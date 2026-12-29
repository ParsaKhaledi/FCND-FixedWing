# Two run paths

The repository has two ways to command the Unity airplane. They share the plant. They do not share a process, a gain set, or a MAVLink dialect on the PX4 side.

## Student Python path

This is the Udacity lab path.

1. Start the Unity player.
2. Pick a scenario from the menu.
3. Click **Run Python code**.
4. Run `fixed_wing_project.py`.

The connection in `fixed_wing_project.py` is:

```python
MavlinkConnection('tcp:127.0.0.1:5760', threaded=False, PX4=False)
```

`PX4=False` tells Udacidrone that the peer is the FCND Unity player. Commands use Unity plane sub-modes.

Longitudinal scenarios 2 through 5 call `cmd_longitude_mode`. Unity holds near-zero bank and sideslip. Lateral scenarios 6 through 11 call `cmd_lateral_mode`. Unity holds altitude and airspeed. Scenario 12 calls `cmd_controls` with all four surfaces. Scenario 1 is Unity-only. Scenario 13 callbacks are `pass`.

This path does not start PX4. It does not open TCP 4560. It does not import `sim_bridge`.

`gains.txt` feeds Unity **Tune parameters**. Python gains belong in `plane_control.py` after the stubs are filled. `gains.txt` is not a Python runtime file.

## PX4 HIL path

This path uses PX4 inner loops.

```text
PX4 SITL (airframe 22010, simulator_mavlink TCP 4560)
    <-> sim_bridge
    <-> Unity FCND-SIM TCP 5760
```

PX4 connects as a TCP client to `sim_bridge` on 4560. Compose sets `PX4_SIM_HOSTNAME=sim_bridge`, so PX4 uses the Compose DNS name. The bridge listens for Unity on TCP 5760 after **Run Python code**. After HEARTBEAT, the bridge requests `SUB_MODE_MANUAL`, arms, and later sends `SET_ACTUATOR_CONTROL_TARGET`.

The student files stay out of this path. `sim_bridge/control_owner.py` records that split. `tests/test_control_owner.py` fails if `sim_bridge/*.py` imports those student modules.

The bridge maps `HIL_ACTUATOR_CONTROLS` to `[aileron, elevator, rudder, throttle]` at 50 Hz or faster. If PX4 pauses, the last command is held. Flaps are dropped. Surface signs stay `+1` until a live flight can check Unity sense.

## Compose services around the HIL path

| Service | Talks to |
| --- | --- |
| `fcnd_sim` | Unity player. TCP 5760 after GUI start |
| `sim_bridge` | PX4 on 4560, Unity on 5760, clock on 4570, reset on 4599 |
| `px4_sitl` | `sim_bridge` and `micro_xrce_agent` |
| `micro_xrce_agent` | PX4 uXRCE-DDS on UDP 8888 |
| `ros_apps` | Capability probe by default. It is not a second HIL translator |

Nothing except `sim_bridge` talks to both PX4 and Unity. Student Python is not a Compose service.

## What a later pad player would still need

A later player that hosts a pad scenario would still use this split. `sim_bridge` would remain the only PX4-Unity link. The student lab would still keep `PX4=False` unless a task asked otherwise. This repository cannot supply that later player.
