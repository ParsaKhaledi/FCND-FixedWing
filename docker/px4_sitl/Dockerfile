# syntax=docker/dockerfile:1.7
# PX4 v1.18 SITL for MAVLink HIL. No Gazebo. Custom airframe 22010.
ARG UBUNTU_TAG=24.04
FROM ubuntu:${UBUNTU_TAG} AS build
ARG PX4_TAG=v1.18.0
ENV DEBIAN_FRONTEND=noninteractive
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
# hadolint ignore=DL3008
RUN apt-get update && apt-get install -y --no-install-recommends \
        ca-certificates git curl \
        build-essential cmake ninja-build \
        python3 python3-dev python3-pip python3-setuptools python3-wheel pkg-config \
        libssl-dev libxml2-dev libxml2-utils libeigen3-dev \
    && rm -rf /var/lib/apt/lists/*

RUN git clone --depth 1 --branch "${PX4_TAG}" https://github.com/PX4/PX4-Autopilot.git /px4 \
    && git -C /px4 submodule update --init --depth 1 --recursive \
        src/modules/uxrce_dds_client/Micro-XRCE-DDS-Client \
        src/modules/mavlink/mavlink \
        src/lib/events/libevents \
        src/drivers/gps/devices

# hadolint ignore=DL3013
RUN grep -Ev '^(matplotlib|pandas|sympy)([=<>!]|$)' \
        /px4/Tools/setup/requirements.txt > /tmp/requirements.txt \
    && python3 -m pip install --no-cache-dir --break-system-packages -r /tmp/requirements.txt \
    && rm /tmp/requirements.txt

COPY includes/px4_airframes/22010_mavlink_fcnd_plane \
     /px4/ROMFS/px4fmu_common/init.d-posix/airframes/22010_mavlink_fcnd_plane
# PX4 lists posix airframes explicitly. The [22000, 22999] comment is not a glob.
RUN chmod +x /px4/ROMFS/px4fmu_common/init.d-posix/airframes/22010_mavlink_fcnd_plane \
    && sed -i '/Reserve for custom models/i\  22010_mavlink_fcnd_plane\n' \
        /px4/ROMFS/px4fmu_common/init.d-posix/airframes/CMakeLists.txt \
    && grep -q '22010_mavlink_fcnd_plane' \
        /px4/ROMFS/px4fmu_common/init.d-posix/airframes/CMakeLists.txt

WORKDIR /px4
# nolockstep: Unity is asynchronous. boards/px4/sitl/nolockstep.cmake sets
# ENABLE_LOCKSTEP_SCHEDULER=no so PX4 uses host time and does not wait on HIL.
RUN make px4_sitl_nolockstep -j"$(nproc)" \
    && rm -rf /px4/build/px4_sitl_nolockstep/external

FROM ubuntu:${UBUNTU_TAG} AS runtime
ENV DEBIAN_FRONTEND=noninteractive
# hadolint ignore=DL3008
RUN apt-get update && apt-get install -y --no-install-recommends \
        ca-certificates procps iproute2 python3 \
    && rm -rf /var/lib/apt/lists/*

COPY --from=build /px4/build/px4_sitl_nolockstep /px4/build/px4_sitl_nolockstep
COPY includes/px4_airframes/22010_mavlink_fcnd_plane \
     /px4/build/px4_sitl_nolockstep/etc/init.d-posix/airframes/22010_mavlink_fcnd_plane
COPY docker/px4_sitl/entrypoint.sh /usr/local/bin/px4_entrypoint.sh
COPY includes/px4_params/unity_plant.params /px4_params/unity_plant.params
RUN chmod +x /usr/local/bin/px4_entrypoint.sh \
        /px4/build/px4_sitl_nolockstep/etc/init.d-posix/airframes/22010_mavlink_fcnd_plane \
    && mkdir -p /artifacts

# Leave PX4_SIMULATOR unset so startup falls through to mavlinksim.
# Compose sets PX4_SIM_HOSTNAME to the bridge so PX4 uses TCP -h, not UDP.
ENV PX4_SYS_AUTOSTART=22010 \
    PX4_SIM_HOST_ADDR="" \
    HEADLESS=1
EXPOSE 14580/udp 18570/udp
WORKDIR /px4
ENTRYPOINT ["/usr/local/bin/px4_entrypoint.sh"]
