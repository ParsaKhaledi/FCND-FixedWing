# Rebuild the Graphify graph

Use this procedure when Python control files change, when `docs/graphify-out/` is missing, or when a task asks for a rebuild. A docs-only change does not require a rebuild.

The PyPI package is `graphifyy`. The command is `graphify`. The graph lives in `docs/graphify-out/`.

## Code-only rebuild

This path needs no LLM key.

1. Install the CLI.

```bash
uv tool install graphifyy
```

or:

```bash
pip install graphifyy
```

2. From the repository root, extract, cluster, and export.

```bash
export GRAPHIFY_OUT=docs/graphify-out
graphify extract . --code-only
graphify cluster-only . --no-label --graph docs/graphify-out/graph.json
graphify export html --graph docs/graphify-out/graph.json
graphify export callflow-html --graph docs/graphify-out/graph.json --output docs/graphify-out/FCND-FixedWing-callflow.html
```

3. Confirm that `docs/graphify-out/graph.json` exists.
4. Read `docs/graphify-out/GRAPH_REPORT.md` for node counts and the built-from commit.
5. Compare that commit with `git rev-parse HEAD`.

## Query an existing graph

```bash
graphify query "How do attitude callbacks reach elevator and aileron commands?" --graph docs/graphify-out/graph.json
graphify path "FixedWingProject" "cmd_controls" --graph docs/graphify-out/graph.json
graphify explain "Udaciplane" --graph docs/graphify-out/graph.json
```

If `graph.json` is missing, rebuild it. Do not invent graph contents.

## Full extract

A full extract of `README.md` and `Diagrams/` needs a Graphify LLM backend. Without a key, use `--code-only` plus `docs/`, this handbook, and `README.md` for scenario and diagram facts.

Dropping `--no-label` names communities with an LLM. Keep `--no-label` when you have no key.

Call edges from callbacks into autopilot methods may be marked INFERRED. Confirm those edges against the Python source.

See [../reference/graphify.md](../reference/graphify.md) for the outputs on the current checkout.
