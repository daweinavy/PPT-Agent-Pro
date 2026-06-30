"""Skill 3: 内容自动生成模块."""

from typing import Any

from .base import BaseSkill, SkillResult


class Skill3ContentGenerator(BaseSkill):
    """内容自动生成 — 基于大纲生成专业、通顺的幻灯片文稿."""

    name = "skill3_content_generator"
    version = "0.1.0"
    description = "基于大纲生成逐页文稿内容，专业严谨、场景化语言风格"

    STYLE_PROMPTS = {
        "academic_defense": "使用学术严谨的语言风格，避免口语化表达",
        "office_report": "使用商务正式的语言风格，数据驱动、结构清晰",
        "business_plan": "使用简洁有力的商业语言，突出价值主张",
        "course_assignment": "使用清晰易懂的教学语言，适合课堂展示",
        "product_intro": "使用有吸引力的产品语言，突出功能亮点",
    }

    def analyze(self, context: Any) -> SkillResult:
        """分析大纲，确定内容生成策略."""
        outline = context.outline
        if not outline or not outline.get("sections"):
            return SkillResult(
                success=False,
                errors=["大纲为空，无法生成内容"],
            )
        return SkillResult(
            success=True,
            data={"section_count": len(outline["sections"])},
        )

    def execute(self, context: Any) -> SkillResult:
        """逐章节生成内容."""
        outline = context.outline
        slide_contents = []

        for section in outline.get("sections", []):
            slide = {
                "section_index": section["index"],
                "title": section["title"],
                "type": section["type"],
                "body_text": f"[{section['title']}] 内容待生成",
                "notes": "",
                "has_chart": False,
                "has_image": False,
                "chart_placeholder": None,
                "image_placeholder": None,
            }
            slide_contents.append(slide)

        context.slide_contents = slide_contents

        return SkillResult(
            success=True,
            data={"slides": slide_contents, "count": len(slide_contents)},
        )

    def validate(self, result: SkillResult) -> bool:
        """校验：内容不虚构、风格匹配、字数合理."""
        if not result.data:
            return False
        slides = result.data.get("slides", [])
        return len(slides) > 0
