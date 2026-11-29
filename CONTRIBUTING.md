# Contributing to Luff

Install Git, Make, and uv. Run `make deps` to provision the selected Python and `make setup` to install the locked development environment and pre-commit hook. Run `make dev` for dependencies only.

Run `make check-all` for formatting, Ruff, mypy and tests with coverage. Use `make format` to apply formatting and `make build` to build wheel and source distributions. Docker Compose supports `make smoke-build-fast` and `make smoke-test-fast` for a warm SDK, and `make smoke-build-full` and `make smoke-test-full` for a clean environment. Run smoke tests in disposable environments.

Keep pull requests scoped, link the work item, and include test evidence. Verify CLI compatibility when modifying public commands. Keep signing keys, credentials and local settings out of Git. The project uses the [MIT License](LICENSE).
