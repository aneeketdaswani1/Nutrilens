# NutriLens - Testing Guide

## Running Tests

### API Tests
```bash
cd api
pip install pytest pytest-asyncio httpx
pytest ../test_api.py -v
```

### ML Tests
```bash
cd ml
pytest test_models.py -v
```

## Test Coverage

- API endpoints and routing
- Database operations
- ML model inference
- Authentication and validation
- Error handling
- Caching functionality

## Continuous Integration

Add to GitHub Actions or similar CI/CD system:

```yaml
name: Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: 3.11
      - run: pip install -r requirements.txt
      - run: pytest
```
