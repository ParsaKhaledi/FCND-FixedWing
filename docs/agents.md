# How to work in this repository

Read this page before you change code, launch the simulator, or connect PX4. Start at [README.md](README.md). The complete handbook is [../handbook/README.md](../handbook/README.md). Agent rules also live in [../AGENTS.md](../AGENTS.md).

## Read first

1. Read [README.md](README.md).
2. Read the guide that matches the task.
3. Read [../README.md](../README.md) for Udacity scenario gates and keyboard maps.
4. Query `docs/graphify-out/graph.json` when you need the control-wiring map. If that file is missing, rebuild it. Do not invent graph contents.

## Keep the vehicle a fixed wing

Use the fixed-wing model. One throttle sits in `[0, 1]`. Aileron, elevator, and rudder sit in `[-1, 1]`. `cmd_controls` packs `[aileron, elevator, rudder, throttle]`.

Do not select a multirotor. Do not treat the FlyingCar VTOL panel as the vehicle. Scenario 13 is the flying-car task. Its Python callbacks are `pass`. VTOL thrust stays unused unless a task puts scenario 13 in scope.

PX4 uses airframe `22010`. That airframe is a plane with one motor, aileron, elevator, and rudder. The PX4 entrypoint refuses airframes `22001` and `4003`.

## Keep the services separate

Two run paths exist. They share the Unity plant. They do not share a controller.

**Student Python.** `fixed_wing_project.py` connects to Unity TCP `127.0.0.1:5760` with `PX4=False`. This path does not start PX4. Leave `PX4=False` unless the task asks you to connect PX4.

**PX4 HIL.** PX4 talks to `sim_bridge` on TCP 4560. `sim_bridge` talks to Unity on TCP 5760. The student files `plane_control.py`, `plane_drone.py`, and `fixed_wing_project.py` stay out of this path.

`sim_bridge` is the only link between PX4 and Unity. Do not point PX4 at Unity. Do not point the student client at PX4. Do not add a second translator in `ros_apps` or `micro_xrce_agent`.

To connect the RL landing service, follow [rl-service.md](rl-service.md) and [../.cursor/rules/rl-service-connect.mdc](../.cursor/rules/rl-service-connect.mdc). The RL service joins through `px4_sitl`, `micro_xrce_agent`, `sim_bridge`, and `fcnd_sim`.

Compose services stay on `fcnd_simnet`. Ports 4560, 4570, and 4599 stay unpublished on the host. See [bridge.md](bridge.md).

Do not connect PX4, start PX4 SITL, or retarget student commands to PX4 offboard setpoints unless the task asks.

## Do not invent a Unity scenario

The closed player offers scenarios 0 through 13. This repository has no Unity project and no simulator source.

Do not invent:

- A landing-pad or runway scenario
- Ground spawn at speed 0
- A MAVLink or headless reset onto a pad
- Scenario 14 as a menu item the current player has

`sim_bridge/config.py` stores `pad_scenario_id = 14` as a placeholder. Player 0.2.1 does not publish 14.

Scenario 13 is not a fixed-wing pad landing. See [scenarios.md](scenarios.md) and [out-of-scope.md](out-of-scope.md).

## Unity 0.2.1 pad and reset limits

Player 0.2.1 cannot run the pad landing.

- No pad spawn
- No pad reset
- No documented non-GUI **Run Python code**
- TCP 5760 opens after the GUI click
- Reset hook on TCP 4599 answers `BLOCKED Unity player cannot respawn on the pad`

Probe the block:

```bash
PYTHONPATH=. python3 -m sim_bridge --probe-capability
```

The command prints `BLOCKED` and exits 2. `live_flight_allowed` is false.

Airborne Unity origins, including scenario 12 near Down = -450 m, are not pad home. Do not map them onto `PX4_HOME_ALT=0`.

Do not launch Unity, fly, or change the Unity scenario unless the task asks.

## Graphify

The graph lives in `docs/graphify-out/`. The rule is in [graphify-rule.md](graphify-rule.md) and [graphify.md](graphify.md).

Run Graphify when you need the control-wiring map, after Python control files change, or when `docs/graphify-out/` is missing or stale.

Code-only rebuild, no LLM key:

```bash
export GRAPHIFY_OUT=docs/graphify-out
graphify extract . --code-only
graphify cluster-only . --no-label --graph docs/graphify-out/graph.json
```

A full extract of `README.md` and `Diagrams/` needs an LLM key. Without a key, use `--code-only` plus `docs/`, `handbook/`, and `README.md`.

A docs-only change does not require a rebuild. Graphify does not replace reading `docs/`.

Confirm counts in `docs/graphify-out/GRAPH_REPORT.md` on your checkout. Do not copy stale counts after a rebuild.

## Student loops

`plane_control.py` methods may still be stubs that return zero. Leave them unless the task is to fill the student controllers. Do not fill them as a side effect of a docs or tooling task.

`gains.txt` feeds Unity **Tune parameters**. Python gains belong in `plane_control.py`.

## Test on the host before you push

Validate the change on your own host. Push only after that host test passes.

When Unity cannot run, a test is every check that host can run:

- `python3 -m py_compile` on edited `.py` files
- Unit tests, if the change added or touched them
- Docs and rules: files exist, links resolve, and the text matches the repo
- Graphify rebuild, if Python control files changed and Graphify is available

A Unity flight is a test only when the player is on that host and the task asks you to fly. If you skip the flight, say so in the commit, pull request, or handoff. Do not treat a skipped flight as a passed flight.

CI runs `lint`, `unit`, `autotune-dry`, and `build`. GUI flight jobs are not in the workflow. `scripts/ci_live_blocked.sh` is a local helper that records `flight=skipped`.

## Out of scope unless asked

See [out-of-scope.md](out-of-scope.md). Do not change simulator or bridge behavior as a side effect of a docs task. Do not add Compose services, Dockerfiles, or landing-stack CI unless asked.
