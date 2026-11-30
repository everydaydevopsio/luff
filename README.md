# Luff

**Build better Flutter applications.**

[![Quality checks](https://github.com/everydaydevopsio/luff/actions/workflows/quality.yaml/badge.svg)](https://github.com/everydaydevopsio/luff/actions/workflows/quality.yaml) [![MIT license](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [![PyPI](https://img.shields.io/pypi/v/everydaydevops-luff)](https://pypi.org/project/everydaydevops-luff/)

Luff is an open-source Everyday DevOps tool for Flutter. Its aim is to give developers and AI agents the same standards for creating, inspecting, migrating, extending, and maintaining Flutter applications.

Use a versioned profile to create a Flutter app, preview the scaffold as JSON, or run verification. Luff uses an installed Flutter SDK. Inspection, standards audit, migration and MCP remain on the roadmap.

```sh
git clone https://github.com/everydaydevopsio/luff.git
cd luff
make dev
uv run --locked luff create field_notes --platforms ios --dry-run --format json
uv run --locked flutter-setup --help
```

The `flutter-setup` entry point retains legacy provisioning and command behavior. The distribution is named `everydaydevops-luff` and the import package remains `flutter_setup`. Existing users should install Luff in a separate environment or uninstall the old distribution first to avoid both packages owning the compatibility command.

`uv tool install everydaydevops-luff` installs the published CLI.

See [installation](docs/installation.md), [agent workflows](docs/agents.md), the [reference application](docs/reference-app.md), [product requirements](PRD.md), [architecture](ARCHITECTURE.md), [roadmap](ROADMAP.md), and [contributor setup](CONTRIBUTING.md). The original [Flutter Setup repository](https://github.com/markcallen/flutter-setup) contains its historical releases and documentation.
