"""
Data models and schemas

This module contains Pydantic models for data validation and serialization.
"""

from app.models.schemas import NewsArticle, NewsSummary

__all__ = [
    "NewsArticle",
    "NewsSummary",
]
