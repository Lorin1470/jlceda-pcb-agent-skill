---
name: jlc-eda-pcb
description: Parse, summarize, and analyze JLCEDA V3 .epro2 PCB projects. Use when a user provides a .epro2 file and asks about schematic/PCB structure, components, placement, pads, nets, routing, vias, layers, board outline, copper pours, design rules, or layout quality. Includes a deterministic Python parser and read-only analysis workflow.
---

# JLCEDA PCB Layout Assistant

Use the bundled parser for `.epro2` before making claims about a board. It reads the ZIP project and produces a compact `board.json` plus a human-readable summary. The parser is read-only and never writes back to the source project.

## Workflow

1. Locate the user-provided `.epro2`; do not modify or unpack beside the source.
2. Run `python3 scripts/jlc_eda_pcb.py parse INPUT.epro2 -o board.json --summary summary.md`.
3. Inspect `board.json` and `summary.md`. Use the structured data for reasoning; do not feed the entire `.epru` stream into context unless debugging the parser.
4. For placement/routing analysis, cite the actual component refs, native coordinates, rotation, layer, pad/net relationships, track endpoints/width/layer, vias, outline, pours, and rules.
5. Clearly separate observed facts, derived measurements, heuristics, and unknowns. Never infer a component's electrical role, safe clearance, signal-speed class, or datasheet requirement unless the schematic, BOM, datasheet, or rules support it.

## Important format behavior

JLCEDA V3 `.epro2` is a ZIP. `project2.json` contains project metadata; the `.epru` member is a line-oriented stream whose records look like `metadata||payload|`. The same stream contains schematic and PCB records. PCB components are identified by `angle`/`layerId`; schematic components generally use `rotation`/`partId`. `PAD_NET` IDs link a component ID and pad ID to a net.

Coordinates are preserved in the file's native coordinate system. Do not label them as millimeters unless an explicit unit conversion is supplied. Track-rule widths may carry an explicit `mm` unit; report that separately from native geometry.

## Analysis guardrails

- Do not edit the original `.epro2` in the first phase.
- Do not call an unconnected pad a routing defect without checking whether its net is intentionally absent.
- A footprint/value/name is evidence from project attributes, not proof of a datasheet-recommended placement.
- Proximity checks are geometric observations. Recommendations for decoupling, crystal load paths, USB differential routing, analog partitioning, or return current require electrical context and should be labeled as engineering review items.
- When data is incomplete or an object association is uncertain, say so and show the raw ID/type rather than guessing.

## Bundled resources

- `scripts/jlc_eda_pcb.py`: parser, summary generator, and CLI.
- `references/schema.md`: normalized output schema and interpretation notes.

## Read-only commands

```text
python3 scripts/jlc_eda_pcb.py inspect INPUT.epro2
python3 scripts/jlc_eda_pcb.py parse INPUT.epro2 -o board.json --summary summary.md
```

Use `inspect` when validating a new JLCEDA variant; use `parse` for normal analysis.
