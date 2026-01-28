"""
AI processing service for news summarization
"""
from typing import List
from app.models.schemas import NewsArticle, NewsSummary
from app.core.logging import get_logger
from agent.engine import AIEngine

logger = get_logger(__name__)


class AIProcessor:
    """Service for AI-powered news processing"""
    
    def __init__(self):
        self.ai_engine = AIEngine()
    
    async def summarize_articles(self, articles: List[NewsArticle]) -> NewsSummary:
        """
        Summarize a list of news articles using AI
        
        Args:
            articles: List of NewsArticle objects
            
        Returns:
            NewsSummary object with aggregated insights
        """
        logger.info(f"Summarizing {len(articles)} articles")
        
        # Prepare article texts for summarization
        article_texts = [
            f"Title: {article.title}\nSource: {article.source}\nContent: {article.description}"
            for article in articles
        ]
        
        # Use AI engine to generate summary
        summary_text = await self.ai_engine.summarize(article_texts)
        key_points = await self.ai_engine.extract_key_points(article_texts)
        
        return NewsSummary(
            topic=articles[0].title.split()[-1] if articles else "General",
            summary=summary_text,
            key_points=key_points,
            article_count=len(articles),
            sources=[article.source for article in articles]
        )
