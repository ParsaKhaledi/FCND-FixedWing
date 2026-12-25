# syntax=docker/dockerfile:1.7
ARG UBUNTU_TAG=24.04
FROM ubuntu:${UBUNTU_TAG} AS build
ARG XRCE_AGENT_TAG=v2.4.3
ENV DEBIAN_FRONTEND=noninteractive
# hadolint ignore=DL3008
RUN apt-get update && apt-get install -y --no-install-recommends \
        ca-certificates git cmake g++ make \
    && rm -rf /var/lib/apt/lists/*
RUN git clone --depth 1 --branch "${XRCE_AGENT_TAG}" \
        https://github.com/eProsima/Micro-XRCE-DDS-Agent.git /src
WORKDIR /src/build
RUN cmake .. -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/opt/xrce \
    && make -j"$(nproc)" && make install

FROM ubuntu:${UBUNTU_TAG} AS runtime
# hadolint ignore=DL3008
RUN apt-get update && apt-get install -y --no-install-recommends procps iproute2 \
    && rm -rf /var/lib/apt/lists/*
COPY --from=build /opt/xrce /opt/xrce
ENV PATH=/opt/xrce/bin:${PATH} \
    LD_LIBRARY_PATH=/opt/xrce/lib
EXPOSE 8888/udp
ENTRYPOINT ["MicroXRCEAgent"]
CMD ["udp4", "-p", "8888"]
