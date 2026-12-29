# Student controls and telemetry

The student controller talks to Unity through Udacidrone. Commands are event-driven from telemetry callbacks. `cmd_freq = 100.0` is stored and unused.

## Telemetry in

`FixedWingProject` registers these callbacks.

| Callback | Udacidrone trigger | Used for |
| --- | --- | --- |
| `state_callback` | `STATE` (`HEARTBEAT`) | Scenario auto-detect, arm, guided stop |
| `airspeed_callback` | `LOCAL_VELOCITY` | Airspeed, sideslip, airspeed loops, rudder |
| `attitude_callback` | `ATTITUDE` | Pitch loop, yaw hold, roll hold, surface commands |
| `local_position_callback` | `LOCAL_POSITION` | Altitude loop, gates, line, orbit, path, waypoints |

`RAW_GYROSCOPE` and `MsgID.AIRSPEED` are comments. Gyro used by the inner loops is `self.gyro_raw`. Udacidrone fills that field from `ATTITUDE_QUATERNION` rates, and from `SCALED_IMU` if that message arrives.

Each callback computes `dt` from Udacidrone timestamps. Non-positive `dt` on velocity or position returns without commanding. Attitude `dt` may be zero on the first sample.

## Frames and derived signals

| State | Frame or unit |
| --- | --- |
| `local_position` | NED metres `[north, east, down]` |
| `local_velocity` | NED m/s |
| `attitude` | Euler `[roll, pitch, yaw]` radians |
| `gyro_raw` | Body rates `[p, q, r]` rad/s |
| Controller altitude | Positive up: `-local_position[2]` |
| Airspeed | Magnitude of `local_velocity`. Comment: assuming no wind |
| Sideslip `beta` | Body-y velocity from `euler2RM`, then `arcsin(v_body_y / airspeed)` |

Waypoints for scenario 12 are `[N, E, D]` metres. North and East are relative to start. Down is absolute.

## Commands out

`Udaciplane` sets a Unity plane sub-mode, then sends MAVLink.

| Helper | Sub-mode | Used by |
| --- | --- | --- |
| `cmd_longitude_mode` | `SUB_MODE_LONGITUDE = 2` | Scenarios 2 through 5 |
| `cmd_lateral_mode` | `SUB_MODE_LATERAL = 3` | Scenarios 6 through 11 |
| `cmd_controls` | `SUB_MODE_MANUAL = 1` | Scenario 12 |
| `cmd_stabilized` | `SUB_MODE_STABILIZED = 4` | Defined, unused by current callbacks |
| `cmd_hybrid`, `cmd_moment`, `cmd_vtol_*` | VTOL modes 9 and 10, or manual | Scenario 13 only |

`cmd_controls` packs `[aileron, elevator, rudder, throttle]`. Surfaces sit in `[-1, 1]`. Throttle sits in `[0, 1]`.

## Student loops

Every function below is a stub marked `# STUDENT CODE HERE` that returns zero.

Longitudinal (`LongitudinalAutoPilot`):

- `pitch_loop`
- `altitude_loop`
- `airspeed_loop`
- `airspeed_pitch_loop`
- `longitudinal_loop`

Lateral (`LateralAutoPilot`):

- `roll_attitude_hold_loop`
- `yaw_hold_loop`
- `sideslip_hold_loop`
- `straight_line_guidance`
- `orbit_guidance`
- `coordinated_turn_ff`
- `path_manager`
- `waypoint_follower`

`euler2RM` is implemented. It builds a rotation matrix and returns its transpose.

README asks for successive loop closure. Inner loops run on attitude messages. Outer loops write setpoints that the inner loops consume on the next attitude sample. Pitch is PD. Altitude, airspeed, climb airspeed, course, and sideslip are PI with anti-windup. Yaw-hold roll commands saturate at 60 degrees.

## Files and logs

| File | Direction | Content |
| --- | --- | --- |
| `gains.txt` | Input to Unity tuner | Longitudinal and lateral gain names. Not used by Python at runtime |
| `gains_new.txt` | Output of Unity save | Same keys after **Tune parameters** |
| `Logs/TLog.txt` | Output of Udacidrone | Telemetry log. Default `tlog_name="TLog.txt"` |
| CLI | Input | Optional `-N` scenario number |

`plane_drone.py` tries to import Visdom. This repository creates no Visdom plots.

## Keyboard maps from README

Fixed-wing manual: C or Space throttle, Up or Down elevator, Left or Right aileron, Q or E rudder, W or S elevator trim.

Fixed-wing stabilized: Up or Down altitude command, Left or Right roll command with max 60 degrees, C or Space airspeed command, Q or E sideslip command.

VTOL keys belong to scenario 13. They are not the pad-landing vehicle.
