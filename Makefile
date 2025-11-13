.PHONY: help install dev run docker-build docker-up docker-down docker-logs format lint clean test

help:
	@echo "ChatKit Demo API - Available commands:"
	@echo ""
	@echo "  make install      - Install dependencies using uv"
	@echo "  make dev          - Install development dependencies"
	@echo "  make run          - Run the application locally"
	@echo "  make docker-build - Build Docker image"
	@echo "  make docker-up    - Start Docker containers"
	@echo "  make docker-down  - Stop Docker containers"
	@echo "  make docker-logs  - View Docker logs"
	@echo "  make format       - Format code with ruff"
	@echo "  make lint         - Lint code with ruff"
	@echo "  make clean        - Remove build artifacts"
	@echo "  make test         - Run tests"

install:
	uv sync

dev:
	uv sync --dev

run:
	uv run uvicorn app.main:app --reload

docker-build:
	docker-compose build

docker-up:
	docker-compose up -d

docker-down:
	docker-compose down

docker-logs:
	docker-compose logs -f

format:
	ruff format .

lint:
	ruff check .

lint-fix:
	ruff check --fix .

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
	rm -rf .pytest_cache .ruff_cache htmlcov .coverage

test:
	pytest -v
