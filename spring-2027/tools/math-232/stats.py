#!/usr/bin/env python3
"""Word and question counts, plus lint: key position balance, missing hint/explanation, key not shown in explanation."""
import re, sys, collections
from fractions import Fraction
from pathlib import Path
import yaml
C = Path(__file__).resolve().parent.parent.parent / 'math-232'
types, pos, words, tfs = collections.Counter(), collections.Counter(), 0, collections.Counter()
order = [c['source'] for c in yaml.safe_load((C/'manifest.yaml').read_text())['chapters']]
n = 0
for ch in order:
    cy = yaml.safe_load((C/ch/'chapter.yaml').read_text())
    for l in cy['lessons']:
        n += 1
        src = (C/ch/l).read_text()
        qs = [yaml.safe_load(m) for m in re.findall(r'^```mcf-question\n(.*?)^```$', src, re.S|re.M)]
        notes = re.sub(r'^```mcf-question\n.*?^```$', '', src, flags=re.S|re.M)
        notes = re.sub(r'^:::mcf-activity\n.*?^:::$', '', notes, flags=re.S|re.M)
        w = len(re.findall(r'\S+', re.sub(r'\$\$.*?\$\$|\$[^$\n]+\$', ' M ', notes, flags=re.S)))
        w0 = len(re.findall(r'\S+', src)); words += w0
        print(f'{l[8:]:42s} notes {w:5d}  all {w0:5d}  questions {len(qs)}')
        for q in qs:
            types[q['type']] += 1
            if q['type'] == 'multiple_choice':
                pos[[o['id'] for o in q['options']].index(q['answer'])] += 1
                for o in q['options']:
                    if o['id'] != q['answer'] and 'feedback' not in o: print('   no feedback', q['id'], o['id'])
            if q['type'] == 'true_false': tfs[q['answer']] += 1
            if 'explanation' not in q: print('   NO EXPLANATION', q['id'])
            if q['type'] == 'numeric':
                a = q['answer']; ex = q.get('explanation', '').replace('{,}', '').replace('\\,', '')
                fr = Fraction(a).limit_denominator(400)
                forms = {f'{a:g}', str(a), f'{abs(a):g}', f'{fr.numerator}/{fr.denominator}', f'\\frac{{{abs(fr.numerator)}}}{{{fr.denominator}}}', f'\\tfrac{{{abs(fr.numerator)}}}{{{fr.denominator}}}', f'\\tfrac{abs(fr.numerator)}{fr.denominator}', f'\\frac{abs(fr.numerator)}{fr.denominator}'}
                if not any(x in ex for x in forms): print('   key not in explanation:', q['id'], a)
print(n, 'lessons', words, 'words (all source tokens)'); print(dict(types), 'auto', sum(v for k, v in types.items() if k not in ('essay','open_response')))
print('MC key positions', dict(pos), 'TF', dict(tfs))
