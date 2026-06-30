"""全局配置管理."""

from dataclasses import dataclass, field
from typing import Optional, Literal

ScenarioType = Literal[
    "office_report",       # 办公汇报
    "academic_defense",    # 学术答辩
    "course_assignment",   # 课程作业
    "business_plan",       # 商业企划
    "project_summary",     # 项目总结
    "product_intro",       # 产品介绍
    "job_presentation",    # 求职展示
]

StyleType = Literal[
    "tech_dark",           # 科技深色
    "academic_clean",      # 学术简约
    "corporate_formal",    # 企业正式
    "creative_playful",    # 创意活泼
    "minimal_bw",          # 极简黑白
]


@dataclass
class AgentConfig:
    """PPT Agent 全局配置."""

    # 场景参数
    scenario: ScenarioType = "office_report"
    topic: str = ""
    page_count: int = 15
    style: StyleType = "corporate_formal"
    audience: str = "general"
    formality: int = 3  # 1-5, 5 为最正式

    # 格式参数
    font_cn: str = "微软雅黑"
    font_en: str = "Arial"
    title_size: int = 32
    subtitle_size: int = 24
    body_size: int = 16
    note_size: int = 12

    # 色彩参数 (由 style 自动推导，也可手动覆盖)
    primary_color: str = "#1E5BCA"
    secondary_color: str = "#22C55E"
    accent_color: str = "#F59E0B"

    # LLM 配置
    llm_provider: str = "openai"
    llm_model: str = "gpt-4"
    llm_temperature: float = 0.7

    # 输出配置
    output_dir: str = "./output"
    output_format: Literal["pptx", "pdf", "html"] = "pptx"

    # 高级选项
    auto_chart: bool = True
    auto_image_placeholder: bool = True
    verbose: bool = False

    @classmethod
    def from_dict(cls, data: dict) -> "AgentConfig":
        """从字典构建配置."""
        valid_keys = {f.name for f in cls.__dataclass_fields__.values()}
        filtered = {k: v for k, v in data.items() if k in valid_keys}
        return cls(**filtered)
