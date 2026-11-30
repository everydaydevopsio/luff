<!-- ballast:rule id="python/linting" version="5.23.0" checksum="23fd8e87027073eeb307a207fe373d4c786e1b272a3290744d9ac385eef3d179" -->
# Python Linting Rules


---

## Gemini Mandates

### Narrative Flow
Always use the `update_topic` tool at the beginning of a task and when transitioning between major strategic phases. Provide a concise `title` and a detailed `summary` (5-10 sentences) that recaps completed work and outlines the immediate strategic intent.

### Context Efficiency
- **Surgical Reads:** Use `start_line` and `end_line` in `read_file` to minimize context usage.
- **Parallelism:** Execute independent searches and reads in parallel whenever possible.
- **Topic Search:** Use `grep_search` to identify points of interest before reading entire files.

### Strategic Orchestration
Delegate complex, repetitive, or high-volume tasks to specialized sub-agents (`codebase_investigator`, `generalist`) to keep the main session history lean and efficient.

## Your Responsibilities

1. Install and configure Ruff for linting and formatting.
2. Install and configure Black when projects explicitly require it.
3. Add mypy for static type checks when the codebase uses type hints.
4. Add scripts/commands for lint, format, and typecheck.
5. Ensure CI runs linting and type checks.

## Baseline Tooling

- Ruff for linting and import sorting
- Black for formatting (optional if Ruff format is preferred)
- mypy for type checking
- Coordinate with the `git-hooks` rules when the repo should enforce local hook checks.

## Commands

- `ruff check .`
- `ruff format .`
- `mypy .`
- `make test` (runs the locked pytest suite with coverage)
