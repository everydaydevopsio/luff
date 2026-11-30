---
name: flutter-migrate
description: Use to prepare changes needed to adopt a profile in an existing Flutter app.
---

# Flutter migrate

## When to use

Use to prepare changes needed to adopt a profile in an existing Flutter app.

## Required inputs

Authorized workspace, current and target profile versions, audit findings, and approval boundaries.

## Supported operations and commands

Prepare a reviewable plan and identify conflicts. Automated adoption, planning, apply and upgrade are planned. `luff append --help` describes the separate legacy tooling operation.

## Expected outputs

A plan with evidence, affected paths, file hashes, expected diffs, verification and rollback.

## Validation

Check the starting tree and preserve known failures. Immediately before the first approved edit, verify that the worktree and file hashes match the approved baseline. Before each subsequent edit, compare affected files with the expected state after the preceding approved edits. If a file differs from that expected state, stop writing, report any edits already applied, and prepare a fresh plan for approval. After applying an approved plan, rerun checks and confirm a repeat run produces no changes.

## Safety

Never regenerate an existing app. Preserve behavior, IDs, signing, tests, database schemas, data, native settings and custom workflows. Obtain approval before applying a plan.
