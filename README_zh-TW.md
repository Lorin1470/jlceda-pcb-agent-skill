<div align="center">

# JLCEDA PCB Agent Skill（嘉立創 EDA PCB 解析 AI 技能）

**讓 AI Agent 能讀懂 JLCEDA Pro V3 `.epro2` PCB 專案的技能套件**

[English](README.md) · [繁體中文](README_zh-TW.md) · [简体中文](README_zh-CN.md)

[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/dependencies-zero-brightgreen)](scripts/jlc_eda_pcb.py)
[![AI Agent Ready](https://img.shields.io/badge/AI%20Agent-Ready-purple?logo=openai)](SKILL.md)

</div>

---

`jlceda-pcb-agent-skill` 讓 AI Agent（Google Antigravity、Claude、OpenAI Codex 等）能夠直接讀取並分析 JLCEDA Pro V3 的 `.epro2` PCB 專案檔，**不需要安裝任何額外套件**。

---

## 🚀 快速開始

### 方式 A — 安裝為 AI Agent Skill（推薦）

只需把本倉庫 clone 到 Agent 的技能目錄，Agent 就會在你提到 `.epro2` 檔案時**自動啟用**此技能：

```bash
# Google Antigravity / Gemini
git clone https://github.com/Lorin1470/jlceda-pcb-agent-skill.git \
    ~/.gemini/config/skills/jlceda-pcb-agent-skill

# 通用 .agents 目錄配置（適用於大多數 AI Agent 框架）
git clone https://github.com/Lorin1470/jlceda-pcb-agent-skill.git \
    .agents/skills/jlceda-pcb-agent-skill
```

安裝後，直接在對話中告訴 Agent 你要分析的檔案，它就會自動處理：

> *「請幫我分析 `PY32F003.epro2` 的元件擺放與佈線品質。」*
> 
> *「這個 PCB 的電源網絡走線有哪些？」*
>
> *「幫我列出所有過孔的位置。」*

---

### 方式 B — 直接使用命令列工具

不需要 Agent 環境，直接在終端機執行 Python 腳本即可。**無需 `pip install`。**

#### 1. 快速預覽（查看元件數量與基本統計）

```bash
python3 scripts/jlc_eda_pcb.py inspect your_project.epro2
```

輸出範例：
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

#### 2. 完整解析（輸出 JSON + Markdown 摘要）

```bash
python3 scripts/jlc_eda_pcb.py parse your_project.epro2 -o board.json --summary summary.md
```

這會產生兩個檔案：
- `board.json` — 包含所有元件、焊盤、網絡、走線、過孔的完整結構化資料
- `summary.md` — 人類可讀的 PCB 概況摘要，方便直接貼入 AI 對話

---

## 🔍 能分析什麼？

解析完成後，你（或 AI Agent）可以查詢：

| 類別 | 可查詢內容 |
|------|-----------|
| 📦 元件 | 位置座標、旋轉角度、所在圖層 |
| 🔌 焊盤 | 網絡名稱、尺寸、焊盤類型 |
| 〰️ 走線 | 起點/終點座標、線寬、所在圖層 |
| ⭕ 過孔 | 位置、孔徑、網絡綁定 |
| 🟫 敷銅 | 多邊形頂點、所屬網絡 |
| 📐 板外框 | 外框幾何尺寸 |
| 📋 DRC 規則 | 設計規則選擇器與清除距離設定 |

---

## ⚙️ 實現原理（簡述）

`.epro2` 本質上是一個 **ZIP 壓縮檔**，內部結構如下：

```
your_project.epro2 (ZIP)
├── project2.json     ← 專案基本資訊
└── *.epru            ← PCB 板的實際資料（逐行文字記錄格式）
```

解析器做的事很簡單：
1. **解壓 ZIP** → 讀取 `.epru` 資料流
2. **逐行識別記錄類型**（元件、焊盤、走線等）→ 提取座標、網絡、圖層等欄位
3. **輸出結構化資料** → 整理為 JSON + Markdown，讓 AI 可以直接推理

整個過程**唯讀**，不會修改原始 `.epro2` 檔案，僅使用 Python 標準庫（`zipfile`、`json`、`re`）。

---

## ✨ 特色

| | 說明 |
|--|------|
| 🤖 **AI Agent 原生** | 內建 `SKILL.md`，符合 Antigravity / Codex Agent 技能標準 |
| 📦 **零依賴** | 純 Python 3 標準庫，無需 `pip install` 任何套件 |
| 🛡️ **唯讀安全** | 原始 `.epro2` **絕不會**被修改 |
| 📊 **雙重輸出** | JSON（精確查詢）+ Markdown（快速閱讀） |

---

## 📄 授權

[MIT License](LICENSE)

