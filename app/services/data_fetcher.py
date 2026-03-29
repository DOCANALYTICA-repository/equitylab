"""
EquityLab Data Fetcher Service

A reusable service for fetching raw stock data for Indian equities using Yahoo Finance.
This is a pure data ingestion layer - no calculations or analysis are performed here.

Dependencies:
    - yfinance: Yahoo Finance API wrapper
    - pandas: Data manipulation library
"""

import logging
import yfinance as yf
import pandas as pd
from typing import Dict, Optional, Any
from datetime import datetime, timedelta

from app.extensions import cache


# Configure logging
logger = logging.getLogger(__name__)


class DataFetcher:
    """
    Service class for fetching stock data from Yahoo Finance.
    
    This class provides methods to retrieve historical price data,
    company information, and financial statements for Indian equities.
    """
    
    def __init__(self):
        """Initialize the DataFetcher service."""
        logger.info("DataFetcher service initialized")
    
    def fetch_stock_data(self, ticker: str) -> Dict[str, Any]:
        """
        Fetch comprehensive stock data for a given ticker.
        
        Args:
            ticker (str): Stock ticker symbol (e.g., 'RELIANCE.NS')
        
        Returns:
            Dict[str, Any]: Dictionary containing:
                - 'ticker': The ticker symbol
                - 'company_info': Basic company information
                - 'historical_data': Historical price data (5 years)
                - 'income_statement': Income statement data
                - 'balance_sheet': Balance sheet data
                - 'cash_flow': Cash flow statement data
                - 'status': 'success' or 'error'
                - 'message': Status message
        """
        logger.info(f"Starting data fetch for ticker: {ticker}")
        
        result = {
            'ticker': ticker,
            'company_info': None,
            'historical_data': None,
            'income_statement': None,
            'balance_sheet': None,
            'cash_flow': None,
            'status': 'error',
            'message': ''
        }
        
        try:
            # Create yfinance Ticker object
            stock = yf.Ticker(ticker)
            
            # Fetch company information
            logger.info(f"Fetching company information for {ticker}")
            company_info = self._fetch_company_info(stock, ticker)
            result['company_info'] = company_info
            
            # Fetch historical price data (last 5 years)
            logger.info(f"Fetching historical price data for {ticker}")
            historical_data = self._fetch_historical_data(stock, ticker)
            result['historical_data'] = historical_data
            
            # Fetch financial statements
            logger.info(f"Fetching financial statements for {ticker}")
            income_statement = self._fetch_income_statement(stock, ticker)
            balance_sheet = self._fetch_balance_sheet(stock, ticker)
            cash_flow = self._fetch_cash_flow(stock, ticker)
            
            result['income_statement'] = income_statement
            result['balance_sheet'] = balance_sheet
            result['cash_flow'] = cash_flow
            
            # Check if we got meaningful data
            if historical_data is None or historical_data.empty:
                logger.warning(f"No historical data found for {ticker}")
                result['status'] = 'error'
                result['message'] = f"No data found for ticker {ticker}. Please verify the ticker symbol."
            else:
                result['status'] = 'success'
                result['message'] = f"Successfully fetched data for {ticker}"
                logger.info(f"Successfully fetched all data for {ticker}")
            
        except Exception as e:
            error_msg = f"Error fetching data for {ticker}: {str(e)}"
            logger.error(error_msg)
            result['status'] = 'error'
            result['message'] = error_msg
        
        return result
    
    def _fetch_company_info(self, stock: yf.Ticker, ticker: str) -> Optional[Dict[str, Any]]:
        """
        Fetch basic company information.
        
        Args:
            stock (yf.Ticker): yfinance Ticker object
            ticker (str): Stock ticker symbol
        
        Returns:
            Optional[Dict[str, Any]]: Company information or None if unavailable
        """
        try:
            info = stock.info
            
            # Extract key company information
            company_data = {
                'name': info.get('longName', info.get('shortName', ticker)),
                'sector': info.get('sector', 'N/A'),
                'industry': info.get('industry', 'N/A'),
                'market_cap': info.get('marketCap', None),
                'currency': info.get('currency', 'INR'),
                'exchange': info.get('exchange', 'NSE'),
                'website': info.get('website', 'N/A'),
                'description': info.get('longBusinessSummary', 'N/A')
            }
            
            logger.info(f"Successfully fetched company info for {ticker}")
            return company_data
            
        except Exception as e:
            logger.warning(f"Could not fetch company info for {ticker}: {str(e)}")
            return None
    
    def _fetch_historical_data(self, stock: yf.Ticker, ticker: str) -> Optional[pd.DataFrame]:
        """
        Fetch historical price data for the last 5 years.
        
        Args:
            stock (yf.Ticker): yfinance Ticker object
            ticker (str): Stock ticker symbol
        
        Returns:
            Optional[pd.DataFrame]: Historical price data or None if unavailable
        """
        try:
            # Calculate date range (5 years)
            end_date = datetime.now()
            start_date = end_date - timedelta(days=5*365)
            
            # Fetch historical data
            hist_data = stock.history(
                start=start_date,
                end=end_date,
                interval='1d'
            )
            
            if not hist_data.empty:
                logger.info(f"Successfully fetched {len(hist_data)} days of historical data for {ticker}")
                return hist_data
            else:
                logger.warning(f"No historical data available for {ticker}")
                return None
                
        except Exception as e:
            logger.warning(f"Could not fetch historical data for {ticker}: {str(e)}")
            return None
    
    def _fetch_income_statement(self, stock: yf.Ticker, ticker: str) -> Optional[pd.DataFrame]:
        """
        Fetch income statement data.
        
        Args:
            stock (yf.Ticker): yfinance Ticker object
            ticker (str): Stock ticker symbol
        
        Returns:
            Optional[pd.DataFrame]: Income statement data or None if unavailable
        """
        try:
            income_stmt = stock.financials
            
            if income_stmt is not None and not income_stmt.empty:
                logger.info(f"Successfully fetched income statement for {ticker}")
                return income_stmt
            else:
                logger.warning(f"No income statement data available for {ticker}")
                return None
                
        except Exception as e:
            logger.warning(f"Could not fetch income statement for {ticker}: {str(e)}")
            return None
    
    def _fetch_balance_sheet(self, stock: yf.Ticker, ticker: str) -> Optional[pd.DataFrame]:
        """
        Fetch balance sheet data.
        
        Args:
            stock (yf.Ticker): yfinance Ticker object
            ticker (str): Stock ticker symbol
        
        Returns:
            Optional[pd.DataFrame]: Balance sheet data or None if unavailable
        """
        try:
            balance_sheet = stock.balance_sheet
            
            if balance_sheet is not None and not balance_sheet.empty:
                logger.info(f"Successfully fetched balance sheet for {ticker}")
                return balance_sheet
            else:
                logger.warning(f"No balance sheet data available for {ticker}")
                return None
                
        except Exception as e:
            logger.warning(f"Could not fetch balance sheet for {ticker}: {str(e)}")
            return None
    
    def _fetch_cash_flow(self, stock: yf.Ticker, ticker: str) -> Optional[pd.DataFrame]:
        """
        Fetch cash flow statement data.
        
        Args:
            stock (yf.Ticker): yfinance Ticker object
            ticker (str): Stock ticker symbol
        
        Returns:
            Optional[pd.DataFrame]: Cash flow data or None if unavailable
        """
        try:
            cash_flow = stock.cashflow
            
            if cash_flow is not None and not cash_flow.empty:
                logger.info(f"Successfully fetched cash flow statement for {ticker}")
                return cash_flow
            else:
                logger.warning(f"No cash flow data available for {ticker}")
                return None
                
        except Exception as e:
            logger.warning(f"Could not fetch cash flow for {ticker}: {str(e)}")
            return None


# Convenience function for quick access
@cache.memoize(timeout=3600)
def fetch_stock_data(ticker: str) -> Dict[str, Any]:
    """
    Convenience function to fetch stock data without creating a DataFetcher instance.
    Cached via Redis for 1 hour to prevent Yahoo Finance API rate limits and speed up response times.
    
    Args:
        ticker (str): Stock ticker symbol (e.g., 'RELIANCE.NS')
    
    Returns:
        Dict[str, Any]: Dictionary containing fetched stock data
    """
    fetcher = DataFetcher()
    return fetcher.fetch_stock_data(ticker)


if __name__ == "__main__":
    # Example usage
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    # Test with RELIANCE.NS
    print("Testing DataFetcher with RELIANCE.NS...")
    result = fetch_stock_data("RELIANCE.NS")
    
    print(f"\nStatus: {result['status']}")
    print(f"Message: {result['message']}")
    
    if result['company_info']:
        print(f"\nCompany: {result['company_info']['name']}")
        print(f"Sector: {result['company_info']['sector']}")
        print(f"Industry: {result['company_info']['industry']}")
    
    if result['historical_data'] is not None:
        print(f"\nHistorical Data: {len(result['historical_data'])} records")
        print(f"Date range: {result['historical_data'].index[0]} to {result['historical_data'].index[-1]}")
