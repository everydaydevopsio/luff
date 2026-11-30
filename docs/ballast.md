# Ballast and Luff

Ballast owns shared engineering rules, repository configuration and distribution of agent skills. Luff owns the Flutter profile and skills under `skills/`, plus Flutter-specific scaffolding, inspection, migration and verification. Changes to Flutter guidance are reviewed in Luff.

The repository uses Ballast’s Python configuration for Codex, Claude Code, and Gemini. The refreshed rules replace the inherited flat rule snapshots. Keep the configured shared testing guidance when regenerating the rules. Luff carries a read-only variant of the Ballast audit skill. Preserve that variant during refreshes until the upstream recovery guidance protects custom rules and local changes. Preserve the Luff-specific pytest, default-branch normalization, and publishing instructions in the generated rule copies as well. Flutter application repositories can separately use the Dart backend.

The starter skills are source definitions for agents reading the repository. For distribution, Ballast should consume a pinned Luff revision and install those definitions into each supported agent's skill directory, tracking ownership and versions for refresh and uninstall. The installed wrapper exposes backend-provided skill selection. Luff distribution through Ballast requires a reviewed upstream integration and an installation check on Codex and Claude Code. ChatGPT execution requires a separate authorized tool connection.

See the [Ballast repository](https://github.com/everydaydevopsio/ballast).
