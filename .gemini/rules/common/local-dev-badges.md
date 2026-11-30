<!-- ballast:rule id="python/local-dev/badges" version="5.23.0" checksum="136db0d80fb98220b1e6e87cb719cdc2e5672fa1e52b7efef50d6c67bc6ef6f5" -->
# Local Development: README Badges

Add standard badges (CI, Release, License, GitHub Release; plus npm for published packages) to the top of README.md.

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

When setting up or improving project documentation, add standard badges near the top of `README.md` for quick visibility into CI status, releases, license, and (for npm packages) registry info.

## Your Responsibilities

1. Place badges immediately after the main title (or project description), before the first `##` heading, on one compact line separated by spaces.
2. Include the standard set:
   - **CI** and **Release**: GitHub Actions badges (`https://github.com/OWNER/REPO/actions/workflows/<file>/badge.svg`) linking to the workflow. Use the actual filenames in `.github/workflows/` (e.g. `ci.yml`, `release.yml`, `publish.yml`) — never assume names.
   - **License**: `https://img.shields.io/github/license/OWNER/REPO` linking to `LICENSE`.
   - **GitHub Release**: `https://img.shields.io/github/v/release/OWNER/REPO` linking to the releases page.
3. For published npm packages, add **npm version** (`https://img.shields.io/npm/v/PACKAGE.svg`) and optionally **npm downloads** (`.../npm/dm/PACKAGE.svg`), both linking to the package page.

## Implementation Order

1. Determine `OWNER/REPO` from the git remote or `package.json` repository field.
2. List `.github/workflows/` to identify the real CI and release workflow filenames.
3. Check `package.json` for a published npm package name.
4. Add the badges after the README title.

## When to Apply

- When creating a project README, when a README lacks badges, or when new CI/release workflows or npm publishing are added without matching badges.
