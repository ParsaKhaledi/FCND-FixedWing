# Master after the v0.1.0 merge

This page records how `master` looked before the v0.1.0 merge, and what the merged tree now holds.

## Shared facts

The student lab, Unity scenarios 0 through 13, `sim_bridge` as the only PX4-Unity link, PX4 airframe 22010, and the Compose stack stay the same. Pad landing stays blocked. Player 0.2.1 has no pad spawn and no pad reset.

## What master had at `ca0ead9`

`master` CI tagged each built image with the full commit hash. The retain job still requested `packages: write`. `docs/` had no `compose.md` and no `landing.md`. Graphify output lived in `graphify-out/` and reported 553 nodes, 988 edges, and 36 communities, built from commit `9a59935b`. Live GUI jobs `e2e`, `e2e-rl`, `autotune`, and `retain` ran with `continue-on-error`.

## What the merged tree adds

GHCR images get the full commit hash and the 7-character short hash. A master or main push also gets `latest`. A git tag on that commit is added too. CI does not delete images.

`docs/compose.md` and `docs/landing.md` document the blocked pad landing. Graphify output lives in `docs/graphify-out/`. The handbook lives in `handbook/`. Agent working rules live in `docs/agents.md`.

CI runs `lint`, `unit`, `autotune-dry`, and `build`. GUI flight jobs are not in the workflow.

## How to read a claim

Simulator behavior, bridge behavior, and the Unity scenario set did not change in this merge. The merge does not add a pad scenario.
