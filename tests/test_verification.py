import json
from pathlib import Path
from subprocess import CompletedProcess
from unittest.mock import patch

from click.testing import CliRunner

from flutter_setup.project_cli import luff


def test_manifest_is_a_required_gate(tmp_path: Path) -> None:
    result = CliRunner().invoke(
        luff, ["verify", "--dir", str(tmp_path), "--format", "json"]
    )
    assert result.exit_code == 1
    assert json.loads(result.stdout)["checks"][0]["status"] == "failed"


def test_reports_failures_and_skips(tmp_path: Path) -> None:
    (tmp_path / ".luff.yaml").write_text(
        "schema_version: 1\nproject: {name: demo, flutter_version: 3.50.1, platforms: [ios]}\n"
    )
    (tmp_path / "pubspec.yaml").touch()
    (tmp_path / "lib").mkdir()

    def run(command: list[str], directory: Path) -> CompletedProcess[str]:
        return CompletedProcess(
            command, int("analyze" in command), "", "analysis details"
        )

    with (
        patch(
            "flutter_setup.project_cli.sdk_executable",
            return_value=Path("/sdk/bin/flutter"),
        ),
        patch("flutter_setup.project_cli.sdk_version", return_value="3.50.1"),
        patch("flutter_setup.project_cli.run_sdk", side_effect=run),
        patch("flutter_setup.verification.platform.system", return_value="Linux"),
    ):
        result = CliRunner().invoke(
            luff, ["verify", "--dir", str(tmp_path), "--format", "json"]
        )
    assert result.exit_code == 1, result.output
    statuses = {
        item["name"]: item["status"] for item in json.loads(result.stdout)["checks"]
    }
    assert statuses["analysis"] == "failed"
    assert statuses["integration"] == "skipped"
    assert statuses["build:ios"] == "unsupported"
