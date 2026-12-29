# FCND-FixedWing docs

Short guides for agents working in this repository. Read these before changing code, launching the simulator, or connecting anything.

| Guide | Use it for |
| --- | --- |
| [agents.md](agents.md) | How an agent works in this repository |
| [overview.md](overview.md) | What this project is, the file map, and the control chain |
| [how-to-run.md](how-to-run.md) | Setup, Unity modes, and how a Python run starts |
| [inputs-and-outputs.md](inputs-and-outputs.md) | Telemetry in, commands out, frames, and logs |
| [scenarios.md](scenarios.md) | Scenarios 0–13 that the closed Unity player already has |
| [out-of-scope.md](out-of-scope.md) | New Unity scenarios, pad landing, and other work this repo cannot do |
| [graphify-rule.md](graphify-rule.md) | Agent rule: run Graphify and keep the output in `docs/graphify-out/` |
| [graphify.md](graphify.md) | When to run Graphify, where the graph lives, and the LLM-key split |
| [bridge.md](bridge.md) | PX4 HIL bridge. `sim_bridge` is the only link between PX4 and Unity |
| [compose.md](compose.md) | Build or pull every Compose image |
| [landing.md](landing.md) | Why the fixed-wing pad landing is blocked on player 0.2.1 |
| [rl-service.md](rl-service.md) | How the RL landing service connects through PX4, XRCE, the bridge, and Unity |

The complete handbook is [../handbook/README.md](../handbook/README.md). It explains the student lab, Unity player, Compose stack, `sim_bridge`, PX4 airframe 22010, XRCE, `ros_apps`, CI, Graphify, and the player 0.2.1 limits.

Agent rules: [../AGENTS.md](../AGENTS.md), [../.cursor/rules/fcnd-fixedwing.mdc](../.cursor/rules/fcnd-fixedwing.mdc), and [../.cursor/rules/rl-service-connect.mdc](../.cursor/rules/rl-service-connect.mdc).

The original Udacity lab text is still [../README.md](../README.md). These guides do not replace it.
