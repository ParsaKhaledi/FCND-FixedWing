# Out of scope

These items live outside this repository or stay blocked. Do not implement them unless a later task asks.

## Student controller and PX4

The student simulator connection stays:

```python
MavlinkConnection('tcp:127.0.0.1:5760', threaded=False, PX4=False)
```

Do not set `PX4=True` or change student command helpers to PX4 offboard setpoints unless the task explicitly asks to connect PX4.

Unity plane sub-modes (`SUB_MODE_MANUAL/LONGITUDE/LATERAL/STABILIZED` and VTOL 9/10) are a Unity/Udacidrone convention. PX4 will not interpret them.

The HIL bridge in `sim_bridge/` is the only link between PX4 and Unity. See [bridge.md](bridge.md). Do not start PX4 SITL unless asked.

The RL landing service is not defined in this Compose file. How it would join through the existing PX4, XRCE, bridge, and Unity services is in [rl-service.md](rl-service.md). Unity 0.2.1 still cannot run that pad landing or reset.

## Unity scenarios the player does not have

The closed Unity player offers scenarios 0–13. This repo has no Unity project, scene files, or simulator binary.

Do not invent:

- A landing-pad / runway scenario
- Ground spawn at speed 0
- A 12–20 m/s landing cruise
- A runway about 1743 m east
- A MAVLink or headless reset onto a pad

Python cannot spawn the aircraft, draw a runway, detect wheels-on-ground, or show a new menu item. Downloading the existing release binary still offers 0 through 13. The bridge reset hook answers `BLOCKED` until a player can respawn on the pad. See [landing.md](landing.md).

## Student loops and flying-car

`plane_control.py` methods may still be stubs that return zero. Leave them unless the task is to fill the student controllers.

Scenario 13 flying-car callbacks are `pass`. VTOL helpers in `plane_drone.py` stay unused until that scenario is implemented.

## Live flight CI

CI and Docker are in this repo. Gating jobs are `lint`, `unit`, `build`, and dry autotune. GUI flight jobs are not in CI while Unity start stays GUI-only and no pad scenario exists. A live RL pad flight stays blocked for the same reason. See [rl-service.md](rl-service.md).

## Other non-goals unless asked

- Flying the Unity simulator
- Changing the Unity binary or `gains.txt` as a flight-tuning result
- Filling student loops as a side effect of a docs or tooling task
- Treating `gains.txt` as Python runtime gains
