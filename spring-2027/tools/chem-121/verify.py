#!/usr/bin/env python3
"""Recomputes the keyed answers of CHEM 121 and compares them with the YAML in the .mcf lessons.

checks.py holds one line per question: lesson id, question id, a Python expression built only from the numbers in the
prompt and the data tables below, and (for non-numeric questions) the number that must appear in the keyed answer.
Exit status is non-zero on any mismatch, unknown question, or numeric question without a check.
"""
import difflib, glob, math, os, re, sys
import numpy as np, yaml
from checks import CHECKS
HERE = os.path.dirname(os.path.abspath(__file__))
COURSE = os.path.join(HERE, '..', '..', 'chem-121')

# CIAAW/IUPAC abridged standard atomic weights
AW = dict(H=1.0080, He=4.0026, Li=6.94, Be=9.0122, B=10.81, C=12.011, N=14.007, O=15.999, F=18.998, Ne=20.180, Na=22.990, Mg=24.305,
          Al=26.982, Si=28.085, P=30.974, S=32.06, Cl=35.45, Ar=39.95, K=39.098, Ca=40.078, Ti=47.867, V=50.942, Cr=51.996, Mn=54.938,
          Fe=55.845, Co=58.933, Ni=58.693, Cu=63.546, Zn=65.38, Br=79.904, Kr=83.798, Sr=87.62, Ag=107.87, Sn=118.71, I=126.90,
          Xe=131.29, Cs=132.91, Ba=137.33, W=183.84, Pt=195.08, Au=196.97, Pb=207.2)
SYM = ('H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd '
       'In Sn Sb Te I Xe Cs Ba').split()
def comp(f):
    """Element counts of a formula such as Ca(OH)2 or CuSO4.5H2O."""
    tot = {}
    for part in f.split('.'):
        m = re.match(r'(\d*)(.*)', part); k = int(m.group(1) or 1); s = m.group(2)
        stack = [{}]
        for t in re.finditer(r'([A-Z][a-z]?)(\d*)|(\()|(\))(\d*)', s):
            if t.group(3): stack.append({})
            elif t.group(4):
                d = stack.pop(); n = int(t.group(5) or 1)
                for e, c in d.items(): stack[-1][e] = stack[-1].get(e, 0) + c*n
            else: stack[-1][t.group(1)] = stack[-1].get(t.group(1), 0) + int(t.group(2) or 1)
        for e, c in stack[0].items(): tot[e] = tot.get(e, 0) + c*k
    return tot
def M(f): return sum(AW[e]*n for e, n in comp(f).items())
def pct(e, f): return 100*AW[e]*comp(f)[e]/M(f)
def Z(s): return SYM.index(s)+1
def val(s):
    z = Z(s)
    for ng in (54, 36, 18, 10, 2, 0):
        if z > ng: v = z-ng; break
    return v if v <= 2 and ng else (v-10 if ng >= 18 and v > 12 else v)
def ve(f, charge=0): return sum(val(e)*n for e, n in comp(f).items()) - charge
SUB = ['1s','2s','2p','3s','3p','4s','3d','4p','5s','4d','5p','6s','4f','5d','6p','7s','5f','6d','7p']
def config(n):
    out = {}
    for s in SUB:
        c = min(n, {'s':2,'p':6,'d':10,'f':14}[s[-1]]); 
        if c: out[s] = c
        n -= c
    return out
def unpaired(cfg):
    u = 0
    for s, c in cfg.items():
        o = {'s':1,'p':3,'d':5,'f':7}[s[-1]]; u += c if c <= o else 2*o-c
    return u
def mo(n, sp_mixing=True):
    """(bond order, unpaired electrons) for a homonuclear diatomic with n valence electrons in 2s/2p."""
    lv = [('b',1),('a',1)] + ([('b',2),('b',1)] if sp_mixing else [('b',1),('b',2)]) + [('a',2),('a',1)]
    b = a = u = 0
    for k, deg in lv:
        c = min(n, 2*deg); n -= c; b += c*(k=='b'); a += c*(k=='a'); u += c if c <= deg else 2*deg-c
    return (b-a)/2, u
HF = {'H2O(l)':-285.8,'H2O(g)':-241.8,'CO2(g)':-393.5,'CO(g)':-110.5,'CH4(g)':-74.6,'C2H2(g)':227.4,'C2H4(g)':52.4,'C2H6(g)':-84.0,'C3H8(g)':-103.8,
      'CH3OH(l)':-239.2,'C2H5OH(l)':-277.6,'C6H6(l)':49.1,'CaO(s)':-634.9,'CaCO3(s)':-1207.6,'Ca(OH)2(s)':-985.2,'HCl(g)':-92.3,'HF(g)':-273.3,
      'Al2O3(s)':-1676.0,'Fe2O3(s)':-824.2,'CuO(s)':-157.3,'Cu2O(s)':-168.6,'NH3(g)':-45.9,'NO(g)':91.3,'NO2(g)':33.2,'N2O4(g)':11.1,'NaCl(s)':-411.2,
      'SO2(g)':-296.8,'SO3(g)':-395.7,'NH4NO3(s)':-365.6,'N2H4(l)':50.6,'H2O2(l)':-187.8,'H2S(g)':-20.6,'ZnO(s)':-350.5,'O3(g)':142.7}
def dH(prod, reac): 
    f = lambda d: sum(n*HF.get(s, 0.0) if s in HF else elem(s) for s, n in d.items())
    return f(prod)-f(reac)
def elem(s):
    if len(comp(s.split('(')[0])) == 1: return 0.0
    raise KeyError(s)
BE = {'HH':436,'CH':415,'NH':390,'OH':464,'HF':569,'HCl':432,'HBr':370,'CC':345,'C=C':611,'C#C':837,'CN':290,'C=N':615,'C#N':891,'CO':350,'C=O':741,
      'CO2':799,'C#O':1080,'CF':439,'CCl':330,'NN':160,'N=N':418,'N#N':946,'OO':140,'O=O':498,'FF':160,'ClCl':243,'BrBr':190,'CBr':275}
def bonds(d): return sum(BE[k]*n for k, n in d.items())
PW = {15:1.706,20:2.333,25:3.173,30:4.240,40:7.373,60:19.92,80:47.34,100:101.3}   # water vapour pressure, kPa
h, c, e, NA, kB, R, me = 6.62607015e-34, 299792458.0, 1.602176634e-19, 6.02214076e23, 1.380649e-23, 8.314462618, 9.1093837e-31
RL = 0.0831446  # L bar/(mol K)
RA = 0.082057   # L atm/(mol K)
RH = 2.17987e-18  # J
RINF = 1.0973732e7
def lam(n1, n2, Zz=1): return 1e9/(RINF*Zz**2*abs(1/n1**2-1/n2**2))
def fit(x, y): return tuple(np.polyfit(np.array(x, float), np.array(y, float), 1))   # slope, intercept
def sd(x): return float(np.std(x, ddof=1))
def mean(x): return float(np.mean(x))
def mix(*ts): 
    """final temperature: (m*c, T) pairs"""
    return sum(a*t for a, t in ts)/sum(a for a, _ in ts)
def dom(f, charge=0, H=False):
    """(steric number, lone pairs) of the central atom, written first in f. Outer atoms take 8 electrons each, hydrogens 2."""
    d = comp(f); first = re.match('[A-Z][a-z]?', f).group(0); d[first] -= 1
    nH = d.get('H', 0); n = sum(d.values()); left = ve(f, charge)-8*(n-nH)-2*nH
    if left < 0: left = 0      # multiple bonds make up the octets of the outer atoms
    lp = math.ceil(left/2); return n+lp, lp
SHAPES = {(2,0):'linear',(3,0):'trigonal planar',(3,1):'bent',(4,0):'tetrahedral',(4,1):'trigonal pyramidal',(4,2):'bent',(5,0):'trigonal bipyramidal',
          (5,1):'seesaw',(5,2):'T-shaped',(5,3):'linear',(6,0):'octahedral',(6,1):'square pyramidal',(6,2):'square planar'}
def shape(f, charge=0): return SHAPES[dom(f, charge)]
ONE = {'NH4','Na','K','Li','Rb','Cs','H'}
def soluble(cat, an):
    """The solubility rules of the course for a cation and an anion given without charges."""
    if cat in ONE or an in ('NO3','CH3COO','ClO4','ClO3'): return True
    if an in ('Cl','Br','I'): return cat not in ('Ag','Pb','Hg2')
    if an == 'SO4': return cat not in ('Ba','Sr','Pb','Ca')
    if an == 'OH': return cat in ('Ca','Sr','Ba')
    return False               # carbonate, phosphate, sulfide, chromate, oxalate
def ox(f, el, charge=0, **known):
    """oxidation number of el in f; H +1, O -2, halogens -1 and group 1/2 unless given"""
    st = dict(H=1, O=-2, F=-1, Cl=-1, Br=-1, I=-1, Na=1, K=1, Li=1, Mg=2, Ca=2, Ba=2, Al=3); st.update(known)
    d = comp(f); return (charge-sum(st[e]*n for e, n in d.items() if e != el))/d[el]
IE = dict(H=13.598,He=24.587,Li=5.392,Be=9.323,B=8.298,C=11.260,N=14.534,O=13.618,F=17.423,Ne=21.565,Na=5.139,Mg=7.646,Al=5.986,Si=8.152,P=10.487,S=10.360,
          Cl=12.968,Ar=15.760,K=4.341,Ca=6.113,Br=11.814,Kr=14.000,Rb=4.177,Sr=5.695,I=10.451,Xe=12.130,Cs=3.894,Ba=5.212)   # eV, NIST ASD
NS = {k: v for k, v in globals().items() if not k.startswith('__')}
from math import sqrt, pi, exp, log, log10, sin, cos, radians
NS.update(sqrt=sqrt, pi=pi, exp=exp, log=log, log10=log10, sin=sin, cos=cos, radians=radians)

def structure(Q):
    """Form of every question, and no two questions with nearly the same prompt."""
    bad = 0
    def say(k, m):
        nonlocal bad; print(f'{k[0]}/{k[1]}: {m}'); bad += 1
    for k, q in Q.items():
        if q['type'] in ('essay', 'open_response'): continue
        if not q.get('hint') or not q.get('explanation'): say(k, 'hint or explanation missing')
        if q['type'] in ('multiple_choice', 'multiple_select'):
            if len({re.sub(r'\s', '', o['text']) for o in q['options']}) != len(q['options']): say(k, 'two equal options')
            if not all(o.get('feedback') for o in q['options']): say(k, 'option without feedback')
        if q['type'] == 'numeric':
            t = q.get('tolerance'); t = t if isinstance(t, dict) else {'absolute': t or 0}
            if t.get('relative', 0) > 0.05 and abs(q['answer']) >= 0.1: say(k, 'tolerance above 5%')
    P = [(k, re.sub(r'[\s$\\{}]|text|times', '', q['prompt'])) for k, q in Q.items() if q['type'] == 'numeric']
    for i, (a, p) in enumerate(P):
        for b, r in P[i+1:]:
            if min(len(p), len(r)) < 90: continue      # short prompts that differ only in the molecule are separate exercises
            m = difflib.SequenceMatcher(None, p, r, autojunk=False)
            if m.real_quick_ratio() > 0.90 and m.quick_ratio() > 0.90 and m.ratio() > 0.90: say(a, 'almost the same prompt as '+'/'.join(b))
    return bad
def tables():
    """The data tables printed in the reference chapter are the numbers used here, and values quoted in lessons agree with them."""
    bad = 0; files = glob.glob(os.path.join(COURSE, 'chapters/*/lessons/*.mcf')); T = {}
    for f in files: T[re.search(r'^id: (\S+)', open(f, encoding='utf8').read(), re.M).group(1)] = open(f, encoding='utf8').read()
    num = lambda x: float(x.replace('−', '-').replace('\u00a0', '').replace(' ', ''))
    t = T.get('data-tables', '')
    if t:
        cells = {}
        for l in t.split('\n'):
            if l.startswith('|'):
                c = [x.strip() for x in l.strip('|\n ').split('|')]
                for i in range(len(c)-1): cells.setdefault(c[i], []).append(c[i+1])
        def need(name, val, tol):
            nonlocal bad
            got = [x for x in cells.get(name, []) if re.fullmatch(r'[-−+]?[\d. ]+', x)]
            if not any(abs(num(g)-val) <= tol for g in got): print(f'data-tables: {name} should be {val}, table has {got}'); bad += 1
        els = {}
        for l in t.split('\n'):
            m = re.match(r'\| *(\d+) *\| *([A-Z][a-z]?) *\| *([a-z]+) *\| *([\d.]+) *\|', l)
            if m: els[m.group(2)] = (int(m.group(1)), float(m.group(4)), [x.strip() for x in l.strip('| \n').split('|')])
        for e, w in AW.items():
            if e not in els or abs(els[e][1]-w) > 1e-9: print('data-tables: atomic weight of', e, w, els.get(e)); bad += 1
        for e, (z, _, row) in els.items():
            if e in SYM and Z(e) != z: print('data-tables: atomic number', e, z); bad += 1
            if e in IE and abs(num(row[5])-IE[e]) > 0.006: print('data-tables: ionization energy', e, row[5], IE[e]); bad += 1
        for s, v in HF.items():
            b, st = re.match(r'(.*)\((\w+)\)$', s).groups()
            lab = r'$\text{'+re.sub(r'(\d+)', r'}_{\1}\\text{', b)+'}('+st+')$'
            lab = lab.replace(r'\text{}', ''); need(lab, v, 0.051)
        lab = {'HH':'H–H','CH':'C–H','NH':'N–H','OH':'O–H','HF':'H–F','HCl':'H–Cl','HBr':'H–Br','CC':'C–C','CN':'C–N','CO':'C–O','CO2':'C=O in CO₂','CF':'C–F','CCl':'C–Cl','CBr':'C–Br',
               'NN':'N–N','OO':'O–O','FF':'F–F','ClCl':'Cl–Cl','BrBr':'Br–Br'}
        for k, v in BE.items(): need(lab.get(k, k.replace('#', '≡')), v, 0)
        row = re.search(r'\| \$P\$ / kPa \|(.*)', t).group(1); got = [float(x) for x in row.strip('| ').split('|')]
        if got != list(PW.values()): print('data-tables: water vapour', got); bad += 1
    for lid, t in T.items():
        for m in re.finditer(r'(?<!\d)\\Delta_fH\^\\circ(?:\[|\(|\\!)*\\text\{([A-Za-z0-9_()]+)\}(?:_(\d))?(?:\\text\{([A-Za-z]+)\})?(?:_(\d))?(?:\((\w+)\))?\)*(?:\]|\))?\s*=\s*([-−+]?[\d.]+)', t):
            b = ''.join(x or '' for x in m.groups()[:4]).replace('_', ''); v = num(m.group(6))
            cand = [w for s, w in HF.items() if s.startswith(b+'(')]
            if cand and not any(abs(w-v) < 0.51 for w in cand): print(f'{lid}: quotes formation enthalpy of {b} as {v}, table {cand}'); bad += 1
    return bad
def figures():
    bad = 0; man = yaml.safe_load(open(os.path.join(COURSE, 'manifest.yaml'), encoding='utf8')); used = {}
    for f in glob.glob(os.path.join(COURSE, 'chapters/*/lessons/*.mcf')):
        for alt, a in re.findall(r'!\[([^\]]*)\]\(asset:([a-z0-9-]+)\)', open(f, encoding='utf8').read()):
            used.setdefault(a, []).append(alt)
            if len(alt) < 20: print('short alternative text for', a); bad += 1
    have = {a['id']: a['source'] for a in man['assets']}
    for a in set(have)-set(used): print('unused figure', a); bad += 1
    for a in set(used)-set(have): print('missing figure', a); bad += 1
    disk = {os.path.basename(p) for p in glob.glob(os.path.join(COURSE, 'assets/images/*'))}
    for x in disk ^ {os.path.basename(s) for s in have.values()}: print('image file and manifest differ:', x); bad += 1
    print(f'{len(have)} figures, all used' if not bad else f'{bad} figure problem(s)'); return bad

def main():
    Q = {}
    for f in glob.glob(os.path.join(COURSE, 'chapters/*/lessons/*.mcf')):
        t = open(f, encoding='utf8').read(); lid = re.search(r'^id: (\S+)', t, re.M).group(1)
        for m in re.finditer(r'^```mcf-question\n(.*?)^```$', t, re.S | re.M):
            q = yaml.safe_load(m.group(1)); Q[lid, q['id']] = q
    bad = 0; seen = set()
    for lid, qid, ex, want in CHECKS:
        q = Q.get((lid, qid))
        if q is None: print('no such question', lid, qid); bad += 1; continue
        seen.add((lid, qid))
        try: v = eval(ex, dict(NS))
        except Exception as err: print(lid, qid, 'ERROR', err, ex); bad += 1; continue
        if q['type'] == 'numeric':
            t = q.get('tolerance', 0); t = {'absolute': t} if not isinstance(t, dict) else t
            # the key must sit well inside its own tolerance: half of it
            lim = max(0.5*t.get('absolute', 0), 0.5*t.get('relative', 0)*abs(q['answer']), 1e-9)
            if abs(v-q['answer']) > lim: print(f'{lid}/{qid}: key {q["answer"]} computed {v:.6g}'); bad += 1
        elif want is None:
            if not v: print(f'{lid}/{qid}: check is false: {ex}'); bad += 1
        else:
            if q['type'] == 'multiple_choice': txt = next(o['text'] for o in q['options'] if o['id'] == q['answer']) + ' ' + q.get('explanation', '')
            else: txt = q.get('explanation', '')
            plain = re.sub(r'\\,|[{}\s]', '', txt).replace('−', '-')
            if want.lstrip('+-') not in plain: print(f'{lid}/{qid}: {want} not in keyed text: {txt[:80]}'); bad += 1
            dec = len(want.split('.')[1]) if '.' in want and 'e' not in want else 0
            if abs(v-float(want)) > max(0.01*abs(v), 0.5000001*10.0**-dec if abs(v) >= 1 else 0, 1e-9): print(f'{lid}/{qid}: text says {want}, computed {v:.6g}'); bad += 1
    bad += structure(Q)+tables()+figures()
    num = {k for k, q in Q.items() if q['type'] == 'numeric'}
    for k in sorted(num-seen): print('numeric question without a check', *k); bad += 1
    rest = [q for k, q in Q.items() if q['type'] != 'numeric']; cov = sum(k in seen for k, q in Q.items() if q['type'] != 'numeric')
    print(f'non-numeric questions: {len(rest)}, of which {cov} also have a computed check')
    print(f'{len(Q)} questions, {len(num)} numeric, {len(CHECKS)} recomputed, {bad} problem(s)')
    return 1 if bad else 0
if __name__ == '__main__': sys.exit(main())
