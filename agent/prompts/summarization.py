"""
Prompts for news summarization tasks
"""

SUMMARIZATION_SYSTEM_PROMPT = """
You are an expert news analyst and summarizer. Your task is to:
1. Read multiple news articles on a given topic
2. Identify the most important information and trends
3. Create a concise, informative summary
4. Maintain objectivity and factual accuracy
5. Highlight key developments and insights

Always cite sources when making specific claims.
"""

SUMMARIZATION_USER_PROMPT = """
Please analyze the following news articles and provide a comprehensive summary:

{articles}

Generate a summary that:
- Captures the main themes and developments
- Identifies key facts and figures
- Notes different perspectives if present
- Is clear and concise (2-3 paragraphs)
"""

KEY_POINTS_PROMPT = """
Based on the following articles, extract 3-5 key points that represent the most important information:

{articles}

Format each key point as a single, clear sentence.
"""
