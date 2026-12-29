# Master and cursor/fcnd-landing-mission

This handbook was written from `master` at `ca0ead9` and from branch `cursor/fcnd-landing-mission` at `a602cda`. `master` is an ancestor of the landing-mission branch. The landing-mission branch is two commits ahead.

## Shared on both refs

Both refs contain:

- The student lab: `fixed_wing_project.py`, `plane_control.py`, `plane_drone.py`, `gains.txt`
- Unity scenarios 0 through 13 in the closed player
- `sim_bridge` as the only PX4-Unity link
- PX4 airframe 22010
- Compose services `micro_xrce_agent`, `fcnd_sim`, `sim_bridge`, `px4_sitl`, `ros_apps`, and `fw_autotune`
- CI jobs `lint`, `unit`, `autotune-dry`, `build`, and the non-gating live jobs
- Graphify output in `graphify-out/`
- Agent guides in `docs/`

On both refs, pad landing stays blocked. Player 0.2.1 has no pad spawn and no pad reset.

## What master has

`master` CI tags each built image with the full commit hash. The retain job still requests `packages: write`. `docs/` on `master` has no `compose.md` and no `landing.md`. Graphify on `master` reports 553 nodes, 988 edges, and 36 communities, built from commit `9a59935b`.

Host checks on this `master` checkout: 47 unit tests passed.

## What cursor/fcnd-landing-mission adds

Commit `143e69b` tags GHCR images with the full commit hash and the 7-character short hash. A master or main push also gets `latest`. A git tag on that commit is added too. The retain job no longer deletes images. `scripts/ci_image_tags.sh` and `tests/test_image_tags.py` land in that commit.

Commit `a602cda` documents the blocked pad landing. It adds `docs/compose.md` and `docs/landing.md`. It states that `sim_bridge` is the only link between PX4 and Unity. It rebuilds Graphify. The landing-mission graph report lists 568 nodes, 1007 edges, and 39 communities, built from commit `143e69bc`.

Open pull request [7](https://github.com/ParsaKhaledi/FCND-FixedWing/pull/7) carries `cursor/fcnd-landing-mission` into `master`. Open pull request [6](https://github.com/ParsaKhaledi/FCND-FixedWing/pull/6) carries the GHCR tag commit.

## How to read a claim

If a page in this handbook names `docs/compose.md` or `docs/landing.md`, that file exists on `cursor/fcnd-landing-mission`. It does not exist on `master` at `ca0ead9`. Image tag rules that mention `latest` and the short hash also belong to the landing-mission branch until that work merges.

Simulator behavior, bridge behavior, and the Unity scenario set are the same on both refs. Neither ref adds a pad scenario.
