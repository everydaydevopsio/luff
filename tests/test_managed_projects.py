import json
import subprocess
from pathlib import Path
from typing import Any
from unittest.mock import patch

import pytest
from click.testing import CliRunner

from flutter_setup.bootstrap import ProjectBootstrap
from flutter_setup.config import Config
from flutter_setup.exceptions import ProjectCreationError
from flutter_setup.project_cli import luff, main, sdk_executable, sdk_version
from flutter_setup.templates import apply_templates


@pytest.fixture(autouse=True)
def isolated_settings(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path / "empty-config"))


@pytest.fixture
def config(tmp_path: Path) -> Config:
    return Config(
        project_name="managed",
        platforms=["ios", "linux"],
        org="io.example",
        channel="stable",
        output_dir=tmp_path,
        template="app",
        ios_language="swift",
        android_language="kotlin",
        flutter_update_mode="skip",
        dry_run=False,
        verbose=False,
        flutter_location=tmp_path / "sdk",
        architecture="clean",
        managed=True,
    )


@pytest.mark.parametrize("material_ui", [True, False])
def test_packaged_template_resources(config: Config, material_ui: bool) -> None:
    config.offline = True
    config.sentry = True
    config.auth_provider = "firebase"
    root = config.project_path
    app = root / "lib/src/app/app.dart"
    app.parent.mkdir(parents=True)
    app.write_text("import 'router.dart';\nThemeData(useMaterial3: true);")
    (root / "lib/main.dart").write_text(
        "import 'package:flutter/material.dart';\nFuture<void> main() async {\n  runApp(app);\n}\n"
    )
    (root / "pubspec.yaml").write_text(
        "dependencies: {material_ui: ^1.1.0}" if material_ui else "dependencies: {}"
    )
    apply_templates(config)
    ProjectBootstrap(config)._use_scaffold_material_import()
    assert "AppTheme.light()" in app.read_text()
    assert (root / "AGENTS.md").is_file()
    assert (root / "lib/src/features/home/domain/home_content.dart").is_file()
    assert (root / "lib/src/core/offline/offline_store.dart").is_file()
    assert "runObservedApp" in (root / "lib/main.dart").read_text()
    assert (
        "package:material_ui" in (root / "lib/main.dart").read_text()
    ) is material_ui
    assert "Firebase startup is off" in (root / "README.md").read_text()
    assert "sentry_flutter" in ProjectBootstrap(config)._runtime_dependencies()


@pytest.mark.parametrize(
    "gate", ["_add_dependencies", "_run_pub_get", "_run_build_runner", "_format_code"]
)
def test_managed_bootstrap_reports_subprocess_errors(config: Config, gate: str) -> None:
    error = subprocess.CalledProcessError(1, "sdk", stderr=b"SDK command failed")
    with (
        patch("flutter_setup.bootstrap.subprocess.run", side_effect=error),
        pytest.raises(ProjectCreationError, match="SDK command failed"),
    ):
        getattr(ProjectBootstrap(config), gate)()


@pytest.fixture
def fake_sdk(tmp_path: Path) -> Path:
    executable = tmp_path / "sdk/bin/flutter"
    executable.parent.mkdir(parents=True)
    executable.write_text('#!/bin/sh\necho \'{"frameworkVersion":"3.50.1"}\'\n')
    executable.chmod(0o755)
    dart = executable.with_name("dart")
    dart.touch()
    dart.chmod(0o755)
    return executable


def test_sdk_resolution_uses_explicit_path_and_legacy_location(
    tmp_path: Path, fake_sdk: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    root = fake_sdk.parent.parent
    monkeypatch.setenv("PATH", str(fake_sdk.parent))
    assert sdk_executable(None) == fake_sdk
    assert sdk_executable(root) == fake_sdk
    assert sdk_version(fake_sdk, tmp_path) == "3.50.1"
    with pytest.raises(ValueError, match="Install Flutter"):
        sdk_executable(tmp_path / "absent")
    settings = tmp_path / "config/flutter-setup"
    settings.mkdir(parents=True)
    (settings / "config.yaml").write_text(f"flutter:\n  location: {root}\n")
    monkeypatch.setenv("XDG_CONFIG_HOME", str(settings.parent))
    monkeypatch.setenv("PATH", "")
    assert sdk_executable(None) == fake_sdk


@pytest.mark.parametrize("stdout", ["unfinished", "{}", '{"frameworkVersion":42}'])
def test_sdk_rejects_invalid_version_reports(tmp_path: Path, stdout: str) -> None:
    with (
        patch(
            "flutter_setup.project_cli.run_sdk",
            return_value=subprocess.CompletedProcess([], 0, stdout, ""),
        ),
        pytest.raises(ValueError, match="did not report"),
    ):
        sdk_version(Path("/sdk"), tmp_path)


def test_interactive_create_prompts_and_uses_selected_profile(tmp_path: Path) -> None:
    defaults = tmp_path / ".luff.yaml"
    defaults.write_text("schema_version: 1\n")
    with (
        patch("click.testing._NamedTextIOWrapper.isatty", return_value=True),
        patch(
            "flutter_setup.project_cli.sdk_executable",
            side_effect=ValueError("test SDK unavailable"),
        ),
    ):
        result = CliRunner().invoke(
            luff,
            ["create", "--profile", "everydaydevops", "--dir", str(tmp_path)],
            input="demo\nios linux\n",
        )
    assert result.exit_code == 1, result.output
    assert "Project name" in result.output and "Platforms" in result.output
    assert "test SDK unavailable" in result.output
    assert not (tmp_path / "demo").exists()


def test_explicit_sdk_mismatch_before_writes(tmp_path: Path, fake_sdk: Path) -> None:
    result = CliRunner().invoke(
        luff,
        [
            "create",
            "demo",
            "--platforms",
            "ios",
            "--dir",
            str(tmp_path),
            "--flutter-sdk",
            str(fake_sdk.parent.parent),
            "--flutter-version",
            "3.1.0",
            "--format",
            "json",
        ],
    )
    assert result.exit_code == 1
    assert "3.1.0 required" in json.loads(result.stdout)["message"]
    assert not (tmp_path / "demo").exists()


def test_cli_parse_errors_are_json(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("sys.argv", ["luff", "create", "--format=json", "--bad-flag"])
    with pytest.raises(SystemExit) as exited:
        main()
    assert exited.value.code == 2
    assert json.loads(capsys.readouterr().out)["status"] == "invalid"


def test_skill_install_is_exclusive(tmp_path: Path) -> None:
    runner = CliRunner()
    target = tmp_path / "skills"
    result = runner.invoke(luff, ["skills", "--dir", str(target)])
    assert result.exit_code == 0, result.output
    copied = target / "flutter-create/SKILL.md"
    assert "flutter-create" in copied.read_text()
    copied.write_text("user changes")
    conflict = runner.invoke(luff, ["skills", "--dir", str(target)])
    assert conflict.exit_code == 1
    assert copied.read_text() == "user changes"


@pytest.fixture
def verifiable(tmp_path: Path) -> Path:
    (tmp_path / ".luff.yaml").write_text(
        "schema_version: 1\nproject: {name: app, flutter_version: 3.50.1, platforms: [android, ios, web], e2e_testing: patrol}\n"
    )
    (tmp_path / "pubspec.yaml").touch()
    for name in ("test/unit", "test/widget", "test/features", "patrol_test"):
        path = tmp_path / name
        path.mkdir(parents=True)
        (path / "app_test.dart").touch()
    return tmp_path


@pytest.mark.parametrize(
    ("mode", "target", "status"),
    [
        ("sdk", "dependencies", "blocked"),
        ("network", "analysis", "blocked"),
        ("device", "integration", "passed"),
        ("no-device-tool", "integration", "blocked"),
        ("no-android-sdk", "build:android", "failed"),
    ],
)
def test_verification_reports_required_and_optional_states(
    verifiable: Path,
    monkeypatch: pytest.MonkeyPatch,
    mode: str,
    target: str,
    status: str,
) -> None:
    monkeypatch.setenv("HOME", str(verifiable))
    monkeypatch.delenv("ANDROID_SDK_ROOT", raising=False)
    monkeypatch.delenv("ANDROID_HOME", raising=False)
    if mode == "device":
        monkeypatch.setenv("ANDROID_HOME", "/android")

    def execute(command: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
        if mode == "network" and "pub" in command:
            raise OSError("network unreachable")
        if mode == "no-android-sdk" and "apk" in command:
            return subprocess.CompletedProcess(
                command, 1, "", "Flutter could not locate Android SDK"
            )
        return subprocess.CompletedProcess(command, 0, "", "")

    with (
        patch(
            "flutter_setup.project_cli.sdk_executable",
            return_value=Path("/sdk/flutter"),
        ),
        patch(
            "flutter_setup.project_cli.sdk_version",
            return_value="3.1.0" if mode == "sdk" else "3.50.1",
        ),
        patch("flutter_setup.project_cli.run_sdk", side_effect=execute),
        patch("flutter_setup.verification.platform.system", return_value="Linux"),
        patch(
            "flutter_setup.verification.shutil.which",
            return_value="/bin/patrol" if mode == "device" else None,
        ),
    ):
        result = CliRunner().invoke(
            luff,
            [
                "verify",
                "--dir",
                str(verifiable),
                "--device",
                "emulator",
                "--format",
                "json",
            ],
        )
    checks = {
        item["name"]: item["status"] for item in json.loads(result.stdout)["checks"]
    }
    assert checks[target] == status
    assert result.exit_code == (0 if mode == "device" else 1)


def test_managed_basic_firebase_requires_explicit_startup(config: Config) -> None:
    config.architecture = "basic"
    config.auth_provider = "firebase"
    main_file = config.project_path / "lib/main.dart"
    main_file.parent.mkdir(parents=True)
    main_file.write_text(
        "import 'package:flutter/material.dart';\nvoid main() { runApp(app); }\n"
    )
    ProjectBootstrap(config)._modify_main_dart()
    contents = main_file.read_text()
    assert "WidgetsFlutterBinding.ensureInitialized();" in contents
    assert "firebase_initializer.dart" in contents
    assert "if (const bool.fromEnvironment('LUFF_FIREBASE_ENABLED'))" in contents
    assert "await initializeFirebase();" in contents


def test_failed_skill_install_can_be_retried(tmp_path: Path) -> None:
    target = tmp_path / "skills"
    original = Path.open

    def open_file(path: Path, mode: str = "r", *args: Any, **kwargs: Any) -> Any:
        if mode == "xb" and path.parent.name == "flutter-create":
            raise PermissionError("simulated skill path refusal")
        return original(path, mode, *args, **kwargs)

    runner = CliRunner()
    with patch.object(Path, "open", open_file):
        result = runner.invoke(luff, ["skills", "--dir", str(target)])
    assert result.exit_code == 1
    assert "simulated skill path refusal" in result.output
    assert not list(target.rglob("SKILL.md"))
    assert runner.invoke(luff, ["skills", "--dir", str(target)]).exit_code == 0


def test_text_preview_displays_resolved_settings(tmp_path: Path) -> None:
    result = CliRunner().invoke(
        luff,
        ["create", "demo", "--dir", str(tmp_path), "--platforms", "ios", "--dry-run"],
    )
    assert result.exit_code == 0
    assert "Would create" in result.output
    assert "everyday-devops-flutter" in result.output
    assert "architecture: clean" in result.output
