<div align="center">

# JLCEDA PCB Agent Skill（嘉立創 EDA PCB 解析 AI 技能）

**針對 JLCEDA Pro V3 `.epro2` PCB 專案的零依賴 Python 解析器與 AI Agent Skill**

[English](README.md) · [繁體中文](README_zh-TW.md) · [简体中文](README_zh-CN.md)

[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/dependencies-zero-brightgreen)](scripts/jlc_eda_pcb.py)
[![AI Agent Ready](https://img.shields.io/badge/AI%20Agent-Ready-purple?logo=openai)](SKILL.md)

</div>

---

`jlceda-pcb-agent-skill` 讓基於 LLM 的 AI Agent（Google Antigravity、Claude、OpenAI Codex、Cursor、AutoGPT）能夠**讀取、解析並推理 JLCEDA Pro V3 `.epro2` PCB 專案檔** — 且完全不需要任何外部依賴。

本專案內建一套確定性、唯讀的 Python 解析器，能將 ZIP 壓縮的 `.epro2` 容器及其內部 `.epru` 記錄流轉換為兩種 AI 友善的產物：

| 輸出 | 格式 | 用途 |
|---|---|---|
| `board.json` | 結構化 JSON | 精確的結構查詢與 LLM 推理 |
| `summary.md` | 精簡 Markdown | 快速檢視 PCB 概況與注入 Prompt 上下文 |

---

## ✨ 特色功能

| | 特色 | 說明 |
|---|---|---|
| 🤖 | **AI Agent 原生支援** | 內建標準化 `SKILL.md` 及嚴格的工程分析守則（Guardrails），適用於 Antigravity 與 Codex |
| 📦 | **零外部依賴** | 純 Python 3 標準庫：`zipfile`、`json`、`re`、`argparse` |
| 🔍 | **無損幾何資料保留** | 原始座標、旋轉角度、圖層 ID、網絡綁定（`PAD_NET`）、走線寬度/端點、過孔、敷銅與板外框 |
| 🛡️ | **唯讀安全設計** | 確定性流程 — 原始 `.epro2` **絕不會**被修改或覆寫 |
| 📊 | **雙重輸出格式** | 完整 JSON + 人類可讀的 Markdown 摘要 |
| 🔬 | **DRC 規則感知** | 抽取設計規則、規則選擇器、焊盤對網絡關聯，以及各網絡的已布線走線長度 |

---

## 🚀 快速開始

### 方式 A — 安裝為 AI Agent Skill

將本倉庫複製至您的 Agent 自訂技能目錄：

```bash
# Google Antigravity / Gemini
git clone https://github.com/Lorin1470/jlceda-pcb-agent-skill.git \
    ~/.gemini/config/skills/jlceda-pcb-agent-skill

# 通用 .agents 目錄配置
git clone https://github.com/Lorin1470/jlceda-pcb-agent-skill.git \
    .agents/skills/jlceda-pcb-agent-skill
```

安裝完成後，只需在 Prompt 中描述您的 `.epro2` 檔案，Agent 就會自動觸發此 Skill：

> *「請幫我分析 `PY32F003.epro2` 的元件擺放與佈線品質。」*

### 方式 B — 獨立 CLI 使用

直接在終端機使用內建解析器。**無需 `pip install`。**

#### 快速檢視（專案元數據與統計數量）

```bash
python3 scripts/jlc_eda_pcb.py inspect path/to/your_project.epro2
```

**範例輸出：**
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

## 📂 專案目錄結構

```
jlceda-pcb-agent-skill/
├── SKILL.md                  # AI Agent Skill 定義檔與工程分析守則
├── README.md                 # 英文說明文件
├── README_zh-TW.md           # 繁體中文說明文件（本檔案）
├── README_zh-CN.md           # 簡體中文說明文件
│
├── scripts/
│   └── jlc_eda_pcb.py        # 確定性 .epro2 解析器與 CLI（僅用標準庫）
│
├── references/
│   └── schema.md             # board.json 正規化資料結構說明
│
├── tests/
│   └── test_parser.py        # 單元測試套件
│
├── agents/
│   └── openai.yaml           # AI Agent 元數據設定檔
│
├── board.json                # 範例輸出 — PY32F003 解析成果 JSON
└── summary.md                # 範例輸出 — PY32F003 解析摘要 Markdown
```

---

## ⚙️ 運作原理

JLCEDA Pro V3 `.epro2` 是 ZIP 壓縮封包，內部結構如下：

```
your_project.epro2 (ZIP)
├── project2.json    ← 專案元數據與板材設定
└── *.epru           ← 以行分隔的記錄流（PCB 與原理圖混合）
```

每一行 `.epru` 的格式如下：

```
{metadata_json}||{payload_json}|
```

解析器透過以下幾個階段處理此資料流：

```
.epro2 (ZIP)
    │
    ▼
.epru 串流讀取器             ← _records()
    │
    ├──▶ 圖層對照表          ← layer_id / layer_name 映射
    ├──▶ PCB 元件            ← 帶有 angle + layerId 的 COMPONENT 記錄
    ├──▶ 焊盤對照表          ← 帶有 centerX/Y、netName、hole 的 PAD 記錄
    ├──▶ 網絡綁定            ← PAD_NET 交叉引用
    ├──▶ 走線               ← 銅層上的 LINE 記錄
    ├──▶ 過孔               ← VIA 記錄
    ├──▶ 敷銅               ← POUR 記錄
    ├──▶ 板外框              ← Layer-11 幾何圖形（LINE/ARC/RECT/POLY）
    └──▶ 設計規則            ← RULE + RULE_SELECTOR 記錄
    │
    ▼
board.json  +  summary.md
```

> **座標系統**：所有幾何資料均保留 JLCEDA 原生座標單位，不進行任何換算。詳細欄位說明請參閱 [`references/schema.md`](references/schema.md)。

---

## 📐 輸出資料結構

`board.json` 的頂層欄位：

| 欄位 | 內容 |
|---|---|
| `project` | `project2.json` 元數據、壓縮檔成員列表 |
| `schematic` | 正規化原理圖元件、原始記錄計數 |
| `pcb` | 元件、焊盤、網絡、`pad_net`、走線、過孔、圖層、板外框、敷銅、DRC 規則 |
| `analysis` | 安全的衍生統計數據、原生座標板框 Bounding Box、各網絡走線長度 |
| `parser` | 解析器版本、來源成員、解析警告 |

詳細欄位說明請參閱 [`references/schema.md`](references/schema.md)。

---

## 🧪 執行單元測試

```bash
python3 -m unittest discover -s tests
```

---

## 🤝 貢獻指南

歡迎提交 Issue 或 Pull Request！若您遇到解析器無法正確處理的 `.epro2` 變體，請在 Issue 中提供：

1. `inspect` 模式的解析器警告輸出
2. 最小復現範例（請對任何私有設計資料進行匿名化處理）

---

## 📜 授權條款

本專案採用 [MIT License](LICENSE) 授權。
