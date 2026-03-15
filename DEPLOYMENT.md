"""
Deployment guide for NutriLens
"""

# Production Deployment Guide

## Prerequisites
- Docker & Docker Compose
- PostgreSQL 13+
- Redis 6+
- NVIDIA GPU (recommended, optional for CPU)
- AWS account (for S3 image storage, optional)

## Environment Setup

1. Copy and configure environment:
```bash
cp .env.example .env
# Edit .env with production values
```

2. Generate JWT secret:
```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

## Database Initialization

```bash
# Run migrations
alembic upgrade head

# Seed initial data
python scripts/seed_db.py
```

## Model Deployment

1. Train models (or download pre-trained):
```bash
# Training takes 1-2 weeks on GPU
python ml/training/train_detector.py
python ml/training/train_classifier.py
python ml/training/train_portion_estimator.py
python ml/training/train_nutrition_mapper.py
```

2. Export to ONNX for production:
Models are automatically exported during training.

## Docker Deployment

```bash
# Build images
docker-compose build

# Start services
docker-compose up -d

# Check logs
docker-compose logs -f api
docker-compose logs -f web
```

## Scaling Considerations

1. **API Scaling**: Run multiple API workers
```yaml
# docker-compose.yml
api:
  deploy:
    replicas: 3
```

2. **Database**: Use PostgreSQL replication
3. **Load Balancing**: Add nginx reverse proxy
4. **Caching**: Redis for predictions and sessions
5. **CDN**: Cloudflare for static assets

## Monitoring & Logging

- API: Structured logs with structlog
- Database: PostgreSQL logs
- Models: Weights & Biases (wandb) for training
- Infrastructure: Prometheus + Grafana

## Security Checklist

- [ ] JWT secret key is unique per environment
- [ ] API CORS properly configured
- [ ] Database connections use SSL
- [ ] Secrets stored in `.env` (not in code)
- [ ] API rate limiting enabled
- [ ] HTTPS enabled in production

## Performance Optimization

- ONNX Runtime for faster inference
- Redis caching for predictions
- Batch inference when possible
- GPU inference recommended (4GB+ VRAM)
- Async request handling

##Stripe Integration

1. Set up Stripe account
2. Configure webhook endpoint
3. Add STRIPE_SECRET_KEY and STRIPE_PUBLISHABLE_KEY to .env
4. Implement payment processing in API
