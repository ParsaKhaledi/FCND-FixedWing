#!/usr/bin/env bash
# Local live-flight helper. CI does not run GUI flight jobs. The current
# Unity player cannot start or reset the pad scenario without the GUI, so
# this reports BLOCKED and exits non-zero. It never claims a flight passed.
set -euo pipefail
cd "$(dirname "$0")/.."
job="${1:-live}"
mkdir -p artifacts/live
python3 -m sim_bridge --probe-capability | tee "artifacts/live/${job}.txt"
echo "job=${job}" >> "artifacts/live/${job}.txt"
echo "flight=skipped" >> "artifacts/live/${job}.txt"
echo "LIVE ${job} blocked: Unity cannot start and reset the pad scenario without the GUI" >&2
exit 2
