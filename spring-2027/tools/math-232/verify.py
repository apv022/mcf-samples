#!/usr/bin/env python3
"""Recompute every calculated answer key in MATH 232 and compare it with the lesson YAML.

Usage: python3 verify.py [COURSE_DIR] [-v]
Each file in checks/ calls num / opts / tf / match / order with values computed here (never read
from the lessons). Exit status is 1 on any mismatch, on a check that names a missing question, or
on a numeric question that has no check. Questions whose key is conceptual are listed with -v.
"""
import re, sys, runpy
from pathlib import Path
import yaml

HERE = Path(__file__).resolve().parent
args = [a for a in sys.argv[1:] if not a.startswith('-')]
COURSE = Path(args[0]) if args else HERE.parent.parent / 'math-232'
VERBOSE = '-v' in sys.argv

Q = {}
for f in sorted(COURSE.glob('chapters/*/lessons/*.mcf')):
    src = f.read_text()
    lesson = yaml.safe_load(src.split('---\n')[1])['id']
    for m in re.finditer(r'^```mcf-question\n(.*?)^```$', src, re.S | re.M):
        q = yaml.safe_load(m.group(1))
        key = (lesson, q['id'])
        assert key not in Q, f'duplicate question id {key}'
        Q[key] = q

errors, done = [], set()

def get(lesson, qid, types):
    q = Q.get((lesson, qid))
    if q is None:
        errors.append(f'{lesson}/{qid}: no such question'); return None
    if q['type'] not in types:
        errors.append(f'{lesson}/{qid}: is {q["type"]}, check expects {types}'); return None
    if (lesson, qid) in done:
        errors.append(f'{lesson}/{qid}: checked twice')
    done.add((lesson, qid))
    return q

def num(lesson, qid, value):
    q = get(lesson, qid, ['numeric'])
    if not q: return
    v, k, t = float(value), float(q['answer']), q.get('tolerance', 0)
    if not isinstance(t, dict): t = {'absolute': t}
    tol = max(t.get('absolute', 0), t.get('relative', 0) * abs(k))
    if abs(v - k) > 0.5 * tol + 1e-12:
        errors.append(f'{lesson}/{qid}: key {k}, computed {v:.6g} (tolerance {tol:.3g})')
    if abs(k) > 1e-9 and tol > 0.06 * abs(k) and tol > 0.011:
        errors.append(f'{lesson}/{qid}: tolerance {tol} is loose for key {k}')

def opts(lesson, qid, **truth):
    """truth[option id] = computed truth of that option; the key must be exactly the true ones."""
    q = get(lesson, qid, ['multiple_choice', 'multiple_select'])
    if not q: return
    ids = {o['id'] for o in q['options']}
    if ids != set(truth):
        errors.append(f'{lesson}/{qid}: options {sorted(ids)} but check covers {sorted(truth)}')
    key = q['answer'] if isinstance(q['answer'], list) else [q['answer']]
    true = {k for k, v in truth.items() if bool(v)}
    if set(key) != true:
        errors.append(f'{lesson}/{qid}: key {sorted(key)}, computed {sorted(true)}')

def tf(lesson, qid, value):
    q = get(lesson, qid, ['true_false'])
    if q and q['answer'] is not bool(value):
        errors.append(f'{lesson}/{qid}: key {q["answer"]}, computed {bool(value)}')

def match(lesson, qid, **pairs):
    q = get(lesson, qid, ['matching'])
    if q and q['answer'] != pairs:
        errors.append(f'{lesson}/{qid}: key {q["answer"]}, computed {pairs}')

def text(lesson, qid, value):
    q = get(lesson, qid, ['short_answer'])
    if q and str(value) not in [str(a) for a in q.get('answers', [q.get('answer')])]:
        errors.append(f'{lesson}/{qid}: computed {value} not accepted')

for f in sorted((HERE / 'checks').glob('*.py')):
    runpy.run_path(str(f), init_globals=dict(num=num, opts=opts, tf=tf, match=match, text=text))

rest = [k for k in Q if k not in done]
for k in rest:
    if Q[k]['type'] == 'numeric':
        errors.append(f'{k[0]}/{k[1]}: numeric question without a check')
auto = [k for k in Q if Q[k]['type'] not in ('essay', 'open_response')]
print(f'{len(auto)} auto-graded questions, {len(done)} recomputed, '
      f'{len([k for k in rest if k in auto])} with a conceptual key')
if VERBOSE:
    for k in rest: print('  conceptual:', '/'.join(k), Q[k]['type'])
for e in errors: print('MISMATCH', e)
print('verify:', 'FAILED' if errors else 'OK')
sys.exit(bool(errors))
