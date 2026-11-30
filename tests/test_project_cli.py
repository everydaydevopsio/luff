import json
from pathlib import Path
from unittest.mock import patch

import pytest
from click.testing import CliRunner

from flutter_setup.project_cli import luff


@pytest.fixture(autouse=True)
def no_user_config(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path / "config"))


def test_dry_run_layers_config_and_never_uses_sdk(tmp_path: Path) -> None:
    user = tmp_path / "config" / "luff"
    user.mkdir(parents=True)
    (user / "config.yaml").write_text(
        "schema_version: 1\nproject: {org: com.user, architecture: basic}\n"
    )
    manifest = tmp_path / "project.yaml"
    manifest.write_text(
        "schema_version: 1\nproject: {name: from_file, org: com.project, platforms: [ios]}\n"
    )
    with patch("flutter_setup.project_cli.sdk_executable") as sdk:
        result = CliRunner().invoke(
            luff,
            [
                "create",
                "from_cli",
                "--config",
                str(manifest),
                "--dir",
                str(tmp_path),
                "--platforms",
                "android",
                "--org",
                "com.override",
                "--dry-run",
                "--format",
                "json",
            ],
        )
    assert result.exit_code == 0, result.output
    payload = json.loads(result.stdout)
    assert payload["status"] == "planned"
    assert payload["manifest"]["project"]["org"] == "com.override"
    assert payload["manifest"]["project"]["architecture"] == "basic"
    assert payload["manifest"]["project"]["platforms"] == ["android"]
    assert not (tmp_path / "from_cli").exists()
    sdk.assert_not_called()


@pytest.mark.parametrize(
    ("args", "message"),
    [
        ([], "project.name"),
        (["demo"], "project.platforms"),
        (["../unsafe", "--platforms", "ios"], "project.name"),
        (["demo", "--platforms", "web", "--database", "sqlite"], "native"),
        (["demo", "--platforms", "web", "--e2e-testing", "patrol"], "Patrol"),
        (["demo", "--platforms", "web", "--auth-provider", "firebase"], "Firebase"),
    ],
)
def test_noninteractive_validation(
    tmp_path: Path, args: list[str], message: str
) -> None:
    result = CliRunner().invoke(
        luff,
        [
            "create",
            *args,
            "--dir",
            str(tmp_path),
            "--non-interactive",
            "--format",
            "json",
        ],
    )
    assert result.exit_code == 2, result.output
    assert message in json.loads(result.stdout)["message"]
    assert not list(tmp_path.iterdir())


def test_existing_target_is_preserved(tmp_path: Path) -> None:
    app = tmp_path / "demo"
    app.mkdir()
    (app / "important").write_text("original")
    result = CliRunner().invoke(
        luff,
        [
            "create",
            "demo",
            "--platforms",
            "ios",
            "--dir",
            str(tmp_path),
            "--format",
            "json",
        ],
    )
    assert result.exit_code == 2
    assert (app / "important").read_text() == "original"


def test_creation_persists_resolved_manifest(tmp_path: Path) -> None:
    from flutter_setup.standards import load_manifest

    with (
        patch(
            "flutter_setup.project_cli.sdk_executable",
            return_value=Path("/sdk/bin/flutter"),
        ),
        patch("flutter_setup.project_cli.sdk_version", return_value="3.50.1"),
        patch("flutter_setup.project_cli.ProjectCreator") as creator,
        patch("flutter_setup.project_cli.ProjectBootstrap") as bootstrap,
    ):
        result = CliRunner().invoke(
            luff,
            [
                "create",
                "demo",
                "--platforms",
                "ios",
                "--dir",
                str(tmp_path),
                "--database",
                "sqlite",
                "--format",
                "json",
            ],
        )
    assert result.exit_code == 0, result.output
    manifest = load_manifest(tmp_path / "demo" / ".luff.yaml")
    assert manifest["project"]["flutter_version"] == "3.50.1"
    assert manifest["capabilities"]["persistence"] is True
    creator.assert_called_once()
    bootstrap.assert_called_once()


def test_legacy_init_org_is_preserved(tmp_path: Path) -> None:
    config = tmp_path / "config/flutter-setup"
    config.mkdir(parents=True)
    (config / "config.yaml").write_text("project: {org: io.legacy}\n")
    result = CliRunner().invoke(
        luff,
        [
            "create",
            "demo",
            "--dir",
            str(tmp_path),
            "--platforms",
            "ios",
            "--dry-run",
            "--format",
            "json",
        ],
    )
    assert result.exit_code == 0, result.output
    assert json.loads(result.stdout)["manifest"]["project"]["org"] == "io.legacy"


def test_plugin_manifest_rejects_explicit_clean_architecture(tmp_path: Path) -> None:
    source = tmp_path / ".luff.yaml"
    source.write_text(
        "schema_version: 1\nproject: {name: demo, platforms: [ios], template: plugin, architecture: clean}\n"
    )
    result = CliRunner().invoke(
        luff, ["create", "--dir", str(tmp_path), "--dry-run", "--format", "json"]
    )
    assert result.exit_code == 2
    assert "Plugin projects" in json.loads(result.stdout)["message"]
