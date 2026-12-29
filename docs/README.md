# FCND-FixedWing docs

Short guides for agents working in this repository. Read these before changing code, launching the simulator, or connecting anything.

| Guide | Use it for |
| --- | --- |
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

Agent rules: [../AGENTS.md](../AGENTS.md) and [../.cursor/rules/fcnd-fixedwing.mdc](../.cursor/rules/fcnd-fixedwing.mdc).

The original Udacity lab text is still [../README.md](../README.md). These guides do not replace it.
