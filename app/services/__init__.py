"""
Business logic and service layer

This module contains service classes that implement the core business logic:
- News fetching from various sources
- AI processing and summarization
"""

from app.services.news_fetcher import NewsFetcher
from app.services.ai_processor import AIProcessor

__all__ = [
    "NewsFetcher",
    "AIProcessor",
]
