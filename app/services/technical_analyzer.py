"""
Backwards-compatible import wrapper for technical analysis services.
"""

from .analysis.technical_analyzer import TechnicalAnalyzer, analyze_technical

__all__ = ['TechnicalAnalyzer', 'analyze_technical']
