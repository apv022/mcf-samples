# Tools for CHEM 121

The `.mcf` files in `../../chem-121` are the source of truth. They were first converted from compact drafts kept outside this repository.
That converter is retired: edit the `.mcf`, `chapter.yaml` and `manifest.yaml` files directly.

| File | Purpose |
|---|---|
| `verify.py` | Recomputes keyed answers from `checks.py`, checks the form of every question, near-duplicate prompts, the printed data tables and the use of figures. Exit status 1 on any problem. |
| `checks.py` | One line per question: lesson id, question id, a Python expression built from the numbers in the prompt, and for non-numeric questions the number that must appear in the keyed text. Edit it together with a question. Every numeric question must have a line. |
| `arith.py` | Checks equalities written out in notes, hints and explanations. Cases that are right but look wrong (unit changes) are listed in `arith_accept.txt`. |
| `figures.py` | Draws all SVG figures into `assets/images`. `figures.json` holds the titles, `elements.json` the element data. |
| `elements.json` | Atomic weights: CIAAW abridged values. Ionization energies (NIST), Pauling electronegativities, Cordero covalent radii: from the open `mendeleev` Python package. |
| `figures-plan.yaml` | Proposed interactive figures. |

Run from `spring-2027`:

    python3 tools/chem-121/verify.py
    python3 tools/chem-121/arith.py
