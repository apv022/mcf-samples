# Tools for spring-2027/phil-105

- **The `.mcf` files in `spring-2027/phil-105` are the source of truth.** They were first generated from a shorthand kept outside this repository, and that generator must not be run again over hand-edited lessons.
- `verify.py` recomputes keyed answers from its own logic (truth tables, an exhaustive test of Venn regions, exact fractions) and compares them with the lesson files. Run `python3 verify.py` (`-v` lists each check). It exits 1 on a mismatch, on a check for a question that doesn't exist, or on a numeric question that no check covers. The checks are in `checks.py`, one block per chapter. If you change a number in a question, change its check too.
- Not covered: questions whose key is a judgement about a passage. Those need a human reader.
- `figures.py` (needs `shapely`) draws every SVG in `assets/images` and writes `figures.json`.
- `figures-plan.yaml` lists the interactive figures proposed for later. `checks.py` tests its lesson ids, headings and values.

Validate after any edit:

    python3 /path/to/mcf-spec/scripts/check_conformance.py spring-2027/phil-105
    node /path/to/mcf-npm/dist/src/cli.js validate spring-2027/phil-105
    node spring-2027/tools/katex_check.mjs spring-2027/phil-105

Conventions used throughout: "or" is inclusive, "some" means at least one, universal claims have no existential import, "cogent" is strong with true premises and nothing important left out, and the 95% margin of error is approximated by 1/sqrt(n).
