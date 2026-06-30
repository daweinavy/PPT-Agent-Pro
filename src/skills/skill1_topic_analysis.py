"""Skill 1: 需求理解与分析模块."""

from typing import Any

from .base import BaseSkill, SkillResult


class Skill1TopicAnalysis(BaseSkill):
    """需求理解与分析 — 识别场景、提取参数、生成确认单."""

    name = "skill1_topic_analysis"
    version = "0.1.0"
    description = "智能识别用户需求场景，自动提取核心参数，生成标准化制作参数确认单"

    SCENARIO_KEYWORDS = {
        "office_report": ["汇报", "周报", "月报", "工作总结", "办公"],
        "academic_defense": ["答辩", "论文", "毕业", "学位", "学术", "研究"],
        "course_assignment": ["作业", "课程", "课件", "教学", "课堂"],
        "business_plan": ["商业", "企划", "创业", "融资", "BP", "商业计划"],
        "project_summary": ["项目", "总结", "结项", "复盘", "交付"],
        "product_intro": ["产品", "介绍", "发布", "推介", "功能"],
        "job_presentation": ["求职", "面试", "简历", "自我介绍", "竞聘"],
    }

    def analyze(self, context: Any) -> SkillResult:
        """解析用户输入，自动识别场景."""
        # 从 topic 文本中匹配场景关键词
        detected_scenario = context.scenario
        topic_lower = context.topic.lower()

        for scenario, keywords in self.SCENARIO_KEYWORDS.items():
            if any(kw in topic_lower or kw in context.topic for kw in keywords):
                detected_scenario = scenario
                break

        return SkillResult(
            success=True,
            data={
                "detected_scenario": detected_scenario,
                "original_scenario": context.scenario,
                "auto_detected": detected_scenario != context.scenario,
            },
        )

    def execute(self, context: Any) -> SkillResult:
        """生成标准化参数确认单."""
        params = {
            "topic": context.topic,
            "scenario": context.scenario,
            "page_count": context.page_count,
            "style": context.style,
            "audience": "通用",
            "formality": 3,
            "chart_ratio": 0.2,
            "image_ratio": 0.3,
            "confirmed": True,
        }

        context.params = params

        return SkillResult(success=True, data=params)

    def validate(self, result: SkillResult) -> bool:
        """校验：确认所有必要参数已填充."""
        if not result.data:
            return False
        required = ["topic", "scenario", "page_count", "style"]
        return all(result.data.get(k) for k in required)
