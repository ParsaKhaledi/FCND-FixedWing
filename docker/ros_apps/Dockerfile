# syntax=docker/dockerfile:1.7
# Python image for dry Autotune, live-job probes, and README Udacidrone setup.
# The landing ROS mission_service / rl_service stay in px4-fixwing-autoland
# and join this network after the Unity player can host the pad scenario.
ARG UBUNTU_TAG=24.04
FROM ubuntu:${UBUNTU_TAG}
ENV DEBIAN_FRONTEND=noninteractive
# hadolint ignore=DL3008
RUN apt-get update && apt-get install -y --no-install-recommends \
        ca-certificates git python3 python3-pip python3-dev \
        build-essential libxml2-dev libxslt1-dev zlib1g-dev \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /opt/fcnd
COPY scripts/install_udacidrone.sh /usr/local/bin/install_udacidrone.sh
# README: pip install -U git+https://github.com/udacity/udacidrone.git
RUN chmod +x /usr/local/bin/install_udacidrone.sh \
    && /usr/local/bin/install_udacidrone.sh
COPY sim_bridge /opt/fcnd/sim_bridge
COPY scripts /opt/fcnd/scripts
COPY includes /opt/fcnd/includes
ENV PYTHONPATH=/opt/fcnd
CMD ["python3", "-m", "sim_bridge", "--probe-capability"]
