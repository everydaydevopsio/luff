<!-- ballast:rule id="python/local-dev/license" version="5.23.0" checksum="908d396f5458507caee35dd53ff2c91590d80d8374485cf46e2d98610139819a" -->
# Local Development: License Setup

Ensure proper license configuration (LICENSE file, package.json, README reference). Default: MIT. Overridable in AGENTS.md or CLAUDE.md.

---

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

When setting up or working on projects, ensure proper license configuration for legal clarity and reuse.

## Default Behavior

**If no license is specified**, use the **MIT License**. Projects can override this in `AGENTS.md` or `CLAUDE.md` with a `## License` section naming an SPDX identifier (e.g. `Apache-2.0`, `ISC`, `BSD-3-Clause`); when both files define one, prefer `AGENTS.md`.

## Your Responsibilities

1. **`LICENSE` file**: create it when missing, using the license from project docs or MIT by default. Use the standard license text verbatim, filling in only its year and copyright-holder placeholders (e.g. from `package.json` author, or a placeholder).
2. **`package.json`**: ensure the `license` field is set to the SPDX identifier; add it when missing.
3. **`README.md`**: end with a License section referencing the file, e.g. `MIT License - see [LICENSE](LICENSE) file for details.`

## Implementation Order

1. Check `AGENTS.md` and `CLAUDE.md` for a license override; otherwise use MIT.
2. Create `LICENSE` if missing.
3. Add or fix the `package.json` `license` field.
4. Add the README License section if missing.

## When to Apply

- When creating a new project, or when `LICENSE`, the `package.json` `license` field, or the README license reference is missing.
