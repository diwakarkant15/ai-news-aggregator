"""
Core configuration and settings

This module provides:
- Application settings and configuration
- Logging setup and utilities
"""

from app.core.config import settings, Settings
from app.core.logging import setup_logging, get_logger

__all__ = [
    "settings",
    "Settings",
    "setup_logging",
    "get_logger",
]
