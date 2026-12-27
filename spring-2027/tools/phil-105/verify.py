#!/usr/bin/env python3
"""Recomputes keyed answers of spring-2027/phil-105 independently and compares them with the lesson files.
Usage: python3 verify.py [-v]. Exits 1 on any mismatch, on a check that points at a missing question,
or on a numeric question that no check covers."""
import re, sys, itertools, pathlib, yaml
from fractions import Fraction as F
from math import comb, sqrt, isclose
ROOT=pathlib.Path(__file__).resolve().parent.parent.parent/'phil-105'
Q={}
for f in ROOT.rglob('*.mcf'):
    s=f.read_text(); lid=yaml.safe_load(s.split('\n---\n')[0].lstrip('-'))['id']
    for m in re.finditer(r'^```mcf-question\n(.*?)^```$',s,re.M|re.S):
        q=yaml.safe_load(m[1]); assert (lid,q['id']) not in Q; Q[lid,q['id']]=q
seen=set(); bad=[]; n=0
def rec(l,q,ok,msg=''):
    global n; n+=1; seen.add((l,q))
    if '-v' in sys.argv: print('ok ' if ok else 'BAD',l,q,msg)
    if not ok: bad.append(f'{l}/{q}: {msg}')
def get(l,q):
    if (l,q) not in Q: bad.append(f'{l}/{q}: no such question'); return None
    return Q[l,q]
def num(l,q,val,within=0.005):
    """key equals the recomputed value (up to the key's rounding) and the recomputed value itself would be accepted"""
    x=get(l,q); 
    if not x: return
    a=x['answer']; v=float(val); t=x.get('tolerance',{}) ; t={'absolute':t} if isinstance(t,(int,float)) else t
    ok=(abs(v-a)<=t.get('absolute',0)+1e-9 or abs(v-a)<=t.get('relative',0)*abs(a)+1e-9) and abs(v-a)<=max(within*max(1,abs(v)),1e-9)
    rec(l,q,ok,f'key {a} computed {v:.6g}')
def keytext(x):
    a=x['answer']; a=a if isinstance(a,list) else [a]
    return [o['text'] for o in x['options'] if o['id'] in a]
def mc(l,q,*subs):
    """the keyed option contains every given substring and no other option contains them all"""
    x=get(l,q)
    if not x: return
    k=keytext(x); others=[o['text'] for o in x['options'] if o['text'] not in k]
    ok=len(k)==1 and all(str(s) in k[0] for s in subs) and not any(all(str(s) in o for s in subs) for o in others)
    rec(l,q,ok,f'{subs} vs key {k}')
def tf(l,q,val):
    x=get(l,q); x and rec(l,q,x['answer'] is bool(val),f"key {x['answer']} computed {bool(val)}")
def opts(l,q,pred):
    """exactly the options satisfying pred(text) are keyed"""
    x=get(l,q)
    if not x: return
    k=set(keytext(x)); c={o['text'] for o in x['options'] if pred(o['text'])}
    rec(l,q,k==c,f'keyed {sorted(k)} computed {sorted(c)}')
def pairs(l,q): 
    x=get(l,q); r={y['id']:y['text'] for y in x['responses']}
    return {p['text']:r[x['answer'][p['id']]] for p in x['premises']}
# ---------- propositional logic: a small TeX parser ----------
def parse(s):
    t=re.findall(r'\\neg|\\land|\\lor|\\to|\\leftrightarrow|[A-Z]|[()]',s); i=0
    def atom():
        nonlocal i; k=t[i]; i+=1
        if k=='\\neg': a=atom(); return lambda v:not a(v)
        if k=='(': a=expr(); assert t[i]==')'; i+=1; return a
        assert re.match('[A-Z]$',k),s; return lambda v:v[k]
    def expr():
        nonlocal i; a=atom()
        if i<len(t) and t[i]!=')':
            o=t[i]; i+=1; b=atom()
            f={'\\land':lambda x,y:x and y,'\\lor':lambda x,y:x or y,'\\to':lambda x,y:(not x) or y,'\\leftrightarrow':lambda x,y:x==y}[o]
            r=lambda v,a=a,b=b,f=f:f(a(v),b(v))
            assert i==len(t) or t[i]==')',('ambiguous',s); return r
        return a
    r=expr(); assert i==len(t),s; return r
def rows(*fs):
    ls=sorted(set(''.join(re.sub(r'\\[a-z]+','',f) for f in fs))&set('ABCDEFGHIJKLMNOPQRSTUVWXYZ'))
    return [dict(zip(ls,v)) for v in itertools.product([True,False],repeat=len(ls))]
def table(f,extra=''): return [parse(f)(v) for v in rows(f,extra)]
def equiv(a,b): return all(parse(a)(v)==parse(b)(v) for v in rows(a,b))
def badrows(ps,c): return [v for v in rows(*ps,c) if all(parse(p)(v) for p in ps) and not parse(c)(v)]
def valid(ps,c): return not badrows(ps,c)
def kind(f): t=table(f); return 'Tautology' if all(t) else 'Contradiction' if not any(t) else 'Contingent'
def tex(s): return re.sub(r'\$','',s)
def seq(s): a,c=tex(s).split('\\therefore'); return [p for p in re.sub(r'\\ ','',a).split(',')],c.replace('\\ ','')
# ---------- categorical logic: every way the 8 regions can be empty or occupied (modern reading) ----------
REG=[(1,0,0),(1,1,0),(0,1,0),(1,0,1),(1,1,1),(0,1,1),(0,0,1),(0,0,0)]
def cat(form,x,y): # x,y in 'SPM'
    ix,iy='SPM'.index(x),'SPM'.index(y)
    inn=[i for i,r in enumerate(REG) if r[ix] and r[iy]]; out=[i for i,r in enumerate(REG) if r[ix] and not r[iy]]
    return {'A':lambda m:not any(m[i] for i in out),'E':lambda m:not any(m[i] for i in inn),'I':lambda m:any(m[i] for i in inn),'O':lambda m:any(m[i] for i in out)}[form]
def syl(spec):
    """'A MP, A SM / A SP' -> valid?"""
    ps,c=spec.split('/'); g=lambda t:cat(t.split()[0],*t.split()[1]); P=[g(p) for p in ps.split(',')]; C=g(c)
    return not any(all(p(m) for p in P) and not C(m) for m in itertools.product([0,1],repeat=8))
def shaded(spec):
    """regions (1..8) empty in every model of the premises"""
    P=[cat(t.split()[0],*t.split()[1]) for t in spec.split(',')]; ms=[m for m in itertools.product([0,1],repeat=8) if all(p(m) for p in P)]
    return {i+1 for i in range(8) if not any(m[i] for m in ms)}
def english(s):
    """'All M are P. No S are M. So no S are P.' -> spec"""
    out=[]
    for c in re.split(r'\.\s*',s.strip().rstrip('.')):
        m=re.match(r'(?:So )?(all|no|some) (\w) are (not )?(\w)$',c.strip(),re.I); assert m,(s,c)
        out.append(({'all':'A','no':'E','some':'O' if m[3] else 'I'}[m[1].lower()])+' '+m[2]+m[4])
    return ', '.join(out[:-1])+' / '+out[-1]
exec((pathlib.Path(__file__).resolve().parent/'checks.py').read_text())
unc=[k for k,q in Q.items() if q['type']=='numeric' and k not in seen]
print(f'{len(Q)} questions, {n} checks over {len(seen)} questions, {len(bad)} mismatches, {len(unc)} numeric questions uncovered')
for b in bad: print('MISMATCH',b)
for u in unc: print('UNCOVERED',u)
sys.exit(1 if bad or unc else 0)
