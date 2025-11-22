.PHONY: help install install-dev dev test test-unit test-functional test-integration test-cov test-watch format lint type-check migrate migration db-upgrade db-downgrade db-reset docker-build docker-up docker-down docker-logs docker-shell docker-clean clean

# Variables
PYTHON := python3
UV := uv
PYTEST := pytest
ALEMBIC := alembic
DOCKER_COMPOSE := docker-compose

# Colors for output
BLUE := \033[0;34m
GREEN := \033[0;32m
RED := \033[0;31m
NC := \033[0m # No Color

help: ## Show this help message
	@echo "$(BLUE)FastAPI Learning Service - Available Commands$(NC)"
	@echo ""
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "$(GREEN)%-20s$(NC) %s\n", $$1, $$2}'

# ================================
# Setup & Installation
# ================================

install: ## Install all dependencies using uv
	@echo "$(BLUE)Installing dependencies with uv...$(NC)"
	$(UV) sync
	@echo "$(GREEN)âœ“ Dependencies installed$(NC)"

install-dev: ## Install dev dependencies
	@echo "$(BLUE)Installing dev dependencies...$(NC)"
	$(UV) sync --extra dev
	@echo "$(GREEN)âœ“ Dev dependencies installed$(NC)"

# ================================
# Development
# ================================

dev: ## Start development server with auto-reload
	@echo "$(BLUE)Starting development server...$(NC)"
	$(UV) run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

format: ## Format code with ruff
	@echo "$(BLUE)Formatting code...$(NC)"
	$(UV) run ruff format app/
	$(UV) run ruff check --fix app/
	@echo "$(GREEN)âœ“ Code formatted$(NC)"

lint: ## Lint code with ruff
	@echo "$(BLUE)Linting code...$(NC)"
	$(UV) run ruff check app/
	@echo "$(GREEN)âœ“ Linting complete$(NC)"

type-check: ## Type check with mypy
	@echo "$(BLUE)Type checking...$(NC)"
	$(UV) run mypy app/ --ignore-missing-imports
	@echo "$(GREEN)âœ“ Type checking complete$(NC)"

# ================================
# Database
# ================================

migrate: ## Run database migrations
	@echo "$(BLUE)Running migrations...$(NC)"
	$(UV) run alembic upgrade head
	@echo "$(GREEN)âœ“ Migrations complete$(NC)"

migration: ## Create a new migration (usage: make migration MSG="your message")
	@echo "$(BLUE)Creating new migration...$(NC)"
	$(UV) run alembic revision --autogenerate -m "$(MSG)"
	@echo "$(GREEN)âœ“ Migration created$(NC)"

db-upgrade: ## Upgrade database to latest version
	@echo "$(BLUE)Upgrading database...$(NC)"
	$(UV) run alembic upgrade head
	@echo "$(GREEN)âœ“ Database upgraded$(NC)"

db-downgrade: ## Downgrade database by one version
	@echo "$(BLUE)Downgrading database...$(NC)"
	$(UV) run alembic downgrade -1
	@echo "$(GREEN)âœ“ Database downgraded$(NC)"

db-reset: ## Reset database (drop all tables and migrate)
	@echo "$(RED)Warning: This will delete all data!$(NC)"
	@read -p "Are you sure? [y/N] " -n 1 -r; \
	echo; \
	if [[ $$REPLY =~ ^[Yy]$$ ]]; then \
		$(UV) run alembic downgrade base; \
		$(UV) run alembic upgrade head; \
		echo "$(GREEN)âœ“ Database reset complete$(NC)"; \
	fi

# ================================
# Testing
# ================================

test: ## Run all tests
	@echo "$(BLUE)Running all tests...$(NC)"
	$(UV) run pytest app/tests/ -v
	@echo "$(GREEN)âœ“ Tests complete$(NC)"

test-unit: ## Run unit tests only
	@echo "$(BLUE)Running unit tests...$(NC)"
	$(UV) run pytest app/tests/unit/ -v -m unit
	@echo "$(GREEN)âœ“ Unit tests complete$(NC)"

test-functional: ## Run functional tests only
	@echo "$(BLUE)Running functional tests...$(NC)"
	$(UV) run pytest app/tests/functional/ -v -m functional
	@echo "$(GREEN)âœ“ Functional tests complete$(NC)"

test-integration: ## Run integration tests only
	@echo "$(BLUE)Running integration tests...$(NC)"
	$(UV) run pytest app/tests/integration/ -v -m integration
	@echo "$(GREEN)âœ“ Integration tests complete$(NC)"

test-cov: ## Run tests with coverage report
	@echo "$(BLUE)Running tests with coverage...$(NC)"
	$(UV) run pytest app/tests/ --cov=app --cov-report=html --cov-report=term
	@echo "$(GREEN)âœ“ Coverage report generated in htmlcov/$(NC)"

test-watch: ## Run tests in watch mode
	@echo "$(BLUE)Running tests in watch mode...$(NC)"
	$(UV) run pytest-watch app/tests/ -v

# ================================
# Docker
# ================================

docker-build: ## Build Docker image
	@echo "$(BLUE)Building Docker image...$(NC)"
	$(DOCKER_COMPOSE) build
	@echo "$(GREEN)âœ“ Docker image built$(NC)"

docker-up: ## Start all services with Docker Compose
	@echo "$(BLUE)Starting Docker services...$(NC)"
	$(DOCKER_COMPOSE) up -d
	@echo "$(GREEN)âœ“ Services started$(NC)"
	@echo "API: http://localhost:8000"
	@echo "Docs: http://localhost:8000/docs"

docker-down: ## Stop all Docker services
	@echo "$(BLUE)Stopping Docker services...$(NC)"
	$(DOCKER_COMPOSE) down
	@echo "$(GREEN)âœ“ Services stopped$(NC)"

docker-logs: ## View Docker logs
	$(DOCKER_COMPOSE) logs -f

docker-shell: ## Open shell in API container
	$(DOCKER_COMPOSE) exec api /bin/sh

docker-clean: ## Remove all containers, volumes, and images
	@echo "$(RED)Warning: This will remove all Docker resources!$(NC)"
	@read -p "Are you sure? [y/N] " -n 1 -r; \
	echo; \
	if [[ $$REPLY =~ ^[Yy]$$ ]]; then \
		$(DOCKER_COMPOSE) down -v --rmi all; \
		echo "$(GREEN)âœ“ Docker resources cleaned$(NC)"; \
	fi

# ================================
# Cleanup
# ================================

clean: ## Clean temporary files and caches
	@echo "$(BLUE)Cleaning temporary files...$(NC)"
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".ruff_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".mypy_cache" -exec rm -rf {} + 2>/dev/null || true
	rm -rf htmlcov/
	rm -f .coverage
	@echo "$(GREEN)âœ“ Cleanup complete$(NC)"
