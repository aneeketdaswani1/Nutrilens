# NutriLens - AI-Powered Food Recognition & Nutrition Tracker

An intelligent application that uses computer vision and machine learning to scan food photos, identify items, estimate portions, and provide detailed nutritional information.

## Features

- **YOLOv8 Food Detection**: Localizes food items in images using bounding boxes
- **EfficientNet Classification**: Identifies 101+ food classes with high accuracy
- **Portion Estimation**: Estimates food weight in grams using deep learning
- **Nutrition Mapping**: Provides detailed nutritional breakdown based on USDA data
- **Full-Stack App**: FastAPI backend + Next.js frontend
- **User Dashboard**: Track meals, analytics, and nutrition trends
- **Stripe Integration**: Subscription-based monetization ($9-$29/month)

## Tech Stack

### ML Pipeline
- PyTorch, YOLOv8, EfficientNet-B5
- USDA FoodData Central database
- Weights & Biases for experiment tracking

### Backend
- FastAPI + SQLAlchemy + PostgreSQL
- Redis caching
- ONNX Runtime for optimized inference

### Frontend
- Next.js 14+ with App Router
- TypeScript
- TailwindCSS

### Infrastructure
- Docker & Docker Compose
- PostgreSQL database
- Redis cache

## Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- Docker & Docker Compose
- GPU recommended (NVIDIA CUDA)

### Setup

1. Clone the repository
2. Copy `.env.example` to `.env` and fill in values
3. Start services:
```bash
docker-compose up -d
```

4. Run ML training (first time only):
```bash
cd ml
python training/train_detector.py
python training/train_classifier.py
python training/train_portion_estimator.py
python training/train_nutrition_mapper.py
```

5. Start API server:
```bash
cd api
uvicorn main:app --reload
```

6. Start frontend:
```bash
cd web
npm install
npm run dev
```

Visit `http://localhost:3000` to access the app.

## Project Structure

```
/nutrilens
  /ml                 # ML training and inference
    /data            # Datasets and preprocessing
    /models          # Model architectures
    /training        # Training scripts
    /inference       # Inference pipeline
    /configs         # YAML configurations
  /api                # FastAPI backend
    /routers         # API endpoints
    /services        # Business logic and model serving
    /schemas         # Pydantic models
  /web                # Next.js frontend
    /app             # App Router pages
    /components      # React components
    /lib             # Utilities and helpers
  /shared             # Shared types and constants
```

## API Endpoints

### Scanning
- `POST /api/v1/scan` - Upload image for food recognition

### Meal Logging
- `POST /api/v1/meals` - Save meal to log
- `GET /api/v1/meals` - Retrieve meal history
- `DELETE /api/v1/meals/{id}` - Delete meal

### Analytics
- `GET /api/v1/analytics/daily` - Daily nutrition totals
- `GET /api/v1/analytics/weekly` - Weekly aggregated data
- `GET /api/v1/analytics/trends` - Historical trends

### User
- `GET /api/v1/user/goals` - Get nutrition targets
- `PUT /api/v1/user/goals` - Update nutrition targets

### Feedback
- `POST /api/v1/feedback` - Correct predictions for model improvement

## Model Performance Targets

- **Detection**: mAP@50 > 0.85
- **Classification**: Top-1 Accuracy > 0.92
- **Portion Estimation**: MAE < 30g, MAPE < 20%
- **Inference Latency**: < 500ms (GPU), < 2s (CPU)

## Monetization

- **Free Tier**: 50 scans/month
- **Pro**: $9/month, 500 scans/month
- **Enterprise**: $29/month, unlimited scans

## Contributing

See CONTRIBUTING.md for development guidelines.

## License

MIT License - see LICENSE file for details.
