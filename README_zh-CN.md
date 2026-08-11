<div align="center">

# JLCEDA PCB Agent Skill（嘉立创 EDA PCB 解析 AI 技能）

**针对 JLCEDA Pro V3 `.epro2` PCB 项目的零依赖 Python 解析器与 AI Agent Skill**

[English](README.md) · [繁體中文](README_zh-TW.md) · [简体中文](README_zh-CN.md)

[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/dependencies-zero-brightgreen)](scripts/jlc_eda_pcb.py)
[![AI Agent Ready](https://img.shields.io/badge/AI%20Agent-Ready-purple?logo=openai)](SKILL.md)

</div>

---

`jlceda-pcb-agent-skill` 让基于 LLM 的 AI Agent（Google Antigravity、Claude、OpenAI Codex、Cursor、AutoGPT）能够**读取、解析并推理 JLCEDA Pro V3 `.epro2` PCB 项目文件** — 且完全不需要任何外部依赖。

本项目内置一套确定性、只读的 Python 解析器，能将 ZIP 压缩的 `.epro2` 容器及其内部 `.epru` 记录流转换为两种 AI 友好的产物：

| 输出 | 格式 | 用途 |
|---|---|---|
| `board.json` | 结构化 JSON | 精确的结构查询与 LLM 推理 |
| `summary.md` | 精简 Markdown | 快速检视 PCB 概况与注入 Prompt 上下文 |

---

## ✨ 特色功能

| | 特色 | 说明 |
|---|---|---|
| 🤖 | **AI Agent 原生支持** | 内置标准化 `SKILL.md` 及严格的工程分析护栏（Guardrails），适用于 Antigravity 与 Codex |
| 📦 | **零外部依赖** | 纯 Python 3 标准库：`zipfile`、`json`、`re`、`argparse` |
| 🔍 | **无损几何数据保留** | 原始坐标、旋转角度、图层 ID、网络绑定（`PAD_NET`）、走线宽度/端点、过孔、铺铜与板框 |
| 🛡️ | **只读安全设计** | 确定性流程 — 原始 `.epro2` **绝不会**被修改或覆盖 |
| 📊 | **双重输出格式** | 完整 JSON + 人类可读的 Markdown 摘要 |
| 🔬 | **DRC 规则感知** | 提取设计规则、规则选择器、焊盘对网络关联，以及各网络的已布线走线长度 |

---

## 🚀 快速开始

### 方式 A — 安装为 AI Agent Skill

将本仓库克隆至您的 Agent 自定义技能目录：

```bash
# Google Antigravity / Gemini
git clone https://github.com/Lorin1470/jlceda-pcb-agent-skill.git \
    ~/.gemini/config/skills/jlceda-pcb-agent-skill

# 通用 .agents 目录配置
git clone https://github.com/Lorin1470/jlceda-pcb-agent-skill.git \
    .agents/skills/jlceda-pcb-agent-skill
```

安装完成后，只需在 Prompt 中描述您的 `.epro2` 文件，Agent 就会自动触发此 Skill：

> *「请帮我分析 `PY32F003.epro2` 的元件摆放与布线质量。」*

### 方式 B — 独立 CLI 使用

直接在终端使用内置解析器。**无需 `pip install`。**

#### 快速检视（项目元数据与统计数量）

```bash
python3 scripts/jlc_eda_pcb.py inspect path/to/your_project.epro2
```

**示例输出：**
```json
{
  "counts": {
    "pcb_components": 21,
    "pads": 131,
    "nets": 29,
    "tracks": 169,
    "vias": 14
  }
}
```

#### 完整解析（JSON + Markdown 摘要）

```bash
python3 scripts/jlc_eda_pcb.py parse path/to/your_project.epro2 \
  -o board.json --summary summary.md
```

---

## 📂 项目目录结构

```
jlceda-pcb-agent-skill/
├── SKILL.md                  # AI Agent Skill 定义文件与工程分析护栏
├── README.md                 # 英文说明文档
├── README_zh-TW.md           # 繁体中文说明文档
├── README_zh-CN.md           # 简体中文说明文档（本文件）
│
├── scripts/
│   └── jlc_eda_pcb.py        # 确定性 .epro2 解析器与 CLI（仅用标准库）
│
├── references/
│   └── schema.md             # board.json 规范化数据结构说明
│
├── tests/
│   └── test_parser.py        # 单元测试套件
│
├── agents/
│   └── openai.yaml           # AI Agent 元数据配置文件
│
├── board.json                # 示例输出 — PY32F003 解析结果 JSON
└── summary.md                # 示例输出 — PY32F003 解析摘要 Markdown
```

---

## ⚙️ 工作原理

JLCEDA Pro V3 `.epro2` 是 ZIP 压缩包，内部结构如下：

```
your_project.epro2 (ZIP)
├── project2.json    ← 项目元数据与板材设置
└── *.epru           ← 以行分隔的记录流（PCB 与原理图混合）
```

每行 `.epru` 的格式如下：

```
{metadata_json}||{payload_json}|
```

解析器通过以下几个阶段处理该数据流：

```
.epro2 (ZIP)
    │
    ▼
.epru 流读取器               ← _records()
    │
    ├──▶ 图层对照表          ← layer_id / layer_name 映射
    ├──▶ PCB 元件            ← 带有 angle + layerId 的 COMPONENT 记录
    ├──▶ 焊盘对照表          ← 带有 centerX/Y、netName、hole 的 PAD 记录
    ├──▶ 网络绑定            ← PAD_NET 交叉引用
    ├──▶ 走线               ← 铜层上的 LINE 记录
    ├──▶ 过孔               ← VIA 记录
    ├──▶ 铺铜               ← POUR 记录
    ├──▶ 板框轮廓            ← Layer-11 几何图形（LINE/ARC/RECT/POLY）
    └──▶ 设计规则            ← RULE + RULE_SELECTOR 记录
    │
    ▼
board.json  +  summary.md
```

> **坐标系统**：所有几何数据均保留 JLCEDA 原生坐标单位，不进行任何换算。详细字段说明请参阅 [`references/schema.md`](references/schema.md)。

---

## 📐 输出数据结构

`board.json` 的顶层字段：

| 字段 | 内容 |
|---|---|
| `project` | `project2.json` 元数据、压缩包成员列表 |
| `schematic` | 规范化原理图元件、原始记录计数 |
| `pcb` | 元件、焊盘、网络、`pad_net`、走线、过孔、图层、板框、铺铜、DRC 规则 |
| `analysis` | 安全的衍生统计数据、原生坐标板框 Bounding Box、各网络走线长度 |
| `parser` | 解析器版本、源成员、解析警告 |

详细字段说明请参阅 [`references/schema.md`](references/schema.md)。

---

## 🧪 运行单元测试

```bash
python3 -m unittest discover -s tests
```

---

## 🤝 贡献指南

欢迎提交 Issue 或 Pull Request！若您遇到解析器无法正确处理的 `.epro2` 变体，请在 Issue 中提供：

1. `inspect` 模式的解析器警告输出
2. 最小复现示例（请对任何私有设计数据进行匿名化处理）

---

## 📜 开源许可

本项目采用 [MIT License](LICENSE) 授权。
