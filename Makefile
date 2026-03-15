"""
Makefile for common development tasks
"""
.PHONY: help install setup dev stop clean lint test docs

help:
	@echo "NutriLens - Available commands:"
	@echo "  make setup      - Initialize project"
	@echo "  make install    - Install dependencies"
	@echo "  make dev        - Start development servers"
	@echo "  make stop       - Stop all services"
	@echo "  make clean      - Clean generated files"
	@echo "  make lint       - Run linters"
	@echo "  make test       - Run tests"
	@echo "  make train      - Train ML models"
	@echo "  make docker     - Build and run with Docker"

setup:
	@echo "Setting up NutriLens..."
	@chmod +x setup.sh
	@./setup.sh

install:
	@echo "Installing dependencies..."
	cd ml && pip install -r requirements.txt
	cd api && pip install -r requirements.txt
	cd web && npm install

dev:
	@echo "Starting development servers..."
	@echo "API: uvicorn api.main:app --reload"
	@echo "Web: npm run dev"
	@echo "Start each in a separate terminal"

stop:
	@docker-compose down

clean:
	@echo "Cleaning up..."
	@find . -type f -name "*.pyc" -delete
	@find . -type d -name "__pycache__" -delete
	@rm -rf .pytest_cache
	@rm -rf ml/venv api/venv
	@rm -rf web/node_modules .next

lint:
	@echo "Running linters..."
	@cd api && pylint *.py
	@cd web && npm run lint

test:
	@echo "Running tests..."
	@pytest test_api.py -v

train:
	@echo "Training ML models..."
	@cd ml && python training/train_detector.py
	@cd ml && python training/train_classifier.py
	@cd ml && python training/train_portion_estimator.py
	@cd ml && python training/train_nutrition_mapper.py

docker:
	@echo "Building Docker images..."
	@docker-compose build
	@echo "Starting services..."
	@docker-compose up -d
	@echo "Access: http://localhost:3000"
