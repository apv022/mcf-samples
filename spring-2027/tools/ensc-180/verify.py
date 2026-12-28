#!/usr/bin/env python3
"""Recompute every keyed answer of the ENSC 180 course and rerun every code sample in GNU Octave.

  python3 verify.py [lesson-id ...]      needs `octave` (apt install octave gnuplot-nox fonts-freefont-otf)

checks/<lesson>.yaml holds, per question id, the code that recomputes the key without looking at it:
  prompt      run the ```matlab block(s) of the prompt; the output must be the key (numeric, short answer, or right option)
  assemble    join the ordering items in the keyed order and run them; any lines after the first are appended (asserts)
  assemble-with SETUP   the same, with SETUP run first
  = EXPR      evaluate EXPR; the result must be the key
  other       Octave code: its output is compared with the key, or for other types it must run its asserts without error
Lists of flags for the notes' ```matlab blocks are in `samples`: norun, err (must raise an error), noout (run, don't compare),
new (start from a cleared workspace). Otherwise blocks run in order in one session and a following ```text block is the expected output.
Every ```matlab block is also checked for constructions that only Octave accepts (lint).
Exits non-zero on any mismatch.
"""
import re,sys,yaml,glob,os,subprocess,tempfile,unicodedata
from concurrent.futures import ThreadPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__)); PKG=os.path.join(HERE,'../../ensc-180')
PRE="1;\nmore off; warning('off','all'); set(0,'defaultfigurevisible','off'); page_screen_output(false);\n"
AUTO={'numeric','short_answer','multiple_choice','multiple_select','true_false','matching','ordering'}
def norm(s):
    s=unicodedata.normalize('NFC',s); s=re.sub(r'\d+[x×]\d+ (logical|int32|uint8|cell|string|struct) array( with fields:)?','',s)
    return ' '.join(s.replace('`','').split())
def same(a,b):
    """Token by token; 100.25 and 100.2500 are the same (Octave and MATLAB pad displayed scalars differently)."""
    a,b=norm(a).split(),norm(b).split()
    def eq(x,y):
        if x==y: return True
        try: return float(x)==float(y)
        except ValueError: return False
    return len(a)==len(b) and all(map(eq,a,b))
def depth(l):
    """Net number of blocks opened by a line."""
    l=re.sub(r"(?<![\w)\]}.'])'[^'\n]*'|\"[^\"\n]*\"",'',l); l=re.sub(r'%.*','',l)
    while True:
        m=re.sub(r'\([^()]*\)|\[[^\[\]]*\]|\{[^{}]*\}','',l)
        if m==l: break
        l=m
    return len(re.findall(r'\b(?:if|for|while|switch|try|function)\b',l))-len(re.findall(r'\bend(?:if|for|while|function)?\b',l))
def hoist(code):
    """Octave needs functions defined before use; MATLAB scripts put them last."""
    fn=[];rest=[];d=0
    for l in code.split('\n'):
        if d>0 or re.match(r'function\b',l): fn.append(l); d+=depth(l)
        else: rest.append(l)
    return '\n'.join(fn),'\n'.join(rest)
def blocks(text,lang='matlab'): return re.findall(rf'^```{lang}\n(.*?)^```',text,re.M|re.S)
def item(name,code,clear=True):
    f,r=hoist(code)
    return (('clear all; close all;\n' if clear else '')+f+f"\nprintf('\\n@@BEGIN {name}\\n');\ntry\n"+r+f"\ncatch err_\nprintf('@@ERROR %s\\n',err_.message);\nend\nprintf('\\n@@END\\n');\n")
def run(items,cwd):
    with tempfile.NamedTemporaryFile('w',suffix='.m',delete=False) as t: t.write(PRE+''.join(items))
    p=subprocess.run(['octave','--norc','-qf','--no-gui','--no-window-system',t.name],capture_output=True,text=True,timeout=400,cwd=cwd); os.unlink(t.name)
    res={m.group(1):m.group(2) for m in re.finditer(r'@@BEGIN (\S+)\n(.*?)\n@@END',p.stdout,re.S)}
    return res,p.stderr
def load(path):
    s=open(path).read(); lid=re.search(r'^id: (\S+)',s,re.M).group(1); qs=[]
    def grab(m): qs.append(yaml.safe_load(m.group(2))); return ''
    s=re.sub(r'^(`{3,})mcf-question\n(.*?)^\1$',grab,s,flags=re.M|re.S)
    return lid,s,qs
def nums(s): return [float(x) for x in re.findall(r'(?<![\w.])[-−]?\d+(?:\.\d+)?(?:e[-+]?\d+)?',s.replace('−','-'))]
def accept(q,v):
    a=q['answer'];t=q.get('tolerance') or {}
    if not isinstance(t,dict): t={'absolute':t}
    return abs(v-a)<=max(t.get('absolute',0),t.get('relative',0)*abs(a))*0.97+1e-9*max(1,abs(a))*(1 if not t else 0)
def lint(code):
    """Things that run in Octave but not in MATLAB."""
    out=[]; c=code.strip('\n'); f,r=hoist(c); body=[l for l in r.split('\n') if l.strip() and not l.strip().startswith('%')]
    if f and body and c.startswith('function'): out.append('script code after a function (MATLAB before R2024a wants functions last)')
    for l in c.split('\n'):
        t=re.sub(r"(?<![\w)\]}.'])'[^'\n]*'",'',l); t=re.sub(r'%.*','',t)
        if re.search(r'=\s*\.\.\.\s*;',t): out.append('placeholder "= ...;" is a line continuation: '+l.strip())
        if re.search(r'\+=|-=|\+\+|!=|(?<![\w.])!\w|#|\bend(if|for|while|function|switch)\b|\bprintf\(|\)\(\d',t): out.append('Octave-only syntax: '+l.strip())
    return out
def check(path):
    lid,s,qs=load(path); bad=[];warn=[];n=dict(q=0,cov=0,samples=0,num=0,numcov=0)
    cp=f'{HERE}/checks/{lid}.yaml'; ck=yaml.safe_load(open(cp)) if os.path.exists(cp) else {'samples':[],'questions':{}}
    tmp=tempfile.mkdtemp(); data=os.path.join(PKG,'assets/data')
    if os.path.isdir(data):
        for f in os.listdir(data): os.symlink(os.path.join(data,f),os.path.join(tmp,f))
    for c in blocks(s): bad+=[f'{lid}: {x}' for x in lint(c)]
    for q in qs: bad+=[f'{lid}/{q["id"]}: {x}' for c in blocks(str(q['prompt'])) for x in lint(c)]
    # samples
    S=[]
    pat=re.compile(r'^```matlab\n(.*?)^```\n(?:\s*```text\n(.*?)^```)?',re.M|re.S)
    found=list(pat.finditer(s)); flags=ck.get('samples') or []
    if len(found)!=len(flags): bad.append(f'{lid}: {len(found)} code blocks but {len(flags)} flag lists')
    for i,(m,f) in enumerate(zip(found,flags)):
        if 'norun' in f: continue
        S.append((i,m.group(1),m.group(2),f))
    if S:
        res,err=run([item(f'S{i}',c,i==S[0][0] or 'new' in f) for i,c,o,f in S],tmp)
        for i,c,o,f in S:
            n['samples']+=1; r=res.get(f'S{i}')
            if r is None: bad.append(f'{lid} sample {i}: no output; {err[-300:]}'); continue
            e='@@ERROR' in r
            if 'err' in f:
                if not e: bad.append(f'{lid} sample {i}: expected an error')
                continue
            if e: bad.append(f'{lid} sample {i}: {r[-300:]}'); continue
            if o is not None and 'noout' not in f and not same(o,r): bad.append(f'{lid} sample {i}: expected <{norm(o)[:300]}> got <{norm(r)[:300]}>')
    Q=[]
    for q in qs:
        if q['type'] in AUTO: n['q']+=1
        if q['type'] in('numeric','short_answer'): n['num']+=1
        c=(ck.get('questions') or {}).get(q['id'])
        if c is None:
            if q['type'] in('numeric','short_answer'): warn.append(f'{lid}/{q["id"]}: not covered')
            continue
        n['cov']+=1
        if q['type'] in('numeric','short_answer'): n['numcov']+=1
        k=c.split('\n')[0].strip()
        if k=='prompt': code='\n'.join(blocks(q['prompt']))+'\n'+'\n'.join(c.split('\n')[1:])
        elif k.split(' ')[0] in('assemble','assemble-with'):
            it={i['id']:i['text'] for i in q['items']}
            code=k[14:]+'\n'+'\n'.join(re.sub(r'^```\w*\n|\n?```$|^`|`$','',it[a]) for a in q['answer'])+'\n'+'\n'.join(c.split('\n')[1:])
        elif k.startswith('= '): code=f"printf('%.15g\\n',{c[2:]});"
        else: code=c
        Q.append((q,k,code))
    if Q:
        res,err=run([item(q['id'],code) for q,k,code in Q],tmp)
        for q,k,code in Q:
            w=f'{lid}/{q["id"]}'; r=res.get(q['id'])
            if r is None: bad.append(f'{w}: no output; {err[-300:]}'); continue
            if '@@ERROR' in r: bad.append(f'{w}: {r[-300:]}'); continue
            if q['type']=='numeric':
                v=nums(r)
                if not v: bad.append(f'{w}: no number in {r!r}')
                elif not accept(q,v[-1]): bad.append(f'{w}: key {q["answer"]} but computed {v[-1]}')
                if q.get('explanation') and not any(accept(dict(q,tolerance=dict(absolute=max(1e-9,abs(q['answer'])*0.02)) if q.get('tolerance') else None),x) for x in nums(re.sub(r'\\times\s*10\^\{?(-?\d+)\}?',r'e\1',q['explanation'].replace('{,}','').replace('\\,','')).replace(' e','e'))): warn.append(f'{w}: explanation does not show {q["answer"]}')
            elif q['type']=='short_answer':
                A=q.get('answers') or [q['answer']]; cs=(q.get('normalization') or {}).get('case_sensitive')
                g=(lambda x:x) if cs else (lambda x:x.lower())
                if g(norm(r)) not in [g(norm(a)) for a in A]: bad.append(f'{w}: key {A} but output {norm(r)!r}')
            elif q['type']=='multiple_choice' and k=='prompt':
                T={o['id']:norm(re.sub(r'^```\w*$','',o['text'],flags=re.M)) for o in q['options']}; g=norm(r)
                if T[q['answer']]!=g: bad.append(f'{w}: key option <{T[q["answer"]]}> but output <{g}>')
                if [i for i,t in T.items() if t==g and i!=q['answer']]: bad.append(f'{w}: a distractor is also right')
    for q in qs:
        t=q.get('tolerance'); 
        if isinstance(t,dict) and t.get('relative',0)>0.05: warn.append(f'{lid}/{q["id"]}: loose tolerance')
    return lid,bad,warn,n
if __name__=='__main__':
    want=sys.argv[1:]; paths=sorted(glob.glob(PKG+'/chapters/*/lessons/*.mcf'))
    if want: paths=[p for p in paths if load(p)[0] in want]
    tot={};fail=0
    with ThreadPoolExecutor(2) as ex:
        for lid,bad,warn,n in ex.map(check,paths):
            for b in bad: print('FAIL',b)
            for x in warn: print('warn',x)
            fail+=len(bad)
            for k,v in n.items(): tot[k]=tot.get(k,0)+v
    print(f"{len(paths)} lessons; {tot['q']} auto-graded questions, {tot['cov']} recomputed ({tot['numcov']}/{tot['num']} numeric and short-answer); {tot['samples']} code samples run; {fail} failure(s)")
    sys.exit(1 if fail else 0)
