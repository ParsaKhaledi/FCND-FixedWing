# Scenarios 0 through 13

The Unity player owns the scenario number. Python follows it. The shipped player offers 0 through 13. This repository cannot add a scenario.

Python does not tell Unity which scenario to run. Selecting the menu item is a Unity GUI action. With Udacidrone 0.3.3 or later, Unity publishes the running number on `Drone.status`. `class Scenario` in `fixed_wing_project.py` names `SANDBOX=0` through `FLYINGCAR=13`.

Exact spawn coordinates live inside the closed player.

| # | Name | Python | Documented start or setpoints |
| --- | --- | --- | --- |
| 0 | Sandbox | wait or auto-detect | Free flight. Starts in manual |
| 1 | Trim | Unity only | Vertical speed below 0.5 m/s and airspeed rate below 0.1 m²/s for 5 s |
| 2 | Altitude hold | yes | Starts 20 m below 450 m. Throttle 0.66. Hold ±3 m within 10 s, then 5 s |
| 3 | Airspeed hold | yes | Hold 41 m/s ±0.5 m/s within 10 s, then 5 s |
| 4 | Steady climb | yes | Full throttle. Hold 41 m/s ±1 m/s within 10 s, then 5 s |
| 5 | Longitudinal challenge | yes | Gates at along-track 200, 1100, 1400, 2200 m. Altitudes 200, 300, 280, 200 m. ±3 m at each gate |
| 6 | Stabilized roll | yes | Starts at 45° roll. Return to wings level. ±5° within 5 s, hold 5 s |
| 7 | Coordinated turn | yes | Command 45° bank. Sideslip ±0.5° within 25 s, hold 5 s |
| 8 | Yaw or course hold | yes | Starts at 45° yaw. Target 0°. ±5° within 10 s, hold 5 s |
| 9 | Straight line | yes | Starts 20 m off the line. Origin `[0, 20, 450]`, course 0. Crosstrack ±3 m within 25 s, hold 5 s |
| 10 | Orbit | yes | Center `[0, 500, -450]`, radius 500 m, clockwise. Radius ±5 m within 15 s, hold 5 s |
| 11 | Lateral challenge | yes | Four gates relative to start. ±5 m lateral at each gate |
| 12 | Full 3D challenge | yes | Waypoint follower and longitudinal state machine. `cmd_controls`. Gates within 5 m. Route: `Diagrams/fw_challenge.png` |
| 13 | Flying car | stub | Flying-car pad. VTOL takeoff, wing, land on the other pad. Callbacks are `pass` |

Default cruise for airborne scenarios is 41 m/s and 450 m. Scenarios 2 through 12 start already flying. Scenario 13 is the documented ground start, and it is a flying-car pad task. The other flying-car pad is North 1545 m, East -1816 m, Down -80 m relative to the start pad.

There is no documented fixed-wing runway, wheel model, or land-detect for scenarios 2 through 12.

## Command modes

- Scenarios 2 through 5: `cmd_longitude_mode`. Unity holds near-zero bank and sideslip.
- Scenarios 6 through 11: `cmd_lateral_mode`. Unity holds altitude and airspeed.
- Scenario 12: `cmd_controls` with one throttle.
- Scenario 1: Unity only.
- Scenario 13: unimplemented in `FixedWingProject`.

## Scenario 12 waypoints and gates

Waypoints, N and E relative to start, D absolute:

- Waypoint 1: N=0 m, E=500 m, D=-400 m
- Waypoint 2: N=2600 m, E=500 m, D=-500 m
- Waypoint 3: N=2600 m, E=-2500 m, D=-400 m
- Waypoint 4: N=100 m, E=500 m, D=-450 m
- Waypoint 5: N=100 m, E=-2000 m, D=-450 m

Gates:

- Gate 1: N=2100 m, E=500 m, D=-450 m
- Gate 2: N=2600 m, E=-1119 m, D=-500 m
- Gate 3: N=984 m, E=-560 m, D=-400 m
- Gate 4: N=100 m, E=-200 m, D=-450 m

## Scenario 11 gates

Relative to start:

- Gate 1: North 500 m, East 20 m
- Gate 2: North 900 m, East -380 m
- Gate 3: North 600 m, East -680 m
- Gate 4: North 100 m, East -680 m

## Success and reset

Unity grades the flight. README lists the gates. Most scenarios have a time limit. Pass requires reaching the band and holding it. Python `stop()` after the last longitudinal gate, or when `guided` drops, is a client-side end. It is not the Unity grade.

Reset today is GUI-only: pick the scenario again, or retry from the result window. No MAVLink reset is documented.

## Adding a scenario

Python can later add an enum value and callbacks. The next unused integer after 13 is 14. Unity must publish that same integer and spawn the matching world. From this repository alone, Unity cannot be given a new menu item, start pose, runway, or success gate.

Scenario 13 is not a fixed-wing pad landing. Do not invent a pad scenario.
