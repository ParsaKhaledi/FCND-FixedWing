#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 -m ruff check sim_bridge tests scripts
python3 -m ruff format --check sim_bridge tests scripts
python3 -m py_compile sim_bridge/*.py
mapfile -t shells < <(find scripts docker -name '*.sh' | sort)
shellcheck "${shells[@]}"
if command -v hadolint >/dev/null 2>&1; then
  mapfile -t dockerfiles < <(find docker -name Dockerfile | sort)
  hadolint "${dockerfiles[@]}"
fi
echo "lint: all checks passed"
