import requests
import os

NEWS_API_KEY = os.getenv("NEWS_API_KEY")

def get_news(query):
    """
    Fetches news articles for a given query from NewsAPI.org.
    """
    url = f"https://newsapi.org/v2/everything?q={query}&apiKey={NEWS_API_KEY}"
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes
        data = response.json()
        return data.get("articles", [])
    except requests.exceptions.RequestException as e:
        print(f"Error fetching news for {query}: {e}")
        return []
