# Tools for MATH 232

The `.mcf` lesson files, the `chapter.yaml` files and `manifest.yaml` in `../../math-232` are the source of truth. Nothing generates the lessons: edit them directly.

| File | What it does |
|---|---|
| `verify.py` + `checks/chNN.py` | Recomputes every calculated answer key (sympy, numpy) and compares it with the lesson YAML by lesson and question id. Exits 1 on a mismatch, a missing question, or a numeric question with no check. `-v` lists questions with a conceptual key. |
| `stats.py` | Words and questions per lesson, counts by type, position of the correct option, and a lint for missing feedback or explanations. |
| `figures.py` | Draws all SVGs into `assets/images`. |
| `project_data.py` | Data for the three projects: resistance readings, link graph, test picture. |
| `figures-plan.yaml` | Fourteen places for interactive figures, with parameters and questions. |

`checks/ch00.py` to `ch08.py` follow the teaching chapters, `ch09.py` the projects, `ch10.py` the tests and banks, `ch11.py` the reference chapter.
When you add a numeric question, add its check, or `verify.py` fails. True statements in the true-or-false bank are theorems, so for some of them the check only records the verdict; the counterexamples for the false ones are computed.

Run from any folder:

```
python3 tools/math-232/verify.py
python3 tools/math-232/stats.py
node tools/katex_check.mjs math-232
```
