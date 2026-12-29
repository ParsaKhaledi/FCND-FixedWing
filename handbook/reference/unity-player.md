# Unity player 0.2.1

The Unity player is a closed binary. It is not in this repository. Linux CI and `docker/fcnd_sim/Dockerfile` use release 0.2.1 asset `FCND-FlyingCar_Linux_64.zip`.

| Field | Value |
| --- | --- |
| Release | `0.2.1` |
| Linux zip | `FCND-FlyingCar_Linux_64.zip` |
| URL | `https://github.com/udacity/FCND-FixedWing/releases/download/0.2.1/FCND-FlyingCar_Linux_64.zip` |
| SHA-256 | `cfcbce65244895468b33ffe8a5e58f936e552e36517da7032326563dfd6cb102` |
| Scenarios | 0 through 13 |
| Student MAVLink | TCP 5760 after **Run Python code** |
| Connection flag | `PX4=False` on the student path |

These constants also live in `sim_bridge/capability.py`.

## Two Unity modes

**Tune parameters.** Unity runs its own longitudinal and lateral controllers. Gains load from `gains.txt` next to the executable. Saving writes `gains_new.txt`. Rename that file to `gains.txt` to reuse the gains. Scenario 1 is Unity-only.

**Run Python code.** Unity shows **Waiting for Python** until a MAVLink client connects and arms.

## UI facts from README

The player shows airspeed, GPS, throttle from 0 to 1, and surface bars from -1 to 1. Evaluation bars use Unity's true state. A bar is green inside the threshold and red otherwise.

The player starts in sandbox. Selecting a scenario resets the aircraft to that scenario start.

## Container player

`fcnd_sim` downloads the zip, checks SHA-256, copies `gains.txt`, and applies sidecar patches. The entrypoint is `/opt/fcnd/launch_unity_xvfb.sh`. That entrypoint starts Xvfb. It does not select a scenario. It does not click **Run Python code**. TCP 5760 stays closed until those GUI actions happen.

Environment in Compose: `DISPLAY` default `:99`, `LIBGL_ALWAYS_SOFTWARE=1`. The service mounts `/tmp/.X11-unix`.

## Sidecar patches

`scripts/apply_fcnd_unity_patches.sh` applies three patches after unpack.

| Patch | Does | Cannot do |
| --- | --- | --- |
| `0001-hil-sidecar-config.patch` | Declare synthesized sensor rates | Make Unity emit HIL |
| `0002-headless-launch.patch` | Xvfb wrapper if the player runs | Create the pad scenario or click **Run Python code** |
| `0003-reset-hook.patch` | Report the reset hook | Respawn on the pad |

The Unity binary is not rewritten.

## Limits

- No pad scenario
- No headless start
- No pad reset
- No documented MAVLink reset
- No speed-up. Bridge and PX4 speed factor stay 1

See [../explanation/pad-landing-blocked.md](../explanation/pad-landing-blocked.md).
