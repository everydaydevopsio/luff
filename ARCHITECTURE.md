# Luff architecture

The current Click commands call Python modules in `flutter_setup`. Machine prerequisites and SDK management live in the platform prerequisite and Flutter manager modules. Existing bootstrap and append commands retain their historical behavior. Future project operations use a separate service layer that receives an existing SDK and never silently installs software or changes SDK versions.

CLI and future MCP adapters share the same typed services and versioned result models. Project commands support non-interactive execution and JSON where appropriate, with diagnostics on stderr and stable exit codes. MCP uses an authorized workspace boundary, redacts secrets and requires explicit approval for writes.

See [standards configuration](docs/standards.md) for the profile, manifest schema, and precedence.

## Migration contract

Inspection and audit are read-only. A plan records source and target profile versions, expected file hashes, target paths, proposed edits, verification and rollback instructions. A dry run renders the plan and diff without changing the project. Apply rejects stale hashes, ambiguous merges, paths outside the workspace, and dirty worktrees by default. Preserve custom files and merge only managed sections or known structured keys. Never regenerate an existing application.

Preserve application behavior, bundle IDs, signing, tests, database schemas, custom workflows, user data, and native configuration. Require explicit approval for risky changes. Stage mutations before applying, guard concurrent changes, and retain originals for rollback. Verify after apply. A second run for the same target must produce zero changes.

Week 2 routes the primary CLI through `project_cli`, which validates and resolves the manifest before invoking project creation and bootstrap. The inherited `flutter-setup` command continues to use its separate compatibility entry point. Verification runs SDK checks and reports host limitations explicitly.
