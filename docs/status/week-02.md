# Week 2 development status

## Baseline and plan

Fetched main at `df660d4`. The exact main tree passed Black, Ruff, mypy, wheel and sdist build, and 480 Python tests at 92.85% statement coverage. The verified replacement baseline supports the legacy handoff. The six-week Google Docs plan was reviewed. The Week 2 scope below supersedes its original identifier assignments.

Land the existing standards and skills in order, then the stacked create, templates, verification, agents, release and reference changes. Complete the Flutter matrix and install checks, validate TestPyPI, then publish to production after approval.

| Work | Linear | PR |
| --- | --- | --- |
| LUFF-04 Foundation and legacy handoff | [MAR-330](https://linear.app/markcallen/issue/MAR-330/luff-04-complete-week-1-foundation-and-legacy-handoff) | [#5](https://github.com/everydaydevopsio/luff/pull/5), [#4](https://github.com/everydaydevopsio/luff/pull/4), [legacy #61](https://github.com/markcallen/flutter-setup/pull/61) |
| LUFF-05 Creation | [MAR-331](https://linear.app/markcallen/issue/MAR-331/luff-05-connect-standards-and-manifests-to-safe-project-creation) | [#6](https://github.com/everydaydevopsio/luff/pull/6) |
| LUFF-06 Templates | [MAR-332](https://linear.app/markcallen/issue/MAR-332/luff-06-compose-and-validate-flutter-application-templates) | [#7](https://github.com/everydaydevopsio/luff/pull/7) |
| LUFF-07 Agent skills | [MAR-333](https://linear.app/markcallen/issue/MAR-333/luff-07-package-agent-skills-and-document-agent-workflows) | [#9](https://github.com/everydaydevopsio/luff/pull/9) |
| LUFF-08 Verification | [MAR-334](https://linear.app/markcallen/issue/MAR-334/luff-08-verify-generated-projects-and-add-ci-matrix) | [#8](https://github.com/everydaydevopsio/luff/pull/8) |
| LUFF-09 Publishing | [MAR-335](https://linear.app/markcallen/issue/MAR-335/luff-09-configure-oidc-publishing-and-validate-luff-packages) | [#10](https://github.com/everydaydevopsio/luff/pull/10) |
| LUFF-10 Reference and release | [MAR-336](https://linear.app/markcallen/issue/MAR-336/luff-10-prepare-public-300-release-and-reference-application) | Pending |

Existing Week 1 tickets MAR-326 through MAR-328 retain their identifiers. Archive and close MAR-326 after the handoff notice lands. MAR-327 remains open until the standards and skills are merged.

## Implementation and evidence

- PR #5 targets main and fixes the unsupported schema override finding. It tests installed profile/schema access. PR #4 is stacked on #5 and carries the verified Week 1 status.
- Luff's primary entry point uses validated project settings and an installed SDK. The compatibility entry point retains legacy behavior. Previews are read-only and report the selected profile. Verify reports platform and device limits independently of required gates.
- The initial Flutter 3.50.1 smoke failed on the deprecated Material import. The template now follows the SDK-generated dependency choice. The fast Docker rerun analyzed and built a Linux debug app successfully.
- Generated-project verification is defined for minimal, default, SQLite, Firebase, Patrol, web, Android and iOS. Device integration requires a supplied device. The iOS job uses GitHub-hosted macOS. No iOS build has been claimed from the desktop.
- The version 3.0.0 package and reference application are under validation. The reference app is disposable and independent of the Wildfolio repository.

## Blockers and owner actions

- The existing standards and skills PRs and the Week 2 stack need maintainer approval and merges. The legacy description points to Luff. The superseded README is in legacy PR #61. Archive only after that PR lands.
- Ballast's Python backend installed in a disposable checkout. The force-language wrapper forwarded `--remove-language typescript` to a backend that rejected it. The wrapper's full refresh completed and left the historical TypeScript rule files in place. The stale tracked rules still need a supported cleanup.
- TestPyPI and production PyPI each returned 404 for the project. Configure pending trusted publishers using the [exact settings](../publishing.md). The GitHub environments allow deployments from main, with an owner review on production. After TestPyPI passes and the release is merged, approve the production job.
- TestPyPI publication, production publication, and GitHub release remain pending. Add the PyPI badge after publication.
