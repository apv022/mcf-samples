#!/bin/sh
# Redraw figures and run every check. Usage: ./build.sh
# The .mcf files are the source of truth. DRAFTS=/path ./build.sh regenerates them from old shorthand and OVERWRITES hand edits.
set -e
cd "$(dirname "$0")"; PKG=../../phys-121
python3 figures.py
if [ -n "$DRAFTS" ]; then python3 expand.py "$DRAFTS" $PKG; fi
python3 verify.py $PKG
python3 proofread.py $PKG
python3 /home/claude/mcf-spec/scripts/check_conformance.py $PKG 2>&1 | cut -c1-400 | head -20
node /home/claude/mcf-npm/dist/src/cli.js validate $PKG
node ../katex_check.mjs $PKG
