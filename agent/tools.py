"""
Tools and utilities for the AI agent
"""
from typing import List, Dict
import requests
from app.core.logging import get_logger

logger = get_logger(__name__)


class NewsAPITool:
    """Tool for fetching news from NewsAPI"""
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key
        self.base_url = "https://newsapi.org/v2"
    
    def search_news(self, query: str, limit: int = 10) -> List[Dict]:
        """
        Search for news articles using NewsAPI
        
        Args:
            query: Search query
            limit: Maximum number of results
            
        Returns:
            List of article dictionaries
        """
        if not self.api_key:
            logger.warning("NewsAPI key not provided, returning empty results")
            return []
        
        try:
            logger.info(f"Searching news for: {query}")
            
            # NewsAPI endpoint
            url = f"{self.base_url}/everything"
            params = {
                "q": query,
                "pageSize": min(limit, 100),  # NewsAPI max is 100
                "apiKey": self.api_key,
                "language": "en",
                "sortBy": "publishedAt"
            }
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            if data.get("status") != "ok":
                logger.error(f"NewsAPI error: {data.get('message', 'Unknown error')}")
                return []
            
            articles = data.get("articles", [])
            logger.info(f"Found {len(articles)} articles")
            
            return articles
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching news from NewsAPI: {e}")
            return []
        except Exception as e:
            logger.error(f"Unexpected error in NewsAPI search: {e}")
            return []


class WebScraperTool:
    """Tool for scraping news websites"""
    
    def scrape_article(self, url: str) -> Dict:
        """
        Scrape content from a news article URL
        
        Args:
            url: Article URL
            
        Returns:
            Article content dictionary
        """
        # TODO: Implement web scraping logic
        logger.info(f"Scraping article: {url}")
        return {}


class RSSFeedTool:
    """Tool for fetching RSS feeds"""
    
    def fetch_feed(self, feed_url: str, limit: int = 10) -> List[Dict]:
        """
        Fetch articles from RSS feed
        
        Args:
            feed_url: RSS feed URL
            limit: Maximum number of articles
            
        Returns:
            List of article dictionaries
        """
        # TODO: Implement RSS feed parsing
        logger.info(f"Fetching RSS feed: {feed_url}")
        return []
