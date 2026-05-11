"""
Backwards-compatible import wrapper for fundamental analysis services.
"""

from .analysis.fundamental_analyzer import FundamentalAnalyzer, analyze_fundamentals

__all__ = ['FundamentalAnalyzer', 'analyze_fundamentals']
