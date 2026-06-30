#!/usr/bin/env python3
"""PPT-Agent-Pro 完整演示脚本.

运行: python examples/demo.py
"""

import sys
import os

# 添加 src 到 path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from agent.orchestrator import PPTAgent
from agent.config import AgentConfig


def main():
    """运行完整演示流程."""

    print("=" * 60)
    print("  🎯 PPT-Agent-Pro 演示")
    print("  全自动化 PPT 生成 Agent")
    print("=" * 60)
    print()

    # ─── 演示 1: 学术答辩场景 ───
    print("📚 演示 1: 学术答辩场景")
    print("-" * 40)

    config = AgentConfig(
        scenario="academic_defense",
        page_count=15,
        style="academic_clean",
        verbose=True,
    )

    agent = PPTAgent(config=config)
    result = agent.run(
        topic="深度学习在医学图像分割中的研究与应用",
        scenario="academic_defense",
        page_count=15,
        style="academic_clean",
    )

    print(f"  大纲章节数: {len(result.outline.get('sections', []))}")
    print(f"  参数确认: {result.params.get('confirmed', False)}")
    print()

    # ─── 演示 2: 企业汇报场景 ───
    print("🏢 演示 2: 企业汇报场景")
    print("-" * 40)

    config2 = AgentConfig(
        scenario="office_report",
        page_count=20,
        style="corporate_formal",
        verbose=True,
    )

    agent2 = PPTAgent(config=config2)
    result2 = agent2.run(
        topic="2025年Q2季度产品研发进展汇报",
        scenario="office_report",
        page_count=20,
        style="corporate_formal",
    )

    print(f"  大纲章节数: {len(result2.outline.get('sections', []))}")
    print(f"  风格配色: {result2.metadata.get('color_scheme', {}).get('primary', 'N/A')}")
    print()

    # ─── 演示 3: 展示可用风格 ───
    print("🎨 可用风格主题预览")
    print("-" * 40)

    from skills.skill5_visual_design import Skill5VisualDesign
    designer = Skill5VisualDesign()
    for style_name, scheme in designer.COLOR_SCHEMES.items():
        primary = scheme["primary"]
        bg = scheme["background"]
        text = scheme["text"]
        print(f"  {style_name:20s}  主色: {primary}  背景: {bg}  文字: {text}")

    print()
    print("=" * 60)
    print("  ✅ 演示完成!")
    print("  💡 提示: 运行 'ppt-agent generate \"你的主题\"' 开始生成")
    print("=" * 60)


if __name__ == "__main__":
    main()
