# Project overview

FCND-FixedWing is the Udacity Flying Car Nanodegree fixed-wing lab. A Python controller talks to a Unity aircraft simulator over MAVLink. PX4 is not connected.

The Unity binary is **not** in this repository. Download it from [FCND-FixedWing releases](https://github.com/udacity/FCND-FixedWing/releases). Python needs Udacidrone **0.3.4 or later**.

## What is in this repo

| Path | Role |
| --- | --- |
| `fixed_wing_project.py` | Entry point, `Scenario` enum, telemetry callbacks, command dispatch |
| `plane_control.py` | Longitudinal and lateral autopilot methods, `euler2RM` |
| `plane_drone.py` | `Udaciplane`: plane sub-modes and command packing |
| `gains.txt` | Unity **Tune parameters** gains. All zeros in this checkout |
| `README.md` | Setup, scenarios, success criteria, keyboard maps |
| `Diagrams/` | Loop diagrams, tuning screenshots, 3D route plot |
| `.github/workflows/manual.yml` | Udacity Jira ticket on pull request |

Class chain: `FixedWingProject` → `Udaciplane` → Udacidrone `Drone`.

## Two run modes

1. **Tune parameters.** Unity runs its own longitudinal and lateral controllers. Gains load from `gains.txt` next to the Unity executable. Scenario 1 (trim) is Unity-only.
2. **Run Python code.** Unity waits on TCP `127.0.0.1:5760`. `fixed_wing_project.py` connects with `PX4=False`, arms, and sends commands.

Longitudinal scenarios 2–5 keep a Unity lateral stabilizer. Lateral scenarios 6–11 keep a Unity longitudinal stabilizer. Scenario 12 commands the full fixed-wing vehicle from Python. Scenario 13 is the flying-car (VTOL + wing) task; its Python callbacks are still `pass`.

## Student loops

Student work lives in `plane_control.py`. In this checkout every control and guidance function is a stub marked `# STUDENT CODE HERE` that returns zero. The callbacks in `fixed_wing_project.py` already call those functions. Completing scenarios 2–12 means filling the stubs, not rewriting the wiring.

`cmd_freq = 100.0` is stored and unused. Commands are event-driven from telemetry callbacks.

## Fixed-wing actuators

The fixed-wing path has **one throttle** in `[0, 1]`, plus aileron, elevator, and rudder in `[-1, 1]`. `cmd_controls` packs `[aileron, elevator, rudder, throttle]`. Flying-car `cmd_hybrid` adds a separate VTOL thrust. That thrust is unused until scenario 13.

## Default cruise

Airborne scenarios use airspeed **41 m/s** and altitude **450 m**. Controllers use `altitude = -local_position[2]` (positive up). Local NED origin for scenarios 2–12 is the scenario start.

See [how-to-run.md](how-to-run.md), [inputs-and-outputs.md](inputs-and-outputs.md), [scenarios.md](scenarios.md), and [out-of-scope.md](out-of-scope.md).
