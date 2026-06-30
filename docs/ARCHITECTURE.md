# 🏗️ PPT-Agent-Pro 系统架构

## 总览

PPT-Agent-Pro 采用**技能模块 + 流水线引擎**的双层架构设计：

```
┌─────────────────────────────────────────────────┐
│                   CLI / API                      │
├─────────────────────────────────────────────────┤
│               Orchestrator (编排器)              │
│  ┌───────────────────────────────────────────┐  │
│  │            Pipeline Engine (流水线)        │  │
│  │  Step1 → Step2 → Step3 → ... → Step7      │  │
│  └───────────────────────────────────────────┘  │
│  ┌───────────────────────────────────────────┐  │
│  │           Skill Registry (技能注册表)      │  │
│  │  Skill1  Skill2  Skill3  ...  Skill8      │  │
│  └───────────────────────────────────────────┘  │
├─────────────────────────────────────────────────┤
│                  Utils / Templates               │
└─────────────────────────────────────────────────┘
```

## 核心组件

### 1. Orchestrator (编排器)

`src/agent/orchestrator.py` — 顶层控制器。

**职责**:
- 接收用户输入，解析需求参数
- 按流水线顺序调度各技能模块
- 管理全局上下文（`Context` 对象），在技能间传递状态
- 处理异常与回退

**关键方法**:
- `run(topic, scenario, **kwargs)` → 执行完整流水线
- `run_step(step_id, context)` → 单独执行某一步
- `register_skill(skill_instance)` → 注册自定义技能

### 2. Pipeline Engine (流水线引擎)

`src/pipeline/pipeline.py` — 7 步标准流程的执行引擎。

**设计模式**: Chain of Responsibility（责任链）

每一步都是一个 `PipelineStep` 对象，包含：
- `step_id`: 步骤标识
- `skill`: 对应的技能模块
- `validate(input)`: 输入校验
- `execute(context)`: 执行逻辑

### 3. Skill Base (技能基类)

`src/skills/base.py` — 所有技能的抽象基类。

```python
class BaseSkill:
    name: str          # 技能名称
    version: str       # 版本号
    description: str   # 一句话描述

    def analyze(self, context) -> dict    # 分析阶段
    def execute(self, context) -> dict    # 执行阶段
    def validate(self, result) -> bool    # 校验阶段
```

### 4. Context (上下文)

贯穿整个流水线的共享状态对象：

```python
class Context:
    topic: str                    # 主题
    scenario: str                 # 场景类型
    page_count: int               # 目标页数
    style: str                    # 风格主题
    outline: dict                 # 大纲结构 (Step2 产出)
    slide_contents: list          # 逐页内容 (Step3 产出)
    pptx_object: Presentation     # PPTX 对象 (Step4+ 操作)
    metadata: dict                # 元信息
```

## 数据流

```
用户输入
  │
  ▼
[Skill 1: 需求分析] ──→ 参数确认单 (dict)
  │
  ▼
[Skill 2: 大纲构建] ──→ 大纲结构 (dict with tree)
  │
  ▼
[Skill 3: 内容生成] ──→ 逐页内容 (list of slide data)
  │
  ▼
[Skill 4: 格式排版] ──→ PPTX 框架 (Presentation obj)
  │
  ▼
[Skill 5: 视觉设计] ──→ 美化后 PPTX
  │
  ▼
[Skill 6: 图表可视] ──→ 嵌入图表后 PPTX
  │
  ▼
[Skill 7: 细节精修] ──→ 终版 PPTX
  │
  ▼
[Skill 8: 合规文档] ──→ PPTX + 说明文档
```

## 扩展性

- **新增技能**: 继承 `BaseSkill`，在 Orchestrator 中注册
- **自定义流水线**: 继承 `Pipeline`，重写步骤顺序
- **新增主题**: 在 `templates/` 下新增 JSON 配置文件
- **替换 LLM 后端**: 实现 `LLMProvider` 接口
