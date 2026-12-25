#!/usr/bin/env bash
# Apply sidecar patches next to the unpacked Unity player.
# Build fails if a patch does not apply. Patches cannot add physics, a pad
# world, a new scenario, or a MAVLink reset.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TARGET="${1:-}"
if [[ -z "${TARGET}" || ! -d "${TARGET}" ]]; then
  echo "usage: scripts/apply_fcnd_unity_patches.sh <unity-dir>" >&2
  exit 2
fi

shopt -s nullglob
patches=("${ROOT}/patches/fcnd_unity/"*.patch)
if [[ ${#patches[@]} -eq 0 ]]; then
  echo "no patches found" >&2
  exit 1
fi

for patch in "${patches[@]}"; do
  echo "applying ${patch}"
  if ! patch -d "${TARGET}" -p1 --forward --batch < "${patch}"; then
    echo "patch failed: ${patch}" >&2
    exit 1
  fi
done

chmod +x "${TARGET}/launch_unity_xvfb.sh" "${TARGET}/reset_hook.sh" 2>/dev/null || true
echo "applied ${#patches[@]} FCND Unity patches"
