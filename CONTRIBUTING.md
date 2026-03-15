"""
Contributing guidelines for NutriLens
"""

# Contributing to NutriLens

## Getting Started

1. Fork the repository
2. Clone your fork
3. Create a feature branch: `git checkout -b feature/amazing-feature`

## Development Setup

```bash
./setup.sh
docker-compose up -d
```

## Making Changes

1. Follow PEP 8 for Python code
2. Use TypeScript in frontend
3. Write tests for new features
4. Update documentation

## Commit Messages

- Use clear, descriptive commit messages
- Format: `type(scope): description`
  - `feat(ml): add new model`
  - `fix(api): resolve caching issue`
  - `docs: update README`

## Pull Requests

1. Update relevant documentation
2. Add tests for new functionality
3. Ensure all tests pass
4. Request review from maintainers

## Code Style

### Python
```bash
pip install black pylint
black ml/ api/
pylint ml/ api/
```

### TypeScript/React
```bash
npm run lint
npm run format
```

## Testing

All PRs must pass:
- `pytest` - API tests
- `npm run lint` - Frontend linting
- ML model validation

## Questions?

Open an issue or contact the maintainers.
