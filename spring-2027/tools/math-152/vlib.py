"""Helpers for independent answer checks. Each checks/*.py file calls num / choice / choices / match on (lesson, question)."""
import math, re, glob, os, yaml
import numpy as np, sympy as sp
from scipy import integrate, optimize
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../math-152'))
FENCE = re.compile(r'^```+mcf-question\n([\s\S]*?)^```+$', re.M)
def load():
    """All questions keyed by (lesson id, question id)."""
    out = {}
    for f in sorted(glob.glob(ROOT + '/chapters/*/lessons/*.mcf')):
        src = open(f).read(); lid = yaml.safe_load(src.split('---\n')[1])['id']
        for m in FENCE.finditer(src):
            q = yaml.safe_load(m.group(1)); k = (lid, q['id'])
            assert k not in out, f'duplicate {k}'
            out[k] = q
    return out
Q = load(); done, bad = {}, []
def _q(l, q):
    if (l, q) not in Q: bad.append(f'{l}/{q}: no such question'); return None
    if (l, q) in done: bad.append(f'{l}/{q}: checked twice')
    return Q[l, q]
def num(l, q, value, note=None):
    """The keyed number must equal the recomputed value to rounding, i.e. well inside its own tolerance."""
    d = _q(l, q); value = float(value)
    if d is None: return
    done[l, q] = 'num'
    if d['type'] != 'numeric': bad.append(f'{l}/{q}: not numeric'); return
    tol = d.get('tolerance', 0); tol = {'absolute': tol} if not isinstance(tol, dict) else tol
    width = max(tol.get('absolute', 0), tol.get('relative', 0)*abs(d['answer']))
    if abs(value-d['answer']) > max(0.5*width, 1e-9): bad.append(f'{l}/{q}: keyed {d["answer"]}, computed {value:.8g}, tolerance {width:.3g}')
def choice(l, q, test, opts=None):
    """multiple_choice / multiple_select / true_false: test(option value) must be True for exactly the keyed option(s).
    opts maps every option id to a value; without it the value is the id itself."""
    d = _q(l, q)
    if d is None: return
    done[l, q] = 'choice'
    if d['type'] == 'true_false':
        if bool(test) != d['answer']: bad.append(f'{l}/{q}: true_false key wrong')
        return
    ids = [o['id'] for o in d['options']]
    if opts is None: opts = {i: i for i in ids}
    if set(ids) != set(opts): bad.append(f'{l}/{q}: option ids {ids} vs {sorted(opts)}'); return
    right = {i for i in ids if bool(test(opts[i]))}
    key = set(d['answer']) if isinstance(d['answer'], list) else {d['answer']}
    if right != key: bad.append(f'{l}/{q}: keyed {sorted(key)}, computed {sorted(right)}')
def near(v, tol=1e-6): return lambda o: abs(float(o)-float(v)) <= tol*max(1, abs(float(v)))
def match(l, q, mapping):
    d = _q(l, q)
    if d is None: return
    done[l, q] = 'match'
    if d['answer'] != mapping: bad.append(f'{l}/{q}: keyed {d["answer"]}, computed {mapping}')
x, t, u, n, k = sp.symbols('x t u n k', real=True)
def quad(f, a, b, **kw): return integrate.quad(f, a, b, limit=400, **kw)[0]
def anti(f, pts=(0.3, 0.7, 1.1), var=x):
    """test for antiderivative options: derivative matches f at sample points"""
    f = sp.sympify(f)
    def test(F):
        D = sp.diff(sp.sympify(F), var)
        return all(abs(complex(sp.N(D.subs(var, p)-f.subs(var, p)))) < 1e-8 for p in pts)
    return test
def same(f, pts=(0.3, 0.7, 1.1), var=x):
    """test for options that are functions equal to f"""
    f = sp.sympify(f)
    return lambda g: all(abs(complex(sp.N((sp.sympify(g)-f).subs(var, p)))) < 1e-8 for p in pts)
