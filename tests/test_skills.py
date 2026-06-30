"""技能模块测试."""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from skills.skill1_topic_analysis import Skill1TopicAnalysis
from skills.skill2_outline_builder import Skill2OutlineBuilder
from skills.skill5_visual_design import Skill5VisualDesign


class MockContext:
    """模拟 Context 对象."""
    def __init__(self, **kwargs):
        self.__dict__.update(kwargs)
        self.params = {}
        self.outline = {}
        self.slide_contents = []
        self.metadata = {}
        self.current_step = 0


def test_skill1_scenario_detection():
    """测试 Skill 1 场景自动识别."""
    skill = Skill1TopicAnalysis()
    ctx = MockContext(
        topic="毕业设计答辩 — 深度学习在图像识别中的应用",
        scenario="office_report",
    )
    result = skill.analyze(ctx)
    assert result.success
    # 应自动检测到 "答辩" 关键词 → academic_defense
    assert result.data["detected_scenario"] == "academic_defense"
    print("✅ test_skill1_scenario_detection 通过")


def test_skill2_outline_template():
    """测试 Skill 2 大纲模板选择."""
    skill = Skill2OutlineBuilder()
    ctx = MockContext(
        topic="测试",
        scenario="academic_defense",
        page_count=15,
    )
    result = skill.execute(ctx)
    assert result.success
    assert len(ctx.outline["sections"]) >= 5
    print("✅ test_skill2_outline_template 通过")


def test_skill5_color_scheme():
    """测试 Skill 5 色彩方案匹配."""
    skill = Skill5VisualDesign()
    ctx = MockContext(style="tech_dark")
    result = skill.analyze(ctx)
    assert result.success
    scheme = result.data["scheme"]
    assert scheme["primary"] == "#1E5BCA"
    assert scheme["background"] == "#0A0A1A"
    print("✅ test_skill5_color_scheme 通过")


if __name__ == "__main__":
    test_skill1_scenario_detection()
    test_skill2_outline_template()
    test_skill5_color_scheme()
    print("\n🎉 所有技能测试通过!")
