"""
API Routers module initialization
"""
from api.routers import (
    scan_router,
    meals_router,
    analytics_router,
    user_router,
)

__all__ = [
    "scan_router",
    "meals_router",
    "analytics_router",
    "user_router",
]
