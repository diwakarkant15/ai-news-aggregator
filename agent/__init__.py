"""
AI Agent Engine Package

This package contains the AI/LLM processing layer:
- Main AI engine for summarization and analysis
- Tools for news fetching (NewsAPI, RSS, web scraping)
- Prompt templates for LLM interactions
"""

from agent.engine import AIEngine
from agent.tools import NewsAPITool, WebScraperTool, RSSFeedTool

__all__ = [
    "AIEngine",
    "NewsAPITool",
    "WebScraperTool",
    "RSSFeedTool",
]
