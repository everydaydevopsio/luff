.PHONY: help build format-check deps setup check-deps install dev test lint type-check format check-all clean smoke-build-fast smoke-build-full smoke-test-fast smoke-test-full

help:
	@echo "Available commands:"
	@echo "  deps               - Install Python using uv (run once per machine)"
	@echo "  setup              - Set up the full dev environment (run after deps)"
	@echo "  check-deps         - Check that required tools are installed"
	@echo "  install            - Install package (production)"
	@echo "  dev                - Install package in development mode"
	@echo "  test               - Run tests with coverage"
	@echo "  lint               - Run ruff linter"
	@echo "  type-check         - Run mypy type checker"
	@echo "  format             - Format code with black"
	@echo "  build              - Build wheel and sdist"
	@echo "  check-all          - Run all quality checks (lint, type-check, test)"
	@echo "  smoke-build-fast   - Build image for fast smoke test"
	@echo "  smoke-build-full   - Build image for full smoke test"
	@echo "  smoke-test-fast    - Run fast smoke test (warm SDK)"
	@echo "  smoke-test-full    - Run full E2E smoke test (clean environment)"
	@echo "  clean              - Remove build artifacts and caches"

UV ?= uv

deps:
	@command -v git >/dev/null
	@command -v $(UV) >/dev/null || (echo 'Install uv from https://docs.astral.sh/uv/getting-started/installation/' && exit 1)
	$(UV) python install

check-deps:
	@command -v git >/dev/null
	@$(UV) --version

setup: dev
	$(UV) run --locked --extra dev pre-commit install

install:
	$(UV) sync --locked

dev:
	$(UV) sync --locked --extra dev

test:
	$(UV) run --locked --extra dev pytest

lint:
	$(UV) run --locked --extra dev ruff check .

type-check:
	$(UV) run --locked --extra dev mypy .

format:
	$(UV) run --locked --extra dev black .

format-check:
	$(UV) run --locked --extra dev black --check --diff .

build:
	$(UV) build

check-all: format-check lint type-check test

smoke-build-fast:
	docker compose -f docker-compose.smoke-fast-build.yaml build

smoke-build-full:
	docker compose -f docker-compose.smoke-full.yaml build

smoke-test-fast:
	docker compose -f docker-compose.smoke-fast.yaml up smoke-test-fast --exit-code-from smoke-test-fast

smoke-test-full:
	docker compose -f docker-compose.smoke-full.yaml up smoke-test-full --exit-code-from smoke-test-full

clean:
	rm -rf build/ dist/ *.egg-info .pytest_cache .ruff_cache .mypy_cache htmlcov coverage.xml
	find . -type d -name "__pycache__" -exec rm -rf {} +
