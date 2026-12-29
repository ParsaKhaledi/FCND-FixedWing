# Connect the RL landing service

This page is the connection path for the RL landing service on this stack. Read it with [bridge.md](bridge.md). The agent rule is [../.cursor/rules/rl-service-connect.mdc](../.cursor/rules/rl-service-connect.mdc).

The RL service is **not** in this repository. It lives in `px4-fixwing-autoland` as Compose service `rl_service`. That landing stack documents its own Gazebo path in `docs/rl_simulation_connection.md`. This repository supplies the Unity plant and the PX4 HIL bridge.

## What this stack already runs

Root [../compose.yaml](../compose.yaml) includes [../docker/compose.yaml](../docker/compose.yaml). Network name: `fcnd_simnet`.

| Service | Role on this stack |
| --- | --- |
| `fcnd_sim` | Unity player 0.2.1. TCP 5760 after **Run Python code** |
| `sim_bridge` | Only PX4-Unity link. Listens for PX4 HIL on TCP 4560. Connects to `fcnd_sim:5760` |
| `px4_sitl` | PX4 v1.18 nolockstep, airframe `22010`, `PX4_SIM_HOSTNAME=sim_bridge` |
| `micro_xrce_agent` | Micro XRCE-DDS Agent, UDP 8888, for PX4 uXRCE |
| `ros_apps` | Python image. Default command probes player capability. It is not ROS 2 and it is not `rl_service` |

`docker/compose.yaml` states that landing `mission_service`, `fake_rl`, `e2e_grader`, and `rl_service` stay in `px4-fixwing-autoland`. They can join `fcnd_simnet` after the Unity player hosts the pad scenario. This Compose file does not add those services.

## Connection path

On the landing stack, the RL never talks to PX4 directly. The same split applies here. The plant behind PX4 is this repository's bridge and Unity player.

```
rl_service  -- /rl_landing/* -->  mission_service
                                      |
                                      | ROS 2 DDS
                                      v
                               micro_xrce_agent  UDP 8888
                                      |
                                      v
                               px4_sitl  airframe 22010
                                      |
                                      | HIL TCP 4560
                                      v
                               sim_bridge
                                      |
                                      | MAVLink TCP 5760
                                      v
                               fcnd_sim  Unity 0.2.1
```

`mission_service` also uses MAVLink UDP 14580 to PX4 for parameters, home, and mission upload. The PX4 image in this repository exposes 14580. Compose does not publish 4560, 4570, or 4599 on the host. Those ports stay on `fcnd_simnet`.

`sim_bridge` is the only process that talks to both PX4 HIL and Unity. `rl_service` must not open Unity TCP 5760, PX4 HIL TCP 4560, or the student `PX4=False` path in `fixed_wing_project.py`.

## Landing ROS contract

Keep the landing `/rl_landing/*` topics. Do not invent a second RL wire on this stack.

| Topic | Direction |
| --- | --- |
| `/rl_landing/observation` | mission → RL |
| `/rl_landing/status` | mission → RL |
| `/rl_landing/landing_target` | mission → RL |
| `/rl_landing/request` | RL → mission |
| `/rl_landing/command` | RL → mission |

The landing reset topic is `/rl_landing/reset`. On this stack the equivalent hook is `sim_bridge` TCP 4599. With Unity 0.2.1 that hook answers `BLOCKED` and does not respawn the aircraft. See [bridge.md](bridge.md).

## Clock and speed

This stack has no Gazebo and no `clock_bridge`. `sim_bridge` stamps HIL from its own monotonic clock and publishes the same time on TCP 4570 as `/clock`. Speed factor is 1. Do not copy the landing Gazebo `/clock` or `PX4_SIM_SPEED_FACTOR=4` path onto this plant.

## Fixed-wing vehicle

Use the fixed-wing model only.

- PX4 `SYS_AUTOSTART` is `22010` (`includes/px4_airframes/22010_mavlink_fcnd_plane`).
- The PX4 entrypoint refuses airframes `22001` and `4003`.
- Unity fixed-wing commands are one throttle in `[0, 1]` plus aileron, elevator, and rudder in `[-1, 1]`.
- Scenario 13 is the flying-car task. It is not the PX4 pad landing.

Do not start landing airframe `4003` or Gazebo `gz_rc_cessna` on this stack.

## What Unity 0.2.1 cannot do

Release 0.2.1 has scenarios 0–13 only. There is no pad spawn, no pad reset, and no documented non-GUI **Run Python code**. A live RL pad landing cannot run on this player. See [out-of-scope.md](out-of-scope.md) and [scenarios.md](scenarios.md).

CI runs the non-GUI checks only: `lint`, `unit`, `autotune-dry`, and `build`. GUI flight jobs are not in the workflow. `scripts/ci_live_blocked.sh` is a local helper that prints `BLOCKED`, records `flight=skipped`, and exits 2. A skipped flight is not a passed flight.

`python3 -m sim_bridge --probe-capability` is the host check for that block.

## What not to add unless asked

- An `rl_service` (or `mission_service`) block in this Compose file
- A Gazebo, `clock_bridge`, or airframe `4003` service
- A direct RL connection to Unity or to `sim_bridge`
- Extra Compose, Dockerfiles, or landing-stack CI

When a later player can host the pad scenario, the landing ROS services still join through `px4_sitl`, `micro_xrce_agent`, `sim_bridge`, and `fcnd_sim`. `sim_bridge` remains the only PX4-Unity link.
