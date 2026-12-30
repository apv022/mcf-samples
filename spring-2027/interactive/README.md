# Interactive editions (MCF 1.2-rc.1)

The six courses are MCF 1.1 packages in `../<course>`. That is their source: fix text there. This folder holds only
what the interactive edition adds. `build.py` puts the two together.

```bash
python3 build.py math-152 phys-121 --out /tmp/interactive   # writes /tmp/interactive/<course>
python3 build.py math-152 --out /tmp/x --validators npm      # one validator, while writing
```

It copies the 1.1 package, sets `mcf: "1.2-rc.1"` and `version: "1.1.0"` (the id stays), applies the overlay and runs
`validate` of all three compilers, expected beside this repository as `mcf-go`, `mcf-npm` (built) and
`mcf-python` (with `.venv`). `MCF_GO=/path/to/binary` skips the Go build. On any error nothing is written.

## Overlay files

`<course>/<lesson-id>.yaml`, one for each lesson that gains something:

```yaml
lesson: riemann-sums
insert:
  - activity: riemann-notes
    after: "the exact last line of a paragraph, or a heading"
    block: figure          # or steps
    content: {id: ..., description: ..., views: [...]}     # the content of the mcf-figure or mcf-steps fence
  - activity: riemann-notes
    replace_image: assets/images/riemann-sums.svg          # instead of after; the picture becomes fallback.image
    block: figure
    content: {...}
questions:
  - activity: riemann-practice
    after_question: p3
    content: {id: x1, type: manipulative, ...}
```

- `after` must equal exactly one source line of the activity outside fenced blocks, and the next line must be blank.
- `replace_image` names the picture by its package path; it must stand alone on its line.
- Blocks with the same `after` or `after_question` appear in the order of the file.
- New questions: only `expression`, `matrix`, `manipulative`, `observation`, `code`, only in `practice` activities.
  Existing questions and their ids never change, so a learner's progress carries over. New ids start with `x`.
- New files go in `<course>/assets/...`; they are copied to the same path and must not exist in the course.
- Unknown keys, duplicate keys, an unknown lesson, activity or question, and a file that adds nothing are errors.
- YAML is read by the 1.2 rules: `yes` is text, `1e-3` a number.

## Looking at the figures

```bash
node shots.mjs /tmp/interactive/phys-121 /tmp/sheets [lesson-id ...]
```

compiles the built course with mcf-npm and photographs each figure at 390 px, at the start and after the moves listed
in `moves/<course>.json`, onto contact sheets of eight. It needs `playwright-core` and a Chromium; see its first lines.
Look for labels on top of each other, readouts like `1.2e-16`, empty views and start values that give an answer away.
