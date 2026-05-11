"""
Backwards-compatible import wrapper for signal alignment services.
"""

from .analysis.signal_aligner import SignalAligner, align_signals

__all__ = ['SignalAligner', 'align_signals']
