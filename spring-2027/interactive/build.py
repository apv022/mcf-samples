#!/usr/bin/env python3
"""Build the interactive edition (MCF 1.2-rc.1) of a course: its 1.1 package plus the overlay in this folder.

    python3 build.py math-152 math-232 --out /tmp/interactive

README.md describes the overlay files. Every surprise is an error: nothing is skipped or guessed.
"""
import argparse
import difflib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
COURSES = HERE.parent
REPOS = HERE.parents[2]  # the folder that holds mcf-samples, mcf-go, mcf-npm and mcf-python side by side
MCF = "1.2-rc.1"
VERSION = "1.1.0"
QUESTION_TYPES = {"expression", "matrix", "manipulative", "observation", "code"}
FENCES = {"figure": "mcf-figure", "steps": "mcf-steps"}


class BuildError(Exception):
    pass


# --- YAML: the 1.2 core schema that MCF uses, not PyYAML's 1.1 (where "yes" is a boolean and 1e-3 a string).

class Loader(yaml.SafeLoader):
    pass


class Dumper(yaml.SafeDumper):
    def ignore_aliases(self, data):
        return True


FLOAT = re.compile(r"^[-+]?(\.[0-9]+|[0-9]+(\.[0-9]*)?)([eE][-+]?[0-9]+)?$")
Loader.yaml_implicit_resolvers = {}
for tag, pattern, first in [
    ("null", r"^(~|null|Null|NULL|)$", ["~", "n", "N", ""]),
    ("bool", r"^(true|True|TRUE|false|False|FALSE)$", list("tTfF")),
    ("int", r"^[-+]?[0-9]+$", list("-+0123456789")),
    ("float", FLOAT.pattern, list("-+.0123456789")),
]:
    Loader.add_implicit_resolver("tag:yaml.org,2002:" + tag, re.compile(pattern), first)
Loader.add_constructor("tag:yaml.org,2002:int", lambda l, n: int(n.value))
Loader.add_constructor("tag:yaml.org,2002:float", lambda l, n: float(n.value))
Dumper.add_implicit_resolver("tag:yaml.org,2002:float", FLOAT, list("-+.0123456789"))


def mapping(loader, node):
    out = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=True)
        if key in out:
            raise BuildError(f"line {key_node.start_mark.line + 1}: duplicate key {key!r}")
        out[key] = loader.construct_object(value_node, deep=True)
    return out


Loader.add_constructor("tag:yaml.org,2002:map", mapping)
Dumper.add_representer(str, lambda d, s: d.represent_scalar(
    "tag:yaml.org,2002:str", s, style="|" if "\n" in s else None))


def load(text, where):
    try:
        return yaml.load(text, Loader)
    except (yaml.YAMLError, BuildError) as error:
        raise BuildError(f"{where}: {error}") from None


def fence(info, content):
    body = yaml.dump(content, Dumper=Dumper, sort_keys=False, allow_unicode=True, width=10**9)
    ticks = "`" * max(3, 1 + max((len(run) for run in re.findall("`+", body)), default=0))
    return [ticks + info, *body.rstrip("\n").split("\n"), ticks]


def fields(entry, required, optional, where):
    if not isinstance(entry, dict):
        raise BuildError(f"{where}: must be a mapping")
    missing, unknown = required - entry.keys(), entry.keys() - required - optional
    if missing or unknown:
        raise BuildError(f"{where}: missing {sorted(missing)}, unknown {sorted(unknown)}")


# --- Lessons

class Lesson:
    """The source lines of a lesson, with its activities, fences and question fences located."""

    def __init__(self, path):
        self.path = path
        self.lines = path.read_text(encoding="utf-8").split("\n")
        self.id = load("\n".join(self.lines[1:self.lines.index("---", 1)]), path)["id"]
        self.activities = {}   # id -> (type, first body line, line of :::mcf-end)
        self.questions = {}    # (activity, question) -> last line of the fence
        self.fenced = set()    # every line of a fenced block
        self.added = {}        # line -> blocks to insert after it
        self.replaced = {}     # line -> block that takes its place
        self.scan()

    def scan(self):
        lines, n = self.lines, 0
        while n < len(lines):
            if lines[n] != ":::mcf-activity":
                n += 1
                continue
            close = lines.index(":::", n)
            head = load("\n".join(lines[n + 1:close]), self.path)
            start = n = close + 1
            while lines[n] != ":::mcf-end":
                opened = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", lines[n])
                if opened:
                    first, marker = n, opened[1]
                    n += 1
                    while not re.match(rf"^ {{0,3}}{re.escape(marker[0])}{{{len(marker)},}} *$", lines[n]):
                        n += 1
                    self.fenced.update(range(first, n + 1))
                    if opened[2].strip() == "mcf-question":
                        question = load("\n".join(lines[first + 1:n]), self.path)
                        self.questions[head["id"], question["id"]] = n
                n += 1
            self.activities[head["id"]] = (head["type"], start, n)

    def activity(self, name, where):
        if name not in self.activities:
            raise BuildError(f"{where}: no activity {name!r}; the lesson has {sorted(self.activities)}")
        return self.activities[name]

    def find(self, activity, test, what, where):
        _, start, end = self.activity(activity, where)
        hits = [n for n in range(start, end) if n not in self.fenced and test(self.lines[n])]
        if len(hits) != 1:
            close = difflib.get_close_matches(what, self.lines[start:end], 1, 0.3) if not hits else []
            what += f" (closest line: {close[0]!r})" if close else ""
            raise BuildError(f"{where}: {what} occurs {len(hits)} times in activity {activity!r}, not once")
        return hits[0]

    def insert(self, entry, assets, where):
        fields(entry, {"activity", "block", "content"}, {"after", "replace_image"}, where)
        if ("after" in entry) == ("replace_image" in entry):
            raise BuildError(f"{where}: give exactly one of after and replace_image")
        if entry["block"] not in FENCES:
            raise BuildError(f"{where}: block must be one of {sorted(FENCES)}")
        content = dict(entry["content"])
        if "after" in entry:
            line = self.find(entry["activity"], lambda s: s == entry["after"], f"line {entry['after']!r}", where)
            if self.lines[line + 1].strip():
                raise BuildError(f"{where}: the line after {entry['after']!r} is not blank, so the block would "
                                 "split a paragraph; name the last line of the paragraph")
            self.added.setdefault(line, []).append(fence(FENCES[entry["block"]], content))
            return
        if entry["block"] != "figure":
            raise BuildError(f"{where}: only a figure can replace an image")
        image = entry["replace_image"]
        names = {image} | {"asset:" + a["id"] for a in assets if a["source"] == image}
        line = self.find(entry["activity"], lambda s: any(re.fullmatch(
            rf"!\[.*\]\((\.\./)*{re.escape(name)}(\s.*)?\)", s) for name in names), f"a line with only the image {image!r}", where)
        fallback = dict(content.get("fallback") or {})
        if "image" in fallback:
            raise BuildError(f"{where}: the replaced image becomes fallback.image; don't write one")
        content["fallback"] = {"image": image, **fallback}
        self.replaced[line] = fence(FENCES["figure"], content)

    def add_question(self, entry, where):
        fields(entry, {"activity", "after_question", "content"}, set(), where)
        kind = self.activity(entry["activity"], where)[0]
        if kind != "practice":
            raise BuildError(f"{where}: {entry['activity']!r} is {kind}; new questions go into practice only")
        content = entry["content"]
        if content.get("type") not in QUESTION_TYPES:
            raise BuildError(f"{where}: type must be one of {sorted(QUESTION_TYPES)}")
        key = entry["activity"], entry["after_question"]
        if key not in self.questions:
            raise BuildError(f"{where}: no question {key[1]!r} in activity {key[0]!r}")
        self.added.setdefault(self.questions[key], []).append(fence("mcf-question", content))

    def write(self):
        out = []
        for n, line in enumerate(self.lines):
            out += self.replaced.get(n, [line])
            for block in self.added.get(n, []):
                out += ["", *block]
        self.path.write_text("\n".join(out), encoding="utf-8")


# --- Courses

def set_once(text, key, value, where):
    text, count = re.subn(rf"^{key}: .*$", f'{key}: "{value}"', text, flags=re.M)
    if count != 1:
        raise BuildError(f"{where}: expected one line '{key}: ...', found {count}")
    return text


def build(course, target):
    source, overlay = COURSES / course, HERE / course
    files = sorted(overlay.glob("*.yaml"))
    strays = [p.name for p in overlay.iterdir() if p not in files and p.name != "assets"] if overlay.is_dir() else []
    if not files or strays:
        raise BuildError(f"{overlay}: needs *.yaml overlays and at most a folder 'assets'; found {len(files)} "
                         f"overlays and {strays}")
    shutil.copytree(source, target)
    for extra in sorted((overlay / "assets").rglob("*")):
        if extra.is_file():
            copy = target / extra.relative_to(overlay)
            if copy.exists():
                raise BuildError(f"{extra}: the course already has this file")
            copy.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(extra, copy)
    manifest = target / "manifest.yaml"
    text = manifest.read_text(encoding="utf-8")
    assets = load(text, manifest).get("assets") or []
    manifest.write_text(set_once(set_once(text, "mcf", MCF, manifest), "version", VERSION, manifest), encoding="utf-8")
    lessons = {}
    for path in sorted(target.glob("chapters/*/lessons/*.mcf")):
        lesson = Lesson(path)
        lessons.setdefault(lesson.id, []).append(lesson)
    counts = {"figure": 0, "steps": 0, "question": 0}
    for file in files:
        where = file.relative_to(HERE)
        data = load(file.read_text(encoding="utf-8"), where)
        fields(data, {"lesson"}, {"insert", "questions"}, where)
        if file.stem != data["lesson"]:
            raise BuildError(f"{where}: the file name must be the lesson id {data['lesson']!r}")
        found = lessons.get(data["lesson"], [])
        if len(found) != 1:
            raise BuildError(f"{where}: {len(found)} lessons have the id {data['lesson']!r}")
        if not data.get("insert") and not data.get("questions"):
            raise BuildError(f"{where}: adds nothing")
        for n, entry in enumerate(data.get("insert") or [], 1):
            found[0].insert(entry, assets, f"{where}: insert {n}")
            counts[entry["block"]] += 1
        for n, entry in enumerate(data.get("questions") or [], 1):
            found[0].add_question(entry, f"{where}: question {n}")
            counts["question"] += 1
        found[0].write()
    return counts


# --- Validators

def validators(names, scratch):
    commands = {}
    for name in names:
        if name == "go":
            binary = os.environ.get("MCF_GO") or str(scratch / "mcf-go")
            if "MCF_GO" not in os.environ:
                subprocess.run(["go", "build", "-o", binary, "./cmd/mcf-go"], cwd=REPOS / "mcf-go", check=True)
            commands[name] = [binary]
        elif name == "npm":
            commands[name] = ["node", str(REPOS / "mcf-npm/dist/src/cli.js")]
        else:
            commands[name] = [str(REPOS / "mcf-python/.venv/bin/mcf")]
    return commands


def validate(command, package):
    run = subprocess.run([*command, "validate", "--format", "json", str(package)], capture_output=True, text=True)
    try:
        report = json.loads(run.stdout)
    except json.JSONDecodeError:
        return False, [(run.stdout + run.stderr).strip()[-2000:]]
    notes = [f"{d.get('severity', 'error')} {d.get('code')} {d.get('file') or ''}:{d.get('line') or ''} "
             f"[{d.get('object_id') or ''}] {d.get('message')}" for d in report.get("diagnostics", [])]
    return run.returncode == 0 and report.get("valid", True) is not False, notes


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("courses", nargs="+", metavar="COURSE")
    parser.add_argument("--out", required=True, type=Path, help="folder that receives one package per course")
    parser.add_argument("--validators", default="go,npm,python", help="comma-separated subset of go,npm,python")
    args = parser.parse_args()
    names = args.validators.split(",")
    if set(names) - {"go", "npm", "python"}:
        parser.error("--validators takes go, npm and python")
    args.out.mkdir(parents=True, exist_ok=True)
    failed = False
    with tempfile.TemporaryDirectory(dir=args.out, prefix=".build-") as folder:
        scratch = Path(folder)
        commands = validators(names, scratch)
        for course in args.courses:
            final = args.out / course
            try:
                if final.exists() and f'mcf: "{MCF}"' not in (final / "manifest.yaml").read_text(encoding="utf-8"):
                    raise BuildError(f"{final} exists and is not an earlier build; not replacing it")
                counts = build(course, scratch / course)
            except (BuildError, OSError) as error:
                print(f"{course}: FAILED\n  {error}")
                failed = True
                continue
            good = True
            for name, command in commands.items():
                valid, notes = validate(command, scratch / course)
                print(f"{course}: {name} {'valid' if valid else 'INVALID'}", *notes, sep="\n  ")
                good = good and valid
            if good:
                if final.exists():
                    shutil.rmtree(final)
                (scratch / course).rename(final)
                print(f"{course}: {counts['figure']} figures, {counts['steps']} steps blocks, "
                      f"{counts['question']} new questions -> {final}")
            else:
                print(f"{course}: FAILED, nothing written")
                failed = True
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
