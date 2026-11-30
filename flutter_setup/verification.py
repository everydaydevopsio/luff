"""Run explicit, reportable quality gates for generated Flutter projects."""

import platform
import shutil
import subprocess
from pathlib import Path
from typing import Any

from .standards import load_manifest


def build_command(target: str, executable: Path) -> list[str] | None:
    host = platform.system()
    tools = {"ios": "Darwin", "macos": "Darwin", "windows": "Windows", "linux": "Linux"}
    if target in tools and host != tools[target]:
        return None
    options = {"ios": ["ios", "--simulator", "--no-codesign"], "android": ["apk"]}
    return [
        str(executable),
        "build",
        *options.get(target, [target]),
        "--debug",
        "--no-pub",
    ]


def verify_project(
    directory: Path, sdk: Path | None, device: str | None, skip_builds: bool
) -> dict[str, Any]:
    from .project_cli import run_sdk, sdk_executable, sdk_version

    checks: list[dict[str, Any]] = []

    def record(name: str, status: str, detail: str = "") -> None:
        checks.append({"name": name, "status": status, "detail": detail})

    def run(name: str, command: list[str]) -> bool:
        try:
            result = run_sdk(command, directory)
        except (OSError, subprocess.SubprocessError) as exc:
            record(name, "blocked", str(exc))
            return False
        detail = (
            (result.stderr or result.stdout).strip()[-3000:]
            if result.returncode
            else ""
        )
        record(name, "failed" if result.returncode else "passed", detail)
        return result.returncode == 0

    def finish() -> dict[str, Any]:
        failed = any(check["status"] in ("failed", "blocked") for check in checks)
        return {"status": "failed" if failed else "passed", "checks": checks}

    try:
        manifest = load_manifest(directory / ".luff.yaml")
        settings = manifest.get("project", {})
        if not (directory / "pubspec.yaml").is_file():
            raise ValueError("pubspec.yaml is missing")
        if not settings.get("flutter_version") or not settings.get("platforms"):
            raise ValueError(
                "Use a resolved manifest with Flutter version and target platforms"
            )
        record("manifest", "passed")
    except ValueError as exc:
        record("manifest", "failed", str(exc))
        return finish()

    gates = ("dependencies", "format", "analysis", "unit", "widget", "integration")
    try:
        executable = sdk_executable(sdk)
        detected = sdk_version(executable, directory)
        required = settings["flutter_version"]
        if detected != required:
            raise ValueError(f"Flutter {required} required, found {detected}")
        record("sdk", "passed", detected)
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        record("sdk", "blocked", str(exc))
        for gate in (*gates, *(f"build:{target}" for target in settings["platforms"])):
            record(gate, "blocked", "SDK is unavailable or incompatible")
        return finish()

    flutter = str(executable)
    if not run("dependencies", [flutter, "pub", "get", "--enforce-lockfile"]):
        for gate in (
            *gates[1:],
            *(f"build:{target}" for target in settings["platforms"]),
        ):
            record(gate, "blocked", "Dependency resolution failed")
        return finish()
    paths = [
        path
        for path in ("lib", "test", "integration_test", "patrol_test")
        if (directory / path).is_dir()
    ]
    if paths:
        run(
            "format",
            [
                str(executable.with_name("dart")),
                "format",
                "--output=none",
                "--set-exit-if-changed",
                *paths,
            ],
        )
    else:
        record("format", "skipped", "No Dart source directories")
    run("analysis", [flutter, "analyze", "--no-pub"])
    for gate in ("unit", "widget"):
        path = Path("test") / gate
        if list((directory / path).rglob("*_test.dart")):
            run(gate, [flutter, "test", "--no-pub", str(path)])
        else:
            record(gate, "skipped", f"No tests under {path}")
    extra = [
        str(path.relative_to(directory))
        for path in (directory / "test").rglob("*_test.dart")
        if path.relative_to(directory).parts[1] not in {"unit", "widget"}
    ]
    if extra:
        run("other_tests", [flutter, "test", "--no-pub", *sorted(extra)])
    patrol_mode = settings.get("e2e_testing") == "patrol"
    integration_path = "patrol_test" if patrol_mode else "integration_test"
    if not list((directory / integration_path).rglob("*_test.dart")):
        record("integration", "skipped", "No integration tests")
    elif not device:
        record("integration", "skipped", "Select a test device with --device")
    elif patrol_mode:
        patrol = shutil.which("patrol")
        if patrol:
            run(
                "integration",
                [patrol, "test", "--flutter-command", flutter, "-d", device],
            )
        else:
            record(
                "integration", "blocked", "Install the Patrol CLI and select a device"
            )
    else:
        run(
            "integration",
            [flutter, "test", "--no-pub", "-d", device, "integration_test"],
        )
    for target in settings["platforms"]:
        label = f"build:{target}"
        command = build_command(target, executable)
        if skip_builds:
            record(label, "skipped", "Builds disabled with --skip-builds")
        elif command is None:
            record(
                label, "unsupported", f"Cannot build {target} on {platform.system()}"
            )
        elif settings.get("template") == "plugin":
            record(
                label, "unsupported", "Plugin builds require verifying the example app"
            )
        else:
            run(label, command)
    return finish()
