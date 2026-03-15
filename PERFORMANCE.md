"""
Performance optimization guide
"""

# NutriLens Performance Guide

## ML Model Optimization

### 1. ONNX Export
- All models automatically exported to ONNX format
- Reduces inference latency by 30-50%
- ~2-3x faster than PyTorch on CPU

### 2. Quantization
```python
# INT8 quantization (WIP)
from onnxruntime.quantization import quantize_dynamic
quantize_dynamic(model_path, output_path)
```

### 3. Batching
- Model service batches concurrent requests
- Throughput: 4-8 images/sec on GPU
- Use batch size 8-16 for optimal performance

## API Optimization

### 1. Caching
- Redis caches predictions (24h TTL)
- Cache hit rate target: 65%+
- Key: SHA256(image_bytes)[:16]

### 2. Connection Pooling
```python
# SQLAlchemy pool settings
pool_size=20
max_overflow=40
```

### 3. Async Processing
- All I/O operations are async
- Request queue handles concurrent scans
- Thread pool for image preprocessing

## Frontend Optimization

### 1. Code Splitting
- Automatic with Next.js
- Route-based chunking

### 2. Image Optimization
- Next.js Image component
- Responsive sizing

### 3. Caching
- Service Worker for offline support
- HTTP headers for browser caching

## Monitoring

### Metrics to Track
- Inference latency p50/p95/p99
- Cache hit rate
- Model accuracy on new data
- API response times
- Database query times

### Tools
- Weights & Biases (ML training)
- Prometheus (infrastructure)
- New Relic (APM)

## Scaling

### Horizontal
- Multiple API workers
- Load balancing with nginx
- PostgreSQL replication

### Vertical
- GPU upgrade for faster inference
- Increase Redis memory
- Database optimization (indexes)

## Bottlenecks

### Common Issues
1. GPU VRAM exhaustion → Reduce batch size or use CPU
2. Database locks → Add connection pooling
3. Image preprocessing → Move to background tasks

### Solutions
- Monitor resource usage continuously
- Use profiling tools (cProfile, py-spy)
- Batch similar requests together
