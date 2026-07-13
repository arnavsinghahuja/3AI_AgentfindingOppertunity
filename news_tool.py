import os

from dotenv import load_dotenv
from newsapi import NewsApiClient
from crewai.tools import tool

load_dotenv()


@tool("Fetch India News")
def fetch_trending_india_news() -> str:
    """Fetches world news with strict relevance or focus on India."""
    api_key = os.environ.get("NEWS_API_KEY")
    if not api_key:
        return "Error: NEWS_API_KEY is missing from .env"

    newsapi = NewsApiClient(api_key=api_key)
    top_headlines = newsapi.get_everything(
        q="India OR Indian",
        language="en",
        sort_by="publishedAt",
        page_size=10,
    )

    articles = top_headlines.get("articles", [])
    results = []
    for idx, art in enumerate(articles, 1):
        title = art.get("title") or "Untitled"
        source = art.get("source", {}).get("name", "Unknown")
        results.append(f"{idx}. {title} (Source: {source})")

    return "\n".join(results) if results else "No news articles found."
