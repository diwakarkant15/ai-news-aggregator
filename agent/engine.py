"""
AI Engine for news processing and summarization
"""
from typing import List
from app.core.config import settings
from app.core.logging import get_logger
from openai import AsyncOpenAI

logger = get_logger(__name__)


class AIEngine:
    """Main AI engine for processing news content"""
    
    def __init__(self):
        self.api_key = settings.OPENAI_API_KEY
        self.client = None
        
        if self.api_key:
            self.client = AsyncOpenAI(api_key=self.api_key)
            logger.info("AI Engine initialized with OpenAI")
        else:
            logger.warning("AI Engine initialized without OpenAI API key")
    
    async def summarize(self, article_texts: List[str]) -> str:
        """
        Generate a comprehensive summary from multiple articles
        
        Args:
            article_texts: List of article text content
            
        Returns:
            Summarized text
        """
        logger.info(f"Generating summary for {len(article_texts)} articles")
        
        if not self.client:
            logger.warning("OpenAI client not initialized, returning placeholder")
            return f"Summary generation requires OpenAI API key. Found {len(article_texts)} articles."
        
        try:
            # Import prompts
            from agent.prompts.summarization import SUMMARIZATION_SYSTEM_PROMPT, SUMMARIZATION_USER_PROMPT
            
            # Combine articles
            combined_articles = "\n\n---\n\n".join(article_texts[:10])  # Limit to 10 articles
            user_prompt = SUMMARIZATION_USER_PROMPT.format(articles=combined_articles)
            
            # Call OpenAI
            response = await self.client.chat.completions.create(
                model="gpt-4o-mini",  # Cost-effective model
                messages=[
                    {"role": "system", "content": SUMMARIZATION_SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7,
                max_tokens=500
            )
            
            summary = response.choices[0].message.content
            logger.info("Summary generated successfully")
            return summary
            
        except Exception as e:
            logger.error(f"Error generating summary: {e}")
            return f"Error generating summary: {str(e)}"
    
    async def extract_key_points(self, article_texts: List[str]) -> List[str]:
        """
        Extract key points from articles
        
        Args:
            article_texts: List of article text content
            
        Returns:
            List of key points
        """
        logger.info(f"Extracting key points from {len(article_texts)} articles")
        
        if not self.client:
            logger.warning("OpenAI client not initialized, returning placeholder")
            return ["OpenAI API key required for key point extraction"]
        
        try:
            # Import prompts
            from agent.prompts.summarization import KEY_POINTS_PROMPT
            
            # Combine articles
            combined_articles = "\n\n---\n\n".join(article_texts[:10])
            user_prompt = KEY_POINTS_PROMPT.format(articles=combined_articles)
            
            # Call OpenAI
            response = await self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are an expert at extracting key information from news articles."},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.5,
                max_tokens=300
            )
            
            # Parse response into list
            content = response.choices[0].message.content
            key_points = [line.strip("- ").strip() for line in content.split("\n") if line.strip()]
            
            logger.info(f"Extracted {len(key_points)} key points")
            return key_points[:5]  # Return top 5
            
        except Exception as e:
            logger.error(f"Error extracting key points: {e}")
            return [f"Error: {str(e)}"]
    
    async def analyze_sentiment(self, text: str) -> dict:
        """
        Analyze sentiment of text
        
        Args:
            text: Text to analyze
            
        Returns:
            Sentiment analysis results
        """
        if not self.client:
            return {"sentiment": "neutral", "confidence": 0.0, "note": "API key required"}
        
        try:
            response = await self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "Analyze the sentiment of the following text. Respond with only: positive, negative, or neutral."},
                    {"role": "user", "content": text[:1000]}  # Limit text length
                ],
                temperature=0.3,
                max_tokens=10
            )
            
            sentiment = response.choices[0].message.content.strip().lower()
            return {
                "sentiment": sentiment,
                "confidence": 0.85
            }
        except Exception as e:
            logger.error(f"Error analyzing sentiment: {e}")
            return {
                "sentiment": "error",
                "confidence": 0.0,
                "error": str(e)
            }
