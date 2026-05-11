"""
Services package initialization for EquityLab.

Expose the canonical service API from the package root while keeping
backwards-compatible import paths available via thin wrapper modules.
"""

from .data import DataFetcher, DataSnapshot, fetch_stock_data, normalize_stock_data
from .analysis import (
    FundamentalAnalyzer,
    TechnicalAnalyzer,
    SignalAligner,
    IndustryAnalyzer,
    analyze_fundamentals,
    analyze_technical,
    align_signals,
    analyze_industry,
    classify_industry_company_attribution,
)
from .attribution import (
    InsightAttributor,
    CurrentAffairsContextEngine,
    QuizGenerator,
    attribute_fundamental_insights,
    attribute_technical_insights,
    get_current_affairs_context,
)
from .utils import TeachingRewriter

__all__ = [
    'DataFetcher',
    'DataSnapshot',
    'fetch_stock_data',
    'normalize_stock_data',
    'FundamentalAnalyzer',
    'TechnicalAnalyzer',
    'SignalAligner',
    'IndustryAnalyzer',
    'analyze_fundamentals',
    'analyze_technical',
    'align_signals',
    'analyze_industry',
    'classify_industry_company_attribution',
    'InsightAttributor',
    'CurrentAffairsContextEngine',
    'QuizGenerator',
    'attribute_fundamental_insights',
    'attribute_technical_insights',
    'get_current_affairs_context',
    'TeachingRewriter',
]
