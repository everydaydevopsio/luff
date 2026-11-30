<!-- ballast:rule id="python/publishing/sdks" version="5.23.0" checksum="634299dc692eae45c3f4ea0982747aecdd679d0002e828c36468f9d4a5130b1f" -->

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

# Publishing SDKs Agent

## Goals

- Publish SDKs with clear API-version compatibility and stable semantic versioning.
- Publish TypeScript SDKs to npmjs, Python SDKs to PyPI, and Go SDKs through GitHub tags and releases.

Follow the shared publishing release pattern (`publishing` rule) for the bump-and-tag workflow, version and tag rules, concurrency, and per-registry publish guidance. This rule adds only the artifact-specific requirements.

## SDK-Specific Requirements

- Match generated package metadata to the computed release version before creating the tag.
- For generated SDKs, check generation reproducibly in CI and fail the release if generated output is stale relative to the source API description.
- Document the upstream API or schema version the SDK targets; keep examples and generated docs in sync with the released package.
- Avoid breaking renames or regenerated surface changes without a semver-major release; record deprecations before removal.
- Changelogs must describe both API compatibility and package-level changes.

## When to Apply

- When a repository publishes reusable API clients, generated clients, or framework SDKs.
- When code generation is part of the release path.
