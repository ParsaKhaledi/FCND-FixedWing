# Graphify

Graphify is the codebase knowledge-graph CLI for this project. The PyPI package is [`graphifyy`](https://pypi.org/project/graphifyy/) (two y’s). The command is `graphify`.

The agent rule is [graphify-rule.md](graphify-rule.md). The graph lives in **`docs/graphify-out/`**.

This repository includes a code-only graph under `docs/graphify-out/`. If `docs/graphify-out/graph.json` is missing or stale after Python control files change, rebuild it. Do not invent graph contents. A docs-only change does not require a rebuild. Rebuild anyway when a task asks to update Graphify.

Set `GRAPHIFY_OUT=docs/graphify-out` before Graphify commands. Query with `--graph docs/graphify-out/graph.json`.

## When to run it

Run Graphify when you need a map of the Python control wiring: imports, class chain, and which callbacks call which autopilot methods.

Typical times:

- After filling or changing `plane_control.py`, `fixed_wing_project.py`, or `plane_drone.py`
- When tracing how attitude, velocity, or position callbacks reach elevator, aileron, rudder, or throttle commands
- When `docs/graphify-out/` is missing or stale relative to the Python files

Do **not** run Graphify as a substitute for reading [overview.md](overview.md) and the other guides in `docs/`. Do not run it to invent Unity scenarios, connect PX4, or fly.

A docs-only or rules-only change does not require a rebuild.

## Code graph versus README and diagrams

| Extract | Needs an LLM key? | What it covers |
| --- | --- | --- |
| `graphify extract . --code-only` | **No.** Local AST parse | Python and workflow files |
| Full extract of `README.md` and `Diagrams/` | **Yes.** Graphify LLM backend | Scenario text, gain names, loop-diagram topology |

`--code-only` skips documents and images. Without a key, use the code graph plus `docs/` and `README.md` for scenario and diagram facts. Do not claim the code graph includes README scenario text or diagram topology.

`graphify cluster-only . --no-label` also needs no key. Dropping `--no-label` names communities with an LLM.

## Rebuild (code-only, no key)

From the repository root:

```bash
uv tool install graphifyy   # or: pip install graphifyy
export GRAPHIFY_OUT=docs/graphify-out
graphify extract . --code-only
graphify cluster-only . --no-label --graph docs/graphify-out/graph.json
graphify export html --graph docs/graphify-out/graph.json
graphify export callflow-html --graph docs/graphify-out/graph.json --output docs/graphify-out/FCND-FixedWing-callflow.html
```

## Where the graph lives

| File | Role |
| --- | --- |
| `docs/graphify-out/graph.json` | Queryable graph for `graphify query`, `path`, and `explain` |
| `docs/graphify-out/GRAPH_REPORT.md` | Hubs, communities, suggested questions |
| `docs/graphify-out/graph.html` | Interactive graph. Loads vis-network from a CDN |
| `docs/graphify-out/FCND-FixedWing-callflow.html` | Call-flow diagrams |

Query examples, after a graph exists:

```bash
graphify query "How do attitude callbacks reach elevator and aileron commands?" --graph docs/graphify-out/graph.json
graphify path "FixedWingProject" "cmd_controls" --graph docs/graphify-out/graph.json
graphify explain "Udaciplane" --graph docs/graphify-out/graph.json
```

God nodes on the code graph are `Udaciplane`, `LateralAutoPilot`, `FixedWingProject`, and `LongitudinalAutoPilot`. GitHub workflow YAML keys can also rank high because that file is small. Treat those YAML nodes as tooling, not flight control.

Call edges from callbacks into autopilot methods may be marked INFERRED. Confirm against the Python source.

## Output on this checkout

These counts come from `docs/graphify-out/GRAPH_REPORT.md`. Re-read that report after a rebuild. Do not copy these numbers if the report has changed.

| Field | Value |
| --- | --- |
| Nodes | 569 |
| Edges | 1007 |
| Communities | 39 |
| Built from commit | `a602cdab` |

`graph.json` exists on this checkout. `graph.html` loads vis-network from a CDN.

Agent working rules, including this Graphify rule, are in [agents.md](agents.md).
