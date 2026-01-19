"""
EquityLab Data Normalizer & Snapshot Service

A service responsible for normalizing raw stock data and creating clean, 
explainable snapshots for analysis. This is the "source of truth" layer.

Dependencies:
    - pandas: Data manipulation library
"""

import logging
import pandas as pd
from typing import Dict, Optional, Any
from datetime import datetime


# Configure logging
logger = logging.getLogger(__name__)


class DataSnapshot:
    """
    Immutable snapshot of normalized stock data.
    
    This represents the "source of truth" for all analysis operations.
    Contains normalized price data and financial statements.
    """
    
    def __init__(
        self,
        ticker: str,
        fetch_timestamp: datetime,
        price_data: Optional[pd.DataFrame],
        income_statement: Optional[pd.DataFrame],
        balance_sheet: Optional[pd.DataFrame],
        cash_flow: Optional[pd.DataFrame],
        metadata: Dict[str, Any]
    ):
        """
        Initialize a DataSnapshot.
        
        Args:
            ticker (str): Stock ticker symbol
            fetch_timestamp (datetime): When the data was fetched
            price_data (pd.DataFrame): Normalized historical price data
            income_statement (pd.DataFrame): Normalized income statement
            balance_sheet (pd.DataFrame): Normalized balance sheet
            cash_flow (pd.DataFrame): Normalized cash flow statement
            metadata (dict): Additional metadata (currency, exchange, etc.)
        """
        self.ticker = ticker
        self.fetch_timestamp = fetch_timestamp
        self.price_data = price_data
        self.income_statement = income_statement
        self.balance_sheet = balance_sheet
        self.cash_flow = cash_flow
        self.metadata = metadata
        
        logger.info(f"DataSnapshot created for {ticker} at {fetch_timestamp}")
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Convert snapshot to dictionary representation.
        
        Returns:
            Dict[str, Any]: Dictionary representation of the snapshot
        """
        return {
            'ticker': self.ticker,
            'fetch_timestamp': self.fetch_timestamp.isoformat(),
            'has_price_data': self.price_data is not None,
            'has_income_statement': self.income_statement is not None,
            'has_balance_sheet': self.balance_sheet is not None,
            'has_cash_flow': self.cash_flow is not None,
            'metadata': self.metadata
        }
    
    def __repr__(self) -> str:
        """String representation of the snapshot."""
        return f"DataSnapshot(ticker={self.ticker}, timestamp={self.fetch_timestamp})"


class DataNormalizer:
    """
    Service class for normalizing raw stock data.
    
    Takes raw data from DataFetcher and produces clean, standardized
    DataSnapshot objects ready for analysis.
    """
    
    def __init__(self):
        """Initialize the DataNormalizer service."""
        logger.info("DataNormalizer service initialized")
    
    def normalize(self, raw_data: Dict[str, Any]) -> DataSnapshot:
        """
        Normalize raw stock data and create a DataSnapshot.
        
        Args:
            raw_data (Dict[str, Any]): Raw data from DataFetcher
        
        Returns:
            DataSnapshot: Normalized data snapshot
        
        Raises:
            ValueError: If raw_data is invalid or missing required fields
        """
        logger.info(f"Starting normalization for ticker: {raw_data.get('ticker', 'unknown')}")
        
        # Validate input
        if not raw_data or 'ticker' not in raw_data:
            raise ValueError("Invalid raw_data: missing 'ticker' field")
        
        ticker = raw_data['ticker']
        fetch_timestamp = datetime.now()
        
        # Normalize each component
        logger.info(f"Normalizing price data for {ticker}")
        price_data = self._normalize_price_data(raw_data.get('historical_data'))
        
        logger.info(f"Normalizing income statement for {ticker}")
        income_statement = self._normalize_financial_statement(
            raw_data.get('income_statement'),
            'income_statement'
        )
        
        logger.info(f"Normalizing balance sheet for {ticker}")
        balance_sheet = self._normalize_financial_statement(
            raw_data.get('balance_sheet'),
            'balance_sheet'
        )
        
        logger.info(f"Normalizing cash flow for {ticker}")
        cash_flow = self._normalize_financial_statement(
            raw_data.get('cash_flow'),
            'cash_flow'
        )
        
        # Extract metadata
        metadata = self._extract_metadata(raw_data)
        
        # Create snapshot
        snapshot = DataSnapshot(
            ticker=ticker,
            fetch_timestamp=fetch_timestamp,
            price_data=price_data,
            income_statement=income_statement,
            balance_sheet=balance_sheet,
            cash_flow=cash_flow,
            metadata=metadata
        )
        
        logger.info(f"Successfully normalized data for {ticker}")
        return snapshot
    
    def _normalize_price_data(self, raw_price_data: Optional[pd.DataFrame]) -> Optional[pd.DataFrame]:
        """
        Normalize historical price data.
        
        Steps:
        1. Ensure datetime index
        2. Standardize column names (lowercase)
        3. Sort chronologically
        4. Ensure numeric types
        
        Args:
            raw_price_data (pd.DataFrame): Raw price data from DataFetcher
        
        Returns:
            Optional[pd.DataFrame]: Normalized price data or None
        """
        if raw_price_data is None or raw_price_data.empty:
            logger.warning("No price data to normalize")
            return None
        
        try:
            # Create a copy to avoid modifying original
            df = raw_price_data.copy()
            
            # Ensure datetime index
            if not isinstance(df.index, pd.DatetimeIndex):
                logger.info("Converting index to DatetimeIndex")
                df.index = pd.to_datetime(df.index)
            
            # Standardize column names to lowercase
            df.columns = df.columns.str.lower()
            
            # Sort by date chronologically (oldest first)
            df = df.sort_index()
            
            # Ensure numeric types for price columns
            numeric_columns = ['open', 'high', 'low', 'close', 'volume']
            for col in numeric_columns:
                if col in df.columns:
                    df[col] = pd.to_numeric(df[col], errors='coerce')
            
            # Log summary
            logger.info(f"Normalized {len(df)} price records from {df.index[0]} to {df.index[-1]}")
            
            return df
            
        except Exception as e:
            logger.error(f"Error normalizing price data: {str(e)}")
            return None
    
    def _normalize_financial_statement(
        self, 
        raw_statement: Optional[pd.DataFrame],
        statement_type: str
    ) -> Optional[pd.DataFrame]:
        """
        Normalize financial statement data.
        
        Steps:
        1. Transpose if needed (metrics as rows, dates as columns)
        2. Standardize column naming
        3. Ensure numeric types
        4. Handle missing values explicitly (keep as NaN)
        5. Sort columns chronologically
        
        Args:
            raw_statement (pd.DataFrame): Raw financial statement
            statement_type (str): Type of statement (for logging)
        
        Returns:
            Optional[pd.DataFrame]: Normalized statement or None
        """
        if raw_statement is None or raw_statement.empty:
            logger.warning(f"No {statement_type} data to normalize")
            return None
        
        try:
            # Create a copy
            df = raw_statement.copy()
            
            # Determine if transposition is needed
            # yfinance typically returns: rows = metrics, columns = dates
            # We want to keep this format for financial statements
            
            # Convert column names to datetime if they aren't already
            try:
                df.columns = pd.to_datetime(df.columns)
                # Sort columns chronologically (oldest first)
                df = df[sorted(df.columns)]
                logger.info(f"Converted {statement_type} columns to datetime and sorted")
            except Exception as e:
                logger.warning(f"Could not convert {statement_type} columns to datetime: {str(e)}")
            
            # Ensure numeric values
            df = df.apply(pd.to_numeric, errors='coerce')
            
            # Missing values are kept as NaN (explicit handling)
            missing_count = df.isna().sum().sum()
            if missing_count > 0:
                logger.info(f"{statement_type} has {missing_count} missing values (kept as NaN)")
            
            # Log summary
            logger.info(f"Normalized {statement_type}: {len(df)} metrics across {len(df.columns)} periods")
            
            return df
            
        except Exception as e:
            logger.error(f"Error normalizing {statement_type}: {str(e)}")
            return None
    
    def _extract_metadata(self, raw_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Extract metadata from raw data.
        
        Args:
            raw_data (Dict[str, Any]): Raw data from DataFetcher
        
        Returns:
            Dict[str, Any]: Metadata dictionary
        """
        metadata = {}
        
        company_info = raw_data.get('company_info')
        if company_info:
            metadata['company_name'] = company_info.get('name', 'N/A')
            metadata['sector'] = company_info.get('sector', 'N/A')
            metadata['industry'] = company_info.get('industry', 'N/A')
            metadata['currency'] = company_info.get('currency', 'INR')
            metadata['exchange'] = company_info.get('exchange', 'NSE')
            metadata['market_cap'] = company_info.get('market_cap', None)
        
        # Add fetch status from raw data
        metadata['fetch_status'] = raw_data.get('status', 'unknown')
        metadata['fetch_message'] = raw_data.get('message', '')
        
        logger.info(f"Extracted metadata: {metadata.get('company_name', 'N/A')} ({metadata.get('currency', 'INR')})")
        
        return metadata


# Convenience function
def normalize_stock_data(raw_data: Dict[str, Any]) -> DataSnapshot:
    """
    Convenience function to normalize stock data without creating a normalizer instance.
    
    Args:
        raw_data (Dict[str, Any]): Raw data from DataFetcher
    
    Returns:
        DataSnapshot: Normalized data snapshot
    """
    normalizer = DataNormalizer()
    return normalizer.normalize(raw_data)


if __name__ == "__main__":
    # Example usage and testing
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    print("DataNormalizer Service - Test Mode")
    print("=" * 60)
    print("\nThis service requires raw data from DataFetcher.")
    print("Example integration:")
    print("""
    from app.services.data_fetcher import fetch_stock_data
    from app.services.data_normalizer import normalize_stock_data
    
    # Fetch raw data
    raw_data = fetch_stock_data("RELIANCE.NS")
    
    # Normalize it
    snapshot = normalize_stock_data(raw_data)
    
    # Use the snapshot
    print(snapshot.ticker)
    print(snapshot.price_data.head())
    print(snapshot.metadata)
    """)
