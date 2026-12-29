# FCND-FixedWing handbook

This folder is a complete guide to the FCND-FixedWing repository. It sits beside the shorter agent guides in `docs/`. Read `docs/` first when you change code. Read this handbook when you need the full picture.

The vehicle is a fixed-wing airplane. Unity player 0.2.1 offers scenarios 0 through 13. This repository cannot add a pad scenario.

## Explanation

These pages explain how the pieces fit and why the limits exist.

| Page | Topic |
| --- | --- |
| [explanation/architecture.md](explanation/architecture.md) | Components, ownership, and the two run paths |
| [explanation/two-run-paths.md](explanation/two-run-paths.md) | Student Python versus PX4 HIL |
| [explanation/pad-landing-blocked.md](explanation/pad-landing-blocked.md) | Why pad landing and reset stay blocked on player 0.2.1 |
| [explanation/what-this-repo-cannot-do.md](explanation/what-this-repo-cannot-do.md) | Work this repository cannot perform |
| [explanation/master-and-landing-mission.md](explanation/master-and-landing-mission.md) | What `master` had, and what the v0.1.0 merge adds |

## How-to

These pages are procedures.

| Page | Topic |
| --- | --- |
| [how-to/run-the-student-lab.md](how-to/run-the-student-lab.md) | Start Unity and run the student Python controller |
| [how-to/build-or-pull-compose-images.md](how-to/build-or-pull-compose-images.md) | Build or pull every Compose image |
| [how-to/rebuild-graphify.md](how-to/rebuild-graphify.md) | Rebuild the code graph |
| [how-to/validate-before-push.md](how-to/validate-before-push.md) | Test on the host, then push |
| [../docs/rl-service.md](../docs/rl-service.md) | Connect the RL landing service through PX4, XRCE, the bridge, and Unity |

## Reference

These pages list facts for lookup.

| Page | Topic |
| --- | --- |
| [reference/files.md](reference/files.md) | Repository file map |
| [reference/student-controls.md](reference/student-controls.md) | Telemetry, frames, commands, and student loops |
| [reference/scenarios.md](reference/scenarios.md) | Scenarios 0 through 13 |
| [reference/unity-player.md](reference/unity-player.md) | Closed Unity player 0.2.1 |
| [reference/compose.md](reference/compose.md) | Compose services, images, ports, and environment |
| [reference/sim-bridge.md](reference/sim-bridge.md) | `sim_bridge` modules, ports, and HIL mapping |
| [reference/px4-airframe.md](reference/px4-airframe.md) | PX4 airframe 22010 and plant parameters |
| [reference/xrce-and-ros-apps.md](reference/xrce-and-ros-apps.md) | Micro XRCE-DDS agent and `ros_apps` |
| [reference/ci.md](reference/ci.md) | CI jobs and scripts |
| [reference/graphify.md](reference/graphify.md) | Graphify outputs on this checkout |

## Tutorial

| Page | Topic |
| --- | --- |
| [tutorial/inspect-the-blocked-pad-flight.md](tutorial/inspect-the-blocked-pad-flight.md) | Confirm on this host that pad flight is blocked |

Agent working rules live in [../docs/agents.md](../docs/agents.md).
