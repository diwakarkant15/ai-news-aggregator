# AI News Aggregator

An AI-powered news aggregation and summarization service that fetches news from multiple sources and uses generative AI to create intelligent summaries and insights.

## 🚀 Features

- **Multi-Source News Fetching**: Aggregate news from various sources (NewsAPI, RSS feeds, web scraping)
- **AI-Powered Summarization**: Generate concise summaries using LLMs
- **Key Point Extraction**: Automatically identify the most important information
- **RESTful API**: Easy-to-use API endpoints for integration
- **Modular Architecture**: Clean separation between API, services, and AI engine

## 📁 Project Structure

```
ai-news-aggregator/
├── app/                    # Main application package
│   ├── api/               # API routes and endpoints
│   ├── core/              # Configuration and logging
│   ├── models/            # Pydantic schemas
│   └── services/          # Business logic layer
├── agent/                 # AI agent engine
│   ├── prompts/           # LLM prompts
│   ├── engine.py          # Main AI engine
│   └── tools.py           # Agent tools (scrapers, APIs)
├── scripts/               # Standalone scripts
│   └── ingest.py          # Manual news ingestion
├── main.py                # Application entry point
├── pyproject.toml         # Project dependencies
└── .env.example           # Environment variables template
```

## 🛠️ Setup

### Prerequisites

- Python 3.14+
- OpenAI API key (or other LLM provider)
- NewsAPI key (optional)

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd ai-news-aggregator
```

2. Create and activate virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -e .
```

4. Configure environment variables:
```bash
cp .env.example .env
# Edit .env with your API keys
```

## 🚀 Usage

### Running the API Server

```bash
python main.py
```

The API will be available at `http://localhost:8000`

API documentation: `http://localhost:8000/docs`

### API Endpoints

- `GET /api/v1/news?topic=AI&limit=10` - Fetch news articles
- `POST /api/v1/summary?topic=AI&limit=5` - Get AI-generated summary

### Manual News Ingestion

```bash
python scripts/ingest.py AI 10
```

## 🔧 Configuration

Edit `.env` file to configure:

- `OPENAI_API_KEY`: Your OpenAI API key
- `NEWS_API_KEY`: Your NewsAPI key
- `DEBUG`: Enable debug mode
- `LOG_LEVEL`: Logging level (INFO, DEBUG, etc.)

## 📝 Development

### Adding New News Sources

1. Create a new tool in `agent/tools.py`
2. Integrate it in `app/services/news_fetcher.py`

### Customizing AI Prompts

Edit prompts in `agent/prompts/` directory

### Adding New API Endpoints

Add routes in `app/api/routes.py`

## 🧪 Testing

```bash
# TODO: Add testing instructions
pytest
```

## 📄 License

MIT License

## 🤝 Contributing

Contributions welcome! Please open an issue or submit a pull request.
