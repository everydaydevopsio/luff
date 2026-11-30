# Repository Guidelines

## Project Structure & Module Organization
- Core package code lives in `flutter_setup/`.
- CLI entrypoint: `flutter_setup/cli.py` (`luff` and compatibility `flutter-setup` console scripts).
- Functional modules are split by concern: `config_manager.py`, `prerequisites.py`, `flutter_manager.py`, `project_creator.py`, `bootstrap.py`, and orchestration in `core.py`.
- Tests live in `tests/` and follow per-module coverage (for example, `tests/test_cli.py`, `tests/test_bootstrap.py`).
- Planning and design docs live at repository root (`README.md`, `ARCHITECTURE.md`, `ROADMAP.md`, `PRD.md`).

## Build, Test, and Development Commands
- Install for development: `make setup`
- Run CLI locally: `uv run --locked luff --help`
- Run tests: `uv run pytest`
- Run tests with coverage report: `uv run pytest --cov=flutter_setup --cov-report=term-missing`
- Format code: `uv run black .`
- Lint: `uv run ruff check .`
- Type check: `uv run mypy .`
- Optional pre-commit gate: `uv run pre-commit run --all-files`

## Coding Style & Naming Conventions
- Python 3.12+ with 4-space indentation and type hints.
- Formatting is enforced by Black (`line-length = 88`).
- Linting uses Ruff; keep imports and control flow lint-clean.
- `mypy` runs in strict mode; new code should include precise types and avoid implicit `Any`.
- Naming: modules/functions in `snake_case`, classes in `PascalCase`, constants in `UPPER_SNAKE_CASE`.

## Testing Guidelines
- Framework: `pytest` with `pytest-cov`.
- Test discovery is configured for `tests/test_*.py`, classes `Test*`, and functions `test_*`.
- Add or update tests for each behavior change; prefer module-aligned test files (for example, changes in `flutter_setup/config.py` should include updates in `tests/test_config.py`).

## Commit & Pull Request Guidelines
- Follow the repository’s existing style: short, imperative, descriptive subjects (for example, `Add tests for bootstrap flow`, `Fix CLI config override behavior`).
- Keep commits focused; avoid mixing refactors and feature changes.
- PRs should include:
  - concise summary of behavior changes,
  - linked issue (if applicable),
  - test evidence (`uv run pytest`, plus lint/type checks),
  - CLI output snippets when user-facing behavior changes.
- CI runs Black check, Ruff, mypy, and pytest coverage on pull requests and `main`; ensure all checks pass before merge.

## Installed agent rules

Created by Ballast. Do not edit this section.

### Repository Tool Policy

- Check `.rulesrc.json` `tools` before adding, installing, or running language tooling.
- Configured tools: python=uv.
- For Python commands, prefer `uv run <command>` and `uv add ...` over bare `python`, `pip`, `pytest`, `ruff`, or `mypy` when the command is project-scoped.

Read and follow these rule files in `.codex/rules/` when they apply:

- `.codex/rules/common/local-dev-autonomy.md` — Rules for common/local-dev-autonomy
- `.codex/rules/common/local-dev-badges.md` — Rules for common/local-dev-badges
- `.codex/rules/common/local-dev-env.md` — Rules for common/local-dev-env
- `.codex/rules/common/local-dev-license.md` — Rules for common/local-dev-license
- `.codex/rules/common/docs.md` — Rules for common/docs
- `.codex/rules/common/cicd.md` — Rules for common/cicd
- `.codex/rules/common/observability.md` — Rules for common/observability
- `.codex/rules/common/publishing.md` — Rules for common/publishing
- `.codex/rules/common/publishing-apps.md` — Rules for common/publishing-apps
- `.codex/rules/common/publishing-cli.md` — Rules for common/publishing-cli
- `.codex/rules/common/publishing-libraries.md` — Rules for common/publishing-libraries
- `.codex/rules/common/publishing-sdks.md` — Rules for common/publishing-sdks
- `.codex/rules/common/git-hooks.md` — Rules for common/git-hooks
- `.codex/rules/common/tasks-task-system.md` — Rules for common/tasks-task-system
- `.codex/rules/common/tasks-todo.md` — Rules for common/tasks-todo
- `.codex/rules/python/python-linting.md` — Rules for python/linting
- `.codex/rules/python/python-logging.md` — Rules for python/logging
- `.codex/rules/python/python-testing.md` — Rules for python/testing

## Installed skills

Created by Ballast. Do not edit this section.

Read and use these skill files in `.codex/skills/` when they are relevant:

- `.codex/skills/ballast-audit/SKILL.md` — audit a Ballast installation for stale, unowned, oversized, and irrelevant rules and skills, and report the narrowest config that still covers the repository
