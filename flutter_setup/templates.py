"""Copy packaged Flutter application resources into a newly created project."""

from importlib.resources import files

import yaml

from .config import Config

EVERYDAY = {
    "theme.dart": "lib/src/core/theme/app_theme.dart",
    "app_log.dart": "lib/src/core/logging/app_log.dart",
    "home_content.dart": "lib/src/features/home/domain/home_content.dart",
    "home_repository.dart": "lib/src/features/home/data/home_repository.dart",
    "home_screen.dart": "lib/src/features/home/presentation/home_screen.dart",
}


def apply_templates(config: Config) -> None:
    root = config.project_path
    resources = files("flutter_setup").joinpath("templates", "everyday")
    selected = {"AGENTS.md": "AGENTS.md"}
    if config.architecture == "clean":
        selected.update(EVERYDAY)
        app = root / "lib/src/app/app.dart"
        content = app.read_text().replace(
            "import 'router.dart';",
            "import '../core/theme/app_theme.dart';\nimport 'router.dart';",
        )
        app.write_text(
            content.replace("ThemeData(useMaterial3: true)", "AppTheme.light()")
        )
    if config.offline:
        selected["offline_store.dart"] = "lib/src/core/offline/offline_store.dart"
    if config.sentry:
        selected["sentry_startup.dart"] = (
            "lib/src/core/observability/sentry_startup.dart"
        )
        main = root / "lib/main.dart"
        content = main.read_text()
        content = (
            "import 'src/core/observability/sentry_startup.dart';\n" + content
        ).replace("runApp(", "await runObservedApp(", 1)
        main.write_text(content)
    for source, target in selected.items():
        destination = root / target
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(resources.joinpath(source).read_bytes())
    pubspec = yaml.safe_load((root / "pubspec.yaml").read_text())
    if "material_ui" in pubspec.get("dependencies", {}):
        for directory in ("lib", "test", "integration_test"):
            for dart in (root / directory).rglob("*.dart"):
                source_text = dart.read_text()
                updated = source_text.replace(
                    "package:flutter/material.dart",
                    "package:material_ui/material_ui.dart",
                )
                if updated != source_text:
                    dart.write_text(updated)
    readme = root / "README.md"
    with readme.open("a", encoding="utf-8") as file:
        file.write(
            "\n## Luff standards\n\nRun `luff verify --dir .` with the Flutter version recorded in `.luff.yaml`.\n"
        )
        if config.offline:
            file.write(
                "\nImplement an app-specific cache behind the generated offline store contract.\n"
            )
        if config.sentry:
            file.write(
                "\nSentry starts only when supplied `--dart-define=SENTRY_DSN=...`. Review telemetry before enabling it.\n"
            )
        if (
            config.auth_provider != "none"
            or config.cloud_database != "none"
            or config.notifications_provider != "none"
        ):
            file.write(
                "\nConfigure your own Firebase project with FlutterFire before enabling or using its adapters. Firebase startup is off by default.\n"
            )
