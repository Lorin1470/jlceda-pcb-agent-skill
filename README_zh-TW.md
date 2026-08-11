# JLCEDA PCB Agent Skill (嘉立創 EDA PCB 解析 AI 技能)

[English](README.md) | [繁體中文](README_zh-TW.md) | [简体中文](README_zh-CN.md)

`jlceda-pcb-agent-skill` 是一個專為 AI Agent（如 Google Antigravity、OpenAI Codex、Claude 等）設計的標準化 Skill，能讓 AI 直接閱讀、解析並理解 **JLCEDA 專業版 (V3) `.epro2` 專案檔** 的電路板 (PCB) 與原理圖結構。

本專案提供純 Python 標準庫實現的解析器，可將 `.epro2` 壓縮檔中的 `.epru` 資料流轉換為結構化的 `board.json` 與適合 LLM 閱讀的 `summary.md`，幫助 AI 輔助進行 PCB 佈線分析、元件擺放檢查、走線與過孔數量統計、銅箔與板外框審查。

---

## 🌟 主要特色

- 🤖 **AI Agent 原生整合**：內建符合 Codex / Antigravity 標準的 `SKILL.md` 說明與工程分析守則（Guardrails）。
- 📦 **零外部依賴**：完全採用 Python 3 標準庫（`zipfile`, `json`, `re`, `argparse`），開箱即用。
- 🔍 **原生幾何資料保留**：精確解析座標、旋轉角度、圖層 ID、網絡綁定 (`PAD_NET`)、走線寬度與端點、過孔、敷銅與板外框。
- 🛡️ **唯讀安全設計**：唯讀解析流程，絕不修改或覆寫原始 `.epro2` 專案檔案。
- 📊 **雙重輸出格式**：
  - `board.json`：完整的結構化數據，方便 LLM 進行精確檢索與邏輯推理。
  - `summary.md`：高濃縮的表格與摘要，方便快速檢視 PCB 概況。

---

## 🚀 AI Agent 整合與使用說明

### 1. 安裝至 AI Agent 環境 (以 Google Antigravity / Codex 為例)

將本專案複製或連結至您的 Agent 自訂技能目錄（例如 `.agents/skills/` 或 `~/.gemini/config/skills/`）：

```bash
git clone https://github.com/Lorin1470/jlceda-pcb-agent-skill.git ~/.gemini/config/skills/jlceda-pcb-agent-skill
```

當您向 AI 發送包含 `.epro2` 檔案的請求時（例如：「*請幫我分析這個 PY32F003.epro2 的 PCB 佈線與元件擺放*」），Agent 會自動觸發此 Skill 並執行分析。

### 2. 手動命令列 CLI 使用

您也可以直接使用命令列解析 `.epro2` 檔案：

#### 檢查 `.epro2` 專案結構
```bash
python3 scripts/jlc_eda_pcb.py inspect path/to/your_project.epro2
```

#### 解析 PCB 並生成結構化數據與摘要
```bash
python3 scripts/jlc_eda_pcb.py parse path/to/your_project.epro2 \
  -o board.json --summary summary.md
```

---

## 📂 檔案目錄結構

```text
jlceda-pcb-agent-skill/
├── SKILL.md              # AI Agent 的 Skill 定義檔與分析守則
├── README.md             # 英文說明文件
├── README_zh-TW.md          # 繁體中文說明文件
├── README_zh-CN.md          # 簡體中文說明文件
├── scripts/
│   └── jlc_eda_pcb.py    # 確定性 .epro2 解析器與 CLI 工具
├── references/
│   └── schema.md         # board.json 的正規化資料結構說明
├── tests/
│   └── test_parser.py    # 基於測試用例的單元測試
├── agents/
│   └── openai.yaml       # AI Agent 元資料設定
├── board.json            # 範例輸出：PY32F003 解析成果 JSON
└── summary.md            # 範例輸出：PY32F003 解析摘要 Markdown
```

---

## ⚙️ 核心解析原理

JLCEDA V3 `.epro2` 是一個 ZIP 壓縮封包：
1. `project2.json`：包含專案基本元數據。
2. `.epru` 檔案：採用以行 delimit (`metadata||payload|`) 的記錄流，同時混合原理圖與 PCB 記錄。
3. 解析器會抽取 PCB 原件、焊盤與網絡標籤關聯 (`PAD_NET`)、圖層資訊、走線與端點座標、過孔、敷銅外框以及 DRC 設計規則。

---

## 🧪 單元測試

執行內建單元測試以驗證解析器邏輯：

```bash
python3 -m unittest discover -s tests
```

---

## 📜 授權條款

本專案採用 [MIT License](LICENSE) 授權。
