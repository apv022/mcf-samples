// Photograph every figure of a built course at 390 px, at the start and after moving controls, on contact sheets.
//   node shots.mjs BUILT_COURSE OUTPUT_DIR [LESSON...]
// Reads moves/<course>.json beside this file: {"figure-id": [{"param": value, ...}, ...]}. A choice is given by its
// position (0, 1, ...), a boolean by true or false, a number by its value, and "time" by a share of the run (0 to 1).
// Needs playwright-core in $TOOLS (default /home/claude/tools-node), Chromium at $CHROMIUM (default /tmp/chromium).
import { createRequire } from "node:module";
import { execFileSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
const here = import.meta.dirname;
const { chromium } = createRequire((process.env.TOOLS ?? "/home/claude/tools-node") + "/")("playwright-core");
const [built, out, ...only] = process.argv.slice(2);
const course = path.basename(path.resolve(built));
const moves = JSON.parse(fs.readFileSync(path.join(here, "moves", course + ".json"), "utf8"));
fs.rmSync(out, { recursive: true, force: true });
fs.mkdirSync(out, { recursive: true });
const html = path.join(out, "html");
execFileSync("node", [path.join(here, "../../../mcf-npm/dist/src/cli.js"), "compile", built, "--output", html]);
const site = fs.readdirSync(html).map((n) => path.join(html, n, "lessons")).find((n) => fs.existsSync(n));
const browser = await chromium.launch({ executablePath: process.env.CHROMIUM ?? "/tmp/chromium", args: ["--no-sandbox", "--headless=new"] });
const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
page.on("pageerror", (e) => console.log("page error:", e.message));
const pictures = [], known = new Set();
const lessons = fs.readdirSync(site).filter((n) => fs.readFileSync(path.join(site, n), "utf8").includes('data-mcf-figure="'));
for (const lesson of lessons) {
  const name = lesson.replace(/\.html$/, "");
  if (only.length && !only.includes(name)) continue;
  await page.goto("file://" + path.resolve(site, lesson));
  await page.waitForTimeout(500);
  for (const id of await page.$$eval("[data-mcf-figure]", (all) => all.map((e) => e.dataset.mcfFigure))) {
    known.add(id);
    const figure = page.locator(`[data-mcf-figure="${id}"]`).first();
    const shot = async (label) => {
      await page.waitForTimeout(250);
      const file = `${name}-${id}-${pictures.length}.png`;
      await figure.screenshot({ path: path.join(out, file) });
      pictures.push({ file, label: `${id}: ${label}` });
    };
    await shot("start");
    for (const state of moves[id] ?? []) {
      await figure.locator(".mcf-reset").last().click();
      for (const [key, value] of Object.entries(state)) {
        if (key === "time") {
          await figure.locator(".mcf-clock input[type=range]")
            .evaluate((e, share) => { e.value = +e.min + share * (e.max - e.min); e.dispatchEvent(new Event("input", { bubbles: true })); e.dispatchEvent(new Event("change", { bubbles: true })); }, value);
          continue;
        }
        const control = figure.locator(".mcf-control").filter({ has: page.locator(`[id$="-p-${key}"]`) });
        if (!(await control.count())) throw new Error(`${id}: no control for ${key}`);
        if (typeof value === "boolean") await control.locator("input[type=checkbox]").evaluate((e, on) => { if (e.checked !== on) e.click(); }, value);
        else if (await control.locator("input[type=radio]").count()) await control.locator("input[type=radio]").nth(value).evaluate((e) => e.click());
        else if (await control.locator("select").count()) await control.locator("select").selectOption({ index: value });
        else { await control.locator("input[type=number]").fill(String(value)); await control.locator("input[type=number]").press("Enter"); }
      }
      await shot(JSON.stringify(state).replaceAll('"', "").slice(1, -1));
    }
  }
}
for (const id of Object.keys(moves)) if (!only.length && !known.has(id)) console.log("the moves name no figure:", id);
for (let n = 0; n < pictures.length; n += 8) {
  const cells = pictures.slice(n, n + 8).map((p) => `<div><b>${p.label}</b><img src="${p.file}"></div>`).join("");
  fs.writeFileSync(path.join(out, "sheet.html"), `<style>body{margin:8px;display:grid;grid-template-columns:repeat(4,392px);gap:8px;font:13px sans-serif}img{display:block;border:1px solid #999;width:390px}</style>${cells}`);
  await page.setViewportSize({ width: 1610, height: 800 });
  await page.goto("file://" + path.resolve(out, "sheet.html"));
  await page.screenshot({ path: path.join(out, `sheet-${1 + n / 8}.png`), fullPage: true });
}
console.log(`${known.size} figures, ${pictures.length} pictures, ${Math.ceil(pictures.length / 8)} sheets in ${out}`);
await browser.close();
