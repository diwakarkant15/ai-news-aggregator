"""
Pydantic schemas for data validation
"""
from pydantic import BaseModel, HttpUrl
from typing import List, Optional
from datetime import datetime


class NewsArticle(BaseModel):
    """Schema for a news article"""
    title: str
    url: str
    source: str
    published_at: str
    description: Optional[str] = None
    content: Optional[str] = None
    author: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "title": "AI Breakthrough in 2026",
                "url": "https://example.com/article",
                "source": "Tech News",
                "published_at": "2026-01-28T00:00:00Z",
                "description": "A major breakthrough in AI technology...",
                "content": "Full article content here...",
                "author": "John Doe"
            }
        }


class NewsSummary(BaseModel):
    """Schema for AI-generated news summary"""
    topic: str
    summary: str
    key_points: List[str]
    article_count: int
    sources: List[str]
    generated_at: str = datetime.now().isoformat()
    
    class Config:
        json_schema_extra = {
            "example": {
                "topic": "AI",
                "summary": "Recent developments in AI show...",
                "key_points": [
                    "Major breakthrough in LLMs",
                    "New regulations proposed",
                    "Industry adoption increasing"
                ],
                "article_count": 5,
                "sources": ["Tech News", "AI Weekly"],
                "generated_at": "2026-01-28T00:00:00Z"
            }
        }
