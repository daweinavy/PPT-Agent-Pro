"""校验工具."""

from typing import Any


def validate_config(config: Any) -> tuple[bool, list[str]]:
    """校验 AgentConfig 是否合法."""
    errors = []

    if not config.topic:
        errors.append("topic 不能为空")

    if config.page_count < 3:
        errors.append("page_count 至少为 3")

    if config.page_count > 200:
        errors.append("page_count 不能超过 200")

    valid_scenarios = [
        "office_report", "academic_defense", "course_assignment",
        "business_plan", "project_summary", "product_intro",
        "job_presentation",
    ]
    if config.scenario not in valid_scenarios:
        errors.append(f"scenario 不在有效值中: {valid_scenarios}")

    return len(errors) == 0, errors


def validate_outline(outline: dict) -> tuple[bool, list[str]]:
    """校验大纲结构是否合法."""
    errors = []

    if not outline:
        errors.append("outline 为空")
        return False, errors

    sections = outline.get("sections", [])
    if len(sections) < 2:
        errors.append("大纲至少需要 2 个章节")

    has_cover = any(s.get("type") == "cover" for s in sections)
    if not has_cover:
        errors.append("大纲缺少封面页")

    return len(errors) == 0, errors
