# Luff

**Build better Flutter applications.**

[![Quality checks](https://github.com/everydaydevopsio/luff/actions/workflows/quality.yaml/badge.svg)](https://github.com/everydaydevopsio/luff/actions/workflows/quality.yaml) [![MIT license](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Luff is an open-source Everyday DevOps tool for Flutter. Its aim is to give developers and AI agents the same standards for creating, inspecting, migrating, extending, and maintaining Flutter applications.

The current CLI carries forward Flutter Setup's SDK and machine provisioning, project bootstrap, and tooling append operations. Use the help for the exact options and run changes in a disposable workspace or a clean Git branch. Use `luff create` for standards-driven creation with an installed SDK. Inspection, audit, and migration are on the roadmap.

```sh
git clone https://github.com/everydaydevopsio/luff.git
cd luff
make dev
uv run --locked luff create field_notes --platforms ios --dry-run --format json
uv run --locked flutter-setup --help
```

The `flutter-setup` entry point retains legacy provisioning and command behavior. The distribution is named `everydaydevops-luff` and the import package remains `flutter_setup`. Existing users should install Luff in a separate environment or uninstall the old distribution first to avoid both packages owning the compatibility command.

See [product requirements](PRD.md), [architecture](ARCHITECTURE.md), [roadmap](ROADMAP.md), and [contributor setup](CONTRIBUTING.md). The original [Flutter Setup repository](https://github.com/markcallen/flutter-setup) contains its historical releases and documentation.
