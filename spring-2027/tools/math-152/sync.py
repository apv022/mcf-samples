"""Rebuilds manifest.yaml from manifest_head.yaml: adds the chapters that exist (fixed order) and one asset entry per figure in make_figures.py."""
import os, json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_figures
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.join(here, '../../math-152')
order = ['start-here','definite-integral','areas-volumes-work','integration-techniques','numerical-improper','further-applications','parametric-polar',
         'differential-equations','sequences-series','power-series','cumulative','reference']
o = open(os.path.join(here, 'manifest_head.yaml')).read().rstrip() + '\nchapters:\n'
o += ''.join(f'  - source: chapters/{c}\n' for c in order if os.path.exists(f'{root}/chapters/{c}/chapter.yaml'))
o += 'assets:\n'
for i, (title, desc) in make_figures.META.items():
    o += f'  - id: {i}\n    source: assets/images/{i}.svg\n    media_type: image/svg+xml\n    title: {json.dumps(title, ensure_ascii=False)}\n    description: {json.dumps(desc, ensure_ascii=False)}\n    creator: "Theoria course team"\n    license: CC-BY-4.0\n'
open(f'{root}/manifest.yaml', 'w').write(o)
