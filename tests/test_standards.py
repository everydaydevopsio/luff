from pathlib import Path
from typing import Any

import pytest

from flutter_setup.standards import StandardsError, load_manifest, resolve_standards


def test_defaults_enable_no_optional_capabilities() -> None:
    result = resolve_standards()
    assert result["profile"] == {"id": "everyday-devops-flutter", "version": "1.0.0"}
    assert not any(result["capabilities"].values())
    assert result["rules"]["architecture.feature-first"] == "error"
    assert result["exceptions"] == {}


def test_resolve_overlays_each_key(tmp_path: Path) -> None:
    user = tmp_path / "config.yaml"
    user.write_text(
        "schema_version: 1\ncapabilities: {offline: true, sentry: true}\n"
        "rules: {test.patrol: info, design.responsive: info}\n"
    )
    project = tmp_path / ".luff.yaml"
    project.write_text(
        "schema_version: 1\ncapabilities: {offline: false}\n"
        "rules: {test.patrol: error}\n"
        "exceptions:\n  test.patrol: {reason: Device unavailable, expires: 2027-02-28}\n"
    )
    result = resolve_standards(
        user=user, project=project, overrides={"rules": {"test.patrol": "warning"}}
    )
    assert result["capabilities"]["offline"] is False
    assert result["capabilities"]["sentry"] is True
    assert result["rules"]["test.patrol"] == "warning"
    assert result["rules"]["design.responsive"] == "info"
    assert result["exceptions"]["test.patrol"]["expires"] == "2027-02-28"


@pytest.mark.parametrize(
    ("body", "message"),
    [
        ("capabilities: {database: true}", "database"),
        ("rules: {missing.rule: error}", "missing.rule"),
        ("rules: {test.patrol: ignore}", "ignore"),
        ("exceptions: {test.patrol: {reason: ' '}}", "reason"),
        ("exceptions: {test.patrol: {reason: Test, expires: 2027-02-29}}", "date"),
        ("profile: {id: everyday-devops-flutter, version: 2.0.0}", "version"),
        ("schema_version: 1", "Duplicate configuration key"),
        (
            "capabilities: {offline: true, offline: false}",
            "Duplicate configuration key",
        ),
        ("capabilities: [", "while parsing"),
    ],
)
def test_rejects_invalid_manifest(tmp_path: Path, body: str, message: str) -> None:
    path = tmp_path / ".luff.yaml"
    path.write_text(f"schema_version: 1\n{body}\n")
    with pytest.raises(StandardsError, match=message):
        load_manifest(path)


def test_rejects_invalid_cli_overrides() -> None:
    overrides: dict[str, Any] = {"capabilities": {"offline": "yes"}}
    with pytest.raises(StandardsError, match="CLI overrides"):
        resolve_standards(overrides=overrides)


def test_missing_explicit_manifest_fails(tmp_path: Path) -> None:
    path = tmp_path / ".luff.yaml"
    with pytest.raises(StandardsError, match=r"\.luff\.yaml"):
        resolve_standards(project=path)


@pytest.mark.parametrize("version", [2, "1"])
def test_rejects_explicit_override_schema_version(version: int | str) -> None:
    with pytest.raises(StandardsError, match="schema_version"):
        resolve_standards(overrides={"schema_version": version})
