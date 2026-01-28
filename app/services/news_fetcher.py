"""
News fetching service
"""
from typing import List
from app.models.schemas import NewsArticle
from app.core.logging import get_logger

logger = get_logger(__name__)


class NewsFetcher:
    """Service for fetching news from various sources"""
    
    def __init__(self):
        from app.core.config import settings
        from agent.tools import NewsAPITool
        
        self.news_api = NewsAPITool(api_key=settings.NEWS_API_KEY)
    
    async def fetch_news(self, topic: str, limit: int = 10) -> List[NewsArticle]:
        """
        Fetch news articles on a given topic
        
        Args:
            topic: Topic to search for
            limit: Maximum number of articles
            
        Returns:
            List of NewsArticle objects
        """
        logger.info(f"Fetching news for topic: {topic}, limit: {limit}")
        
        # Fetch from NewsAPI
        raw_articles = self.news_api.search_news(query=topic, limit=limit)
        
        if not raw_articles:
            logger.warning(f"No articles found for topic: {topic}")
            return []
        
        # Convert to NewsArticle objects
        articles = []
        for article_data in raw_articles:
            try:
                article = NewsArticle(
                    title=article_data.get("title", "No title"),
                    url=article_data.get("url", ""),
                    source=article_data.get("source", {}).get("name", "Unknown"),
                    published_at=article_data.get("publishedAt", ""),
                    description=article_data.get("description"),
                    content=article_data.get("content"),
                    author=article_data.get("author")
                )
                articles.append(article)
            except Exception as e:
                logger.warning(f"Failed to parse article: {e}")
                continue
        
        logger.info(f"Successfully fetched {len(articles)} articles")
        return articles
