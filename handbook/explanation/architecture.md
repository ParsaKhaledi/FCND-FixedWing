# How the repository is put together

FCND-FixedWing is two stacks that share one Unity plant. They do not share a controller.

The first stack is the Udacity Flying Car Nanodegree fixed-wing lab. A Python process talks to the Unity player over MAVLink TCP `127.0.0.1:5760` with `PX4=False`. Student loops live in `plane_control.py`. In this checkout those loops are stubs that return zero.

The second stack is a PX4 hardware-in-the-loop path. PX4 SITL speaks Simulator MAVLink on TCP 4560. Unity speaks Udacity MAVLink on TCP 5760. Those dialects differ, so `sim_bridge` sits between them. `sim_bridge` is the only link between PX4 and Unity.

```text
Student path:
  plane_control.py -> fixed_wing_project.py -> Udacidrone (PX4=False) -> Unity :5760

PX4 HIL path:
  PX4 SITL airframe 22010 --TCP 4560--> sim_bridge --TCP 5760--> Unity
```

## Why the stacks stay separate

Unity 0.2.1 does not emit `HIL_SENSOR` or `HIL_GPS`. PX4 `simulator_mavlink` expects those HIL messages in, and `HIL_ACTUATOR_CONTROLS` out. Unity expects pose and attitude in, and surface commands out. Pointing PX4 at Unity, or pointing the student client at PX4, would mix two contracts.

The student helpers also pack Unity plane sub-modes. PX4 does not interpret `SUB_MODE_LONGITUDE`, `SUB_MODE_LATERAL`, or `SUB_MODE_STABILIZED`. The student connection therefore stays `PX4=False` unless a task asks to connect PX4.

On the HIL path, PX4 owns the inner loops. The bridge uses `SUB_MODE_MANUAL` and `cmd_controls` packing. It does not import `plane_control.py`, `plane_drone.py`, or `fixed_wing_project.py`. Student gains are not PX4 `FW_*` gains.

## What owns what

| Owner | Owns |
| --- | --- |
| Unity player 0.2.1 | Scenario menu, spawn pose, grading, GUI start |
| `fixed_wing_project.py` | Student scenario dispatch and telemetry callbacks |
| `plane_control.py` | Student longitudinal and lateral loops |
| `plane_drone.py` | Unity command packing and plane sub-modes |
| `sim_bridge` | HIL translation, clock, reset hook, capability report |
| PX4 airframe 22010 | Fixed-wing mixer: one motor, aileron, elevator, rudder |
| Compose | Five images on network `fcnd_simnet` |

The Unity binary is not in this repository. Python cannot add a menu item, spawn pose, runway, or success gate.

## Fixed-wing actuators

The fixed-wing path has one throttle in `[0, 1]`. Aileron, elevator, and rudder sit in `[-1, 1]`. `cmd_controls` packs `[aileron, elevator, rudder, throttle]`. Flying-car VTOL thrust is a separate channel. Scenario 13 callbacks are `pass`, so that thrust stays unused.

## Runtime limits that shape the design

Player 0.2.1 has scenarios 0 through 13. None of those items is a fixed-wing pad start. Reset is a Unity GUI action. TCP 5760 opens after **Run Python code**. The reset hook on TCP 4599 answers `BLOCKED`. GUI flight jobs are not in CI for that reason.

See [two-run-paths.md](two-run-paths.md), [pad-landing-blocked.md](pad-landing-blocked.md), and [../reference/sim-bridge.md](../reference/sim-bridge.md).
