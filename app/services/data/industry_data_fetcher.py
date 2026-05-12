import requests
import os

ALPHA_VANTAGE_API_KEY = os.getenv("ALPHA_VANTAGE_API_KEY")

def get_industry_data(ticker):
    """
    Fetches industry data for a given stock ticker from Alpha Vantage.
    """
    url = f"https://www.alphavantage.co/query?function=OVERVIEW&symbol={ticker}&apikey={ALPHA_VANTAGE_API_KEY}"
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes
        data = response.json()
        if data.get("Sector") and data.get("Industry"):
            return {
                "sector": data["Sector"],
                "industry": data["Industry"]
            }
        else:
            return None
    except requests.exceptions.RequestException as e:
        print(f"Error fetching industry data for {ticker}: {e}")
        return None
