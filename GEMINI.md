# GEMINI.md

This file provides guidance to Gemini CLI for working in this repository.

@./AGENTS.md

## Installed agent rules

Created by Ballast. Do not edit this section.

### Repository Tool Policy

- Check `.rulesrc.json` `tools` before adding, installing, or running language tooling.
- Configured tools: python=uv.
- For Python commands, prefer `uv run <command>` and `uv add ...` over bare `python`, `pip`, `pytest`, `ruff`, or `mypy` when the command is project-scoped.

Read and follow these rule files in `.gemini/rules/` when they apply:

- `.gemini/rules/common/local-dev-autonomy.md` — Rules for common/local-dev-autonomy
- `.gemini/rules/common/local-dev-badges.md` — Rules for common/local-dev-badges
- `.gemini/rules/common/local-dev-env.md` — Rules for common/local-dev-env
- `.gemini/rules/common/local-dev-license.md` — Rules for common/local-dev-license
- `.gemini/rules/common/docs.md` — Rules for common/docs
- `.gemini/rules/common/cicd.md` — Rules for common/cicd
- `.gemini/rules/common/observability.md` — Rules for common/observability
- `.gemini/rules/common/publishing.md` — Rules for common/publishing
- `.gemini/rules/common/publishing-apps.md` — Rules for common/publishing-apps
- `.gemini/rules/common/publishing-cli.md` — Rules for common/publishing-cli
- `.gemini/rules/common/publishing-libraries.md` — Rules for common/publishing-libraries
- `.gemini/rules/common/publishing-sdks.md` — Rules for common/publishing-sdks
- `.gemini/rules/common/git-hooks.md` — Rules for common/git-hooks
- `.gemini/rules/common/tasks-task-system.md` — Rules for common/tasks-task-system
- `.gemini/rules/common/tasks-todo.md` — Rules for common/tasks-todo
- `.gemini/rules/python/python-linting.md` — Rules for python/linting
- `.gemini/rules/python/python-logging.md` — Rules for python/logging
- `.gemini/rules/python/python-testing.md` — Rules for python/testing

## Installed skills

Created by Ballast. Do not edit this section.

Read and use these skill files in `.gemini/rules/` when they are relevant:

- `.gemini/rules/ballast-audit.md` — audit a Ballast installation for stale, unowned, oversized, and irrelevant rules and skills, and report the narrowest config that still covers the repository
