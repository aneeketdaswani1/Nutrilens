"""
Development & Production scripts
"""

# Quick start commands
```bash
# Development setup
./setup.sh

# Build Docker images
docker-compose build

# Start services
docker-compose up -d

# Train ML models (GPU recommended)
cd ml
python training/train_detector.py
python training/train_classifier.py
python training/train_portion_estimator.py
python training/train_nutrition_mapper.py

# Run API
cd api
pip install -r requirements.txt
uvicorn main:app --reload

# Run frontend
cd web
npm install
npm run dev
```

## Database Setup

```bash
# Initialize database
docker exec nutrilens-api python -m alembic upgrade head

# Or manually:
docker exec -it nutrilens-api bash
python -c "from api.database import init_db; init_db()"
```

## Testing

```bash
# Test ML pipeline
python ml/inference/pipeline.py

# Test API endpoints
curl http://localhost:8000/health

# Test frontend
http://localhost:3000
```
