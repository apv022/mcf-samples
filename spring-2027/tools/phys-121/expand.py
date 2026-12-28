"""One-way helper: turns the authors' shorthand drafts into MCF 1.1 lessons and collects the answer checks.
Usage: python3 expand.py DRAFTS_DIR PACKAGE_DIR. After the first release edit the .mcf files directly (see README.md)."""
import sys, re, os, glob, random, hashlib, json, yaml
D, P = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
checks, notes_checks = {}, {}
def block(key, text, ind=0):
    text = text.strip("\n"); pad = " "*ind
    if "\n" not in text:
        return f"{pad}{key}: '" + text.strip().replace("'", "''") + "'\n"
    return f"{pad}{key}: |-\n" + "".join((pad+"  "+l.rstrip()+"\n") if l.strip() else "\n" for l in text.split("\n"))
def item(id_, text, extra="", ind=2):
    s = " "*ind+f"- id: {id_}\n"+block("text", text, ind+2)
    return s+(block("feedback", extra, ind+2) if extra else "")
def number(t):
    m, _, x = t.partition("e")
    if not x: return t
    if 0 < int(x) < 6: return f"{float(t):.10g}"
    return (m if "." in m else m+".0")+"e"+(x if x[0] == "-" else "+"+x)
def question(raw, lesson, where):
    lines = raw.strip("\n").split("\n"); h = lines[0].split(); kind, qid = h[1], h[2]; rest = h[3:]
    sec = {"prompt": [], "hint": [], "expl": [], "items": []}; cur = "prompt"; chk = None
    for l in lines[1:]:
        if l.startswith(">> "): cur = "hint"; l = l[3:]
        elif l.startswith("== "): cur = "expl"; l = l[3:]
        elif l.startswith("%% "): chk = l[3:].strip(); continue
        elif (l.startswith("- ") or l.startswith("-* ")) and kind in ("mc", "ms", "match", "order") and cur in ("prompt", "items"): sec["items"].append(l[1:].strip()); cur = "items"; continue
        if cur == "items":
            if l.strip(): sec["items"][-1] += "\n"+l
            continue
        sec[cur].append(l)
    full = {"mc": "multiple_choice", "ms": "multiple_select", "num": "numeric", "match": "matching", "order": "ordering", "tf": "true_false", "sa": "short_answer", "essay": "essay", "open": "open_response"}[kind]
    o = f"```mcf-question\nid: {qid}\ntype: {full}\n"+block("prompt", "\n".join(sec["prompt"]))
    rng = random.Random(int(hashlib.md5((lesson+qid).encode()).hexdigest(), 16))
    if kind in ("mc", "ms"):
        opts = []
        for it in sec["items"]:
            star = it.startswith("*"); it = it.lstrip("*").strip(); tx, _, fb = it.partition(" :: "); opts.append((star, tx.strip(), fb.strip()))
        if "keep" not in rest: rng.shuffle(opts)
        ids = "abcdefgh"; o += "options:\n"+"".join(item(ids[i], t, f) for i, (s, t, f) in enumerate(opts))
        key = [ids[i] for i, x in enumerate(opts) if x[0]]
        assert key and (kind == "ms" or len(key) == 1), f"{where}: {qid} key"
        assert all(x[2] for x in opts) or kind == "ms", f"{where}: {qid} feedback missing"
        o += f"answer: {key[0]}\n" if kind == "mc" else f"answer: [{', '.join(key)}]\nscoring: partial\n"
    elif kind == "num":
        o += f"answer: {number(rest[0])}\n"
        u = (rest[1] if len(rest) > 1 else "-").replace("^2", "²").replace("^3", "³").replace("^-1", "⁻¹").replace("^-3", "⁻³")
        if u != "-": o += f"unit: '{u}'\n"
        rel, ab = 0.02, None
        for r in rest[2:]:
            if r.startswith("r="): rel = float(r[2:])
            if r.startswith("a="): ab = float(r[2:]); rel = None if not any(q.startswith("r=") for q in rest[2:]) else rel
        o += "tolerance:\n"+(f"  absolute: {ab}\n" if ab is not None else "")+(f"  relative: {rel}\n" if rel is not None else "")
    elif kind == "match":
        pairs = [tuple(x.strip() for x in it.split(" => ")) if " => " in it else ("", it.replace("=>", "").strip()) for it in sec["items"]]
        resp = []
        for a, b in pairs:
            if b not in resp: resp.append(b)
        rng.shuffle(resp); reuse = len({b for a, b in pairs if a}) < len([1 for a, b in pairs if a])
        o += "premises:\n"+"".join(item(f"p{i+1}", a) for i, (a, b) in enumerate([p for p in pairs if p[0]]))
        o += "responses:\n"+"".join(item(f"r{i+1}", r) for i, r in enumerate(resp))
        o += "answer:\n"+"".join(f"  p{i+1}: r{resp.index(b)+1}\n" for i, (a, b) in enumerate([p for p in pairs if p[0]]))
        o += "scoring: partial\n"+("reuse_responses: true\n" if reuse else "")
    elif kind == "order":
        n = len(sec["items"]); perm = list(range(n))
        while perm == list(range(n)): rng.shuffle(perm)
        o += "items:\n"+"".join(item(f"s{perm.index(i)+1}" if 0 else f"s{k+1}", sec["items"][i]) for k, i in enumerate(perm))
        o += "answer: ["+", ".join(f"s{perm.index(i)+1}" for i in range(n))+"]\nscoring: partial\n"
    elif kind == "tf": o += f"answer: {rest[0]}\n"
    elif kind == "sa": o += "answers:\n"+"".join(f"  - '{a.strip()}'\n" for a in " ".join(rest).split("|"))
    elif kind == "essay": o += "evaluation: manual\n"+(f"rubric: {rest[0]}\n" if rest else "")
    if sec["hint"]: o += block("hint", "\n".join(sec["hint"]))
    if sec["expl"]: o += block("explanation", "\n".join(sec["expl"]))
    if chk: checks[f"{lesson}/{qid}"] = chk
    if kind not in ("essay", "open") and (not sec["expl"] or not sec["hint"]): print(f"WARN {where}: {qid} lacks hint/explanation")
    if kind == "num" and not chk: print(f"WARN {where}: {qid} numeric without check")
    return o+"```\n"
def lesson(path, out):
    src = open(path, encoding="utf8").read(); head, *acts = re.split(r"^%(?=(?:notes|practice|check|test|assignment)\b)", src, flags=re.M)
    f = dict(re.findall(r"^#(id|title|time|desc) (.+)$", head, flags=re.M)); lid = f["id"]
    fm = f"---\nid: {lid}\n"+block("title", f["title"])+(block("description", f["desc"]) if "desc" in f else "")+f"estimated_duration: {f['time']}\n"
    los = re.findall(r"^#lo (\S+) \| (.+)$", head, flags=re.M)
    if los: fm += "learning_outcomes:\n"+"".join(f"  - id: {a}\n"+block("statement", b, 4) for a, b in los)
    m = re.search(r"^#yaml\n(.*?)^#endyaml$", head, flags=re.M | re.S)
    if m: fm += m.group(1)
    body, comp = "", []
    for a in acts:
        first, _, rest = a.partition("\n"); kind, _, title = first.partition(" ")
        n = sum(1 for x in comp if x[0] == kind); aid = f"{lid}-{kind}"+(f"-{n+1}" if n else "")
        if kind == "assignment":
            title, rub, modes, *mx = [x.strip() for x in title.split("|")]
            body += f"\n:::mcf-activity\ntype: assignment\nid: {aid}\n"+block("title", title)+f"evaluation: manual\nrubric: {rub}\nsubmission:\n  modes: [{modes}]\n"+(f"  maximum_files: {mx[0]}\n" if mx else "")+":::\n\n"
        else:
            typ = {"notes": "notes", "practice": "practice", "check": "assessment", "test": "assessment"}[kind]
            body += f"\n:::mcf-activity\ntype: {typ}\nid: {aid}\n"+block("title", title)+("passing_score: 0.7\n" if typ == "assessment" else "")+("evaluation: automatic\n" if typ == "practice" and "@@ essay" not in rest and "@@ open" not in rest else "")+":::\n\n"
        comp.append((kind, aid))
        for ln in re.findall(r"^%% (.+)$", re.sub(r"^@@ .*?^@@$", "", rest, flags=re.M | re.S), flags=re.M): notes_checks.setdefault(lid, []).append(ln)
        out_txt, pos = "", 0
        for m in re.finditer(r"^@@ .*?(?=^@@$)^@@$\n?", rest, flags=re.M | re.S):
            out_txt += re.sub(r"^%% .*\n", "", rest[pos:m.start()], flags=re.M)+question(m.group(0).rsplit("@@", 1)[0], lid, path); pos = m.end()
        out_txt += re.sub(r"^%% .*\n", "", rest[pos:], flags=re.M)
        body += out_txt.strip("\n")+"\n\n:::mcf-end\n"
    kinds = dict(comp)
    if "notes" in kinds and "check" in kinds:
        fm += f"completion:\n  all:\n    - activity: {kinds['notes']}\n      requirement: viewed\n    - activity: {kinds['check']}\n      requirement: passed\n      minimum_score: 0.7\n"
    open(out, "w", encoding="utf8").write(fm+"---\n"+body)
conf = yaml.safe_load(open(f"{HERE}/course.yaml")); done = []
for ch in conf["chapters"]:
    files = sorted(glob.glob(f"{D}/{ch['id']}/*.txt"))
    if not files: continue
    os.makedirs(f"{P}/chapters/{ch['id']}/lessons", exist_ok=True); names = []
    for p in files:
        n = os.path.basename(p)[:-4]+".mcf"; lesson(p, f"{P}/chapters/{ch['id']}/lessons/{n}"); names.append(n)
    open(f"{P}/chapters/{ch['id']}/chapter.yaml", "w").write(f"id: {ch['id']}\n"+block("title", ch["title"])+block("description", ch["description"])+"lessons:\n"+"".join(f"  - lessons/{n}\n" for n in names)); done.append(ch["id"])
man = conf["manifest"].rstrip("\n")+"\n"
figs = json.load(open(f"{HERE}/figures.json")) if os.path.exists(f"{HERE}/figures.json") else []
if figs: man += "assets:\n"+"".join(f"  - id: {g['id']}\n    source: assets/images/{g['id']}.svg\n    media_type: image/svg+xml\n"+block("title", g["title"], 4)+block("description", g["desc"], 4)+"    creator: Theoria course team\n    license: CC-BY-4.0\n" for g in figs)
for g in conf.get("data", []): man += f"  - id: {g['id']}\n    source: {g['source']}\n    media_type: text/csv\n"+block("title", g["title"], 4)+block("description", g["desc"], 4)+"    creator: Theoria course team\n    license: CC-BY-4.0\n"
man += "chapters:\n"+"".join(f"  - source: chapters/{c}\n" for c in done)
open(f"{P}/manifest.yaml", "w").write(man)
with open(f"{HERE}/checks.py", "w") as fh:
    fh.write('"""Independent recomputation of every keyed calculation: CHECKS["lesson/question"] is an expression in the givens.\nNOTES holds worked-example values as "expression ~ value printed in the notes"."""\nCHECKS = {\n')
    for k, v in checks.items(): fh.write(f"    {k!r}: {v!r},\n")
    fh.write("}\nNOTES = {\n")
    for k, v in notes_checks.items(): fh.write(f"    {k!r}: [\n"+"".join(f"        {x!r},\n" for x in v)+"    ],\n")
    fh.write("}\n")
