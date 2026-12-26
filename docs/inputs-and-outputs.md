# Inputs and outputs

The student controller talks to Unity through Udacidrone. The PX4 HIL path uses `sim_bridge/` as the only link between PX4 and Unity. See [bridge.md](bridge.md).

## Telemetry in

`FixedWingProject` registers:

| Callback | Udacidrone trigger | Used for |
| --- | --- | --- |
| `state_callback` | `STATE` (`HEARTBEAT`) | Scenario auto-detect, arm, guided stop |
| `airspeed_callback` | `LOCAL_VELOCITY` | Airspeed, sideslip, airspeed/climb/longitudinal loops, rudder |
| `attitude_callback` | `ATTITUDE` | Pitch loop, yaw hold, roll hold, surface commands |
| `local_position_callback` | `LOCAL_POSITION` | Altitude loop, gates, line/orbit/path/waypoint guidance |

`RAW_GYROSCOPE` and `MsgID.AIRSPEED` are registered only as comments. Gyro used by the inner loops is `self.gyro_raw`, which Udacidrone fills from `ATTITUDE_QUATERNION` rates (and from `SCALED_IMU` if that message arrives).

Each callback computes `dt` from Udacidrone timestamps. Non-positive `dt` on velocity or position returns without commanding. Attitude `dt` may be zero on the first sample.

## Frames and derived signals

| State | Frame / unit |
| --- | --- |
| `local_position` | NED meters `[north, east, down]` |
| `local_velocity` | NED m/s |
| `attitude` | Euler `[roll, pitch, yaw]` radians |
| `gyro_raw` | Body rates `[p, q, r]` rad/s |
| Altitude for controllers | Positive up: `-local_position[2]` |
| Airspeed | `\|\|local_velocity\|\|` with the comment “Assuming no wind.” |
| Sideslip `beta` | Body-y velocity from `euler2RM`, then `arcsin(v_body_y / airspeed)`. Positive sideslip is documented as nose left |

Waypoints for scenario 12 are `[N, E, D]` meters. North/East are relative to start. Down is absolute.

## Commands out

`Udaciplane` sets a Unity plane sub-mode, then sends MAVLink.

| Helper | Sub-mode | Used by |
| --- | --- | --- |
| `cmd_longitude_mode(elevator, throttle, ...)` | `SUB_MODE_LONGITUDE = 2` | Scenarios 2–5. Python owns elevator and throttle. Unity holds lateral |
| `cmd_lateral_mode(aileron, rudder, altitude, airspeed)` | `SUB_MODE_LATERAL = 3` | Scenarios 6–11. Python owns aileron and rudder. Unity holds altitude and airspeed |
| `cmd_controls(aileron, elevator, rudder, throttle)` | `SUB_MODE_MANUAL = 1` | Scenario 12. All four surfaces. **One throttle** |
| `cmd_stabilized(...)` | `SUB_MODE_STABILIZED = 4` | Defined, unused by current scenario callbacks |
| `cmd_hybrid` / `cmd_moment` / `cmd_vtol_*` | VTOL modes 9–10 or manual | Scenario 13 only |

Surface commands: aileron, elevator, rudder in `[-1, 1]`. Throttle in `[0, 1]`.

Scenario dispatch:

- Longitudinal 2–5: `cmd_longitude_mode` from attitude (airspeed-hold throttle from the velocity callback).
- Lateral 6–11: `cmd_lateral_mode` from attitude, after rudder is updated on the velocity callback.
- Scenario 12: `cmd_controls` from attitude after both inner loops.
- Scenario 13: no commands yet.

## Files

| File | Direction | Content |
| --- | --- | --- |
| `gains.txt` | Input to Unity tuner | Longitudinal and lateral gain names. All `0` here. Not used by Python at runtime |
| `gains_new.txt` | Output of Unity save | Same keys after Tune parameters |
| `Logs/TLog.txt` | Output of Udacidrone | Telemetry log. Default `tlog_name="TLog.txt"` |
| CLI | Input | Optional `-N` scenario number |

Python gains belong in `plane_control.py` once the stubs are filled.

## Console and Unity UI

- Python prints scenario start lines, gate targets, waypoint adds, and a gyro dump when `|q| >= 1`.
- Unity shows GPS, airspeed, throttle 0–1, surface bars −1–1, and evaluation bars. Evaluation uses Unity’s true state.
- `plane_drone.py` tries to import Visdom. This repository creates no Visdom plots.

There is no plotting CLI and no ROS/PX4 interface here.
