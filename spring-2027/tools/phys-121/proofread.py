"""Second, independent check: evaluates every purely numeric chain a = b = c printed in the TeX of notes and solutions,
and checks that each numeric prompt names the unit of its key. Usage: python3 proofread.py [PACKAGE_DIR]. Lists suspects; exits 1 if any."""
import sys, os, re, glob, math, yaml
root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../phys-121")
UNITS = r"\\(?:mathrm|text|mathsf)\s*\{[^}]*\}(?:\^\{?-?\d\}?)?"
def group(s, i):                       # s[i] == '{': returns (inside, index after)
    d = 0
    for j in range(i, len(s)):
        d += s[j] == "{"; d -= s[j] == "}"
        if d == 0: return s[i+1:j], j+1
    raise ValueError
def conv(s):
    s = re.sub(UNITS, "", s); s = re.sub(r"\\mathrm\s*[A-Za-z]", "", s)
    for a, b in ((r"\left", ""), (r"\right", ""), (r"\big", ""), (r"\,", ""), (r"\ ", ""), (r"\;", ""), (r"\!", ""), ("{,}", ""), (r"\quad", ""), (r"\qquad", ""), (r"\Omega", ""), (r"\%", ""), ("&", ""), (r"\dfrac", r"\frac"), (r"\tfrac", r"\frac"), (r"\times", "*"), (r"\cdot", "*"), (r"\pi", "(pi)"), ("[", "("), ("]", ")"), (r"^\circ", "")): s = s.replace(a, b)
    s = re.sub(r"([\d.]+)\s*\*\s*10\^\{?(-?\d+)\}?", r"(\1*10**(\2))", s)          # 3.0 x 10^8 is one number
    out, i = "", 0
    while i < len(s):
        if s.startswith(r"\frac", i):
            i += 5; ab = []
            for _ in range(2):
                while s[i] == " ": i += 1
                if s[i] == "{": g, i = group(s, i)
                else: g, i = s[i], i+1
                ab.append(conv(g))
            out += f"(({ab[0]})/({ab[1]}))"
        elif s.startswith(r"\sqrt", i):
            i += 5
            while s[i] == " ": i += 1
            if s[i] == "{": g, i = group(s, i)
            else: g, i = s[i], i+1
            out += f"sqrt({conv(g)})"
        elif (m := re.match(r"\\(sin|cos|tan|ln)(\^\{?-1\}?|\^2)?\s*(\([^()]*\)|[\d.]+)", s[i:])):
            f, p, a = m.groups(); i += m.end(); a = a.strip("()"); a = conv(a)
            if p and "1" in p: out += f"a{f}d({a})"
            else: out += f"({f}d({a}))"+("**2" if p else "")
        elif s[i] == "^":
            i += 1
            if s[i] == "{": g, i = group(s, i)
            else: g, i = s[i], i+1
            out += f"**({conv(g)})"
        else: out += s[i]; i += 1
    if re.search(r"[A-Za-z\\{}_]", re.sub(r"\b(sqrt|a?sind|a?cosd|a?tand|lnd|pi)\b", "", out)): raise ValueError
    out = re.sub(r"\s+", " ", out).strip()
    out = re.sub(r"(?<=[\d)])\s*(?=\()", "*", out); out = re.sub(r"(?<=\))\s*(?=[\d]|sqrt|a?sind|a?cosd|a?tand|lnd)", "*", out); out = re.sub(r"(?<=\d)(?=sqrt|a?sind|a?cosd|a?tand|lnd)", "*", out)
    out = re.sub(r"\b(a?sind|a?cosd|a?tand|lnd|sqrt)\*\(", r"\1(", out)
    return out
R, D = math.radians, math.degrees
ENV = dict(pi=math.pi, sqrt=math.sqrt, sind=lambda x: math.sin(R(x)), cosd=lambda x: math.cos(R(x)), tand=lambda x: math.tan(R(x)), asind=lambda x: D(math.asin(x)), acosd=lambda x: D(math.acos(x)), atand=lambda x: D(math.atan(x)), lnd=math.log, __builtins__={})
# unit definitions, deliberate rounding and radians: read by eye and correct
KNOWN = {
    ('1\\ \\mathrm{kWh}', '(1000\\ \\mathrm W)(3600\\ \\mathrm s)'),
    ('0.03/8.99', '0.003'),
    ('1\\ \\mathrm u', '1.66\\times10^{-27}'),
    ('1\\ \\mathrm{eV}', '1.60\\times10^{-19}'),
    ('250\\ \\mathrm{eV}', '4.00\\times10^{-17}'),
    ('1.50\\sin45^\\circ', '1.06>1'),
    ('\\sin^{-1}(1/1.50)', '41.8^\\circ<45^\\circ'),
    ('(208)^2(0.400)', '17'),
    ('\\sin0.05', '0.04998'),
    ('\\tan0.05', '0.05004'),
    ('\\sqrt{(0.010)^2+(0.020)^2}', '0.022'),
    ('9.14/3600', '0.15^\\circ'),
    ('1.10^\\circ', '0.01920'),
}
n = 0; sus = []
def chain(tex, where):
    global n
    prev = None
    for seg in re.split(r"=|\\approx|\\\\|\\Rightarrow|;|,\s", tex):
        try: v = float(eval(conv(seg), ENV)) if re.search(r"\d", seg) else None
        except Exception: v = None
        if v is not None and prev is not None and v and prev[0]:
            n += 1; r = abs(v/prev[0]); k = round(math.log10(r)) if r else 0
            if k % 1 == 0 and abs(r/10**k-1) > 0.012 or v*prev[0] < 0 or k not in (0, 2, 3, 6, 9, 12, -2, -3, -4, 4, -6, -9, -12): (prev[1].strip(), seg.strip()) in KNOWN or sus.append(f"{where}: {prev[1].strip()[:80]}  ->  {seg.strip()[:60]}   ({prev[0]:.5g} vs {v:.5g})")
        prev = (v, seg) if v is not None else None
        if v is None: prev = None
for p in sorted(glob.glob(f"{root}/chapters/*/lessons/*.mcf")):
    src = open(p, encoding="utf8").read(); lid = os.path.basename(p)[:-4]
    for m in re.finditer(r"\$\$(.+?)\$\$|\$([^$\n]+?)\$", src, flags=re.S):
        line = src.count("\n", 0, m.start())+1; tex = (m.group(1) or m.group(2)).replace("''", "'")
        for part in re.split(r",\\qquad|\\quad|\\qquad|\\\\", tex): chain(part, f"{lid}:{line}")
    for y in re.findall(r"^```mcf-question\n(.*?)^```$", src, flags=re.M | re.S):
        q = yaml.safe_load(y)
        if q["type"] == "numeric" and q.get("unit"):
            u = q["unit"]; t = q["prompt"]; flat = re.sub(r"\\mathrm|\\text|[{}$\\, ~]", "", t).replace("^2", "²").replace("^3", "³").replace("^-1", "⁻¹").replace("^", "")
            names = {"m⁻³": ["m-3", "per m³", "m^-3"], "deg": ["degree"], "D": ["dioptre", "D"], "%": ["percent"], "Ω": ["Ω", "Omega"]}.get(u, [u, u.replace("^", ""), u.replace("^2", "²").replace("^3", "³").replace("^-1", "⁻¹"), u.replace("·", ""), u.replace("Ω", "Omega")])
            if not any(k.replace(" ", "") in flat for k in names): sus.append(f"{lid}/{q['id']}: unit {u} not named in the prompt")
print("\n".join(sus)); print(f"{n} printed equalities evaluated, {len(sus)} suspects"); sys.exit(1 if sus else 0)
