# FCND-SIM bridge

Middle service between PX4 Simulator MAVLink TCP 4560 and Unity TCP 5760.

```
PX4 SITL (airframe 22010, simulator_mavlink TCP 4560)
    <-> sim_bridge
    <-> Unity FCND-SIM TCP 5760
```

## README setup

From `README.md`:

1. Clone this repository.
2. Install Udacidrone 0.3.4 or later:
   `pip install -U git+https://github.com/udacity/udacidrone.git`
3. Download the OS simulator from
   [FCND-FixedWing releases](https://github.com/udacity/FCND-FixedWing/releases).
   Linux CI uses `FCND-FlyingCar_Linux_64.zip` tag `0.2.1`.
4. Start Unity, select a scenario, click **Run Python code**, then connect
   to `tcp:127.0.0.1:5760`. If the client starts first, connect stalls.

Docker and CI follow that setup. On Python 3.12 the Udacidrone 0.3.5 pins
(`lxml==4.1.1`, `pymavlink==2.2.8`, `uvloop==0.9.1`) do not build, so
`scripts/install_udacidrone.sh` installs current wheels and then Udacidrone
from the README git URL at commit `4d0addf86055f622b313a977913ab5372fb11ac1`.

`gains.txt` is copied next to the Unity executable, as the README requires.

The student `fixed_wing_project.py` controller is not in the PX4 path. The
bridge uses PX4 inner loops, `SUB_MODE_MANUAL`, `cmd_controls`, and PX4
`FW_*` gains. Student `plane_control.py` gains are not reused.

PX4 is built as `px4_sitl_nolockstep`. The bridge stamps `HIL_SENSOR` from
its own monotonic clock and publishes the same time on TCP 4570 as `/clock`.
Unity boot-time restarts do not rewind that clock. A bridge restart resumes
from the persisted stamp. Speed factor is 1.

HIL starts with a stationary placeholder so PX4 can boot while Unity TCP
5760 is still closed. After Unity publishes a pose, stale samples are not
reused. Missing `SCALED_IMU` uses gravity plus the velocity derivative.
Current airborne scenarios are not mapped onto `PX4_HOME_ALT=0` as pad home.
Baro altitude includes `PX4_HOME_ALT`. Compose does not publish 4560, 4570,
or 4599 on the host.

`HIL_ACTUATOR_CONTROLS` maps to `[aileron, elevator, rudder, throttle]` at
50 Hz or faster. The last command is held if PX4 pauses. Flaps are dropped.
Surface signs and throttle scale stay unverified until a first flight.

## What is blocked

Release 0.2.1 has scenarios 0–13 only. There is no pad spawn, no pad reset,
and no documented non-GUI **Run Python code**. The reset hook on TCP 4599
answers `BLOCKED`. Live CI jobs `e2e`, `e2e-rl`, `autotune`, and `retain`
are `continue-on-error` and report that block. They do not claim a flight
passed.

This repository cannot add a Unity scenario.

## CI

| Job | Gates? |
| --- | --- |
| `lint` | yes |
| `unit` | yes |
| `autotune-dry` | yes |
| `build` | yes |
| `e2e` | no |
| `e2e-rl` | no |
| `autotune` | no |
| `retain` | no |

Master builds push each image to `ghcr.io/parsakhaledi` with the full
commit hash and the 7-character short hash. The newest master push also
gets `latest`. If that commit has a git tag, the image gets that tag too.
The retain job does not delete old image builds. GHCR container storage is
currently free; see
[GitHub Packages billing](https://docs.github.com/en/billing/concepts/product-billing/github-packages).
