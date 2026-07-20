#!/usr/bin/env bash
set -u

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
npm_repo="$(cd "${MCF_NPM_REPO:-$repo_root/../mcf-npm}" 2>/dev/null && pwd || true)"
python_repo="$(cd "${MCF_PYTHON_REPO:-$repo_root/../mcf-python}" 2>/dev/null && pwd || true)"
node_output="${MCF_NODE_OUTPUT:-$repo_root/.build/node}"
python_output="${MCF_PYTHON_OUTPUT:-$repo_root/.build/python}"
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

mkdir -p "$node_output" "$python_output"
echo "Node output:   $node_output"
echo "Python output: $python_output"

status=0
for course in "${courses[@]}"; do
  echo "== $course =="
  (cd "$npm_repo" && npm run mcf -- compile "$repo_root/$course" --output "$node_output") || status=1
  (cd "$python_repo" && "${python_cmd[@]}" compile "$repo_root/$course" --output "$python_output") || status=1
done
exit "$status"
