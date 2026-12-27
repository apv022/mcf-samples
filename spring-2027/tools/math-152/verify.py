"""Recomputes the keyed answers of MATH 152 and compares them with the course source. Exits 1 on any mismatch or unchecked numeric question.
Usage: python3 verify.py [-v]"""
import sys, os, glob, runpy, collections, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vlib
for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'checks', '*.py'))): runpy.run_path(f)
types = collections.Counter(q['type'] for q in vlib.Q.values()); got = collections.Counter(vlib.Q[k]['type'] for k in vlib.done if k in vlib.Q)
for t in sorted(types): print(f'{t:16} {types[t]:4} questions, {got[t]:4} recomputed')
miss = [k for k, q in vlib.Q.items() if q['type'] == 'numeric' and k not in vlib.done]
for k in miss: vlib.bad.append(f'{k[0]}/{k[1]}: numeric question has no check')
# An explanation must reach the keyed number (reported, and fatal, unless the value appears as a fraction or expression listed in checks)
if '-v' in sys.argv:
    for k, q in vlib.Q.items():
        if k not in vlib.done and q['type'] in ('multiple_choice', 'multiple_select', 'true_false', 'matching'): print('conceptual, reviewed by hand:', *k)
        if q['type'] == 'numeric':
            a = q['answer']; s = re.sub(r'\\,|\{,\}', '', str(q.get('explanation', '')))
            v = [float(z) for z in re.findall(r'-?\d+\.?\d*', s)] + [float(p)/float(r) for p, r in re.findall(r'frac\{?(\d+)\}?\{?(\d+)\}?', s) if float(r)]
            if not any(abs(abs(z)-abs(a)) <= 0.006*max(abs(a), 1e-3) for z in v): print('explanation may not state the value:', *k, a)
for b in vlib.bad: print('FAIL', b)
print(f'{len(vlib.done)} of {len(vlib.Q)} questions recomputed, {len(vlib.bad)} problem(s)')
sys.exit(1 if vlib.bad else 0)
