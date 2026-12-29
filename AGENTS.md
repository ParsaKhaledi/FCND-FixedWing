# Agent rules for FCND-FixedWing

Read `docs/` first. Start at [docs/README.md](docs/README.md). Then read the guide that matches the task. How an agent works here is [docs/agents.md](docs/agents.md). The complete handbook is [handbook/README.md](handbook/README.md). The Udacity lab text is [README.md](README.md).

## How to use this project

- This repo is a Python controller for the Udacity FCND Unity fixed-wing simulator. Connection is MAVLink TCP `127.0.0.1:5760` with `PX4=False`.
- The Unity binary is not in this repository. Scenarios live in that closed player.
- Student loops in `plane_control.py` may still be stubs that return zero (`# STUDENT CODE HERE`). Do not assume the aircraft can pass a scenario until those loops are filled.
- Fixed-wing uses **one throttle** in `[0, 1]`, plus aileron, elevator, and rudder in `[-1, 1]`. `cmd_controls` packs `[aileron, elevator, rudder, throttle]`. Flying-car VTOL thrust is a separate channel and stays unused unless scenario 13 is in scope.
- `gains.txt` feeds Unity **Tune parameters**. Python gains belong in `plane_control.py`.
- Do not launch Unity, fly, or fill student loops unless the current task asks for that work.

## Unity scenarios

- The closed player offers scenarios **0–13** only. Follow [docs/scenarios.md](docs/scenarios.md).
- Do not invent Unity scenarios the closed player does not have. Python cannot add a menu item, spawn pose, runway, pad, or success gate.
- Do not add a landing-pad, runway, or PX4 scenario unless a later task supplies a player that already hosts it.

## PX4

- The student controller still connects with `PX4=False`. Leave that path alone unless asked.
- A PX4 HIL bridge lives in `sim_bridge/`. It is the only link between PX4 and Unity. Read [docs/bridge.md](docs/bridge.md) before changing it.
- Compose must build or pull every stack image. See [docs/compose.md](docs/compose.md).
- Do not connect PX4 unless asked. Do not start PX4 SITL or retarget student commands to PX4 offboard setpoints on your own.
- A pad landing flight is still blocked: the closed player has scenarios 0–13 only.
- To connect the RL landing service, follow [docs/rl-service.md](docs/rl-service.md) and [.cursor/rules/rl-service-connect.mdc](.cursor/rules/rl-service-connect.mdc). The RL service joins through `px4_sitl`, `micro_xrce_agent`, `sim_bridge`, and `fcnd_sim`. `sim_bridge` stays the only PX4-Unity link.

## CI and Docker

- CI and Docker match `px4-fixwing-autoland`: `lint`, `unit`, `build`, dry autotune, Compose images, plus `.github/workflows/manual.yml`.
- CI runs those non-GUI checks only. GUI flight jobs are not in the workflow while Unity start stays GUI-only.
- Do not add extra Compose, Dockerfiles, or landing-stack CI unless asked.

## Graphify

- Follow [docs/graphify-rule.md](docs/graphify-rule.md). Read [docs/graphify.md](docs/graphify.md) before mapping the code.
- Run Graphify when you need the control-wiring map, after Python control files change, or when `docs/graphify-out/` is missing or stale.
- The graph lives in `docs/graphify-out/`. Query `docs/graphify-out/graph.json`. If that file is missing, rebuild it. Do not invent graph contents.
- Set `GRAPHIFY_OUT=docs/graphify-out` before Graphify commands.
- Code graph: `graphify extract . --code-only` then `graphify cluster-only . --no-label`. This needs **no** LLM key.
- A full extract of `README.md` and `Diagrams/` **needs an LLM key**. Without a key, use `--code-only` plus `docs/` and `README.md` for scenario and diagram facts.
- Graphify does not replace reading `docs/` first.

## Validate before push

Before push, validate the change by testing it on your own accessible host. Push only after that host test passes.

When Unity cannot run on that host, a test is every check that host can actually run. Typical checks:

- Python syntax or import of changed modules (`python -m py_compile` on edited `.py` files)
- Unit tests, if the change added or touched them
- Docs and rules: files exist, links resolve, and the text matches the repo
- Graphify rebuild, if Python control files changed and Graphify is available

A Unity flight is a test only when the player is on that host and the task asks to fly. If the flight test is skipped, say so in the commit, PR, or handoff. Do not treat a skipped flight as a passed flight.

## Out of scope unless asked

See [docs/out-of-scope.md](docs/out-of-scope.md). Do not change the Unity scenario or fly as a side effect of another task.
