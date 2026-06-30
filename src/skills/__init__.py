"""技能模块."""

from .base import BaseSkill
from .skill1_topic_analysis import Skill1TopicAnalysis
from .skill2_outline_builder import Skill2OutlineBuilder
from .skill3_content_generator import Skill3ContentGenerator
from .skill4_format_layout import Skill4FormatLayout
from .skill5_visual_design import Skill5VisualDesign
from .skill6_chart_visualization import Skill6ChartVisualization
from .skill7_detail_polish import Skill7DetailPolish
from .skill8_compliance_docs import Skill8ComplianceDocs

__all__ = [
    "BaseSkill",
    "Skill1TopicAnalysis",
    "Skill2OutlineBuilder",
    "Skill3ContentGenerator",
    "Skill4FormatLayout",
    "Skill5VisualDesign",
    "Skill6ChartVisualization",
    "Skill7DetailPolish",
    "Skill8ComplianceDocs",
]
