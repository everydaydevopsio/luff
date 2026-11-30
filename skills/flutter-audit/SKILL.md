---
name: flutter-audit
description: Use to assess an existing Flutter app against a pinned profile.
---

# Flutter audit

## When to use

Use to assess an existing Flutter app against a pinned profile.

## Required inputs

Authorized Flutter workspace, manifest or profile version, platform list if known, and existing exceptions.

## Supported operations and commands

Read the pubspec, manifest, tests, CI and platform configuration and compare them with the profile. Automated inspection and audit are planned.

## Expected outputs

A report with rule IDs, severity, evidence paths, applicable exceptions, and proposed remedies. Mark unsupported and unknown checks.

## Validation

Capture repository status before and after reading. Verify every reported finding against a file or check.

## Safety

Keep the audit read-only and redact signing details and credentials. `luff --help` lists available commands.
