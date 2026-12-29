# PX4 airframe 22010

PX4 in this stack is a fixed-wing plane. Airframe `22010` is a custom posix model in the reserved 22000 to 22999 range. PX4 v1.18 has no `none_plane` and no `SYS_AUTOSTART 22001`. The digits `22010` are the id this repository installed. The source comments explain custom plane, not 22001, not Gazebo 4003. They do not explain why 22010 rather than another free id.

The airframe file is `includes/px4_airframes/22010_mavlink_fcnd_plane`.

## Mixer

The mixer matches `10041_sihsim_airplane`.

| Parameter | Value | Meaning |
| --- | --- | --- |
| `CA_ROTOR_COUNT` | 1 | One motor |
| `CA_ROTOR0_PX` | 0.3 | Rotor x position |
| `CA_SV_CS_COUNT` | 3 | Three surfaces |
| `CA_SV_CS0_TYPE` | 15 | Aileron |
| `CA_SV_CS1_TYPE` | 3 | Elevator |
| `CA_SV_CS2_TYPE` | 4 | Rudder |
| `PWM_MAIN_FUNC1` | 201 | Aileron |
| `PWM_MAIN_FUNC2` | 202 | Elevator |
| `PWM_MAIN_FUNC3` | 203 | Rudder |
| `PWM_MAIN_FUNC4` | 101 | Motor |

`EKF2_MULTI_IMU` is 1 and `SENS_IMU_MODE` is 1 because the bridge publishes `HIL_SENSOR` id 0 only.

Rate-loop seeds come from 10041: `FW_RR_P 0.05`, `FW_PR_P 0.08`, `FW_YR_P 0.05`, and the matching I and FF terms. Live autotune would rewrite these after a pad flight. That flight is blocked.

## Image and entrypoint

`docker/px4_sitl/Dockerfile` clones PX4 `v1.18.0` by default. It copies the airframe into ROMFS and lists `22010_mavlink_fcnd_plane` in `CMakeLists.txt`. The reserved-range comment is not a glob. The build target is `px4_sitl_nolockstep` because Unity is asynchronous.

`docker/px4_sitl/entrypoint.sh`:

- Loads `PX4_PARAMS_FILE`, default `/px4_params/unity_plant.params`
- Resolves `XRCE_AGENT_HOST` and sets `PX4_PARAM_UXRCE_DDS_AG_IP`
- Defaults `PX4_SYS_AUTOSTART` to `22010`
- Refuses `22001` and `4003` with exit 2
- Unsets `PX4_SIMULATOR` so startup uses `mavlinksim`
- Keeps speed factor 1
- Uses `PX4_SIM_HOSTNAME` when Compose sets it

Gazebo is not used. `PX4_SIMULATOR` stays unset.

## Plant parameters

`includes/px4_params/unity_plant.params` sets EKF, arming, and XRCE overrides. Home altitude 0 m matches a pad-origin scenario. The current player does not host that scenario. The comment in the file says these values wait for that player.

`UXRCE_DDS_SYNCT` is 0. Speed factor stays 1.

## What this airframe is not

- Not a multirotor
- Not Gazebo plane 4003
- Not missing airframe 22001
- Not the flying-car VTOL panel
