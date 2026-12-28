# MATH 152 tools

The `.mcf` files under `../../math-152/chapters` are the source of truth. Edit them directly. Nothing here regenerates lesson text.

- `check.sh` runs everything: draws the figures, rebuilds the manifest, validates (conformance script, npm CLI, KaTeX), recomputes the answers. Set `MCF_SPEC` and `MCF_NPM` if those repositories are elsewhere.
- `make_figures.py` + `svgkit.py` write `assets/images/*.svg`. Add a figure with `@figure(id, title, description)`; `sync.py` puts it into the manifest.
- `sync.py` rebuilds `manifest.yaml` from `manifest_head.yaml`, the fixed chapter order and the figure list. Change metadata in `manifest_head.yaml`, not in the manifest.
- `verify.py` runs `checks/c00..c10`. Each file recomputes the keys of one chapter by a route that doesn't use the written solution (numerical integration, ODE solver, high-precision limits, brute-force search). It exits 1 on a mismatch or if any numeric question has no check. `-v` lists the questions reviewed by hand and explanations that don't show the keyed number.
- `vlib.py` has the check helpers, `seriestools.py` the numerical classifiers for series and power series (mpmath).
- `figures-plan.yaml` lists 14 places for interactive figures.
