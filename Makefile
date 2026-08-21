.DEFAULT_GOAL := help

.PHONY: help install sync lock lint format typecheck test cov check clean

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-12s\033[0m %s\n", $$1, $$2}'

install: ## Create the venv and install all dependency groups
	uv sync --all-extras
	uv run pre-commit install

sync: ## Sync the venv with uv.lock
	uv sync --all-extras

lock: ## Refresh uv.lock
	uv lock

lint: ## Run ruff checks
	uv run ruff check .
	uv run ruff format --check .

format: ## Auto-format and auto-fix
	uv run ruff check --fix .
	uv run ruff format .

typecheck: ## Run mypy in strict mode
	uv run mypy

test: ## Run the test suite (skips slow experiments)
	uv run pytest -m "not slow"

cov: ## Run tests with coverage
	uv run pytest --cov --cov-report=term-missing --cov-report=html

check: lint typecheck test ## Run everything CI runs

clean: ## Remove build and cache artifacts
	rm -rf .pytest_cache .ruff_cache .mypy_cache htmlcov .coverage dist build
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
