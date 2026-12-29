# sim_bridge

`sim_bridge` translates PX4 Simulator MAVLink and Unity FCND MAVLink. It is the only link between PX4 and Unity.

```text
PX4 SITL TCP 4560 <-> sim_bridge <-> Unity TCP 5760
```

Start the process with `python3 -m sim_bridge`. `--probe-capability` prints the player report and exits 2. `--no-unity` skips the Unity client. Unit tests and dry bring-up use that flag.

## Modules

| File | Role |
| --- | --- |
| `sim_bridge/__main__.py` | Module entry. Calls `bridge.main` |
| `sim_bridge/bridge.py` | Main loop, CLI, placeholder HIL, origin policy |
| `sim_bridge/config.py` | Ports, rates, home, pad flags |
| `sim_bridge/capability.py` | Player 0.2.1 limits and `BLOCKED` report |
| `sim_bridge/control_owner.py` | PX4 owns the bridge. Student files stay out |
| `sim_bridge/px4_link.py` | TCP server for `simulator_mavlink` |
| `sim_bridge/unity_link.py` | GCS-style MAVLink client to Unity |
| `sim_bridge/sensors.py` | `HIL_SENSOR` and `HIL_GPS` synthesis |
| `sim_bridge/actuators.py` | Map HIL actuators to Unity surfaces |
| `sim_bridge/clock.py` | Monotonic clock and `/clock` on 4570 |
| `sim_bridge/reset.py` | Reset hook on 4599 |
| `sim_bridge/origin.py` | Refuse airborne Unity NED as pad home |
| `sim_bridge/frames.py` | Frame helpers |
| `sim_bridge/autotune.py` | Dry and live autotune helpers |

## Default configuration

| Field | Default |
| --- | --- |
| `px4_hil_host` | `127.0.0.1` |
| `px4_hil_port` | `4560` |
| `unity_host` | `127.0.0.1` |
| `unity_port` | `5760` |
| `reset_port` | `4599` |
| `clock_port` | `4570` |
| `clock_state_path` | `/tmp/fcnd_sim_bridge_clock` |
| `speed_factor` | `1.0` |
| `home_lat_deg` | `47.397742` |
| `home_lon_deg` | `8.545594` |
| `home_alt_m` | `0.0` |
| `hil_sensor_hz` | `250.0` |
| `hil_gps_hz` | `30.0` |
| `actuator_hz` | `50.0` |
| `unity_connect_timeout_s` | `5.0` |
| `pad_reset_supported` | `False` unless `FCND_PAD_RESET=1` |
| `pad_scenario_id` | `14` (placeholder, not a player menu item) |

`SimBridge` raises if `actuator_hz` is below 50 or if `speed_factor` is not 1.

## Main loop

1. Print the capability report.
2. Print `control_owner=px4 student=plane_control unused`.
3. Start reset and clock servers.
4. Listen for PX4 on 4560.
5. Stream a stationary placeholder so PX4 can boot while Unity TCP 5760 is closed.
6. Connect to Unity in a retry thread. After HEARTBEAT, request `SUB_MODE_MANUAL` and arm.
7. Stamp HIL from the bridge monotonic clock. Ignore Unity boot time.
8. Send `HIL_SENSOR` at the sensor rate. Send `HIL_GPS` only when pad mapping is allowed.
9. Poll `HIL_ACTUATOR_CONTROLS`. Hold the last command if PX4 pauses.
10. Send Unity controls at the actuator rate while Unity is connected.

After Unity publishes a pose, stale samples are not reused. Missing `SCALED_IMU` uses gravity plus the velocity derivative. Baro altitude includes `PX4_HOME_ALT`.

## Actuator mapping

Airframe 22010 mixer order:

| Index | Surface |
| --- | --- |
| 0 | Aileron |
| 1 | Elevator |
| 2 | Rudder |
| 3 | Throttle |

`UnityControls.as_list()` returns `[aileron, elevator, rudder, throttle]`. Surfaces clamp to `[-1, 1]`. Throttle clamps to `[0, 1]`. If a throttle sample is negative, the bridge maps `(raw + 1) * 0.5` into `[0, 1]`. Signs default to `+1`. Flaps are dropped.

## Control owner

| Constant | Value |
| --- | --- |
| `BRIDGE_CONTROLLER` | `px4` |
| `STUDENT_CONTROLLER` | `plane_control` |
| `BRIDGE_UNITY_MODE` | `SUB_MODE_MANUAL` |
| Forbidden imports | `plane_control`, `plane_drone`, `fixed_wing_project` |
| Forbidden modes | `SUB_MODE_LONGITUDE`, `SUB_MODE_LATERAL`, `SUB_MODE_STABILIZED` |

PX4 gain names on this path are `FW_RR_P` and the rest of the `FW_*` set in `control_owner.py`. Student names such as `Kp_speed` stay off the PX4 airframe.

## Reset wire

The hook accepts `RESET` or `reset`. Other commands return `FAILED unknown`. On player 0.2.1 the reply is `BLOCKED Unity player cannot respawn on the pad`.

## Clock

Unity boot time can restart. PX4 HIL stamps and `/clock` must not go backwards. The bridge owns a monotonic microsecond clock. A process restart resumes from the persisted stamp.
