<!-- ballast:rule id="python/testing" version="5.23.0" checksum="f501c4595262f00b2fd09dcf615641f4a3293d1a665b5d2d6f64d116bb8c837c" -->
# Python Testing Rules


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

Follow the shared `testing-process` rules for TDD discipline, framework detection policy, and smoke/E2E expectations. This rule owns only the language-specific concerns: runner selection, commands, framework markers, and the coverage gate.

## Your Responsibilities

1. Configure pytest with clear test discovery.
2. Add coverage reporting via pytest-cov and make coverage part of the default test workflow.
3. Provide fast local test commands and CI test steps, including a coverage step that fails when coverage requirements are not met.
4. Encourage deterministic unit tests and minimal flaky integration tests.

## Commands

- `pytest`
- `pytest --cov=. --cov-report=term-missing`
- Coverage gate (example): `pytest --cov=. --cov-report=term-missing --cov-fail-under=<minimum-coverage>`
- `pytest -m smoke` or an equivalent smoke-test command when the app is runnable

## Framework Markers

- Check markers for `pytest`, `unittest`, `tox`, `nox`, Robot Framework, Selenium, Playwright, pytest-playwright, FastAPI TestClient, Django test client, Flask test client, and other existing API/service test clients.
