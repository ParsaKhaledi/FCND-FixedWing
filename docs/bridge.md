# FCND-SIM bridge

`sim_bridge` sits between PX4 and Unity. It is the only link between those two programs.

```text
PX4 SITL (airframe 22010, simulator_mavlink TCP 4560)
    <-> sim_bridge
    <-> Unity FCND-SIM TCP 5760
```

Unity and PX4 stay separate. Unity 0.2.1 does not speak PX4 HIL. PX4 `simulator_mavlink` expects `HIL_SENSOR` and `HIL_GPS` in, and `HIL_ACTUATOR_CONTROLS` out. Unity expects FCND pose and attitude in, and surface commands out. The bridge translates those messages.

Compose keeps ports 4560, 4570, and 4599 on `fcnd_simnet`. Those ports are not published on the host. PX4 reaches the bridge by Compose DNS name `sim_bridge`.

## Two run paths

**Student Python.** Start Unity, pick a scenario, click **Run Python code**, then connect to `tcp:127.0.0.1:5760` with `PX4=False`. This path never starts PX4 and never opens port 4560. See [how-to-run.md](how-to-run.md).

**PX4 HIL.** PX4 connects to `sim_bridge` on TCP 4560. The bridge connects to Unity on TCP 5760 after **Run Python code**. The student files `plane_control.py`, `plane_drone.py`, and `fixed_wing_project.py` are not in this path. `sim_bridge/control_owner.py` forbids importing them.

## Fixed-wing model

PX4 boots airframe `22010`. That airframe is a plane. It has one motor, aileron, elevator, and rudder. The entrypoint refuses airframes `22001` and `4003`.

The bridge maps `HIL_ACTUATOR_CONTROLS` to `[aileron, elevator, rudder, throttle]`. Throttle stays in `[0, 1]`. Scenario 13 VTOL thrust stays unused.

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
Baro altitude includes `PX4_HOME_ALT`.

`HIL_ACTUATOR_CONTROLS` maps to `[aileron, elevator, rudder, throttle]` at
50 Hz or faster. The last command is held if PX4 pauses. Flaps are dropped.
Surface signs and throttle scale stay unverified until a first flight.

## Docker Compose

Every stack image has a Compose `image:` name and a `build:` block. Compose can build all five images locally. Compose can pull them when `IMAGE_REGISTRY` and `IMAGE_TAG` name published tags. See [compose.md](compose.md).

## What is blocked

Release 0.2.1 has scenarios 0 through 13. There is no pad spawn, no pad reset,
and no documented non-GUI **Run Python code**. The reset hook on TCP 4599
answers `BLOCKED`. CI runs the non-GUI checks only. GUI flight jobs are
not in the workflow. A skipped flight is not a passed flight.

This repository cannot add a Unity scenario. See [landing.md](landing.md).

The RL landing service is not in this Compose file. Connection through `px4_sitl`, `micro_xrce_agent`, `sim_bridge`, and `fcnd_sim` is in [rl-service.md](rl-service.md).

## CI

| Job | Gates? |
| --- | --- |
| `lint` | yes |
| `unit` | yes |
| `autotune-dry` | yes |
| `build` | yes |

Master builds push each image to `ghcr.io/parsakhaledi` with the full
commit hash and the 7-character short hash. The newest master push also
gets `latest`. If that commit has a git tag, the image gets that tag too.
CI does not delete old image builds. GHCR container storage is
currently free. See
[GitHub Packages billing](https://docs.github.com/en/billing/concepts/product-billing/github-packages).
