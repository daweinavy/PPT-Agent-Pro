"""工具模块."""

from .pptx_builder import PPTXBuilder
from .validators import validate_config, validate_outline

__all__ = ["PPTXBuilder", "validate_config", "validate_outline"]
