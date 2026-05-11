"""
Backwards-compatible import wrapper for the teaching rewriter.
"""

from .utils.teaching_rewriter import (
    AUTHORITATIVE_PATTERNS,
    PREDICTIVE_PATTERNS,
    PROHIBITED_PHRASES,
    TeachingRewriter,
    get_teaching_rewriter,
    rewrite_for_teaching,
)

__all__ = [
    'AUTHORITATIVE_PATTERNS',
    'PREDICTIVE_PATTERNS',
    'PROHIBITED_PHRASES',
    'TeachingRewriter',
    'get_teaching_rewriter',
    'rewrite_for_teaching',
]
