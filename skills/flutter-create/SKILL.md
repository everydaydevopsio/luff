---
name: flutter-create
description: Generate a new Flutter app from versioned Luff standards in an empty destination.
---

# Create a Flutter application

Ask for the app name, target platforms, bundle prefix, expected features, optional services, and the installed Flutter version. Translate them into a YAML manifest. Start with the Everyday DevOps profile and enable optional capabilities only when requested.

```yaml
schema_version: 1
profile:
  id: everyday-devops-flutter
  version: 1.0.0
project:
  name: field_notes
  org: io.example
  platforms: [ios]
capabilities:
  persistence: true
```

Preview with `luff create --config project.yaml --dry-run --format json`. Review the destination, settings, and capability choices in the JSON. A successful preview is read-only and does not prove the SDK is installed.

Create with `luff create --config project.yaml --non-interactive --format json`. An existing target is an error. Provide `--flutter-sdk` when the approved installed SDK is outside PATH. Never install or upgrade a machine tool implicitly. Read the generated `.luff.yaml` and `AGENTS.md`, then verify with `luff verify --dir "$DESTINATION" --format json` using the creation result’s `destination` as `$DESTINATION`. Carry the same `--flutter-sdk` value into verification if you selected a specific SDK. Summarize the generated files, verification results, and any skipped or unsupported checks.

Implement application behavior inside its feature boundaries. Keep Riverpod state, GoRouter, existing identity and services, and the profile choices consistent. Use real service configuration supplied by the developer. Keep credentials out of the manifest.
