#!/usr/bin/env bash
# Dockerfile path and build-args for one CI image.
set -euo pipefail
image="${1:-}"
case "${image}" in
  px4_sitl)
    dockerfile="docker/px4_sitl/Dockerfile"
    build_args="$(printf '%s\n' 'UBUNTU_TAG=24.04' 'PX4_TAG=v1.18.0')"
    ;;
  micro_xrce_agent)
    dockerfile="docker/micro_xrce_agent/Dockerfile"
    build_args="$(printf '%s\n' 'UBUNTU_TAG=24.04' 'XRCE_AGENT_TAG=v2.4.3')"
    ;;
  sim_bridge)
    dockerfile="docker/sim_bridge/Dockerfile"
    build_args="$(printf '%s\n' 'UBUNTU_TAG=24.04')"
    ;;
  fcnd_sim)
    dockerfile="docker/fcnd_sim/Dockerfile"
    build_args="$(printf '%s\n' 'UBUNTU_TAG=24.04')"
    ;;
  ros_apps)
    dockerfile="docker/ros_apps/Dockerfile"
    build_args="$(printf '%s\n' 'UBUNTU_TAG=24.04')"
    ;;
  *)
    echo "usage: scripts/ci_image_build.sh {px4_sitl|micro_xrce_agent|sim_bridge|fcnd_sim|ros_apps}" >&2
    exit 1
    ;;
esac
if [[ -z "${GITHUB_OUTPUT:-}" ]]; then
  echo "dockerfile=${dockerfile}"
  printf '%s\n' "${build_args}"
  exit 0
fi
{
  echo "dockerfile=${dockerfile}"
  echo "${image}_dockerfile=${dockerfile}"
  echo "build_args<<EOF"
  printf '%s\n' "${build_args}"
  echo "EOF"
  echo "${image}_build_args<<EOF"
  printf '%s\n' "${build_args}"
  echo "EOF"
} >> "${GITHUB_OUTPUT}"
