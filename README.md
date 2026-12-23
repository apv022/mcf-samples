# mcf-samples

Seven complete sample courses for **MCF 1.0 (Modular Curriculum Format)**.

The normative format definition lives in [`mcf-spec`](https://github.com/apv022/mcf-spec). This repository contains practical course packages for testing, demonstrations, compiler parity, and Theoria.

## Courses

| Directory | Purpose |
| --- | --- |
| `minimal` | Smallest useful MCF course |
| `showcase` | Broad MCF 1.0 feature coverage |
| `calculus-i` | Flagship mathematics course |
| `basic-arithmetic` | Introductory number sense and operations |
| `edgar-allan-poe` | Literature course on Poe’s life, craft, Gothic fiction, and detective stories |
| `ancient-egypt` | History course on the Nile, the state, belief, and legacy |
| `history-of-computer-science` | Computing history from algorithms to networks and responsibility |

Each course is self-contained. Open its `manifest.yaml` to see the declared chapter order, then follow each chapter’s `chapter.yaml` lesson list.

## Quick checks

The helper scripts use sibling compiler checkouts by default:

```text
../mcf-npm
../mcf-python
```

Override those locations with `MCF_NPM_REPO` and `MCF_PYTHON_REPO`.

```bash
python3 scripts/check_assets.py
python3 scripts/inventory_courses.py
scripts/validate_all.sh
scripts/compile_all.sh
```

`compile_all.sh` writes to `.build/node` and `.build/python` by default. Override them with `MCF_NODE_OUTPUT` and `MCF_PYTHON_OUTPUT`.

Examples:

```bash
MCF_NODE_OUTPUT="$HOME/samplenpm" \
MCF_PYTHON_OUTPUT="$HOME/samplepy" \
scripts/compile_all.sh
```

The Python script automatically uses `mcf-python/.venv/bin/python` when that environment exists.

## Direct compiler commands

From `mcf-npm`:

```bash
npm run mcf -- validate ../mcf-samples/basic-arithmetic
npm run mcf -- compile ../mcf-samples/basic-arithmetic --output ./courses
```

From an activated `mcf-python` environment:

```bash
python -m mcf_compiler validate ../mcf-samples/basic-arithmetic
python -m mcf_compiler compile ../mcf-samples/basic-arithmetic --output ./courses
```

## Theoria

The courses can also be imported into the deployed browser application:

https://theoria-core.vercel.app/

Create a ZIP whose root contains the course’s `manifest.yaml`, `chapters/`, and `assets/`, then use Theoria’s Compile workflow.

## Documentation

- [`docs/course-inventory.md`](docs/course-inventory.md)
- [`docs/feature-coverage.md`](docs/feature-coverage.md)
- [`docs/compiler-parity.md`](docs/compiler-parity.md)
- [`ATTRIBUTIONS.md`](ATTRIBUTIONS.md)

Generated compiler output, caches, virtual environments, and test artifacts are ignored.

## License

The scripts, documentation and `minimal` course in this repository are licensed under the [GNU Affero General Public License v3.0](LICENSE)
(AGPL-3.0). Every other course keeps the content license in its `manifest.yaml`
(CC-BY-4.0, or CC0-1.0 for `showcase`), and third-party images keep the terms of their sources,
listed in each course's attribution file.
