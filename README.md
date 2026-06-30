# 🎯 PPT-Agent-Pro

> **全自动化 PPT 生成 Agent** — 从需求到成品，一键生成专业级演示文稿

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-green.svg)](https://www.python.org/)
[![Status: Alpha](https://img.shields.io/badge/Status-Alpha-orange.svg)]()

---

## 📖 项目定位

PPT-Agent-Pro 是一个**工业级、全自动化**的 PPT 生成 Agent 系统。它具备从需求理解、大纲构建、内容生成、格式排版、视觉设计到细节精修、合规输出的**全闭环自动化能力**。

严格遵循企业与学术双高标准，拒绝粗糙排版、拒绝内容空洞、拒绝格式混乱——目标是**可直接使用的成品级 PPT**。

### 🧬 核心特性

- **8 大技能模块**：覆盖 PPT 制作的每一个环节
- **7 步流水线**：标准化的端到端执行流程
- **模块化架构**：每个技能可独立调用、可自由组合
- **多场景适配**：学术答辩 / 企业汇报 / 项目路演 / 产品介绍 / 求职展示
- **开源可扩展**：MIT 协议，支持自定义新技能 / 新流程

---

## 🧠 八大技能模块 (Skills)

| # | 技能模块 | 说明 |
|---|---------|------|
| **Skill 1** | 📋 需求理解与分析 | 智能识别场景类型，自动提取核心参数（页数、色调、受众、正式度） |
| **Skill 2** | 🏗️ 大纲架构构建 | 遵循"引入→展开→总结→展望"逻辑，分层规划章节与页数 |
| **Skill 3** | ✍️ 内容自动生成 | 原则上不虚构数据，逻辑通顺专业严谨，支持多语言风格 |
| **Skill 4** | 📐 标准格式排版 | 全局统一规范：字体/字号/层级/行距/段距/页边距，自适应布局 |
| **Skill 5** | 🎨 全案视觉设计 | 多套预设风格主题，主色+辅色+点缀色自动匹配，全场景视觉闭环 |
| **Skill 6** | 📊 图表数据可视化 | 自动识别图表类型，预设柱状/折线/饼图/流程图/架构图结构 |
| **Skill 7** | 🔍 细节精修校准 | 全页逐项排查格式错误，统一页脚页码规范，优化重点页视觉 |
| **Skill 8** | 📄 合规化交付文档 | 自动生成 PPT 使用说明、修改指南、可替换清单 |

---

## ⚙️ 七步执行流程 (Pipeline)

```
Step 1  →  Step 2  →  Step 3  →  Step 4  →  Step 5  →  Step 6  →  Step 7
需求分析    大纲构建    内容生成    格式排版    视觉设计    细节精修    合规交付
```

| 步骤 | 名称 | 输入 | 输出 |
|------|------|------|------|
| Step 1 | 📥 需求理解与结构分析 | 用户原始需求 / 素材 | PPT 制作参数确认单 |
| Step 2 | 🏗️ 大纲架构构建 | 确认的参数单 | 完整的 PPT 大纲结构 |
| Step 3 | ✍️ 逐页内容生成 | 大纲 & 上下文 | 所有页面的文稿内容 |
| Step 4 | 📐 全局格式统一排版 | 内容文稿 | 格式统一的 PPT 框架 |
| Step 5 | 🎨 全案视觉设计 | PPT 框架 + 风格参数 | 视觉完整的 PPT |
| Step 6 | 🔍 细节全面检查校准 | 完整 PPT | 精修后的终版 PPT |
| Step 7 | 📄 交付物 + 文档说明 | 终版 PPT | PPT 成品 + 使用说明书 |

---

## 🚀 快速开始

```bash
# 克隆仓库
git clone https://github.com/your-username/PPT-Agent-Pro.git
cd PPT-Agent-Pro

# 安装依赖
pip install -r requirements.txt

# 运行示例
python examples/demo.py
```

### 基础用法

```python
from agent.orchestrator import PPTAgent

agent = PPTAgent()

# 输入你的需求
result = agent.run(
    topic="管道爬行焊缝智能检测机器人",
    scenario="academic_defense",   # 学术答辩
    page_count=15,
    style="tech_dark"              # 科技深色风格
)

# 导出 PPTX
result.save("output.pptx")
```

---

## 📁 项目结构

```
PPT-Agent-Pro/
├── README.md                     # 项目总览
├── LICENSE                       # MIT 许可证
├── requirements.txt              # Python 依赖
├── setup.py                      # 包安装配置
├── docs/
│   ├── ARCHITECTURE.md           # 系统架构文档
│   ├── SKILLS.md                 # 八大技能详解
│   └── WORKFLOW.md               # 七步流水线详解
├── src/
│   ├── agent/
│   │   ├── __init__.py
│   │   ├── orchestrator.py       # 核心编排器：串联所有技能
│   │   ├── config.py             # 全局配置管理
│   │   └── cli.py                # 命令行入口
│   ├── skills/
│   │   ├── __init__.py
│   │   ├── base.py               # 技能基类
│   │   ├── skill1_topic_analysis.py
│   │   ├── skill2_outline_builder.py
│   │   ├── skill3_content_generator.py
│   │   ├── skill4_format_layout.py
│   │   ├── skill5_visual_design.py
│   │   ├── skill6_chart_visualization.py
│   │   ├── skill7_detail_polish.py
│   │   └── skill8_compliance_docs.py
│   ├── pipeline/
│   │   ├── __init__.py
│   │   └── pipeline.py           # 七步流水线引擎
│   ├── templates/
│   │   ├── academic_clean.json   # 学术简约风
│   │   ├── tech_dark.json        # 科技深色风
│   │   ├── corporate_formal.json # 企业正式风
│   │   └── creative_playful.json # 创意活泼风
│   └── utils/
│       ├── __init__.py
│       ├── pptx_builder.py       # PPTX 构建工具
│       └── validators.py         # 格式校验工具
├── tests/
│   ├── __init__.py
│   ├── test_pipeline.py
│   └── test_skills.py
└── examples/
    └── demo.py                   # 完整演示脚本
```

---

## 🎨 预设主题风格

| 主题 ID | 名称 | 风格特征 |
|---------|------|---------|
| `tech_dark` | 科技深色 | 深蓝底色、霓虹高亮、未来感 |
| `academic_clean` | 学术简约 | 纯白底、衬线标题、严谨克制 |
| `corporate_formal` | 企业正式 | 深蓝+白、品牌辅助色、商务大气 |
| `creative_playful` | 创意活泼 | 暖色系、圆角卡片、青春活力 |
| `minimal_bw` | 极简黑白 | 黑白灰、瑞士国际主义、字体排版 |

---

## 🔧 技术栈

- **PPT 生成**: `python-pptx` — 原生 Office 格式输出
- **AI 引擎**: 可插拔 LLM 后端（OpenAI / Anthropic / 本地模型）
- **模板渲染**: `Jinja2` — 灵活的内容模板
- **图表**: `Matplotlib` — 数据可视化嵌入
- **CLI**: `Click` / `Rich` — 友好的命令行体验

---

## 🤝 贡献指南

本项目遵循 GitHub 开源项目标准规范。欢迎提交 Issue、PR 或自定义技能模块。

### 新增自定义技能

1. 在 `src/skills/` 下新建 `skillX_xxx.py`
2. 继承 `skills.base.BaseSkill` 基类
3. 在 `orchestrator.py` 中注册新技能
4. 在 `tests/` 中添加对应测试

---

## 📄 许可证

本项目基于 [MIT License](LICENSE) 开源。

---

> ⚡ **接收指令 → 理解需求 → 自动生成 → 专业交付**  
> 零手动排版 · 全流程闭环 · 开源可审计
