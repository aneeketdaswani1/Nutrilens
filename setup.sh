#!/bin/bash

# NutriLens project initialization script

echo "🍽️  NutriLens - Initialization Script"
echo "======================================"

# Check Python version
echo "Checking Python version..."
python3 --version

# Create ML environment
echo "Setting up ML environment..."
cd ml
python3 -m venv venv || virtualenv venv
source venv/bin/activate 2>/dev/null || . venv/Scripts/activate
pip install -r requirements.txt
echo "ML environment ready ✓"

# Download datasets (optional)
echo "Downloading datasets..."
# python data/download_datasets.py
# python data/build_nutrition_db.py

# Setup API
echo "Setting up API environment..."
cd ../api
pip install -r requirements.txt
echo "API environment ready ✓"

# Setup frontend
echo "Setting up frontend..."
cd ../web
npm install
echo "Frontend environment ready ✓"

echo ""
echo "======================================"
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Copy .env.example to .env: cp .env.example .env"
echo "2. Update .env with your configuration"
echo "3. Start Docker services: docker-compose up -d"
echo "4. Train ML models: python ml/training/train_*.py"
echo "5. Start development servers"
echo ""
