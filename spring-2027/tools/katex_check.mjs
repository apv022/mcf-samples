// Checks every TeX span in an MCF package with KaTeX and looks for control characters that broken YAML escapes leave behind.
// Usage: node katex_check.mjs PACKAGE_DIR   (needs a sibling mcf-npm checkout with node_modules, or MCF_NPM=path)
import { createRequire } from 'node:module';
import { readdirSync, readFileSync, statSync } from 'node:fs';
import { join, dirname, relative } from 'node:path';
import { fileURLToPath } from 'node:url';
const here = dirname(fileURLToPath(import.meta.url));
const npm = process.env.MCF_NPM ?? join(here, '../../../mcf-npm');
const require = createRequire(join(npm, 'package.json'));
const katex = require('katex');
const YAML = require('yaml');
const root = process.argv[2];
let bad = 0, spans = 0;
const report = (file, msg) => { bad++; console.log(`${relative(root, file)}: ${msg}`); };
const walk = (d) => readdirSync(d).flatMap((n) => { const p = join(d, n); return statSync(p).isDirectory() ? walk(p) : [p]; });
function rich(file, text, where) {
  if (/[\u0000-\u0008\u000b-\u001f]/.test(text) || /\t(?:imes|an|heta|au|o\b|ext)/.test(text)) report(file, `control character in ${where} (YAML escape problem?)`);
  const noCode = text.replace(/^( {0,3})(`{3,}|~{3,})[^\n]*\n[\s\S]*?^\1\2[ \t]*$/gm, '').replace(/(`+)[^\n]*?\1/g, '');
  const rest = noCode.replace(/(?<!\\)\$\$([\s\S]*?)(?<!\\)\$\$/g, (_, t) => { check(file, t, true, where); return ' '; })
    .replace(/(?<!\\)\$([^\n$]+)\$/g, (_, t) => { check(file, t, false, where); return ' '; });
  if (/(?<!\\)\$/.test(rest)) report(file, `unpaired $ in ${where}: ${rest.split('\n').find((l) => /(?<!\\)\$/.test(l))?.trim().slice(0, 100)}`);
}
function check(file, tex, displayMode, where) {
  spans++;
  try { katex.renderToString(tex, { displayMode, throwOnError: true, strict: 'ignore' }); }
  catch (e) { report(file, `${where}: ${String(e.message).slice(0, 160)} in ${tex.slice(0, 80)}`); }
}
const each = (file, v, where) => {
  if (typeof v === 'string') rich(file, v, where);
  else if (Array.isArray(v)) v.forEach((x, i) => each(file, x, `${where}[${i}]`));
  else if (v && typeof v === 'object') for (const [k, x] of Object.entries(v)) if (!['id', 'type', 'answer', 'answers', 'extensions', 'expression', 'views', 'definitions', 'model'].includes(k)) each(file, x, `${where}.${k}`);
};
for (const file of walk(root)) {
  if (!file.endsWith('.mcf')) continue;
  const src = readFileSync(file, 'utf8').replace(/\r\n/g, '\n');
  const body = src.replace(/^```+mcf-(question|steps|figure)\n([\s\S]*?)^```+$/gm, (_, kind, y) => {
    try { const q = YAML.parse(y); each(file, q, `${kind} ${q.id}`); } catch (e) { report(file, `${kind} YAML: ${String(e.message).split('\n')[0]}`); }
    return '';
  }).replace(/^:::mcf-activity\n[\s\S]*?^:::$/gm, '').replace(/^---\n[\s\S]*?^---$/m, '');
  rich(file, body, 'notes');
}
console.log(`${spans} TeX spans checked, ${bad} problem(s)`);
process.exit(bad ? 1 : 0);
