"""
Backwards-compatible import wrapper for insight attribution services.
"""

from .attribution.insight_attributor import (
    InsightAttributor,
    attribute_fundamental_insights,
    attribute_technical_insights,
)

__all__ = [
    'InsightAttributor',
    'attribute_fundamental_insights',
    'attribute_technical_insights',
]
