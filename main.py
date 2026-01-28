"""
AI News Aggregator - Main Application Entry Point
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from app.core.config import settings
from app.core.logging import setup_logging
from app.api.routes import router

# Setup logging
setup_logging()

# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="AI-powered news aggregation and summarization service"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(router, prefix="/api/v1")


@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Welcome to AI News Aggregator",
        "version": settings.APP_VERSION,
        "documentation": "http://127.0.0.1:8000/docs",
        "available_endpoints": {
            "health_check": "/api/v1/",
            "fetch_news": "/api/v1/news?topic=AI&limit=10",
            "summarize_news": "/api/v1/summary?topic=AI&limit=5"
        },
        "usage_examples": {
            "get_news": "GET /api/v1/news?topic=AI&limit=10",
            "get_summary": "POST /api/v1/summary?topic=AI&limit=5"
        }
    }


def main():
    """Run the application"""
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=settings.DEBUG
    )


if __name__ == "__main__":
    main()
