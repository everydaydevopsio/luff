---
name: ballast-audit
description: Inspect Ballast rules, ownership metadata, and skill indexes without changing the repository.
---

# Ballast audit

Audit the repository from its root. This skill reports findings. Follow the repository’s approval rules for remediation.

1. Read `.rulesrc.json` and record its configured targets, language paths, agents, and skills. Check `ballast --version` and `ballast doctor`. Report missing or outdated backends and user skills. If the repository has no Ballast manifest, stop after recording that.
2. Inventory each configured target’s rule files recursively. Use paths relative to that target’s rules directory, including nested `common/` and `python/` files. Count rule bytes and the target’s support document bytes, such as `AGENTS.md`, `CLAUDE.md`, or `GEMINI.md`. Record discovered skills separately from rule files. Estimate tokens as bytes divided by four and label the figures estimates.
3. Generate a comparison baseline in a disposable copy using the configured Ballast version and the same language paths, with existing agent rule directories excluded. Do not refresh the live checkout to construct a baseline. Compare sorted relative paths and rule bodies recursively, and compare the configured targets for parity. When comparing bodies, strip only a recognized Ballast ownership comment at the start of a file or immediately after front matter. Report ownership metadata separately. An older version stamp alone does not establish drift.
4. Verify that indexed rules and skills exist. For every missing, unexpected, changed, or oversized rule, report the path, target, and evidence. Classify unexpected or markerless rules using repository history and their contents. They may be handwritten or contain local edits. Leave them in place if ownership or intent is uncertain.
5. Report proposed configuration changes and files that may be obsolete. Before any approved cleanup, preserve the affected files and their uncommitted changes in a recoverable backup. Remove only specific files confirmed to be obsolete Ballast output. Do not delete an entire rules directory. Repeat the inventory after any separately approved changes.
