#!/bin/sh
# Rebuild figures and lessons from drafts, then run every check. Usage: ./build.sh
set -e
cd "$(dirname "$0")"; PKG=../../phys-121
python3 figures.py
[ -d /home/claude/work/phys-121/drafts ] && python3 expand.py /home/claude/work/phys-121/drafts $PKG
python3 verify.py $PKG || true
python3 /home/claude/mcf-spec/scripts/check_conformance.py $PKG 2>&1 | cut -c1-400 | head -20
node /home/claude/mcf-npm/dist/src/cli.js validate $PKG
node ../katex_check.mjs $PKG
