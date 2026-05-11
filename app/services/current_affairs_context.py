"""
Backwards-compatible import wrapper for current affairs context services.
"""

from .attribution.current_affairs_context import CurrentAffairsContextEngine, get_current_affairs_context

__all__ = ['CurrentAffairsContextEngine', 'get_current_affairs_context']
