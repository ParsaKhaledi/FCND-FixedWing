#!/usr/bin/env bash
# Dry Autotune merge. No SITL, no Unity. Can gate.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p artifacts/autotune
python3 - <<'PY'
from pathlib import Path
from sim_bridge.autotune import dry_autotune
out = dry_autotune(Path("includes/px4_params/unity_plant.params"), Path("artifacts/autotune"))
print("wrote", out)
PY
