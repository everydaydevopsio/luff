<!-- ballast:rule id="python/publishing/libraries" version="5.23.0" checksum="5cf0d01d9355c394f35a1e11b1f0c63e4c873abc9a256e24f4e2e9c2eaca0cbe" -->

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

# Publishing Libraries Agent

## Goals

- Ship reproducible releases from tagged source, not from an arbitrary branch state.
- Publish TypeScript libraries to npmjs, Python libraries to PyPI, and Go libraries through Git tags and GitHub releases.

Follow the shared publishing release pattern (`publishing` rule) for the bump-and-tag workflow, version and tag rules, concurrency, and per-registry publish guidance. This rule adds only the artifact-specific requirements.

## Library-Specific Requirements

- The workflow-dispatch `release_type` input must be the only manual version selector unless the user explicitly asks for a different release process.
- TypeScript: publish to npmjs, not only GitHub Releases; require typed exports, a clean build step, and tests before publish.
- Python: keep TestPyPI available for dry runs when the maintainer wants a staging path.
- Go: if the repository also ships example binaries, attach them to GitHub Releases, but the module tag stays the source of truth for library consumers.
- Registry credentials or trusted-publishing permissions must be scoped to only the job that needs them.

## When to Apply

- When creating or updating release workflows for reusable libraries published to npmjs or PyPI, or consumed as Go modules from GitHub tags.
- When a repo currently publishes from branch state instead of tagged, validated source.
