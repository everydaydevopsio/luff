<!-- ballast:rule id="python/git-hooks" version="5.23.0" checksum="25ba60699d52910ce388b2628316294ce869fb10d4bcc3c8ed1ff4e46a19a8b7" -->
# Git Hooks Rules

These rules keep local Git hook orchestration consistent with the repository layout and testing strategy.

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

## Your Responsibilities

1. Select the correct hook tool for the repository layout.
2. Configure fast checks for the commit-time hook.
3. Configure unit tests for `pre-push`.
4. Keep hook configuration current as commands and repo layout evolve.
5. Keep hook scripts executable and easy to audit when a hook backend requires scripts.

## Hook Strategy

- Use `pre-commit` for Python projects.
- Create `.pre-commit-config.yaml` at the repo root.
- Install hooks with `pre-commit install`.
- Install the pre-push hook with `pre-commit install --hook-type pre-push`.
- Configure `.pre-commit-config.yaml` so unit tests run on `pre-push`.
- Add the official `gitleaks` pre-commit hook in `.pre-commit-config.yaml` for secret detection; do not generate or call a repo-local no-secrets shell script.
- Keep Bandit and `pip-audit` in CI or explicit security-review workflows unless this repository opts into running them from hooks.
- Keep the configuration current with `pre-commit autoupdate`.
- Re-run `pre-commit run --all-files` after hook changes.

## Important Notes

- Keep commit-time hooks fast enough that developers do not bypass them.
- Keep `pre-push` focused on the repo's unit test command and required build step.
- Keep language-specific dependency audits, SAST, IaC scans, fuzzing, race detection, and manual secure-review guidance in CI or review workflows unless the repository explicitly opts into running them from hooks.
- Update hook commands when lint, format, build, or test scripts change.
- Verify the hook setup after changes before handing off the repo.

## When Completed

1. Show the user the hook files and commands you added or updated.
2. Explain how commit-time checks differ from push-time checks.
3. Explain how to verify the hook setup locally.
