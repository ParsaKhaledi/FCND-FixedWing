# Why pad landing stays blocked

The landing mission is a fixed-wing pad landing. The aircraft starts on the pad at speed 0, flies an approach, and lands. Unity player 0.2.1 cannot host that mission.

## What the player offers

The closed player has scenarios 0 through 13. Scenarios 2 through 12 start in the air. Default airborne cruise is 41 m/s at 450 m. Scenario 13 is the flying-car VTOL task. It starts on a flying-car pad. It is not a PX4 fixed-wing pad landing. Do not select scenario 13 for the pad mission.

This repository has no Unity project, scene files, or simulator source. Downloading release 0.2.1 still offers 0 through 13. Python cannot add a menu item, pad spawn, runway, or success gate.

`sim_bridge/config.py` stores `pad_scenario_id = 14`. That integer is a placeholder for a later player. Player 0.2.1 does not publish scenario 14. Do not treat 14 as a scenario the current player has.

## Capability flags

`sim_bridge/capability.py` records the live-flight gates as false:

- `pad_scenario`
- `headless_start`
- `pad_reset`
- `tcp_5760_without_gui`

`live_flight_allowed` is true only when pad scenario, headless start, and pad reset are all true. Today it is false. `python3 -m sim_bridge --probe-capability` prints `BLOCKED` and exits 2.

## Reset and start

Selecting a scenario and clicking **Run Python code** are Unity GUI actions. Sandbox does not open TCP 5760. The `fcnd_sim` entrypoint starts the player under Xvfb. It does not click **Run Python code**.

Reset today is GUI-only: pick the scenario again, or retry from the result window. No MAVLink reset onto a pad is documented.

The bridge reset hook listens on TCP 4599. A `RESET` command returns:

```text
BLOCKED Unity player cannot respawn on the pad
```

`pad_reset_supported` defaults to false. Setting `FCND_PAD_RESET=1` is not enough. `current_player_capability().pad_reset` is still false, so the hook still answers `BLOCKED`.

The sidecar patch `patches/fcnd_unity/0003-reset-hook.patch` reports the same block. It does not respawn the aircraft.

## Origin mapping

Airborne Unity origins must not be treated as pad home. Scenario 12 starts near Down = -450 m. Mapping that pose onto `PX4_HOME_ALT=0` would tell PX4 the airplane spawned on the pad while it is hundreds of metres up.

`sim_bridge/origin.py` allows pad mapping only when the first pose is near Down = 0 and the scenario id is outside 1 through 13. Player 0.2.1 never provides that pose. The bridge still streams live IMU from Unity. It withholds pad `HIL_GPS` until a pad-origin pose is observed.

## CI consequence

Gating jobs are `lint`, `unit`, `build`, and dry autotune. Live jobs `e2e`, `e2e-rl`, `autotune`, and `retain` use `continue-on-error`. `scripts/ci_live_blocked.sh` records `flight=skipped` and exits 2. A skipped flight is not a passed flight.

See [what-this-repo-cannot-do.md](what-this-repo-cannot-do.md) and [../reference/unity-player.md](../reference/unity-player.md).
