"""Skill 8: 合规化交付文档模块."""

from typing import Any

from .base import BaseSkill, SkillResult


class Skill8ComplianceDocs(BaseSkill):
    """合规化交付文档 — 生成 PPT 配套说明文档与修改指南."""

    name = "skill8_compliance_docs"
    version = "0.1.0"
    description = "自动生成 PPT 使用说明书、色彩方案说明、可替换清单、修改指引"

    def analyze(self, context: Any) -> SkillResult:
        """收集需要写入说明文档的信息."""
        info = {
            "topic": context.topic,
            "scenario": context.scenario,
            "page_count": context.page_count,
            "style": context.style,
            "color_scheme": context.metadata.get("color_scheme", {}),
            "format_spec": context.metadata.get("format_spec", {}),
        }
        return SkillResult(success=True, data=info)

    def execute(self, context: Any) -> SkillResult:
        """生成交付文档."""
        docs = {
            "usage_guide": self._generate_usage_guide(context),
            "color_scheme": context.metadata.get("color_scheme", {}),
            "format_spec": context.metadata.get("format_spec", {}),
            "replaceable_items": self._generate_replaceable_list(context),
            "modification_guide": self._generate_modification_guide(context),
        }

        context.metadata["delivery_docs"] = docs

        return SkillResult(success=True, data=docs)

    def validate(self, result: SkillResult) -> bool:
        """校验：说明文档完备."""
        if not result.data:
            return False
        required_docs = ["usage_guide", "replaceable_items", "modification_guide"]
        return all(k in result.data for k in required_docs)

    def _generate_usage_guide(self, context: Any) -> str:
        """生成使用说明."""
        return f"""# {context.topic} — 使用说明书

## 基本信息
- 场景类型: {context.scenario}
- 总页数: {context.page_count}
- 视觉风格: {context.style}

## 使用建议
- 建议演示时长: {context.page_count * 1.5:.0f} 分钟
- 建议屏幕分辨率: 1920×1080
- 兼容 PowerPoint 2016+ / WPS Office

## 可替换内容
详见可替换清单。
"""

    def _generate_replaceable_list(self, context: Any) -> list:
        """生成可替换清单."""
        return [
            {"item": "封面标题与副标题", "type": "text", "location": "page 1"},
            {"item": "数据图表", "type": "chart", "location": "数据分析页"},
            {"item": "团队照片/Logo", "type": "image", "location": "封面 & 团队页"},
            {"item": "配色方案", "type": "theme", "location": "全局"},
        ]

    def _generate_modification_guide(self, context: Any) -> str:
        """生成修改指引."""
        return """# 修改指引

## 文字修改
直接点击文本框编辑即可，字体和字号已统一设置。

## 图表替换
右键图表 → 编辑数据 → 更新 Excel 数据源。

## 配色更换
视图 → 幻灯片母版 → 修改主题颜色。

## 图片替换
右键图片 → 更改图片 → 选择新图片。
"""
