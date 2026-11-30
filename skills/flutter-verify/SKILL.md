---
name: flutter-verify
description: Use before handing off a Flutter app creation, migration or feature.
---

# Flutter verify

## When to use

Use before handing off a Flutter app creation, migration or feature.

## Required inputs

Workspace, configured SDK, affected platforms, local CI instructions and checks to run.

## Supported operations and commands

Run project-owned checks, `flutter analyze`, `flutter test`, and a build for every affected platform supported by the host. `luff check --help` describes the inherited environment check. Profile-aware verification is planned.

## Expected outputs

Check commands, exit statuses, relevant findings and any checks skipped with reasons.

## Validation

Use the configured SDK, record versions and report unsupported platform builds as skipped.

## Safety

Use read-only format checks where possible. Keep build outputs out of Git and avoid publishing, signing or deploying in verification.
