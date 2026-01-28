"""
Standalone script for manual news ingestion
"""
import asyncio
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.services.news_fetcher import NewsFetcher
from app.core.logging import setup_logging, get_logger

logger = get_logger(__name__)


async def ingest_news(topic: str = "AI", limit: int = 10):
    """
    Manually fetch and display news articles
    
    Args:
        topic: Topic to search for
        limit: Number of articles to fetch
    """
    setup_logging()
    logger.info(f"Starting news ingestion for topic: {topic}")
    
    fetcher = NewsFetcher()
    articles = await fetcher.fetch_news(topic=topic, limit=limit)
    
    logger.info(f"Fetched {len(articles)} articles")
    
    for i, article in enumerate(articles, 1):
        print(f"\n{i}. {article.title}")
        print(f"   Source: {article.source}")
        print(f"   URL: {article.url}")
        print(f"   Published: {article.published_at}")
        if article.description:
            print(f"   Description: {article.description[:100]}...")


if __name__ == "__main__":
    topic = sys.argv[1] if len(sys.argv) > 1 else "AI"
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    
    asyncio.run(ingest_news(topic=topic, limit=limit))
