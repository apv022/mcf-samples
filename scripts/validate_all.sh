#!/usr/bin/env bash
set -u

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
npm_repo="$(cd "${MCF_NPM_REPO:-$repo_root/../mcf-npm}" 2>/dev/null && pwd || true)"
python_repo="$(cd "${MCF_PYTHON_REPO:-$repo_root/../mcf-python}" 2>/dev/null && pwd || true)"
courses=(minimal showcase calculus-i basic-arithmetic edgar-allan-poe ancient-egypt history-of-computer-science)

if [[ -z "$npm_repo" || ! -f "$npm_repo/package.json" ]]; then
  echo "mcf-npm not found. Set MCF_NPM_REPO." >&2
  exit 2
fi
if [[ -z "$python_repo" || ! -f "$python_repo/pyproject.toml" ]]; then
  echo "mcf-python not found. Set MCF_PYTHON_REPO." >&2
  exit 2
fi

if [[ -x "$python_repo/.venv/bin/python" ]]; then
  python_cmd=("$python_repo/.venv/bin/python" -m mcf_compiler)
else
  python_cmd=(python3 -m mcf_compiler)
fi

status=0
for course in "${courses[@]}"; do
  echo "== $course =="
  (cd "$npm_repo" && npm run mcf -- validate "$repo_root/$course") || status=1
  (cd "$python_repo" && "${python_cmd[@]}" validate "$repo_root/$course") || status=1
done
exit "$status"
