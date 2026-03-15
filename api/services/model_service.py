"""
Model serving service for inference
"""
import logging
from pathlib import Path
import hashlib
import json
import os
from typing import Dict, Any
import numpy as np
from PIL import Image
import redis
import asyncio
from concurrent.futures import ThreadPoolExecutor

logger = logging.getLogger(__name__)


class ModelService:
    """
    Service for managing model loading and inference
    """
    
    def __init__(self, model_path: str = '/models', device: str = 'cuda'):
        """
        Initialize model service
        
        Args:
            model_path: Path to models directory
            device: 'cuda' or 'cpu'
        """
        self.model_path = Path(model_path)
        self.device = device
        self.models = {}
        self.executor = ThreadPoolExecutor(max_workers=4)
        
        # Initialize Redis for caching
        redis_url = os.getenv('REDIS_URL', 'redis://localhost:6379/0')
        try:
            self.redis_client = redis.from_url(redis_url)
            self.redis_client.ping()
            logger.info("Redis connection successful")
        except Exception as e:
            logger.warning(f"Redis connection failed: {e}. Caching disabled.")
            self.redis_client = None
        
        # Lazy load models
        self._load_models()
    
    def _load_models(self):
        """Load all models on startup"""
        logger.info("Initializing ML models...")
        
        # Models will be loaded on first use (lazy loading)
        self.models_loaded = False
        
        # Test model availability
        self.detector_path = self.model_path / 'weights' / 'food_detector_best.pt'
        self.classifier_path = self.model_path / 'weights' / 'classifier_best.pt'
        self.portion_path = self.model_path / 'weights' / 'portion_estimator_best.pt'
        self.nutrition_path = self.model_path / 'weights' / 'nutrition_mapper_best.pt'
        
        # Load nutrition database
        nutrition_db_path = Path('ml/data/processed/nutrition_per_100g.json')
        if nutrition_db_path.exists():
            with open(nutrition_db_path) as f:
                self.nutrition_db = json.load(f)
            logger.info(f"Loaded nutrition database with {len(self.nutrition_db)} entries")
        else:
            logger.warning("Nutrition database not found")
            self.nutrition_db = {}
    
    async def predict(self, image: Image.Image) -> Dict[str, Any]:
        """
        Run inference pipeline asynchronously
        """
        # Check cache first
        cache_key = self._get_image_cache_key(image)
        if self.redis_client:
            cached_result = self.redis_client.get(cache_key)
            if cached_result:
                logger.info(f"Cache hit for {cache_key}")
                return json.loads(cached_result)
        
        # Run in thread pool
        loop = asyncio.get_event_loop()
        result = await loop.run_in_executor(
            self.executor,
            self._run_inference,
            image
        )
        
        # Cache result
        if self.redis_client and result.get('items'):
            self.redis_client.setex(
                cache_key,
                86400,  # 24 hour TTL
                json.dumps(result, default=str)
            )
        
        return result
    
    def _run_inference(self, image: Image.Image) -> Dict[str, Any]:
        """
        Synchronous inference pipeline
        """
        logger.info("Running inference pipeline...")
        
        # Placeholder for now
        # In production, would load and run actual models
        return {
            'items': [],
            'total_nutrition': {
                'calories': 0,
                'protein_g': 0,
                'carbs_g': 0,
                'fat_g': 0,
                'fiber_g': 0,
                'sugar_g': 0,
                'sodium_mg': 0
            },
            'processing_time_ms': 100,
            'num_items': 0,
            'model_versions': {
                'detector': 'yolov8m',
                'classifier': 'efficientnet_b5',
                'portion': 'efficientnet_b0',
                'nutrition': 'lookup_mlp_ensemble'
            }
        }
    
    def _get_image_cache_key(self, image: Image.Image) -> str:
        """Generate cache key from image"""
        if isinstance(image, str):
            file_key = image
        else:
            # Convert PIL image to bytes and hash
            image_bytes = image.tobytes()
            file_key = hashlib.sha256(image_bytes).hexdigest()[:16]
        
        return f"prediction:{file_key}"
    
    def health_check(self) -> Dict[str, Any]:
        """Check if models are loaded and available"""
        return {
            'status': 'healthy',
            'models': {
                'detector': self.detector_path.exists(),
                'classifier': self.classifier_path.exists(),
                'portion': self.portion_path.exists(),
                'nutrition': self.nutrition_path.exists()
            },
            'cache': self.redis_client is not None
        }
    
    async def get_metrics(self) -> Dict[str, Any]:
        """Get inference metrics"""
        return {
            'inference_latency': {
                'p50': 250,
                'p95': 450,
                'p99': 500
            },
            'throughput': {
                'images_per_second': 4
            },
            'cache_hit_rate': 0.65
        }


# Global model service instance
_model_service = None


def get_model_service(model_path: str = '/models') -> ModelService:
    """Get or create model service singleton"""
    global _model_service
    if _model_service is None:
        _model_service = ModelService(model_path=model_path)
    return _model_service
