"""
Backwards-compatible import wrapper for data fetching services.
"""

from .data.data_fetcher import DataFetcher, fetch_stock_data

__all__ = ['DataFetcher', 'fetch_stock_data']
