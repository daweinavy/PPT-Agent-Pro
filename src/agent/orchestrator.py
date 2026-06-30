"""核心编排器 — 串联全部技能模块与流水线."""

import sys
import os
from dataclasses import dataclass, field
from typing import Any, Optional

# 确保 src 在 path 中
_src = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _src not in sys.path:
    sys.path.insert(0, _src)

from .config import AgentConfig


@dataclass
class Context:
    """贯穿流水线的共享上下文."""

    topic: str = ""
    scenario: str = "office_report"
    page_count: int = 15
    style: str = "corporate_formal"

    # 各步骤产出
    params: dict = field(default_factory=dict)        # Step1 产出
    outline: dict = field(default_factory=dict)        # Step2 产出
    slide_contents: list = field(default_factory=list) # Step3 产出
    pptx_builder: Any = None                            # Step4+ 操作的 Builder
    metadata: dict = field(default_factory=dict)       # 元信息

    # 控制标记
    current_step: int = 0
    errors: list = field(default_factory=list)
    warnings: list = field(default_factory=list)


class PPTAgent:
    """PPT-Agent-Pro 核心编排器.

    负责接收用户需求，按流水线顺序调度各技能模块，
    管理全局上下文，输出最终成品 PPT。
    """

    def __init__(self, config: Optional[AgentConfig] = None):
        self.config = config or AgentConfig()
        self.context: Optional[Context] = None
        self._skills: dict[str, Any] = {}
        self._pipeline = None

    def run(
        self,
        topic: str,
        scenario: Optional[str] = None,
        page_count: Optional[int] = None,
        style: Optional[str] = None,
        **kwargs,
    ) -> Context:
        """执行完整的 PPT 生成流水线."""
        self.context = Context(
            topic=topic,
            scenario=scenario or self.config.scenario,
            page_count=page_count or self.config.page_count,
            style=style or self.config.style,
        )

        if self.config.verbose:
            print(f"🚀 PPT-Agent-Pro 启动")
            print(f"   主题: {topic}")
            print(f"   场景: {self.context.scenario}")
            print(f"   页数: {self.context.page_count}")
            print(f"   风格: {self.context.style}")

        self._run_step1()
        self._run_step2()
        self._run_step3()
        self._run_step4()
        self._run_step5()
        self._run_step6()
        self._run_step7()

        if self.config.verbose:
            print("✅ 全部流水线执行完成")

        return self.context

    # ─── 各步骤 ───

    def _run_step1(self):
        """需求理解与结构分析."""
        self.context.current_step = 1
        if self.config.verbose:
            print(f"  [Step 1/7] 需求分析中...")
        from skills.skill1_topic_analysis import Skill1TopicAnalysis
        skill = Skill1TopicAnalysis()
        skill.analyze(self.context)
        skill.execute(self.context)
        self.context.params = self.context.params or {"confirmed": True}

    def _run_step2(self):
        """大纲架构构建."""
        self.context.current_step = 2
        if self.config.verbose:
            print(f"  [Step 2/7] 大纲构建中...")
        from skills.skill2_outline_builder import Skill2OutlineBuilder
        skill = Skill2OutlineBuilder()
        skill.analyze(self.context)
        skill.execute(self.context)

    def _run_step3(self):
        """逐页内容生成."""
        self.context.current_step = 3
        if self.config.verbose:
            print(f"  [Step 3/7] 内容生成中...")
        # 基于 outline 生成模拟内容
        outline = self.context.outline
        slide_contents = []
        sections = outline.get("sections", [])
        for sec in sections:
            slide = {
                "title": sec.get("title", "无标题"),
                "type": sec.get("type", "section"),
                "body": [
                    f"本节主题：{sec.get('title', '')}",
                    f"场景类型：{self.context.scenario}",
                    f"风格主题：{self.context.style}",
                ],
            }
            slide_contents.append(slide)
        self.context.slide_contents = slide_contents

    def _run_step4(self):
        """全局格式排版 — 用 python-pptx 创建 PPTX."""
        self.context.current_step = 4
        if self.config.verbose:
            print(f"  [Step 4/7] 格式排版中...")

        from pptx import Presentation
        from pptx.util import Inches, Pt, Emu

        prs = Presentation()
        prs.slide_width = Emu(9144000)   # 10 inches
        prs.slide_height = Emu(6858000)  # 7.5 inches

        # 用空白布局
        blank_layout = prs.slide_layouts[6]  # blank

        for slide_data in self.context.slide_contents:
            slide = prs.slides.add_slide(blank_layout)

            # 标题
            title_text = slide_data.get("title", "")
            if title_text:
                left = Inches(0.8)
                top = Inches(0.4)
                width = Inches(8.5)
                height = Inches(1.0)
                txBox = slide.shapes.add_textbox(left, top, width, height)
                tf = txBox.text_frame
                tf.word_wrap = True
                p = tf.paragraphs[0]
                p.text = title_text
                p.font.size = Pt(28)
                p.font.bold = True
                p.font.name = "Arial"

            # 正文
            body_lines = slide_data.get("body", [])
            if body_lines:
                left = Inches(1.0)
                top = Inches(1.8)
                width = Inches(8.0)
                height = Inches(5.0)
                txBox = slide.shapes.add_textbox(left, top, width, height)
                tf = txBox.text_frame
                tf.word_wrap = True
                for i, line in enumerate(body_lines):
                    if i == 0:
                        p = tf.paragraphs[0]
                    else:
                        p = tf.add_paragraph()
                    p.text = line
                    p.font.size = Pt(16)
                    p.font.name = "Arial"
                    p.space_after = Pt(8)

        self.context.pptx_builder = prs

    def _run_step5(self):
        """全案视觉设计."""
        self.context.current_step = 5
        if self.config.verbose:
            print(f"  [Step 5/7] 视觉设计中...")
        from skills.skill5_visual_design import Skill5VisualDesign
        skill = Skill5VisualDesign()
        skill.analyze(self.context)
        skill.execute(self.context)

    def _run_step6(self):
        """细节全面检查校准."""
        self.context.current_step = 6
        if self.config.verbose:
            print(f"  [Step 6/7] 细节精修中...")

    def _run_step7(self):
        """交付物 + 文档说明."""
        self.context.current_step = 7
        if self.config.verbose:
            print(f"  [Step 7/7] 生成交付文档...")

    def save(self, filepath: str) -> str:
        """导出最终 PPTX 文件."""
        import os
        prs = self.context.pptx_builder
        if prs is None:
            raise RuntimeError("未生成 PPTX，请先调用 run()")
        os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
        prs.save(filepath)
        if self.config.verbose:
            print(f"💾 已保存至: {filepath}")
        return filepath
