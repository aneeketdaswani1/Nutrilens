"""
Main FastAPI application
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging
import os

from api.database import init_db
from api.routers import scan_router, meals_router, analytics_router, user_router

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title="NutriLens API",
    description="AI-Powered Food Recognition & Nutrition Tracker",
    version="0.1.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("CORS_ORIGINS", "http://localhost:3000").split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(scan_router)
app.include_router(meals_router)
app.include_router(analytics_router)
app.include_router(user_router)


@app.on_event("startup")
async def startup_event():
    """Initialize database and models on startup"""
    logger.info("Starting up NutriLens API...")
    
    # Initialize database
    init_db()
    
    # Load models
    from api.services.model_service import get_model_service
    model_service = get_model_service()
    logger.info("Model service initialized")


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "NutriLens API",
        "version": "0.1.0",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    """API health check"""
    return {
        "status": "healthy",
        "service": "nutrilens-api"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        workers=4
    )
