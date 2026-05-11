"""
Backwards-compatible import wrapper for industry analysis services.
"""

from .analysis.industry_analyzer import IndustryAnalyzer, analyze_industry

__all__ = ['IndustryAnalyzer', 'analyze_industry']
