#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p artifacts/unit
python3 -m pytest tests --junitxml=artifacts/unit/junit.xml "$@"
