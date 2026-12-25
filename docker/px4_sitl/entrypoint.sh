#!/usr/bin/env bash
# Start PX4 SITL with the custom MAVLink-sim plane. Gazebo is not used.
set -euo pipefail

log() { printf '{"service":"px4_sitl","msg":"%s"}\n' "$*"; }

PARAMS_FILE="${PX4_PARAMS_FILE:-/px4_params/unity_plant.params}"
BUILD_DIR=/px4/build/px4_sitl_nolockstep

if [[ -f "${PARAMS_FILE}" ]]; then
  while read -r name value _; do
    [[ -z "${name}" || "${name}" == \#* ]] && continue
    [[ "${value}" == "?" ]] && continue
    export "PX4_PARAM_${name}=${value}"
  done < <(sed 's/#.*//' "${PARAMS_FILE}")
fi

AGENT_HOST="${XRCE_AGENT_HOST:-micro_xrce_agent}"
agent_ip=""
for _ in $(seq 1 30); do
  agent_ip="$(getent hosts "${AGENT_HOST}" | awk '{print $1; exit}')" || true
  [[ -n "${agent_ip}" ]] && break
  sleep 1
done
if [[ -n "${agent_ip}" ]]; then
  IFS=. read -r a b c d <<< "${agent_ip}"
  ip_int=$(( (a << 24) | (b << 16) | (c << 8) | d ))
  (( ip_int > 2147483647 )) && ip_int=$(( ip_int - 4294967296 ))
  export PX4_PARAM_UXRCE_DDS_AG_IP="${ip_int}"
  log "uXRCE-DDS agent ${AGENT_HOST}=${agent_ip}"
else
  log "micro_xrce_agent not resolved; continuing without DDS IP"
fi

export PX4_SYS_AUTOSTART="${PX4_SYS_AUTOSTART:-22010}"
if [[ "${PX4_SYS_AUTOSTART}" == "22001" || "${PX4_SYS_AUTOSTART}" == "4003" ]]; then
  log "refusing SYS_AUTOSTART=${PX4_SYS_AUTOSTART}; this image is the MAVLink HIL plane 22010"
  exit 2
fi
# Unset so px4-rc.simulator uses mavlinksim. Do not start Gazebo.
unset PX4_SIMULATOR || true
# Speed factor stays 1. Unity has no documented speed-up.
export PX4_SIM_SPEED_FACTOR="${PX4_SIM_SPEED_FACTOR:-1}"
# Compose talks to sim_bridge by hostname (-h). Localhost uses -c 4560.
if [[ -n "${PX4_SIM_HOSTNAME:-}" ]]; then
  log "PX4_SIM_HOSTNAME=${PX4_SIM_HOSTNAME} (TCP 4560, nolockstep)"
else
  log "simulator_mavlink TCP -c 4560 (nolockstep)"
fi

cd "${BUILD_DIR}"
log "starting PX4 SYS_AUTOSTART=${PX4_SYS_AUTOSTART}"
exec ./bin/px4 -d "${BUILD_DIR}/etc" -s etc/init.d-posix/rcS
