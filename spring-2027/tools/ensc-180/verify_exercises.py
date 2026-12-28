#!/usr/bin/env python3
"""Runs the code_exercises of figures-plan.yaml in GNU Octave.
For each test: solution + input must print `expected` (number-aware comparison), and the starter must fail at least one test.
   python3 verify_exercises.py [exercise-id ...]        `--print` shows the actual output"""
import sys,os,yaml,tempfile
import verify as V
P=yaml.safe_load(open(os.path.join(V.HERE,'figures-plan.yaml'))); want=[a for a in sys.argv[1:] if a[0]!='-']; show='--print' in sys.argv
import glob
HEAD={V.load(p)[0]:open(p).read() for p in glob.glob(V.PKG+'/chapters/*/lessons/*.mcf')}
fail=0;n=0;tests=0
for g in ('figures','code_exercises'):
    for x in P[g]:
        s=HEAD.get(x['lesson'])
        if s is None: print('FAIL',x['id'],'unknown lesson',x['lesson']); fail+=1
        elif '\n## '+x['after']+'\n' not in s: print('FAIL',x['id'],'heading not found:',x['after']); fail+=1
tmp=tempfile.mkdtemp(); d=os.path.join(V.PKG,'assets/data')
for f in os.listdir(d): os.symlink(os.path.abspath(os.path.join(d,f)),os.path.join(tmp,f))
for x in P['code_exercises']:
    if want and x['id'] not in want: continue
    n+=1; assert 2<=len(x['tests'])<=4,x['id']
    def go(code):
        r,err=V.run([V.item(f'T{i}',code+'\n'+t['input']) for i,t in enumerate(x['tests'])],tmp)
        return [r.get(f'T{i}') for i in range(len(x['tests']))],err
    a,err=go(x['solution']); tests+=len(a)
    for t,r in zip(x['tests'],a):
        ok=r is not None and '@@ERROR' not in r and V.same(t['expected'],r)
        if show or not ok: print('ok  ' if ok else 'FAIL',x['id'],repr(t['input'][:60]),'expected',repr(t['expected']),'got',repr(r) if r is not None else err[-300:])
        fail+=not ok
    b,_=go(x['starter'])
    if all(r is not None and '@@ERROR' not in r and V.same(t['expected'],r) for t,r in zip(x['tests'],b)): print('FAIL',x['id'],'the starter already passes'); fail+=1
print(f"{len(P['figures'])} figures, {n} code exercises, {tests} tests run, {fail} failure(s)"); sys.exit(1 if fail else 0)
