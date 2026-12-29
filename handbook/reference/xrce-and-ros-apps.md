# XRCE and ros_apps

PX4 uXRCE-DDS and the Python helper image sit on `fcnd_simnet`. Neither service is the PX4-Unity link.

## micro_xrce_agent

`docker/micro_xrce_agent/Dockerfile` builds eProsima Micro-XRCE-DDS-Agent `v2.4.3` on Ubuntu 24.04. The runtime image exposes UDP 8888. Compose command:

```text
udp4 -p 8888 -v 4
```

`px4_sitl` depends on this service. The PX4 entrypoint resolves `XRCE_AGENT_HOST`, default `micro_xrce_agent`, and writes the IPv4 address into `PX4_PARAM_UXRCE_DDS_AG_IP` as a 32-bit integer. If the name does not resolve within 30 seconds, PX4 continues without a DDS IP.

`includes/px4_params/unity_plant.params` sets `UXRCE_DDS_SYNCT 0`.

XRCE carries PX4 DDS topics to an agent. It does not speak Unity MAVLink. It does not replace `sim_bridge`.

## ros_apps

`docker/ros_apps/Dockerfile` builds a Python image on Ubuntu 24.04. It installs Udacidrone with `scripts/install_udacidrone.sh`. It copies `sim_bridge/`, `scripts/`, and `includes/`.

Compose default command:

```text
python3 -m sim_bridge --probe-capability
```

That command prints `BLOCKED` on player 0.2.1 and exits 2.

The Dockerfile comment says landing `mission_service` and `rl_service` stay in `px4-fixwing-autoland`. Those ROS nodes are not in this image. How the RL service would join this stack is in [../../docs/rl-service.md](../../docs/rl-service.md).

`ros_apps` joins profiles `cpu`, `gui`, and `autotune`.

## fw_autotune

`fw_autotune` uses the `ros_apps` image. Profile: `autotune`. Command:

```text
python3 scripts/ci_live_autotune.py
```

It depends on `px4_sitl` and `sim_bridge`. `AUTOTUNE_ALT_M` defaults to 30. Live autotune stays blocked while the pad scenario is missing. Dry autotune does not start this service. Dry autotune runs `scripts/ci_dry_autotune.sh` on the host or in CI.

## Separation

| Process | Talks to PX4 HIL 4560 | Talks to Unity 5760 |
| --- | --- | --- |
| `sim_bridge` | yes | yes |
| `px4_sitl` | yes | no |
| `fcnd_sim` | no | yes, as the player |
| `micro_xrce_agent` | no | no |
| `ros_apps` | no | no |
| Student `fixed_wing_project.py` | no | yes, on the lab path |
