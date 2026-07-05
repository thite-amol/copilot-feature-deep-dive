.PHONY: help install install-dev test lint run docker-up docker-down docker-build clean

# ── Default target ─────────────────────────────────────────────────────────────
help:
	@echo ""
	@echo "  install       Install runtime dependencies and package"
	@echo "  install-dev   Install all dependencies + pre-commit hooks"
	@echo "  test          Run pytest with coverage"
	@echo "  lint          Run pre-commit (ruff + mypy + file hygiene)"
	@echo "  run           Start the API with hot-reload on :8000"
	@echo "  docker-build  Build the production Docker image"
	@echo "  docker-up     Start the stack with docker compose (SQLite)"
	@echo "  docker-pg     Start the stack with docker compose + Postgres"
	@echo "  docker-down   Stop and remove all compose containers"
	@echo "  clean         Remove all generated cache and artefact files"
	@echo ""

# ── Dependency management ──────────────────────────────────────────────────────
install:
	pip install -r requirements.txt
	pip install -e .

install-dev: install
	pip install -r dev-requirements.txt
	pre-commit install

# ── Quality ────────────────────────────────────────────────────────────────────
test:
	pytest

lint:
	pre-commit run --all-files

# ── Development server ────────────────────────────────────────────────────────
run:
	uvicorn src.main:app --reload --port 8000

# ── Docker ────────────────────────────────────────────────────────────────────
docker-build:
	docker build --target production -t api:latest .

docker-up:
	docker compose up

docker-pg:
	docker compose --profile postgres up

docker-down:
	docker compose down --remove-orphans

# ── Cleanup ───────────────────────────────────────────────────────────────────
clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name ".pytest_cache" -delete
	find . -type d -name ".mypy_cache" -delete
	find . -type d -name ".ruff_cache" -delete
	rm -rf htmlcov coverage.xml .coverage app.db
