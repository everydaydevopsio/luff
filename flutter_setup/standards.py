"""Load a versioned Flutter profile and validate configuration without writes."""

import json
from importlib.resources import files
from pathlib import Path
from typing import Any, cast

import yaml
from jsonschema import Draft202012Validator, FormatChecker


class StandardsError(ValueError):
    """A standards configuration could not be read or validated."""


def _data(name: str) -> dict[str, Any]:
    resource = files("flutter_setup").joinpath("standards_data", name)
    return json.loads(resource.read_text(encoding="utf-8"))


class _ManifestLoader(yaml.SafeLoader):
    # YAML dates must remain strings so they can be validated against JSON Schema.
    yaml_implicit_resolvers = {
        key: [
            (tag, regex)
            for tag, regex in resolvers
            if tag != "tag:yaml.org,2002:timestamp"
        ]
        for key, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
    }

    def construct_mapping(
        self, node: yaml.MappingNode, deep: bool = False
    ) -> dict[Any, Any]:
        result: dict[Any, Any] = {}
        for key_node, value_node in node.value:
            key = self.construct_object(key_node, deep=deep)
            if not isinstance(key, str):
                raise StandardsError("Configuration keys must be strings")
            if key in result:
                raise StandardsError(f"Duplicate configuration key {key!r}")
            result[key] = self.construct_object(value_node, deep=deep)
        return result


def _validate(document: object, source: str) -> dict[str, Any]:
    validator = Draft202012Validator(
        _data("manifest-v1.schema.json"), format_checker=FormatChecker()
    )
    error = next(validator.iter_errors(document), None)
    if error is not None:
        key_path = ".".join(map(str, error.absolute_path))
        location = f"{source} ({key_path})" if key_path else source
        raise StandardsError(f"{location}: {error.message}")
    return cast(dict[str, Any], document)


def load_manifest(path: Path) -> dict[str, Any]:
    """Load and validate YAML or JSON configuration from an explicit path."""
    try:
        document = yaml.load(path.read_text(encoding="utf-8"), Loader=_ManifestLoader)
    except (OSError, ValueError, yaml.YAMLError) as exc:
        raise StandardsError(f"{path}: {exc}") from exc
    return _validate(document, str(path))


def resolve_standards(
    *,
    project: Path | None = None,
    user: Path | None = None,
    overrides: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Resolve explicit CLI values, project, user, profile, then defaults."""
    layers = [load_manifest(path) for path in (user, project) if path is not None]
    if overrides is not None:
        layers.append(_validate({"schema_version": 1, **overrides}, "CLI overrides"))

    selection = {"id": "everyday-devops-flutter", "version": "1.0.0"}
    for layer in layers:
        selection = layer.get("profile", selection)
    profile = _data(f"{selection['id']}-{selection['version']}.json")
    resolved: dict[str, Any] = {
        "schema_version": 1,
        "profile": selection,
        "capabilities": dict(profile["capabilities"]),
        "rules": {key: rule["severity"] for key, rule in profile["rules"].items()},
        "exceptions": {},
        "project": dict(profile.get("project", {})),
    }
    project_values: dict[str, Any] = {}
    for layer in layers:
        project_values.update(layer.get("project", {}))
        for key in ("capabilities", "rules", "exceptions", "project"):
            resolved[key].update(layer.get(key, {}))
    if project_values.get("template") == "plugin":
        for key, default in (("architecture", "basic"), ("testing", "standard")):
            if key not in project_values:
                resolved["project"][key] = default
    return resolved
