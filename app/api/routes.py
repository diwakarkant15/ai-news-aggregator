"""
API route definitions
"""
from fastapi import APIRouter, HTTPException
from typing import List
from app.models.schemas import NewsArticle, NewsSummary
from app.services.news_fetcher import NewsFetcher
from app.services.ai_processor import AIProcessor

router = APIRouter()


@router.get("/")
async def root():
    """Health check endpoint"""
    return {"status": "ok", "message": "AI News Aggregator API"}


@router.get("/news", response_model=List[NewsArticle])
async def get_news(topic: str = "AI", limit: int = 10):
    """
    Fetch latest news articles on a given topic
    
    Args:
        topic: News topic to search for
        limit: Maximum number of articles to return
    """
    try:
        fetcher = NewsFetcher()
        articles = await fetcher.fetch_news(topic=topic, limit=limit)
        return articles
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/summary", response_model=NewsSummary)
async def summarize_news(topic: str = "AI", limit: int = 5):
    """
    Fetch and summarize news articles using AI
    
    Args:
        topic: News topic to search for
        limit: Maximum number of articles to summarize
    """
    try:
        fetcher = NewsFetcher()
        processor = AIProcessor()
        
        articles = await fetcher.fetch_news(topic=topic, limit=limit)
        summary = await processor.summarize_articles(articles)
        
        return summary
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
