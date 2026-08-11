# JLCEDA PCB Agent Skill (嘉立创 EDA PCB 解析 AI 技能)

[English](README.md) | [繁體中文](README_zh-TW.md) | [简体中文](README_zh-CN.md)

`jlceda-pcb-agent-skill` 是一个专为 AI Agent（如 Google Antigravity、OpenAI Codex、Claude 等）设计的标准化 Skill，能让 AI 直接阅读、解析并理解 **嘉立创 EDA 专业版 (V3) `.epro2` 工程文件** 的电路板 (PCB) 与原理图结构。

本项目提供纯 Python 标准库实现的解析器，可将 `.epro2` 压缩包中的 `.epru` 数据流转换为结构化的 `board.json` 与适合 LLM 阅读的 `summary.md`，帮助 AI 辅助进行 PCB 布线分析、元件放置检查、走线与过孔数量统计、铜箔与板外框审查。

---

## 🌟 主要特色

- 🤖 **AI Agent 原生集成**：内置符合 Codex / Antigravity 标准的 `SKILL.md` 指引与工程分析守则（Guardrails）。
- 📦 **零外部依赖**：完全采用 Python 3 标准库（`zipfile`, `json`, `re`, `argparse`），开箱即用。
- 🔍 **原生几何数据保留**：精确解析坐标、旋转角度、图层 ID、网络绑定 (`PAD_NET`)、走线宽度与端点、过孔、敷铜与板外框。
- 🛡️ **只读安全设计**：只读解析流程，绝不修改或覆盖原始 `.epro2` 工程文件。
- 📊 **双重输出格式**：
  - `board.json`：完整的结构化数据，方便 LLM 进行精确检索与逻辑推理。
  - `summary.md`：高浓缩的表格与摘要，方便快速预览 PCB 概况。

---

## 🚀 AI Agent 集成与使用说明

### 1. 安装至 AI Agent 环境 (以 Google Antigravity / Codex 为例)

将本项目克隆或链接至您的 Agent 自定义技能目录（例如 `.agents/skills/` 或 `~/.gemini/config/skills/`）：

```bash
git clone https://github.com/Lorin1470/jlceda-pcb-agent-skill.git ~/.gemini/config/skills/jlceda-pcb-agent-skill
```

当您向 AI 发送包含 `.epro2` 文件的请求时（例如：“*请帮我分析这个 PY32F003.epro2 的 PCB 布线与元件摆放*”），Agent 会自动触发此 Skill 并执行分析。

### 2. 手动命令行 CLI 使用

您也可以直接使用命令行解析 `.epro2` 文件：

#### 检查 `.epro2` 工程结构
```bash
python3 scripts/jlc_eda_pcb.py inspect path/to/your_project.epro2
```

#### 解析 PCB 并生成结构化数据与摘要
```bash
python3 scripts/jlc_eda_pcb.py parse path/to/your_project.epro2 \
  -o board.json --summary summary.md
```

---

## 📂 文件目录结构

```text
jlceda-pcb-agent-skill/
├── SKILL.md              # AI Agent 的 Skill 定义文件与分析守则
├── README.md             # 英文说明文件
├── README_zh-TW.md          # 繁体中文说明文件
├── README_zh-CN.md          # 简体中文说明文件
├── scripts/
│   └── jlc_eda_pcb.py    # 确定性 .epro2 解析器与 CLI 工具
├── references/
│   └── schema.md         # board.json 的规范化数据结构说明
├── tests/
│   └── test_parser.py    # 基于测试用例的单元测试
├── agents/
│   └── openai.yaml       # AI Agent 元数据配置
├── board.json            # 示例输出：PY32F003 解析成果 JSON
└── summary.md            # 示例输出：PY32F003 解析摘要 Markdown
```

---

## ⚙️ 核心解析原理

JLCEDA V3 `.epro2` 是一个 ZIP 压缩包：
1. `project2.json`：包含工程基本元数据。
2. `.epru` 文件：采用以行分隔 (`metadata||payload|`) 的记录流，同时混合原理图与 PCB 记录。
3. 解析器会抽取 PCB 器件、焊盘与网络标签关联 (`PAD_NET`)、图层信息、走线与端点坐标、过孔、敷铜外框以及 DRC 设计规则。

---

## 🧪 单元测试

执行内置单元测试以验证解析器逻辑：

```bash
python3 -m unittest discover -s tests
```

---

## 📜 许可证

本项目采用 [MIT License](LICENSE) 授权。
