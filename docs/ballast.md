# Ballast and Luff

Ballast owns shared engineering rules, repository configuration and distribution of agent skills. Luff owns the Flutter profile and skills under `skills/`, plus Flutter-specific scaffolding, inspection, migration and verification. Changes to Flutter guidance are reviewed in Luff.

The imported `.rulesrc.json` selects the Python backend for this CLI repository. Its generated rules remain legacy snapshots. Use Ballast's own tooling to refresh them once the backend and targets are installed. Flutter application repositories can separately use the Dart backend.

The starter skills are source definitions for agents reading the repository. For distribution, Ballast should consume a pinned Luff revision and install those definitions into each supported agent's skill directory, tracking ownership and versions for refresh and uninstall. The installed wrapper exposes backend-provided skill selection. Luff distribution through Ballast requires a reviewed upstream integration and an installation check on Codex and Claude Code. ChatGPT execution requires a separate authorized tool connection.

See the [Ballast repository](https://github.com/everydaydevopsio/ballast).
