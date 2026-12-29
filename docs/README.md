# FCND-FixedWing docs

Short guides for agents working in this repository. Read these before changing code, launching the simulator, or connecting anything.

| Guide | Use it for |
| --- | --- |
| [overview.md](overview.md) | What this project is, the file map, and the control chain |
| [how-to-run.md](how-to-run.md) | Setup, Unity modes, and how a Python run starts |
| [inputs-and-outputs.md](inputs-and-outputs.md) | Telemetry in, commands out, frames, and logs |
| [scenarios.md](scenarios.md) | Scenarios 0–13 that the closed Unity player already has |
| [out-of-scope.md](out-of-scope.md) | New Unity scenarios, pad landing, and other work this repo cannot do |
| [graphify.md](graphify.md) | When to run Graphify, where the graph lives, and the LLM-key split |
| [bridge.md](bridge.md) | PX4 HIL bridge, Docker, CI, and what is still blocked |
| [rl-service.md](rl-service.md) | How the RL landing service connects through PX4, XRCE, the bridge, and Unity |

Agent rules: [../AGENTS.md](../AGENTS.md), [../.cursor/rules/fcnd-fixedwing.mdc](../.cursor/rules/fcnd-fixedwing.mdc), and [../.cursor/rules/rl-service-connect.mdc](../.cursor/rules/rl-service-connect.mdc).

The original Udacity lab text is still [../README.md](../README.md). These guides do not replace it.
