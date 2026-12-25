# syntax=docker/dockerfile:1.7
# FCND Unity player from the README release page.
# Linux asset: FCND-FlyingCar_Linux_64.zip, tag 0.2.1.
# GitHub digest is null; SHA-256 was measured after download.
# This player has scenarios 0-13 only. It cannot host the landing pad mission.
ARG UBUNTU_TAG=24.04
FROM ubuntu:${UBUNTU_TAG}
ENV DEBIAN_FRONTEND=noninteractive
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
ARG UNITY_URL=https://github.com/udacity/FCND-FixedWing/releases/download/0.2.1/FCND-FlyingCar_Linux_64.zip
ARG UNITY_SHA256=cfcbce65244895468b33ffe8a5e58f936e552e36517da7032326563dfd6cb102

# hadolint ignore=DL3008
RUN apt-get update && apt-get install -y --no-install-recommends \
        ca-certificates curl unzip patch python3 \
        xvfb libx11-6 libxcursor1 libxrandr2 libxi6 libxinerama1 \
        libglu1-mesa libgl1 libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /opt/fcnd
RUN curl -fL --retry 4 -o /tmp/unity.zip "${UNITY_URL}" \
    && echo "${UNITY_SHA256}  /tmp/unity.zip" | sha256sum -c - \
    && unzip -q /tmp/unity.zip -d /opt/fcnd \
    && rm /tmp/unity.zip \
    && chmod +x /opt/fcnd/FCND-FlyingCar_Linux_64-bit

# README: gains.txt lives in the same folder as the simulation executable.
COPY gains.txt /opt/fcnd/gains.txt
COPY patches /opt/fcnd-src/patches
COPY scripts/apply_fcnd_unity_patches.sh /opt/fcnd-src/scripts/apply_fcnd_unity_patches.sh
COPY sim_bridge /opt/fcnd/sim_bridge
RUN chmod +x /opt/fcnd-src/scripts/apply_fcnd_unity_patches.sh \
    && /opt/fcnd-src/scripts/apply_fcnd_unity_patches.sh /opt/fcnd

ENV DISPLAY=:99 \
    LIBGL_ALWAYS_SOFTWARE=1 \
    PYTHONPATH=/opt/fcnd
EXPOSE 5760
# Starts the player under Xvfb. Scenario select and Run Python code stay GUI
# actions, so TCP 5760 does not open from this entrypoint alone.
CMD ["/opt/fcnd/launch_unity_xvfb.sh"]
