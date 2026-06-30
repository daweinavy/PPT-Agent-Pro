"""命令行入口."""

import click
from rich.console import Console
from rich.table import Table

from .orchestrator import PPTAgent
from .config import AgentConfig

console = Console()


@click.group()
@click.version_option(version="0.1.0", prog_name="ppt-agent")
def main():
    """PPT-Agent-Pro CLI — 全自动化 PPT 生成工具."""
    pass


@main.command()
@click.argument("topic")
@click.option("--scenario", "-s", default="office_report",
              type=click.Choice(["office_report", "academic_defense",
                                 "course_assignment", "business_plan",
                                 "project_summary", "product_intro",
                                 "job_presentation"]),
              help="场景类型")
@click.option("--pages", "-p", default=15, type=int, help="目标页数")
@click.option("--style", "-t", default="corporate_formal",
              type=click.Choice(["tech_dark", "academic_clean",
                                 "corporate_formal", "creative_playful",
                                 "minimal_bw"]),
              help="视觉风格")
@click.option("--output", "-o", default="./output/presentation.pptx",
              help="输出文件路径")
@click.option("--verbose", "-v", is_flag=True, help="显示详细信息")
def generate(topic, scenario, pages, style, output, verbose):
    """生成 PPT — 输入主题，一键产出成品."""
    config = AgentConfig(
        scenario=scenario,
        page_count=pages,
        style=style,
        verbose=verbose,
    )

    agent = PPTAgent(config=config)

    console.print(f"\n[bold blue]🎯 PPT-Agent-Pro[/bold blue]")
    console.print(f"   主题: {topic}")

    result = agent.run(
        topic=topic,
        scenario=scenario,
        page_count=pages,
        style=style,
    )

    filepath = agent.save(output)
    console.print(f"\n[bold green]✅ 生成完成![/bold green]")
    console.print(f"   📁 {filepath}")


@main.command()
def list_styles():
    """列出所有可用的视觉风格."""
    table = Table(title="可用视觉风格")
    table.add_column("ID", style="cyan")
    table.add_column("名称", style="green")
    table.add_column("特征")

    styles = [
        ("tech_dark", "科技深色", "深蓝底色、霓虹高亮、未来感"),
        ("academic_clean", "学术简约", "纯白底、衬线标题、严谨克制"),
        ("corporate_formal", "企业正式", "深蓝+白、品牌辅助色、商务大气"),
        ("creative_playful", "创意活泼", "暖色系、圆角卡片、青春活力"),
        ("minimal_bw", "极简黑白", "黑白灰、瑞士国际主义、字体排版"),
    ]

    for sid, name, desc in styles:
        table.add_row(sid, name, desc)

    console.print(table)


if __name__ == "__main__":
    main()
