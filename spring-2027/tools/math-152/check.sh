#!/bin/sh
# Runs every check for the MATH 152 package.
set -e
D=$(cd "$(dirname "$0")" && pwd); C="$D/../../math-152"
python3 "$D/make_figures.py"; python3 "$D/sync.py"
python3 "${MCF_SPEC:-/home/claude/mcf-spec}/scripts/check_conformance.py" "$C"
node "${MCF_NPM:-/home/claude/mcf-npm}/dist/src/cli.js" validate "$C"
node "$D/../katex_check.mjs" "$C"
python3 "$D/verify.py" "$@"
