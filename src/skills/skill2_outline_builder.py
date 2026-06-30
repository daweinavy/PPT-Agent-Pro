"""Skill 2: 大纲架构构建模块."""

from typing import Any

from .base import BaseSkill, SkillResult


class Skill2OutlineBuilder(BaseSkill):
    """大纲架构构建 — 生成层次分明、逻辑自洽的 PPT 结构."""

    name = "skill2_outline_builder"
    version = "0.1.0"
    description = "遵循引入→展开→总结→展望逻辑，分层规划章节结构"

    OUTLINE_TEMPLATES = {
        "academic_defense": [
            ("封面", "cover"),
            ("目录", "toc"),
            ("研究背景与意义", "section"),
            ("国内外研究现状", "section"),
            ("研究方法与技术路线", "section"),
            ("实验数据与分析", "section"),
            ("结论与展望", "section"),
            ("致谢", "ending"),
        ],
        "office_report": [
            ("封面", "cover"),
            ("目录", "toc"),
            ("工作概述", "section"),
            ("重点项目进展", "section"),
            ("数据分析与成果", "section"),
            ("问题与反思", "section"),
            ("下阶段计划", "section"),
            ("总结", "ending"),
        ],
        "business_plan": [
            ("封面", "cover"),
            ("目录", "toc"),
            ("市场分析", "section"),
            ("产品方案", "section"),
            ("商业模式", "section"),
            ("竞争优势", "section"),
            ("财务预测", "section"),
            ("团队介绍", "section"),
            ("融资需求", "ending"),
        ],
    }

    def analyze(self, context: Any) -> SkillResult:
        """分析场景，选择合适的大纲模板."""
        scenario = context.scenario
        template = self.OUTLINE_TEMPLATES.get(
            scenario,
            self.OUTLINE_TEMPLATES["office_report"],
        )
        return SkillResult(success=True, data={"template": template})

    def execute(self, context: Any) -> SkillResult:
        """基于模板生成完整大纲."""
        scenario = context.scenario
        template = self.OUTLINE_TEMPLATES.get(
            scenario,
            self.OUTLINE_TEMPLATES["office_report"],
        )

        total_pages = context.page_count
        sections = []
        pages_per_section = max(1, (total_pages - 2) // max(1, len(template) - 2))

        for i, (title, slide_type) in enumerate(template):
            sections.append({
                "index": i + 1,
                "title": title,
                "type": slide_type,
                "pages": 1 if slide_type in ("cover", "toc", "ending") else pages_per_section,
                "subsections": [],
            })

        context.outline = {
            "sections": sections,
            "total_pages": total_pages,
            "scenario": scenario,
        }

        return SkillResult(success=True, data=context.outline)

    def validate(self, result: SkillResult) -> bool:
        """校验：大纲逻辑链完整，层级合理."""
        if not result.data:
            return False
        sections = result.data.get("sections", [])
        return len(sections) >= 3  # 至少封面 + 内容 + 结尾
