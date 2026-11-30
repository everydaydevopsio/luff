# Week 1 development status

## Completed and verified

- Reviewed the [six-week plan](https://docs.google.com/document/d/1co9ieilSYBMGqj9oCLOgb1nsxiHFt51WVuE5b4FhLSM/edit), local tools and Git authentication, both GitHub repositories, legacy instructions, and installed Ballast state.
- Imported Flutter Setup's Git history and original MIT license and attribution on a review branch. The source is legacy `main` at `6be99cf5f024e45a6ccbd60b40a7c960bf988683`. Its history contains the planned `v2.1.2` commit `4a6454f2321ca9767a97043484c201a3887f364e`, subsequent PR #56 fixes, and the legacy fix-branch tip. The Luff repository had no refs. Its empty initial commit provides a PR base.
- Added `luff` as the primary command and retained `flutter-setup` as an alias. Both use `flutter_setup`, preserving the Python import path. The distribution uses `everydaydevops-luff`. PyPI already had a separate `luff` project and returned HTTP 404 for the chosen candidate.
- Reworked product, architecture and contributor documentation. Standardized locked uv development and Python CI, kept both Docker smoke paths, and added a manual Luff release artifact workflow. The inherited tag-triggered publication workflow was removed from the import tree.
- Implemented the Everyday DevOps Flutter 1.0.0 profile and v1 `.luff.yaml` validation with stable IDs, severities, exceptions, optional capabilities and configuration precedence. The Python API is available for future CLI and MCP adapters.
- Authored all five starter Flutter skills and documented the Ballast distribution boundary. Ballast 5.23.0 is installed, but doctor reported missing backend executables, generated tools and user-level skills. The imported Python rules metadata and generated rules are older snapshots.

## Pull requests and work items

| Merge order | Work | Linear | Pull request |
| --- | --- | --- | --- |
| 1 | Baseline import | [LUFF-01 / MAR-326](https://linear.app/markcallen/issue/MAR-326/luff-01-repository-and-brand-migration) | [#1](https://github.com/everydaydevopsio/luff/pull/1) |
| 2 | Brand, CLI and release artifacts | [LUFF-01 / MAR-326](https://linear.app/markcallen/issue/MAR-326/luff-01-repository-and-brand-migration) | [#2](https://github.com/everydaydevopsio/luff/pull/2) |
| 3 | Documentation, tooling and CI | [LUFF-02 / MAR-328](https://linear.app/markcallen/issue/MAR-328/luff-02-product-documentation-and-development-environment) | [#3](https://github.com/everydaydevopsio/luff/pull/3) |
| 4 | Standards profile and schema | [LUFF-03 / MAR-327](https://linear.app/markcallen/issue/MAR-327/luff-03-engineering-standards-and-agent-skills) | [#5](https://github.com/everydaydevopsio/luff/pull/5) |
| 5 | Skills and Ballast | [LUFF-03 / MAR-327](https://linear.app/markcallen/issue/MAR-327/luff-03-engineering-standards-and-agent-skills) | [#4](https://github.com/everydaydevopsio/luff/pull/4) |

## Test and build evidence

| Checkout | Passing tests | Python statement coverage |
| --- | ---: | ---: |
| Legacy tag `v2.1.2` | 463 | 92.80% |
| Imported legacy `main` | 480 | 92.90% |
| Week 1 stack | 493 | 92.97% |

All three ran on Linux with Python 3.12.3 and uv. The tag was tested with `--frozen` because its lockfile still records project version 2.1.1. The imported source and Week 1 stack used `--locked`. Week 1 passed Black, Ruff, mypy and `uv build`. Both CLI entry points ran from the wheel in isolated uv environments. The profile and schema are included in the wheel. `make setup` installed the locked environment and Git hook.

Fast and full Docker smoke tests passed. Both generated a Linux desktop app, ran `flutter analyze` without findings and built a Linux debug bundle using Flutter 3.50.1. The initial local fast smoke failed because the container tried to chown the host checkout. It now works in a private directory with a read-only source mount. The first import quality job failed on an inherited cast after selecting unpinned mypy dependencies. Locked uv fixed the job, and the import PR's quality, tests and fast smoke rerun passed.

## Architectural decisions

- SDK and machine provisioning stay in the inherited setup layer. Future project services accept a configured SDK, support non-interactive execution and JSON, and serve both CLI and MCP.
- The profile specifies Flutter expectations and leaves optional services off by default. Week 1 validates the configuration and does not enforce rules against an application. Existing bootstrap uses its inherited configuration, while Week 2 will wire the standards into project creation.
- Migration plans must record versions, file hashes and diffs. Require explicit apply approval, conflict detection, preservation of app and platform state, idempotency, and rollback evidence.
- Luff owns Flutter project operations, standards and the source skill definitions. Ballast owns general engineering rules and installation of agent skills. Integration and agent installation verification are later work.

## Current work and outstanding decisions

- PRs #1, #2 and #3 merged. The import used a merge commit and preserves upstream commit IDs. Main passed quality, tests and both smoke jobs after the SDK image moved to the Luff GHCR namespace. PR #5 targets main and PR #4 remains stacked on #5. Both await merge approval.
- The legacy description now points to Luff. [Legacy PR #61](https://github.com/markcallen/flutter-setup/pull/61) contains the superseded notice and passed quality and test checks. Archival is approved and waits for the notice to land. Existing tags, issues and releases remain in the legacy repository.
- [PR #12](https://github.com/everydaydevopsio/luff/pull/12) contains the supported Ballast cleanup of the legacy TypeScript rules. MAR-328 is Done. MAR-326 and MAR-327 remain in review.
- The release artifact workflow succeeded for the merged baseline. [Week 2 status](week-02.md) records the public publishing work, required approvals, and package evidence.
