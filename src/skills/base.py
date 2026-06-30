"""技能基类 — 所有 Skill 的抽象基类."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any, Optional


@dataclass
class SkillResult:
    """技能执行结果."""

    success: bool
    data: Any = None
    errors: list[str] = None
    warnings: list[str] = None

    def __post_init__(self):
        if self.errors is None:
            self.errors = []
        if self.warnings is None:
            self.warnings = []


class BaseSkill(ABC):
    """所有 PPT-Agent 技能的抽象基类.

    每个技能实现三个核心方法:
        analyze  — 分析输入，准备执行计划
        execute  — 执行核心逻辑
        validate — 校验输出结果
    """

    name: str = "base"
    version: str = "0.1.0"
    description: str = "技能基类"

    def __init__(self, config: Optional[Any] = None):
        self.config = config

    @abstractmethod
    def analyze(self, context: Any) -> SkillResult:
        """分析阶段：检查上下文，准备执行."""
        ...

    @abstractmethod
    def execute(self, context: Any) -> SkillResult:
        """执行阶段：核心逻辑."""
        ...

    @abstractmethod
    def validate(self, result: SkillResult) -> bool:
        """校验阶段：检查输出是否合格."""
        ...

    def run(self, context: Any) -> SkillResult:
        """标准执行流程: analyze → execute → validate."""
        result = self.analyze(context)
        if not result.success:
            return result

        result = self.execute(context)
        if not result.success:
            return result

        if not self.validate(result):
            result.warnings.append(f"[{self.name}] 校验未完全通过，请人工检查")
            result.success = False

        return result
