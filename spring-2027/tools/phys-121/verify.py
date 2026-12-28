"""Recomputes the keyed answers of PHYS 121 from the givens and compares them with the YAML. Exits 1 on any mismatch.
Usage: python3 verify.py [PACKAGE_DIR]"""
import sys, os, re, glob, math, yaml
import numpy as np, sympy as sp
from scipy.integrate import quad as _quad
from scipy.optimize import brentq
from checks import CHECKS, NOTES
root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../phys-121")
K, e, eps0, mu0, c, g, me, mp, u = 8.99e9, 1.60e-19, 8.85e-12, 4e-7*math.pi, 3.00e8, 9.81, 9.11e-31, 1.67e-27, 1.66e-27
pi, sqrt, exp, ln, log10 = math.pi, math.sqrt, math.exp, math.log, math.log10
sin = lambda d: math.sin(math.radians(d)); cos = lambda d: math.cos(math.radians(d)); tan = lambda d: math.tan(math.radians(d))   # degrees
asin = lambda x: math.degrees(math.asin(x)); acos = lambda x: math.degrees(math.acos(x)); atan = lambda x: math.degrees(math.atan(x)); atan2 = lambda y, x: math.degrees(math.atan2(y, x))
rsin, rcos, hypot = math.sin, math.cos, math.hypot                                                                                  # radians
par = lambda *r: 1/sum(1/x for x in r)
image = lambda f, d: 1/(1/f-1/d)                                                                                                     # thin lens or mirror
quad = lambda f, a, b: _quad(f, a, b)[0]
def solve(A, b): return np.linalg.solve(np.array(A, float), np.array(b, float))
fit = lambda x, y: np.polyfit(x, y, 1)
NS = {k: v for k, v in globals().items() if not k.startswith("__")}
def val(expr):
    v = eval(expr, dict(NS)); return v
def nums(text):
    text = text.replace("\\,", "").replace("{,}", "").replace("−", "-"); out = []
    for m in re.finditer(r"(-?\d+(?:\.\d+)?)(?:\s*\\times\s*10\^\{?(-?\d+)\}?)?", text): out.append(float(m.group(1))*10**int(m.group(2) or 0))
    for m in re.finditer(r"\\t?frac\{?(\d+)\}?\{?(\d+)\}?", text): out += [int(m.group(1))/int(m.group(2))] if int(m.group(2)) else []
    for m in re.finditer(r"(\d+|[A-Za-z}])/([1-9]\d*)", text): out.append((int(m.group(1)) if m.group(1).isdigit() else 1)/int(m.group(2)))
    return out
close = lambda a, b, r=0.02: abs(a-b) <= r*max(abs(a), abs(b)) or abs(a-b) < 1e-30
bad = n_num = n_mc = n_other = n_notes = unchecked_num = 0; seen = set()
for p in sorted(glob.glob(f"{root}/chapters/*/lessons/*.mcf")):
    src = open(p, encoding="utf8").read(); lid = yaml.safe_load(src.split("---\n")[1])["id"]
    for y in re.findall(r"^```mcf-question\n(.*?)^```$", src, flags=re.M | re.S):
        q = yaml.safe_load(y); key = f"{lid}/{q['id']}"; expr = CHECKS.get(key); seen.add(key)
        ex = q.get("explanation", "")
        if q["type"] == "numeric":
            n_num += 1; a = float(q["answer"])
            if expr is None: print("NO CHECK", key); bad += 1; continue
            v = float(val(expr)); t = q["tolerance"]
            rel, ab = t.get("relative", 0), t.get("absolute", 0)
            if not (abs(v-a) <= 0.55*rel*abs(a)+1e-12*abs(a) or abs(v-a) <= max(0.5*ab, 1e-12 if ab else 0)): print(f"MISMATCH {key}: key {a}, recomputed {v:.6g}"); bad += 1
            if not any(close(abs(x), abs(a), 0.021) or (a == 0 and x == 0) for x in nums(ex)): print(f"EXPLANATION {key}: key {a} not stated in explanation"); bad += 1
        elif expr is not None:
            if q["type"] == "multiple_choice":
                n_mc += 1; v = val(expr); opts = {o["id"]: o["text"] for o in q["options"]}
                if isinstance(v, (bool, np.bool_)):
                    if not v: print("FALSE", key); bad += 1
                    continue
                v = v if isinstance(v, tuple) else (v,)
                ok = lambda t: all(any(close(abs(x), abs(float(w)), 0.03) for x in nums(t)) for w in v)
                if not ok(opts[q["answer"]]): print(f"MISMATCH {key}: option '{opts[q['answer']]}' vs {v}"); bad += 1
            else:
                n_other += 1
                if not val(expr): print("FALSE", key); bad += 1
for l, lst in NOTES.items():
    for x in lst:
        ex, w = x.rsplit("~", 1); n_notes += 1; v = val(ex)
        if not close(float(v), float(w), 0.012): print(f"NOTES {l}: {ex.strip()} = {float(v):.6g}, printed {w.strip()}"); bad += 1
for k in set(CHECKS)-seen: print("STALE CHECK", k); bad += 1
print(f"numeric {n_num}, multiple choice {n_mc}, other {n_other}, worked-example values {n_notes}; problems {bad}")
sys.exit(1 if bad else 0)
