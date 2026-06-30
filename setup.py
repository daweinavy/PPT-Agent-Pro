"""PPT-Agent-Pro: 全自动化 PPT 生成 Agent 系统."""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="ppt-agent-pro",
    version="0.1.0",
    description="全自动化 PPT 生成 Agent — 从需求到成品，一键生成",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="PPT-Agent-Pro Contributors",
    url="https://github.com/your-username/PPT-Agent-Pro",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    include_package_data=True,
    install_requires=[
        "python-pptx>=0.6.21",
        "python-docx>=0.8.11",
        "openai>=1.0.0",
        "jinja2>=3.1.2",
        "pillow>=10.0.0",
        "pydantic>=2.0.0",
        "pyyaml>=6.0",
        "rich>=13.0.0",
        "click>=8.1.0",
    ],
    entry_points={
        "console_scripts": [
            "ppt-agent=agent.cli:main",
        ],
    },
    python_requires=">=3.10",
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Office/Business :: Office Suites",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
)
