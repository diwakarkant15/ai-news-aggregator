"""
AI News Aggregator - Application Package

This package contains the main application logic including:
- API routes and endpoints
- Core configuration and logging
- Data models and schemas
- Service layer for business logic
"""

__version__ = "0.1.0"

# Import core components for easier access
from app.core.config import settings
from app.core.logging import setup_logging, get_logger

__all__ = [
    "settings",
    "setup_logging",
    "get_logger",
    "__version__",
]
