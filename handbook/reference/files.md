# Repository files

This map lists the files that define the lab, the bridge, and the stack. Counts below match `master` at `ca0ead9` unless a row says otherwise.

## Student lab

| Path | Role |
| --- | --- |
| `fixed_wing_project.py` | Entry point, `Scenario` enum, telemetry callbacks, command dispatch |
| `plane_control.py` | Longitudinal and lateral autopilot methods, `euler2RM` |
| `plane_drone.py` | `Udaciplane`: plane sub-modes and command packing |
| `gains.txt` | Unity **Tune parameters** gains. All values are `0` |
| `README.md` | Udacity setup, scenarios, success criteria, keyboard maps |
| `Diagrams/` | Loop diagrams, tuning screenshots, 3D route plot |

Class chain: `FixedWingProject` inherits `Udaciplane`, which inherits Udacidrone `Drone`.

## Agent guides and rules

| Path | Role |
| --- | --- |
| `docs/` | Short agent guides |
| `docs/agents.md` | How an agent works in this repository |
| `AGENTS.md` | Agent rules |
| `.cursor/rules/fcnd-fixedwing.mdc` | Always-applied workspace rule |
| `handbook/` | This complete handbook |

On `cursor/fcnd-landing-mission`, `docs/` also contains `compose.md` and `landing.md`.

## PX4 HIL stack

| Path | Role |
| --- | --- |
| `sim_bridge/` | The only PX4-Unity link |
| `includes/px4_airframes/22010_mavlink_fcnd_plane` | Custom PX4 plane airframe |
| `includes/px4_params/unity_plant.params` | PX4 overrides for the Unity plant |
| `patches/fcnd_unity/` | Sidecar patches applied after the Unity zip unpacks |
| `compose.yaml` | Root Compose entry. Includes `docker/compose.yaml` |
| `docker/compose.yaml` | Service definitions |
| `docker/px4_sitl/` | PX4 v1.18 nolockstep image |
| `docker/sim_bridge/` | Bridge image |
| `docker/fcnd_sim/` | Unity 0.2.1 Linux player image |
| `docker/micro_xrce_agent/` | Micro XRCE-DDS Agent image |
| `docker/ros_apps/` | Python image for probes and autotune |
| `.env.example` | Default Compose environment |

## CI, scripts, and tests

| Path | Role |
| --- | --- |
| `.github/workflows/ci.yml` | Gated lint, unit, build, dry autotune. Live jobs non-gating |
| `.github/workflows/manual.yml` | Udacity Jira ticket on pull request |
| `scripts/install_udacidrone.sh` | Udacidrone install for Python 3.12 |
| `scripts/ci_lint.sh` | Ruff, py_compile, shellcheck, optional hadolint |
| `scripts/ci_unit.sh` | `pytest tests` |
| `scripts/ci_build.sh` | `docker compose --profile cpu build` |
| `scripts/ci_dry_autotune.sh` | Dry autotune merge. No SITL |
| `scripts/ci_live_blocked.sh` | Live job helper. Records `flight=skipped` |
| `scripts/ci_live_autotune.py` | Live autotune command used by `fw_autotune` |
| `scripts/ghcr_retain.py` | Retain job. Skips while live flight is blocked |
| `scripts/apply_fcnd_unity_patches.sh` | Applies Unity sidecar patches |
| `scripts/ci_image_build.sh` | Resolves Dockerfile and build args for CI |
| `tests/` | Unit tests for the bridge, wiring, and setup contract |
| `pyproject.toml` | Python 3.12, Ruff, pytest |

On `cursor/fcnd-landing-mission`, `scripts/ci_image_tags.sh` and `tests/test_image_tags.py` also exist.

## Graphify

| Path | Role |
| --- | --- |
| `GRAPHIFY.md` | Short rebuild note |
| `docs/graphify.md` | When to run Graphify and where output lives |
| `graphify-out/` | Graph files |

See [graphify.md](graphify.md) for node counts on this checkout.
