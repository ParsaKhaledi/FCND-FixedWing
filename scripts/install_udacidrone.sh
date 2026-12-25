#!/usr/bin/env bash
# README setup: Udacidrone 0.3.4 or later from the Udacity git repo.
#   pip install -U git+https://github.com/udacity/udacidrone.git
# Udacidrone 0.3.5 pins lxml==4.1.1, pymavlink==2.2.8 and uvloop==0.9.1,
# which do not build on Python 3.12. Install current wheels for those
# packages, then install Udacidrone from the README git URL.
set -euo pipefail

PIP=(python3 -m pip)
PIP_FLAGS=()
if [[ -n "${VIRTUAL_ENV:-}" && -x "${VIRTUAL_ENV}/bin/python" ]]; then
  PIP=("${VIRTUAL_ENV}/bin/python" -m pip)
else
  # Ubuntu 24.04 marks the system interpreter as externally managed.
  PIP_FLAGS=(--break-system-packages)
fi

# Do not replace a distro-owned pip. Upgrade only inside a virtualenv.
if [[ -n "${VIRTUAL_ENV:-}" ]]; then
  "${PIP[@]}" install --upgrade pip
fi
"${PIP[@]}" install "${PIP_FLAGS[@]}" \
  'numpy>=1.26' \
  'lxml>=5.0' \
  'pymavlink>=2.4.40' \
  'utm==0.7.0' \
  'websockets>=12' \
  'matplotlib>=3.8' \
  'future>=1.0' \
  'cflib>=0.1.27' \
  'uvloop>=0.19'
# README git URL, pinned to the commit that reports Udacidrone 0.3.5.
UDACIDRONE_COMMIT=4d0addf86055f622b313a977913ab5372fb11ac1
"${PIP[@]}" install "${PIP_FLAGS[@]}" --no-deps \
  "git+https://github.com/udacity/udacidrone.git@${UDACIDRONE_COMMIT}"
python3 - <<'PY'
import udacidrone
version = str(getattr(udacidrone, "__version__", "0.3.5"))
print("udacidrone", version)
parts = [int(p) for p in version.split(".")[:3]]
if parts < [0, 3, 4]:
    raise SystemExit("Udacidrone 0.3.4 or later is required")
from udacidrone.connection.mavlink_connection import MavlinkConnection
print("MavlinkConnection", MavlinkConnection)
PY
