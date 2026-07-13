import os

from dotenv import load_dotenv
from googleapiclient.discovery import build
from crewai.tools import tool

load_dotenv()


@tool("Fetch YouTube Trends")
def fetch_top_trending_videos() -> str:
    """Fetches the top 10 trending videos globally from YouTube."""
    api_key = os.environ.get("YOUTUBE_API_KEY")
    if not api_key:
        return "Error: YOUTUBE_API_KEY is missing from .env"

    youtube = build("youtube", "v3", developerKey=api_key)
    request = youtube.videos().list(
        part="snippet,statistics",
        chart="mostPopular",
        regionCode="US",
        maxResults=10,
    )
    response = request.execute()

    results = []
    for idx, item in enumerate(response.get("items", []), 1):
        title = item["snippet"]["title"]
        channel = item["snippet"]["channelTitle"]
        views = item["statistics"].get("viewCount", "N/A")
        results.append(f"{idx}. {title} by {channel} (Views: {views})")

    return "\n".join(results) if results else "No trending videos found."
