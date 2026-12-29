# Graphify rule

Agents run Graphify for this project and keep every Graphify file inside the project, under `docs/`.

## Output folder

Write the graph to `docs/graphify-out/`.

Do not leave the graph only at the repository root. The default Graphify folder `graphify-out/` is not the project location.

Set the output folder before each Graphify command:

```bash
export GRAPHIFY_OUT=docs/graphify-out
```

## When to run Graphify

Run Graphify when any of these is true:

- You need the Python control-wiring map.
- Python control files changed.
- `docs/graphify-out/graph.json` is missing.
- `docs/graphify-out/` is stale relative to the Python files.
- The current task asks to update Graphify.

A docs-only change does not require a rebuild unless the task asks for one.

## Rebuild

From the repository root:

```bash
export GRAPHIFY_OUT=docs/graphify-out
graphify extract . --code-only
graphify cluster-only . --no-label --graph docs/graphify-out/graph.json
graphify export html --graph docs/graphify-out/graph.json
graphify export callflow-html --graph docs/graphify-out/graph.json --output docs/graphify-out/FCND-FixedWing-callflow.html
```

`--code-only` needs no LLM key. A full extract of `README.md` and `Diagrams/` needs an LLM key. Without a key, use the code graph plus `docs/` and `README.md`.

If `docs/graphify-out/graph.json` is missing after those commands, stop and report that. Do not invent graph contents.

## Query

```bash
graphify query "How do attitude callbacks reach elevator and aileron commands?" --graph docs/graphify-out/graph.json
graphify path "FixedWingProject" "cmd_controls" --graph docs/graphify-out/graph.json
graphify explain "Udaciplane" --graph docs/graphify-out/graph.json
```

Read [graphify.md](graphify.md) for the file list and the LLM-key split. Graphify does not replace reading [README.md](README.md) first.
