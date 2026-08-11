# JLCEDA PCB Agent Skill

[English](README.md) | [繁體中文](README_zh-TW.md) | [简体中文](README_zh-CN.md)

`jlceda-pcb-agent-skill` is an AI Agent Skill designed for LLM agents (such as Google Antigravity, OpenAI Codex, Claude, Cursor, and AutoGPT) to read, parse, analyze, and understand **JLCEDA Pro (V3) `.epro2` PCB project archives**.

It provides a zero-dependency, standard-library Python parser that extracts the binary ZIP `.epro2` format and its internal `.epru` record streams into an AI-friendly `board.json` model and a human-readable `summary.md` report.

---

## 🌟 Key Features

- 🤖 **AI Agent Native**: Includes a standardized `SKILL.md` instruction set with strict engineering analysis guardrails for Codex and Antigravity workflows.
- 📦 **Zero External Dependencies**: Pure Python 3 standard library (`zipfile`, `json`, `re`, `argparse`).
- 🔍 **Native Coordinate & Geometry Preservation**: Preserves raw coordinates, rotation angles, layer IDs, net binding (`PAD_NET`), trace width/endpoints, vias, copper pours, and board outlines.
- 🛡️ **Read-Only Safety**: Deterministic read-only workflow that never modifies or overwrites the source `.epro2` project file.
- 📊 **Dual Output Model**:
  - `board.json`: Comprehensive normalized JSON for precise structural querying and LLM reasoning.
  - `summary.md`: Compact Markdown summary formatted for rapid inspection and prompt context injection.

---

## 🚀 AI Agent Integration & Usage

### 1. Install as an AI Agent Skill (e.g., Google Antigravity / Codex)

Clone or link this repository into your agent's custom skills directory (`.agents/skills/` or `~/.gemini/config/skills/`):

```bash
git clone https://github.com/Lorin1470/jlceda-pcb-agent-skill.git ~/.gemini/config/skills/jlceda-pcb-agent-skill
```

When an AI user asks about a `.epro2` file (e.g., *"Please review the placement and routing quality of PY32F003.epro2"*), the AI Agent automatically triggers this skill to parse and inspect the board.

### 2. Standalone CLI Usage

You can also use the bundled Python parser directly via command line:

#### Inspect `.epro2` Record Streams
```bash
python3 scripts/jlc_eda_pcb.py inspect path/to/your_project.epro2
```

#### Parse PCB & Generate Structural JSON + Summary
```bash
python3 scripts/jlc_eda_pcb.py parse path/to/your_project.epro2 \
  -o board.json --summary summary.md
```

---

## 📂 Repository Structure

```text
jlceda-pcb-agent-skill/
├── SKILL.md              # AI Agent skill prompt & engineering guardrails
├── README.md             # Primary English documentation
├── README_zh-TW.md          # Traditional Chinese documentation
├── README_zh-CN.md          # Simplified Chinese documentation
├── scripts/
│   └── jlc_eda_pcb.py    # Deterministic parser & CLI executable
├── references/
│   └── schema.md         # Normalized JSON schema specification
├── tests/
│   └── test_parser.py    # Unit test suite
├── agents/
│   └── openai.yaml       # AI Agent metadata configuration
├── board.json            # Sample output: Parsed PY32F003 project JSON
└── summary.md            # Sample output: Parsed PY32F003 summary Markdown
```

---

## ⚙️ How It Works

JLCEDA Pro V3 `.epro2` projects are ZIP archives containing:
1. `project2.json`: Project metadata and board settings.
2. `.epru` stream: A line-oriented record stream (`metadata||payload|`) containing both schematic and PCB layout entities.
3. The parser extracts component placements, pad-to-net mappings (`PAD_NET`), layer stackups, track line segments, via positions, polygon copper pours, board outlines, and clearance/track width DRC rules.

---

## 🧪 Running Unit Tests

Run the test suite to verify parser behavior:

```bash
python3 -m unittest discover -s tests
```

---

## 📜 License

This project is released under the [MIT License](LICENSE).
