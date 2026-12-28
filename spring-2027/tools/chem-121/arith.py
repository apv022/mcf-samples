#!/usr/bin/env python3
"""Checks the arithmetic written out in CHEM 121 notes, hints and explanations.

Every math span is split at = and \\approx. Neighbouring parts that are purely numerical (units dropped, fractions, powers,
roots and logarithms evaluated) must agree within the rounding of the shorter one. Parts that contain letters are skipped.
Prints the disagreements; ACCEPT lists the ones that were looked at and are right (unit changes, deliberate wrong values).
Usage: python3 arith.py [-a]     (-a also prints accepted ones). Exit status 1 if an unaccepted disagreement remains.
"""
import glob, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); COURSE = os.path.join(HERE, '..', '..', 'chem-121')
def group(s, i):
    d = 0
    for j in range(i, len(s)):
        d += (s[j] == '{')-(s[j] == '}')
        if d == 0: return s[i+1:j], j+1
    raise ValueError
def conv(s):
    s = re.sub(r'\\(?:left|right|displaystyle|,|;|!|quad|qquad)(?![a-z])', ' ', s)
    s = re.sub(r'\\(?:text|mathrm)\{[^{}]*\}(?:\^\{?-?\d\}?)?', ' ', s)   # units and words
    while True:
        m = re.search(r'\\[dt]?frac\s*(?=[\d{])', s)
        if not m: break
        i = m.end(); a = []
        for _ in 2*[0]:
            while s[i] == ' ': i += 1
            if s[i] == '{': g, i = group(s, i)
            else: g = s[i]; i += 1
            a.append(g)
        s = s[:m.start()]+f'(({a[0]})/({a[1]}))'+s[i:]
    s = re.sub(r'\\sqrt\s*\{', r'sqrt{', s)
    s = re.sub(r'\\sqrt\s*(\d)', r'sqrt{\1}', s)
    s = s.replace(r'\log_{10}', 'lg').replace(r'\ln', 'log').replace(r'\sin', 'sin').replace(r'\cos', 'cos').replace(r'\pi', '(pi)').replace(r'\times', '*').replace(r'\cdot', '*').replace(r'\%', '')
    s = s.replace('−', '-').replace('{', '(').replace('}', ')').replace('[', '(').replace(']', ')').replace('^', '**').replace('\\', ' ')
    s = re.sub(r'(?<=\d) (?=\d{3}\b)', '', s)
    s = re.sub(r'\b(lg|log|sin|cos|sqrt)\s*([\d.]+)', r'\1(\2)', s)
    s = re.sub(r'(?<=[\d).])\s*(?=\(|lg|log|sqrt|sin|cos)', '*', s)
    s = re.sub(r'(lg|log|sqrt|sin|cos)\*\(', r'\1(', s)
    s = re.sub(r'\)\s*(?=[\d.])', ')*', s)
    s = re.sub(r'(?<![\d.*])(\d[\d.]*)\s*\*\s*10\*\*\s*\(\s*([-+]?\d+)\s*\)', r'(\1*10**(\2))', s)   # a power of ten belongs to its number
    s = re.sub(r'(?<![\d.*])(\d[\d.]*)\s*\*\s*10\*\*\s*(\d)', r'(\1*10**(\2))', s)
    return s.strip()
NAMES = dict(log=math.log, lg=math.log10, sqrt=math.sqrt, sin=lambda d: math.sin(math.radians(d)), cos=lambda d: math.cos(math.radians(d)), pi=math.pi)
def number(s):
    """(value, half a unit in the last place, is a bare number) or None"""
    try: t = conv(s)
    except ValueError: return None   # an unclosed group: the span was split inside a fraction
    if not re.search(r'\d', t) or re.search(r'[A-Za-z]', re.sub(r'lg|log|sqrt|sin|cos|pi', '', t)) or re.search(r'[°$&<>,;:|_]', t): return None
    if t.count('(') != t.count(')'): return None
    try: v = eval(t, {'__builtins__': {}}, NAMES)
    except Exception: return None
    if not isinstance(v, (int, float)): return None
    m = re.fullmatch(r'[-+]?\s*\(?(\d+)(?:\.(\d+))?\s*(?:\*\s*10\*\*\(?\s*([-+]?\d+)\s*\)?)?\)?', t)
    if m: return float(v), 0.5*10.0**(-len(m.group(2) or '')+int(m.group(3) or 0)), True
    return float(v), 0.0, False
def spans(t):
    for m in re.finditer(r'\$\$(.+?)\$\$|\$([^$\n]+?)\$', t, re.S): yield (m.group(1) or m.group(2)), m.start(), t[m.end():m.end()+12]
def problems(t):
    out = []; n = 0
    for s, pos, after in spans(t):
        after_all = after if re.match(r'\s*(k?J|m?mol|m?L|k?Pa|m?g|bar|mbar|[pn]m)\b', after) else ''
        after_all = 'text' if after_all else ''
        for row in re.split(r'\\\\|\\qquad|\\quad|\\Rightarrow|,\\ |;', s):
            parts = re.split(r'=|\\approx', row.replace('&', ''))
            vals = [number(p) for p in parts]
            for (p, a), (q, b) in zip(zip(parts, vals), list(zip(parts, vals))[1:]):
                if a is None or b is None: continue
                n += 1
                if any(abs(abs(a[0]*k)-abs(b[0])) <= 0.0045*abs(b[0])+b[1]+k*a[1] for k in (1e3, 1e-3)) and re.search(r'text|mathrm', p+q+after_all): continue   # unit change such as J to kJ
                tol = a[1]+b[1]+0.0006*max(abs(a[0]), abs(b[0]))
                if not a[2]: tol += 0.0035*abs(a[0])       # factors in the product are themselves rounded
                if abs(a[0]-b[0]) > tol*1.02 and abs(a[0]*100-b[0]) > 100*tol+b[1]: out.append((pos, f'{p.strip()}  =?=  {q.strip()}   [{a[0]:.6g} / {b[0]:.6g}]'))
    return out, n
ACCEPT = [l.rstrip('\n') for l in open(os.path.join(HERE, 'arith_accept.txt'), encoding='utf8')] if os.path.exists(os.path.join(HERE, 'arith_accept.txt')) else []
def main():
    bad = tot = acc = 0
    for f in sorted(glob.glob(os.path.join(COURSE, 'chapters/*/lessons/*.mcf'))):
        t = open(f, encoding='utf8').read(); lid = re.search(r'^id: (\S+)', t, re.M).group(1); pr, n = problems(t); tot += n
        for pos, msg in pr:
            key = lid+' :: '+re.sub(r'\s+', ' ', msg)
            if key in ACCEPT:
                acc += 1
                if '-a' in sys.argv: print('accepted', key)
                continue
            bad += 1; print(key)
    print(f'{tot} written equalities checked, {acc} accepted by hand, {bad} open'); return 1 if bad else 0
if __name__ == '__main__': sys.exit(main())
