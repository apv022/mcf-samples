# PHYS 121 course tools

**The `.mcf` files in `../../phys-121` are the source of truth.** Edit them directly, then run `./build.sh`.

- `build.sh` redraws the figures and runs every check. It stops at the first failure. The two validator paths in it point at local checkouts of the MCF spec and npm packages; change them for your machine.
- `verify.py` recomputes keyed answers from the givens and compares them with the YAML. `checks.py` holds one expression per question, plus values printed in worked examples. When you change or add a numeric question, edit its line in `checks.py`: a numeric question without one fails. In expressions, `sin`, `cos`, `asin` and so on take or give **degrees**; `rsin` and `rcos` use radians.
- `proofread.py` evaluates the numeric equalities printed in the TeX (`a = b = c`) and checks that each prompt names the unit of its key. It can only read chains that are purely numeric. `KNOWN` lists unit definitions and deliberate roundings that were read by eye.
- `figures.py`, `figs_*.py`, `svglib.py` draw the SVGs and write `figures.json`. A new figure also needs an entry under `assets` in `phys-121/manifest.yaml`.
- `make_lab_data.py` generates the two synthetic lab data sets with a fixed seed.
- `figures-plan.yaml` lists 14 places for interactive figures, with formulas, ranges and a question with its answer.
- `expand.py` and `course.yaml` built the first version from shorthand that isn't in this repository. `DRAFTS=/path ./build.sh` would run them again and **overwrite** the lessons, manifest and `checks.py`.

Constants used in every answer: k = 8.99e9, e = 1.60e-19, eps0 = 8.85e-12, mu0 = 4 pi 1e-7, c = 3.00e8, g = 9.81 (SI).
