# Build or pull Compose images

Use this procedure when you need the PX4 HIL stack images. Compose can build every image the stack names. Compose can pull those images when the registry and tag already exist.

Root `compose.yaml` includes `docker/compose.yaml`. Image names are:

```text
${IMAGE_REGISTRY:-fcnd}/<name>:${IMAGE_TAG:-0.1.0}
```

Default local tags `fcnd/<name>:0.1.0` are not a public registry.

## List image names

From the repository root:

```bash
docker compose --profile cpu --profile gui --profile autotune config --images
```

You should see names for `micro_xrce_agent`, `fcnd_sim`, `sim_bridge`, `px4_sitl`, and `ros_apps`. `fw_autotune` reuses the `ros_apps` image.

## Build locally

```bash
export IMAGE_REGISTRY=fcnd
export IMAGE_TAG=local
docker compose --profile cpu --profile autotune build
```

That command builds all five images. `scripts/ci_build.sh` runs `docker compose --profile cpu build`.

A local build still downloads Ubuntu 24.04, PX4, Micro XRCE-DDS Agent, the Unity zip, and Udacidrone. Those downloads are Dockerfile inputs. They are not `compose pull` of the finished FCND images.

## Pull published tags

Set the registry and tag to images that already exist, then pull:

```bash
export IMAGE_REGISTRY=ghcr.io/parsakhaledi
export IMAGE_TAG=<full-sha>
docker compose --profile cpu pull
```

On `master` at `ca0ead9`, CI tags each image with the full commit hash.

On `cursor/fcnd-landing-mission`, CI also tags the 7-character short hash. A master or main push also gets `latest`. A git tag on that commit is added too. See [../explanation/master-and-landing-mission.md](../explanation/master-and-landing-mission.md).

If a pull fails because the package is private or missing, build that image locally. Do not leave a Compose service without an image.

## What a Compose start still cannot do

Starting the stack does not open Unity TCP 5760. The GUI **Run Python code** click is still required. Pad landing stays blocked on player 0.2.1. See [../explanation/pad-landing-blocked.md](../explanation/pad-landing-blocked.md).

Do not start this stack unless the current task asks you to connect PX4.
