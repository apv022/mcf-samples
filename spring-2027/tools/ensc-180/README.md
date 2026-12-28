# Tools for ENSC 180

The `.mcf` lesson files, the `chapter.yaml` files and `manifest.yaml` in `../../ensc-180` are the source of truth. Nothing here generates the lessons: edit them directly. (They were first drafted in a compact shorthand outside this repository; don't rebuild from it.)

| File | What it does |
|---|---|
| `verify.py` + `checks/<lesson>.yaml` | Runs every code sample of the notes and recomputes the answer keys in GNU Octave. `questions` maps a question id to the code that recomputes its key; `samples` lists one flag list per ```` ```matlab ```` block (`norun`, `err`, `noout`, `new`), so add an entry when you add a block. It also flags code that only Octave accepts (functions before script code, `+=`, `!=`, `endif`, `x = ...;` as a placeholder). Exits 1 on a mismatch and warns if a numeric or short-answer question has no check. |
| `figures-plan.yaml` | 14 interactive figures and 22 code exercises to add later. The exercises use the fields of the MCF 1.2 `code` question. |
| `verify_exercises.py` | Runs each exercise's solution against its tests, makes sure that the starter fails, and checks lesson ids and headings. |
| `figures.py` | Draws every SVG in `assets/images` (`figures.py name ...` for some). |
| `data.py` | Writes the synthetic project data (fixed seed). `tank_log.csv` was typed by hand. |

Needs `octave` (8.4 was used: `apt install octave gnuplot-nox fonts-freefont-otf`), Python 3 with PyYAML, numpy, scipy, matplotlib.

```
python3 tools/ensc-180/verify.py [lesson-id ...]
python3 tools/ensc-180/verify_exercises.py [exercise-id ...] [--print]
node tools/katex_check.mjs ensc-180
```
