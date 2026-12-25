# syntax=docker/dockerfile:1.7
ARG UBUNTU_TAG=24.04
FROM ubuntu:${UBUNTU_TAG}
ENV DEBIAN_FRONTEND=noninteractive
# hadolint ignore=DL3008
RUN apt-get update && apt-get install -y --no-install-recommends \
        ca-certificates git python3 python3-pip python3-venv python3-dev \
        build-essential libxml2-dev libxslt1-dev zlib1g-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /opt/sim_bridge
COPY scripts/install_udacidrone.sh /usr/local/bin/install_udacidrone.sh
# README: pip install -U git+https://github.com/udacity/udacidrone.git
RUN chmod +x /usr/local/bin/install_udacidrone.sh \
    && /usr/local/bin/install_udacidrone.sh
COPY sim_bridge /opt/sim_bridge/sim_bridge
COPY includes /opt/sim_bridge/includes
ENV PYTHONPATH=/opt/sim_bridge \
    PX4_HIL_PORT=4560 \
    UNITY_PORT=5760
EXPOSE 4560 4599 4570
CMD ["python3", "-m", "sim_bridge"]
