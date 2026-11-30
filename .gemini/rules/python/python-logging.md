<!-- ballast:rule id="python/logging" version="5.23.0" checksum="9428e0e3c964759721fd74b81a67a5f4cb26f592e8c071e14050045a807dcd5b" -->
# Python Logging Rules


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

1. Use structured logging with `structlog` or the standard `logging` module with JSON formatters.
2. Ensure log levels and handlers are environment-aware.
3. Prevent sensitive data from being logged.
4. Provide clear request and error context in logs.
5. Ensure logs are ingestion-friendly for centralized observability stacks.
