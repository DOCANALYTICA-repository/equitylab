import logging
from app.services.data.data_fetcher import fetch_stock_data

logger = logging.getLogger(__name__)

def get_industry_data(ticker):
    """
    Fetches industry data for a given stock ticker using yfinance.
    """
    logger.info(f"Fetching industry data for {ticker} using yfinance")
    try:
        data = fetch_stock_data(ticker)
        
        company_info = data.get("company_info", {})
        if company_info and company_info.get("sector") and company_info.get("industry"):
            sector = company_info.get("sector")
            industry = company_info.get("industry")
            
            # yfinance returns 'N/A' when it doesn't have the info
            if sector != 'N/A' and industry != 'N/A':
                logger.info(f"Successfully fetched sector ({sector}) and industry ({industry}) for {ticker}.")
                return {
                    "sector": sector,
                    "industry": industry
                }
        
        logger.warning(f"Sector or Industry not found in yfinance response for {ticker}.")
        return None
    except Exception as e:
        logger.error(f"Error fetching industry data for {ticker}: {e}")
        return None
