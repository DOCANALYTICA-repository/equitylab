import requests
import os
import logging

logger = logging.getLogger(__name__)

ALPHA_VANTAGE_API_KEY = os.getenv("ALPHA_VANTAGE_API_KEY")

def get_industry_data(ticker):
    """
    Fetches industry data for a given stock ticker from Alpha Vantage.
    """
    if not ALPHA_VANTAGE_API_KEY:
        logger.error("ALPHA_VANTAGE_API_KEY not set. Industry data fetch skipped.")
        return None

    url = f"https://www.alphavantage.co/query?function=OVERVIEW&symbol={ticker}&apikey={ALPHA_VANTAGE_API_KEY}"
    logger.info(f"Fetching industry data for {ticker} from URL: {url}")
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes
        data = response.json()

        logger.info(f"Raw API response for {ticker}: {data}")

        if data.get("Sector") and data.get("Industry"):
            logger.info(f"Successfully fetched sector and industry for {ticker}.")
            return {
                "sector": data["Sector"],
                "industry": data["Industry"]
            }
        else:
            logger.warning(f"Sector or Industry not found in Alpha Vantage response for {ticker}. Response: {data}")
            return None
    except requests.exceptions.RequestException as e:
        logger.error(f"Error fetching industry data for {ticker}: {e}")
        return None
