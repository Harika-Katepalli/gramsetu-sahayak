"""Services package for AI guidance and cyber fraud analysis."""

from .ai_service import ask_assistant, get_ai_mode
from .scam_analyzer import analyze_scam_message

__all__ = ["ask_assistant", "get_ai_mode", "analyze_scam_message"]
