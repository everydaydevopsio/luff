---
name: flutter-create
description: Use for a new Flutter app in an empty destination.
---

# Flutter create

## When to use

Use for a new Flutter app in an empty destination.

## Required inputs

Project name, target platforms, organization or bundle prefix, SDK version, and optional capabilities.

## Supported operations and commands

Inspect the legacy scaffold options with `luff create --help`. The inherited create command can bootstrap a new project. Profile-driven non-interactive creation and JSON output are planned.

## Expected outputs

A generated project in the requested destination and a record of the options and validation results.

## Validation

Check the target is absent; run formatting, analysis, tests and an available platform build after creation.

## Safety

Get approval for any SDK or machine provisioning and avoid existing destinations and credentials.
