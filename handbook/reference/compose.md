# Compose services

Root `compose.yaml` sets project name `fcnd_sim_bridge` and includes `docker/compose.yaml`. The network name is `fcnd_simnet`.

`.env.example` defaults:

| Variable | Default |
| --- | --- |
| `COMPOSE_PROFILES` | `cpu` |
| `IMAGE_REGISTRY` | `fcnd` |
| `IMAGE_TAG` | `0.1.0` |
| `PX4_TAG` | `v1.18.0` |
| `PX4_HOME_LAT` | `47.397742` |
| `PX4_HOME_LON` | `8.545594` |
| `PX4_HOME_ALT` | `0` |
| `PX4_SIM_SPEED_FACTOR` | `1` |

## Services

| Service | Profiles | Image | Role |
| --- | --- | --- | --- |
| `micro_xrce_agent` | `cpu`, `gui` | `micro_xrce_agent` | Micro XRCE-DDS Agent UDP 8888 |
| `fcnd_sim` | `cpu`, `gui` | `fcnd_sim` | Unity 0.2.1 under Xvfb |
| `sim_bridge` | `cpu`, `gui` | `sim_bridge` | HIL translator. Listens 4560, 4570, 4599. Connects to `fcnd_sim:5760` |
| `px4_sitl` | `cpu`, `gui` | `px4_sitl` | PX4 v1.18 nolockstep, airframe 22010 |
| `ros_apps` | `cpu`, `gui`, `autotune` | `ros_apps` | Default command: capability probe |
| `fw_autotune` | `autotune` | `ros_apps` | Live autotune script. Depends on `px4_sitl` and `sim_bridge` |

`cpu` and `gui` select the same five runtime services. `fw_autotune` has no Dockerfile of its own.

Landing `mission_service`, `fake_rl`, `e2e_grader`, and `rl_service` are not defined here. The Compose comment says they stay in `px4-fixwing-autoland`.

## Ports

| Port | Owner | Published on the host |
| --- | --- | --- |
| 5760 TCP | Unity player | Player listener after **Run Python code**. Compose does not publish it |
| 4560 TCP | `sim_bridge` HIL | No. Stays on `fcnd_simnet` |
| 4570 TCP | `sim_bridge` `/clock` | No |
| 4599 TCP | `sim_bridge` reset | No |
| 8888 UDP | `micro_xrce_agent` | Compose command binds UDP 8888 on the service network |
| 14580 UDP, 18570 UDP | `px4_sitl` Dockerfile `EXPOSE` | Not published by Compose `ports:` |

PX4 reaches the bridge by Compose DNS name `sim_bridge`.

## Bridge environment in Compose

| Variable | Compose value |
| --- | --- |
| `PX4_HIL_HOST` | `0.0.0.0` |
| `PX4_HIL_PORT` | `4560` |
| `UNITY_HOST` | `fcnd_sim` |
| `UNITY_PORT` | `5760` |
| `RESET_HOST` | `0.0.0.0` |
| `RESET_PORT` | `4599` |
| `CLOCK_HOST` | `0.0.0.0` |
| `CLOCK_PORT` | `4570` |
| `FCND_CLOCK_STATE` | `/tmp/fcnd_sim_bridge_clock` |

## PX4 environment in Compose

| Variable | Compose value |
| --- | --- |
| `XRCE_AGENT_HOST` | `micro_xrce_agent` |
| `PX4_SYS_AUTOSTART` | `22010` |
| `PX4_SIM_HOSTNAME` | `sim_bridge` |
| `PX4_SIM_SPEED_FACTOR` | `1` |
| `PX4_PARAMS_FILE` | `/px4_params/unity_plant.params` |
| `HEADLESS` | `1` |

`includes/px4_params` mounts read-only at `/px4_params`.

## Images

Every runtime service has both `image:` and `build:`. Build context is the repository root. `px4_sitl` takes build arg `PX4_TAG`, default `v1.18.0`.

CI sets `IMAGE_REGISTRY: ghcr.io/parsakhaledi`.

See [../how-to/build-or-pull-compose-images.md](../how-to/build-or-pull-compose-images.md).
