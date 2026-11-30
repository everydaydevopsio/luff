# Week 2 development status

## Baseline and plan

Fetched main at `df660d4`. The exact main tree passed Black, Ruff, mypy, wheel and sdist build, and 480 Python tests at 92.85% statement coverage. The verified replacement baseline supports the legacy handoff. The six-week Google Docs plan was reviewed. The Week 2 scope below supersedes its original identifier assignments.

Land the existing standards and skills in order, then the stacked create, templates, verification, agents, release and reference changes. Complete the Flutter matrix and install checks, validate TestPyPI, then publish to production after approval.

| Work | Linear | PR |
| --- | --- | --- |
| LUFF-04 Foundation and legacy handoff | [MAR-330](https://linear.app/markcallen/issue/MAR-330/luff-04-complete-week-1-foundation-and-legacy-handoff) | [#5](https://github.com/everydaydevopsio/luff/pull/5), [#4](https://github.com/everydaydevopsio/luff/pull/4), [#12](https://github.com/everydaydevopsio/luff/pull/12), [legacy #61](https://github.com/markcallen/flutter-setup/pull/61) |
| LUFF-05 Creation | [MAR-331](https://linear.app/markcallen/issue/MAR-331/luff-05-connect-standards-and-manifests-to-safe-project-creation) | [#6](https://github.com/everydaydevopsio/luff/pull/6) |
| LUFF-06 Templates | [MAR-332](https://linear.app/markcallen/issue/MAR-332/luff-06-compose-and-validate-flutter-application-templates) | [#7](https://github.com/everydaydevopsio/luff/pull/7) |
| LUFF-07 Agent skills | [MAR-333](https://linear.app/markcallen/issue/MAR-333/luff-07-package-agent-skills-and-document-agent-workflows) | [#9](https://github.com/everydaydevopsio/luff/pull/9) |
| LUFF-08 Verification | [MAR-334](https://linear.app/markcallen/issue/MAR-334/luff-08-verify-generated-projects-and-add-ci-matrix) | [#8](https://github.com/everydaydevopsio/luff/pull/8) |
| LUFF-09 Publishing | [MAR-335](https://linear.app/markcallen/issue/MAR-335/luff-09-configure-oidc-publishing-and-validate-luff-packages) | [#10](https://github.com/everydaydevopsio/luff/pull/10) |
| LUFF-10 Reference and release | [MAR-336](https://linear.app/markcallen/issue/MAR-336/luff-10-prepare-public-300-release-and-reference-application) | [#11](https://github.com/everydaydevopsio/luff/pull/11) |

Existing Week 1 tickets MAR-326 through MAR-328 retain their identifiers. Archive and close MAR-326 after the handoff notice lands. MAR-327 remains open until the standards and skills are merged.

## Implementation and evidence

- PR #5 targets main and fixes the unsupported schema override finding. It tests installed profile/schema access. PR #4 is stacked on #5 and carries the verified Week 1 status.
- Luff's primary entry point uses validated project settings and an installed SDK. The compatibility entry point retains legacy behavior. Previews are read-only and report the selected profile. Verify reports platform and device limits independently of required gates.
- The initial Flutter 3.50.1 smoke failed on the deprecated Material import. The template now follows the SDK-generated dependency choice. The fast Docker rerun analyzed and built a Linux debug app successfully.
- Generated-project verification is defined for minimal, default, SQLite, Firebase, Patrol, web, Android and iOS. Device integration requires a supplied device. The iOS job uses GitHub-hosted macOS. No iOS build has been claimed from the desktop.
- The version 3.0.0 package and reference application are under validation. The reference app is disposable and independent of the Wildfolio repository.

## Validation and current work

- The final managed-project suite passed 530 tests at 93.18% statement coverage after the review fixes. Black, Ruff, mypy and both Docker smoke paths passed. The wheel and source distribution passed strict Twine metadata validation, and both console scripts plus all five skill files worked from the installed wheel.
- The eight-case hosted matrix passed, including Android and an iOS simulator build on GitHub-hosted macOS. [Matrix run](https://github.com/everydaydevopsio/luff/actions/runs/46349967986).
- The installed 3.0.0 candidate previewed and created the disposable field notebook. The generated iOS project targets iPhone and iPad. The verified generated skeleton is available in the local distribution output as `dist/reference/field_notebook.tar.gz`. The Linux validation passed dependencies, formatting, analysis, unit tests, widget tests, and a Linux debug build. Device integration was skipped, and iOS was unsupported on that host.
- Main protection requires the full Python test suite and quality checks. MAR-328 is Done. Other Week 1 tickets remain in review.
- Production publication promotes the exact artifact built and verified in a successful same-commit TestPyPI run. GitHub checks the notes, tag, and configured reviewer before upload.

## Published release

- PRs #6 through #11 merged after their GitHub Actions checks. The final local release suite passed 530 tests at 93.02% coverage. The additional Sentry-enabled web build passed from an installed candidate.
- [TestPyPI 3.0.0](https://test.pypi.org/project/everydaydevops-luff/3.0.0/) passed indexed installation and artifact hash verification. The same artifacts were approved and published to [PyPI](https://pypi.org/project/everydaydevops-luff/3.0.0/).
- The initial production verifier timed out waiting for both distribution files to appear in PyPI's JSON response. Independent hash verification subsequently passed. Retrying the failed job verified installation and created [GitHub release v3.0.0](https://github.com/everydaydevopsio/luff/releases/tag/v3.0.0). [Release workflow](https://github.com/everydaydevopsio/luff/actions/runs/46360307191).
- Clean installation from production verified both CLI entry points and a JSON creation preview. Install with `uv tool install everydaydevops-luff==3.0.0`.
- The legacy repository is archived after its notice merged. [PR #12](https://github.com/everydaydevopsio/luff/pull/12) remains open for the Python-only Ballast rule refresh.
