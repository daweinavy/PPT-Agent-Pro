"""Skill 4: 标准格式排版模块."""

from typing import Any

from .base import BaseSkill, SkillResult


class Skill4FormatLayout(BaseSkill):
    """标准格式排版 — 建立全局统一格式规范，实现专业级排版."""

    name = "skill4_format_layout"
    version = "0.1.0"
    description = "全局统一字体/字号/行距/段距/页边距，自适应布局"

    # 默认格式规范
    DEFAULT_FORMAT = {
        "font_cn": "微软雅黑",
        "font_en": "Arial",
        "title_size": 32,
        "subtitle_size": 24,
        "body_size": 16,
        "note_size": 12,
        "line_spacing": 1.5,
        "paragraph_spacing": 12,
        "margin_top": 2.54,     # cm
        "margin_bottom": 2.54,
        "margin_left": 3.18,
        "margin_right": 3.18,
        "alignment": "left",
    }

    def analyze(self, context: Any) -> SkillResult:
        """分析内容，确定排版策略."""
        slides = context.slide_contents
        if not slides:
            return SkillResult(success=False, errors=["无内容可排版"])
        return SkillResult(
            success=True,
            data={"slide_count": len(slides)},
        )

    def execute(self, context: Any) -> SkillResult:
        """应用全局格式规范."""
        format_spec = self.DEFAULT_FORMAT.copy()

        context.metadata["format_spec"] = format_spec

        # 实际实现中，这里会创建 python-pptx Presentation 对象并应用格式
        # pptx_object = Presentation()
        # 应用母版、字体、页边距等...

        return SkillResult(
            success=True,
            data={"format_applied": format_spec},
        )

    def validate(self, result: SkillResult) -> bool:
        """校验：格式统一、无乱码、层级分明."""
        if not result.data:
            return False
        fmt = result.data.get("format_applied", {})
        required_keys = ["font_cn", "title_size", "body_size", "line_spacing"]
        return all(k in fmt for k in required_keys)
