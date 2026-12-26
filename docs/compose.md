# Build or pull every Compose image

Docker Compose can build or pull every image the stack uses. No service points at an image that Compose cannot name.

Root `compose.yaml` includes `docker/compose.yaml`. Image names are:

```text
${IMAGE_REGISTRY:-fcnd}/<name>:${IMAGE_TAG:-0.1.0}
```

## Images

| Service | Profiles | Image name | Dockerfile |
| --- | --- | --- | --- |
| `micro_xrce_agent` | `cpu`, `gui` | `micro_xrce_agent` | `docker/micro_xrce_agent/Dockerfile` |
| `fcnd_sim` | `cpu`, `gui` | `fcnd_sim` | `docker/fcnd_sim/Dockerfile` |
| `sim_bridge` | `cpu`, `gui` | `sim_bridge` | `docker/sim_bridge/Dockerfile` |
| `px4_sitl` | `cpu`, `gui` | `px4_sitl` | `docker/px4_sitl/Dockerfile` |
| `ros_apps` | `cpu`, `gui`, `autotune` | `ros_apps` | `docker/ros_apps/Dockerfile` |
| `fw_autotune` | `autotune` | `ros_apps` | none. Reuses `ros_apps` |

List the names Compose will use:

```bash
docker compose --profile cpu --profile gui --profile autotune config --images
```

## Build locally

From the repository root:

```bash
export IMAGE_REGISTRY=fcnd
export IMAGE_TAG=local
docker compose --profile cpu --profile autotune build
```

That command builds all five images. `fw_autotune` does not need a sixth image.

CI `scripts/ci_build.sh` runs the same Compose build with `--profile cpu`.

## Pull published tags

Set the registry and tag to images that already exist, then pull:

```bash
export IMAGE_REGISTRY=ghcr.io/parsakhaledi
export IMAGE_TAG=<full-sha-or-short-sha-or-latest-or-git-tag>
docker compose --profile cpu pull
```

Master CI pushes each of the five images to `ghcr.io/parsakhaledi`. Tags are the full commit hash and the 7-character short hash. The newest master push also gets `latest`. A git tag on that commit is added too. See [bridge.md](bridge.md).

Default local tags `fcnd/<name>:0.1.0` are not published. Pull those only after you have built or tagged them.

If a pull fails because the package is private or missing, build that image locally. Do not leave a Compose service without an image.

## What Compose does not do

Compose does not start Gazebo. PX4 uses `simulator_mavlink` and airframe `22010`. `sim_bridge` is the only service that talks to both PX4 and Unity. See [bridge.md](bridge.md).

Pad landing is still blocked. See [landing.md](landing.md).
