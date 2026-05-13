import os
from dotenv import load_dotenv

# Load env before importing our app modules
load_dotenv()

from app.services.data.news_fetcher import get_news

print("Testing News API with key:", os.environ.get("NEWS_API_KEY"))
articles = get_news("RELIANCE.NS")
print(f"Found {len(articles)} articles.")
if len(articles) > 0:
    print(f"First article title: {articles[0].get('title')}")
else:
    print("No articles returned. Check if API limit or search query is an issue.")
