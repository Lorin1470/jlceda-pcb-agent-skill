# Normalized output schema

`board.json` has these top-level sections:

- `project`: `project2.json` metadata and archive/member information.
- `schematic`: counts and normalized schematic components plus raw record counts.
- `pcb`: normalized PCB components, footprints, pads, nets, `pad_net`, tracks, vias, layers, outline, pours, rules, and raw type counts.
- `analysis`: safe derived counts, native-coordinate outline bounding box, and per-net track lengths.
- `parser`: parser version, source member, and warnings.

Geometry fields preserve JLCEDA values under `*_native` or `native` keys. No unverified unit conversion is applied. `layer_id` is numeric where available and `layer_name` is resolved from layer records when possible. Raw records are not emitted by default, but unknown types and parse warnings are counted so the parser can be extended without silently losing evidence.

`components` are PCB placements. Each includes `ref` when the `Designator` attribute exists, `value` from `Name`/`Value` when present, `x_native`, `y_native`, `rotation`, `layer_id`, `is_mirror`, `attrs`, and associated pads. `footprint` is the project attribute value when available; `footprint_id` is the component record ID.
