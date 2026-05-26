"""Token usage analyzer that estimates costs, detects token-heavy patterns, and optimizes prompts for efficiency"""

from .core import TokenCounter

__all__ = ["TokenCounter"]
__version__ = "1.0.0"
