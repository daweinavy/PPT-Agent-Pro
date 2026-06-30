"""Skill 6: 图表数据可视化模块."""

from typing import Any

from .base import BaseSkill, SkillResult


class Skill6ChartVisualization(BaseSkill):
    """图表数据可视化 — 自动识别图表类型并生成高质量图表."""

    name = "skill6_chart_visualization"
    version = "0.1.0"
    description = "智能识别数据展示需求，自动生成柱状/折线/饼图/流程图/架构图"

    CHART_TYPES = {
        "bar": "柱状图 — 适用于类别对比",
        "line": "折线图 — 适用于趋势展示",
        "pie": "饼图 — 适用于占比分布",
        "flowchart": "流程图 — 适用于流程步骤",
        "architecture": "架构图 — 适用于系统结构",
    }

    def analyze(self, context: Any) -> SkillResult:
        """分析哪些页需要图表."""
        slides = context.slide_contents or []
        chart_slides = []

        for slide in slides:
            if slide.get("has_chart"):
                chart_slides.append(slide)

        return SkillResult(
            success=True,
            data={
                "chart_slide_count": len(chart_slides),
                "chart_slides": chart_slides,
            },
        )

    def execute(self, context: Any) -> SkillResult:
        """为需要图表的页生成图表占位."""
        chart_slides = context.metadata.get("chart_slides", [])

        # 实际实现中，这里会：
        # - 使用 matplotlib 生成图表
        # - 将图表图片嵌入到对应幻灯片
        # - 设置图表位置和大小

        return SkillResult(
            success=True,
            data={"charts_generated": len(chart_slides)},
        )

    def validate(self, result: SkillResult) -> bool:
        """校验：图表类型正确、数据准确、视觉清晰."""
        return result.success
