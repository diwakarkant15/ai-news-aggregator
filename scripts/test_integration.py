"""
Test script for real news fetching and AI summarization
"""
import asyncio
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.services.news_fetcher import NewsFetcher
from app.services.ai_processor import AIProcessor
from app.core.logging import setup_logging, get_logger

logger = get_logger(__name__)


async def test_news_fetching():
    """Test NewsAPI integration"""
    print("\n" + "="*60)
    print("Testing NewsAPI Integration")
    print("="*60)
    
    fetcher = NewsFetcher()
    articles = await fetcher.fetch_news(topic="Artificial Intelligence", limit=3)
    
    print(f"\n✓ Fetched {len(articles)} articles\n")
    
    for i, article in enumerate(articles, 1):
        print(f"{i}. {article.title}")
        print(f"   Source: {article.source}")
        print(f"   URL: {article.url}")
        print(f"   Published: {article.published_at}")
        if article.description:
            print(f"   Description: {article.description[:100]}...")
        print()
    
    return articles


async def test_ai_summarization(articles):
    """Test OpenAI integration"""
    print("\n" + "="*60)
    print("Testing OpenAI Summarization")
    print("="*60)
    
    if not articles:
        print("⚠ No articles to summarize")
        return
    
    processor = AIProcessor()
    summary = await processor.summarize_articles(articles)
    
    print(f"\n✓ Generated summary from {summary.article_count} articles\n")
    print(f"Topic: {summary.topic}")
    print(f"\nSummary:\n{summary.summary}\n")
    print(f"Key Points:")
    for i, point in enumerate(summary.key_points, 1):
        print(f"  {i}. {point}")
    print(f"\nSources: {', '.join(set(summary.sources))}")
    print()


async def main():
    """Run all tests"""
    setup_logging()
    
    print("\n🚀 AI News Aggregator - Integration Test")
    print("="*60)
    
    try:
        # Test 1: News Fetching
        articles = await test_news_fetching()
        
        # Test 2: AI Summarization
        await test_ai_summarization(articles)
        
        print("\n" + "="*60)
        print("✅ All tests completed successfully!")
        print("="*60 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error during testing: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(main())
