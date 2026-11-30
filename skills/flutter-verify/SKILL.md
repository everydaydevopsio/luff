---
name: flutter-verify
description: Verify a generated Flutter app with the SDK and platforms recorded in its Luff manifest.
---

# Verify a Flutter application

Use the authorized project path, its resolved `.luff.yaml`, and the installed matching SDK. Run `luff verify --dir "$PROJECT_DIR" --format json`, with `$PROJECT_DIR` set to the authorized project directory. The command checks the manifest and SDK, installs packages from the existing lockfile, checks Dart formatting and static analysis, runs unit and widget tests, and builds declared platforms when the host supports them.

Pass `--device DEVICE_ID` to run device integration tests. Patrol also needs the Patrol CLI installed. Pass `--skip-builds` only when the user accepts an explicit skip. Use `--flutter-sdk` to select an existing SDK.

Report each check as passed, failed, skipped, unsupported, or blocked. A successful result can contain skipped and unsupported checks. Record their reasons. An SDK mismatch, required gate failure, or blocked required check returns a nonzero exit status. Keep signing, deployment, and machine provisioning separate from verification.
