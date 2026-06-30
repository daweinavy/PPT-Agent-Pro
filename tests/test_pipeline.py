"""流水线引擎测试."""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from pipeline.pipeline import Pipeline, PipelineStep


def test_pipeline_creation():
    """测试流水线创建."""
    p = Pipeline(name="test")
    assert p.name == "test"
    assert len(p.steps) == 0
    print("✅ test_pipeline_creation 通过")


def test_add_step():
    """测试添加步骤."""
    p = Pipeline("test")
    step = PipelineStep(step_id=1, name="需求分析", description="第一步")
    p.add_step(step)
    assert len(p.steps) == 1
    assert p.get_step(1) == step
    print("✅ test_add_step 通过")


def test_pipeline_summary():
    """测试流水线摘要."""
    p = Pipeline("test")
    p.add_step(PipelineStep(1, "Step1", "第一步"))
    p.add_step(PipelineStep(2, "Step2", "第二步"))
    summary = p.summary()
    assert "test" in summary
    assert "2 steps" in summary
    print("✅ test_pipeline_summary 通过")


def test_validators():
    """测试校验工具."""
    from utils.validators import validate_outline

    # 空大纲
    ok, errors = validate_outline({})
    assert not ok
    print(f"✅ test_validators 通过 (空大纲检测: {errors})")

    # 合法大纲
    ok, errors = validate_outline({
        "sections": [
            {"type": "cover", "title": "封面"},
            {"type": "section", "title": "内容"},
            {"type": "ending", "title": "结尾"},
        ]
    })
    assert ok
    print("✅ test_validators 通过 (合法大纲)")


if __name__ == "__main__":
    test_pipeline_creation()
    test_add_step()
    test_pipeline_summary()
    test_validators()
    print("\n🎉 所有测试通过!")
