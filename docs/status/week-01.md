# Week 1 development status

## Completed

- Reviewed the six-week plan, GitHub repositories, Git refs, legacy instructions, and desktop tools.
- Fetched legacy `main` at `6be99cf5f024e45a6ccbd60b40a7c960bf988683`. Its ancestry contains the planned `v2.1.2` baseline at `4a6454f2321ca9767a97043484c201a3887f364e` and the subsequent PR #56 fixes. The legacy fix branch is already in that history. The original MIT license and attribution are preserved.

## Current work

- Baseline import review. GitHub requires a base branch for a pull request, so Luff uses an empty initial commit on `main`. The import branch combines that base and the original source history. Merge using GitHub's merge-commit option to retain upstream commit IDs.
- The inherited tag-triggered publication workflow is removed from the import tree. An independent Luff workflow will follow with the rebrand.
- Ballast 5.23.0 is installed. The legacy metadata requests Python rules with Ballast 5.12.0 and the Claude target. Doctor reported missing backends, generated tools, and user-level skills. The tracked Codex rules contain some TypeScript guidance left by the legacy configuration.

## Work items and pull requests

| Scope | Linear | Pull request |
| --- | --- | --- |
| Baseline, brand and release | [MAR-326](https://linear.app/markcallen/issue/MAR-326/luff-01-repository-and-brand-migration) | [#1](https://github.com/everydaydevopsio/luff/pull/1) |
| Documentation, tooling and CI | [MAR-328](https://linear.app/markcallen/issue/MAR-328/luff-02-product-documentation-and-development-environment) | Pending |
| Standards and skills | [MAR-327](https://linear.app/markcallen/issue/MAR-327/luff-03-engineering-standards-and-agent-skills) | Pending |

## Baseline checks

- `make setup` stopped because pyenv does not select Python 3.12. Locked uv sync with Python 3.12.3 succeeded. The full baseline suite passed all 480 tests with 92.90% statement coverage.

## Decisions and blockers

- The PyPI name `luff` is occupied. A PyPI JSON lookup for `everydaydevops-luff` returned HTTP 404. Keep `flutter_setup` as the import package and both console entry points in the rebrand. Public release requires approval and Luff-specific publishing configuration.
- Legacy README, description, and archival depend on the merged and verified replacement. The original release tags and GitHub releases remain in the legacy repository.
- Week 2 depends on the merged foundation and verified quality gates.
