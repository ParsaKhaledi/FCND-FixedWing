# Out of scope

These items are planned or live outside this repository. Do not implement them unless a later task asks.

## PX4 connection is planned, not built

PX4 is **not** connected. The simulator connection stays:

```python
MavlinkConnection('tcp:127.0.0.1:5760', threaded=False, PX4=False)
```

Do not set `PX4=True`, start a PX4 process, add a HIL bridge, or change command helpers to PX4 offboard setpoints unless the task explicitly asks to connect PX4.

Unity plane sub-modes (`SUB_MODE_MANUAL/LONGITUDE/LATERAL/STABILIZED` and VTOL 9/10) are a Unity/Udacidrone convention. PX4 will not interpret them.

A later bridge would sit between PX4 and Unity. That work is not in this repo. Capture of the live Unity MAVLink stream, a custom PX4 airframe, Docker images, and a middle service are all unbuilt here.

## Unity scenarios the player does not have

The closed Unity player offers scenarios 0–13. This repo has no Unity project, scene files, or simulator binary.

Do not invent:

- A landing-pad / runway scenario
- Ground spawn at speed 0
- A 12–20 m/s landing cruise
- A runway about 1743 m east
- A MAVLink or headless reset onto a pad

Python cannot spawn the aircraft, draw a runway, detect wheels-on-ground, or show a new menu item. Downloading the existing release binary still only offers 0–13.

## Student loops and flying-car

`plane_control.py` methods may still be stubs that return zero. Leave them unless the task is to fill the student controllers.

Scenario 13 flying-car callbacks are `pass`. VTOL helpers in `plane_drone.py` stay unused until that scenario is implemented.

## CI and Docker

CI and Docker are **planned** to match [px4-fixwing-autoland](https://github.com/ParsaKhaledi/px4-fixwing-autoland) (`lint`, `unit`, `build`, `e2e`, `e2e-rl`, `retain`, Compose images). They are **not in this repo yet**.

The only workflow here is `.github/workflows/manual.yml`, which opens a Udacity Jira ticket on pull request. Do not add Dockerfiles, Compose, or a landing-stack CI copy unless asked.

Flight jobs in that planned CI cannot gate while Unity start stays GUI-only.

## Other non-goals unless asked

- Flying the Unity simulator
- Changing the Unity binary or `gains.txt` as a flight-tuning result
- Filling student loops as a side effect of a docs or tooling task
- Treating `gains.txt` as Python runtime gains
