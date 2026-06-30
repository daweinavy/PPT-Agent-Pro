"""七步流水线引擎 — Chain of Responsibility 模式."""

from dataclasses import dataclass, field
from typing import Any, Callable, Optional


@dataclass
class PipelineStep:
    """流水线中的一个步骤."""

    step_id: int
    name: str
    description: str = ""
    skill: Any = None
    validate_input: Optional[Callable] = None

    def execute(self, context: Any) -> dict:
        """执行该步骤."""
        if self.validate_input:
            self.validate_input(context)
        if self.skill:
            return self.skill.run(context)
        return {"success": True}


class Pipeline:
    """PPT-Agent 七步标准流水线引擎.

    采用 Chain of Responsibility 模式，
    每一步是一个 PipelineStep，按顺序执行。
    """

    def __init__(self, name: str = "standard"):
        self.name = name
        self.steps: list[PipelineStep] = []
        self._current_index: int = 0

    def add_step(self, step: PipelineStep) -> "Pipeline":
        """添加一个步骤到流水线."""
        self.steps.append(step)
        return self

    def remove_step(self, step_id: int) -> "Pipeline":
        """移除指定步骤."""
        self.steps = [s for s in self.steps if s.step_id != step_id]
        return self

    def insert_step(self, index: int, step: PipelineStep) -> "Pipeline":
        """在指定位置插入步骤."""
        self.steps.insert(index, step)
        return self

    def run(self, context: Any) -> bool:
        """按顺序执行全部步骤."""
        self._current_index = 0
        for step in self.steps:
            try:
                context.current_step = step.step_id
                result = step.execute(context)
                if isinstance(result, dict) and not result.get("success", True):
                    context.errors.append(f"Step {step.step_id} 失败: {step.name}")
                    return False
            except Exception as e:
                context.errors.append(f"Step {step.step_id} 异常: {e}")
                return False
        return True

    def run_from(self, start_step: int, context: Any) -> bool:
        """从指定步骤开始执行."""
        for step in self.steps:
            if step.step_id < start_step:
                continue
            context.current_step = step.step_id
            result = step.execute(context)
            if isinstance(result, dict) and not result.get("success", True):
                context.errors.append(f"Step {step.step_id} 失败: {step.name}")
                return False
        return True

    def get_step(self, step_id: int) -> Optional[PipelineStep]:
        """获取指定步骤."""
        for step in self.steps:
            if step.step_id == step_id:
                return step
        return None

    def summary(self) -> str:
        """返回流水线摘要."""
        lines = [f"Pipeline: {self.name} ({len(self.steps)} steps)"]
        for s in self.steps:
            lines.append(f"  Step {s.step_id}: {s.name} — {s.description}")
        return "\n".join(lines)
