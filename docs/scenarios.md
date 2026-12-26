# Scenarios

The Unity player owns the scenario number. Python follows it. This repository cannot add a scenario the closed player does not already have. The shipped player offers **0–13 only**.

Python does not tell Unity which scenario to run. Selecting the menu item is a Unity GUI action. With Udacidrone 0.3.3+, Unity publishes the running number on `Drone.status` (HEARTBEAT `system_status`). `class Scenario(Enum)` in `fixed_wing_project.py` names `SANDBOX=0` through `FLYINGCAR=13`.

Exact spawn coordinates live inside the closed player. What this repo documents:

| # | Name | Python? | Documented start / setpoints |
| --- | --- | --- | --- |
| 0 | Sandbox | wait / auto-detect | Free flight. Starts in manual |
| 1 | Trim | Unity only | Find throttle trim. Vertical speed < 0.5 m/s and airspeed rate < 0.1 m²/s for 5 s |
| 2 | Altitude hold | yes | Starts 20 m below 450 m. Throttle 0.66. Hold ±3 m within 10 s, then 5 s |
| 3 | Airspeed hold | yes | Hold 41 m/s ±0.5 m/s within 10 s, then 5 s |
| 4 | Steady climb | yes | Full throttle, hold 41 m/s ±1 m/s within 10 s, then 5 s |
| 5 | Longitudinal challenge | yes | Gates at along-track 200/1100/1400/2200 m, altitudes 200/300/280/200 m. ±3 m at each gate |
| 6 | Stabilized roll | yes | Starts at 45° roll. Return to wings level. ±5° within 5 s, hold 5 s |
| 7 | Coordinated turn | yes | Command 45° bank. Sideslip ±0.5° within 25 s, hold 5 s. Init writes `airspeed_cmd` |
| 8 | Yaw / course hold | yes | Starts at 45° yaw. Target 0°. ±5° within 10 s, hold 5 s |
| 9 | Straight line | yes | Starts 20 m off the line. Origin `[0, 20, 450]`, course 0. Crosstrack ±3 m within 25 s, hold 5 s |
| 10 | Orbit | yes | Center `[0, 500, -450]`, radius 500 m, clockwise. Radius ±5 m within 15 s, hold 5 s |
| 11 | Lateral challenge | yes | Four gates relative to start. ±5 m lateral at each gate |
| 12 | Full 3D challenge | yes | Waypoint follower + longitudinal state machine; `cmd_controls`. Hit gates within 5 m. Route: `Diagrams/fw_challenge.png` |
| 13 | Flying car | stub | On a landing pad. VTOL takeoff, wing, land on the other pad. Callbacks are `pass`. No success/failure criterion |

Default cruise for airborne scenarios: **41 m/s**, **450 m**. Scenarios 2–12 start already flying. Scenario 13 is the only documented ground start, and it is a flying-car pad task, not a runway takeoff. Other pad: North 1545 m, East −1816 m, Down −80 m relative to the start pad.

There is no documented fixed-wing runway, wheel model, or land-detect for scenarios 2–12.

## Command modes

- Scenarios 2–5: `cmd_longitude_mode`. Unity holds near-zero bank and sideslip.
- Scenarios 6–11: `cmd_lateral_mode`. Unity holds altitude and airspeed.
- Scenario 12: `cmd_controls` with one throttle.
- Scenario 1: Unity only.
- Scenario 13: unimplemented in `FixedWingProject`.

## Success and reset

Unity grades the flight. README lists the gates. Most scenarios have a time limit. Pass requires reaching the band **and** holding it. Python `stop()` after the last longitudinal gate, or when `guided` drops, is a client-side end, not the Unity grade.

Reset today is GUI-only: pick the scenario again, or retry from the result window. No MAVLink reset is documented.

## Adding a scenario

Python can later add an enum value and callbacks. Next unused integer after 13 is 14, but Unity must publish that same integer and spawn the matching world. From this repo alone, Unity cannot be given a new menu item, start pose, runway, or success gate.

Do not invent a pad, runway, landing, or PX4 scenario that the closed player does not have. Scenario 13 is the flying-car VTOL task. It is not a fixed-wing pad landing. See [landing.md](landing.md) and [out-of-scope.md](out-of-scope.md).
