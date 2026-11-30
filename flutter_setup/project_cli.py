"""Luff project commands and structured command results."""

import json
import os
import shutil
import subprocess
import sys
from contextlib import ExitStack, redirect_stdout
from importlib.metadata import distribution, version
from pathlib import Path
from typing import Any

import click
import yaml

from .bootstrap import ProjectBootstrap
from .cli import append_command, check_command, init_config
from .config import Config
from .config_manager import ConfigManager
from .exceptions import FlutterSetupError
from .project_creator import ProjectCreator
from .standards import StandardsError, resolve_standards

PLATFORMS = ("android", "ios", "linux", "macos", "web", "windows")


@click.group()
@click.version_option(package_name="everydaydevops-luff")
def luff() -> None:
    """Build better Flutter applications."""


for command in (append_command, check_command, init_config):
    luff.add_command(command)


def emit(result: dict[str, Any], output_format: str) -> None:
    if output_format == "json":
        click.echo(json.dumps(result, sort_keys=True))
    elif result["status"] == "planned":
        click.echo(f"Would create {result['destination']}")
        click.echo(yaml.safe_dump(result["manifest"], sort_keys=False).rstrip())
    elif result["status"] == "created":
        click.echo(f"Created {result['destination']}")
    else:
        click.echo(result.get("message", result["status"]))


def user_manifest() -> Path | None:
    directory = Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config")
    candidate = directory / "luff" / "config.yaml"
    return candidate if candidate.is_file() else None


def legacy_settings(section: str) -> dict[str, Any]:
    path = ConfigManager().config_file
    if not path.is_file():
        return {}
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        raise ValueError(f"Invalid legacy configuration: {path}") from exc
    if not isinstance(data, dict) or not isinstance(data.get(section, {}), dict):
        raise ValueError(f"Expected a configuration mapping for {section!r} in {path}")
    return data.get(section, {})


def sdk_executable(explicit: Path | None) -> Path:
    """Locate an installed Flutter SDK without provisioning."""
    if explicit is not None:
        candidate = explicit / "bin" / "flutter"
    elif executable := shutil.which("flutter"):
        candidate = Path(executable)
    else:
        location = legacy_settings("flutter").get("location")
        if location is not None and not isinstance(location, str):
            raise ValueError("Legacy flutter.location must be a path string")
        root = Path(location) if location else Path.home() / "development" / "flutter"
        candidate = root / "bin" / "flutter"
    if not candidate.is_file() or not os.access(candidate, os.X_OK):
        raise ValueError(
            "Install Flutter or use --flutter-sdk to select an installed SDK"
        )
    resolved = candidate.resolve()
    if resolved.parent.name != "bin" or not os.access(
        resolved.with_name("dart"), os.X_OK
    ):
        raise ValueError(
            "Flutter resolves to a wrapper or incomplete SDK. Use --flutter-sdk with the installed SDK root."
        )
    return resolved


def run_sdk(command: list[str], directory: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        command,
        cwd=directory,
        capture_output=True,
        text=True,
        stdin=subprocess.DEVNULL,
        timeout=900,
        env={**os.environ, "CI": "true", "FLUTTER_SUPPRESS_ANALYTICS": "true"},
    )


def sdk_version(executable: Path, directory: Path) -> str:
    result = run_sdk([str(executable), "--version", "--machine"], directory)
    if result.returncode:
        raise ValueError(result.stderr.strip() or "Flutter SDK version check failed")
    try:
        detected = json.loads(result.stdout)["frameworkVersion"]
        if not isinstance(detected, str):
            raise TypeError
        return detected
    except (ValueError, KeyError, TypeError) as exc:
        raise ValueError("Flutter did not report a framework version") from exc


@luff.command()
@click.argument("name", required=False)
@click.option("--config", "manifest", type=click.Path(path_type=Path, dir_okay=False))
@click.option(
    "--profile", type=click.Choice(["everydaydevops", "everyday-devops-flutter"])
)
@click.option("--platforms", multiple=True, type=click.Choice(PLATFORMS))
@click.option("--org")
@click.option("--dir", "output_dir", default=".", type=click.Path(path_type=Path))
@click.option("--flutter-sdk", type=click.Path(path_type=Path))
@click.option("--flutter-version")
@click.option("--flutter-update", type=click.Choice(["skip"]), hidden=True)
@click.option("--template", type=click.Choice(["app", "plugin"]))
@click.option("--architecture", type=click.Choice(["basic", "clean"]))
@click.option("--database", type=click.Choice(["none", "sqlite"]))
@click.option("--testing", type=click.Choice(["standard", "mocktail"]))
@click.option("--e2e-testing", type=click.Choice(["integration_test", "patrol"]))
@click.option("--auth-provider", type=click.Choice(["none", "firebase"]))
@click.option("--cloud-database", type=click.Choice(["none", "firestore"]))
@click.option("--notifications-provider", type=click.Choice(["none", "firebase"]))
@click.option("--ios-language", type=click.Choice(["swift", "objc"]))
@click.option("--android-language", type=click.Choice(["kotlin", "java"]))
@click.option("--non-interactive", is_flag=True)
@click.option("--dry-run", is_flag=True)
@click.option(
    "--format", "output_format", type=click.Choice(["text", "json"]), default="text"
)
@click.option("--verbose", "-v", is_flag=True)
@click.pass_context
def create(
    ctx: click.Context,
    /,
    manifest: Path | None,
    profile: str | None,
    platforms: tuple[str, ...],
    output_dir: Path,
    flutter_sdk: Path | None,
    flutter_update: str | None,
    database: str | None,
    auth_provider: str | None,
    non_interactive: bool,
    dry_run: bool,
    output_format: str,
    verbose: bool,
    **project_options: str | None,
) -> None:
    """Create a new Flutter app using a versioned standards profile."""
    try:
        local_manifest = output_dir / ".luff.yaml"
        if manifest is None and local_manifest.is_file():
            manifest = local_manifest
        project: dict[str, Any] = {
            key: value for key, value in project_options.items() if value is not None
        }
        if platforms:
            project["platforms"] = list(platforms)
        capabilities = {}
        if database is not None:
            capabilities["persistence"] = database == "sqlite"
        if auth_provider is not None:
            capabilities["authentication"] = auth_provider == "firebase"
        overrides: dict[str, Any] = {"project": project, "capabilities": capabilities}
        if profile:
            overrides["profile"] = {"id": "everyday-devops-flutter", "version": "1.0.0"}
        user = user_manifest()
        resolved = resolve_standards(project=manifest, user=user, overrides=overrides)
        settings = resolved["project"]
        interactive = (
            not (non_interactive or dry_run or output_format == "json")
            and sys.stdin.isatty()
        )
        for key, prompt in (
            ("name", "Project name"),
            ("platforms", "Platforms (space-separated)"),
        ):
            if key in settings:
                continue
            if not interactive:
                flag = "a project name" if key == "name" else "--platforms"
                raise ValueError(f"Provide {flag} or set project.{key} in the manifest")
            answer = click.prompt(
                prompt, default="ios android" if key == "platforms" else None, err=True
            )
            project[key] = answer.split() if key == "platforms" else answer
        resolved = resolve_standards(project=manifest, user=user, overrides=overrides)
        settings = resolved["project"]
        if "org" not in settings:
            legacy_org = legacy_settings("project").get("org", "com.example")
            # Route inherited values through the same manifest schema as CLI values.
            project["org"] = legacy_org
            resolved = resolve_standards(
                project=manifest, user=user, overrides=overrides
            )
            settings = resolved["project"]
        settings.setdefault("template", "app")
        features = resolved["capabilities"]
        mobile = set(settings["platforms"]) & {"ios", "android"}
        if settings.get("e2e_testing") == "patrol" and not mobile:
            raise ValueError("Patrol requires an iOS or Android target")
        if features["persistence"] and "web" in settings["platforms"]:
            raise ValueError("The SQLite scaffold requires native platforms")
        if (
            features["authentication"]
            or settings.get("cloud_database", "none") != "none"
            or settings.get("notifications_provider", "none") != "none"
        ) and not mobile:
            raise ValueError("Firebase scaffolding requires an iOS or Android target")
        if features["sentry"] and settings["architecture"] != "clean":
            raise ValueError("Sentry scaffolding requires clean architecture")
        if settings["template"] == "plugin" and (
            any(features.values())
            or settings["architecture"] != "basic"
            or settings["testing"] != "standard"
            or settings["e2e_testing"] != "integration_test"
            or settings.get("cloud_database", "none") != "none"
            or settings.get("notifications_provider", "none") != "none"
        ):
            raise ValueError("Plugin projects support minimal scaffolding only")
        if not output_dir.is_dir():
            raise ValueError(f"Output directory does not exist: {output_dir}")
        destination = output_dir.resolve() / settings["name"]
        if destination.exists() or destination.is_symlink():
            raise ValueError(f"Destination already exists: {destination}")
    except (StandardsError, ValueError, OSError) as exc:
        emit({"status": "invalid", "message": str(exc)}, output_format)
        ctx.exit(2)

    if dry_run:
        emit(
            {
                "status": "planned",
                "destination": str(destination),
                "manifest": resolved,
            },
            output_format,
        )
        return

    try:
        with redirect_stdout(sys.stderr):
            executable = sdk_executable(flutter_sdk)
            detected = sdk_version(executable, destination.parent)
            required = settings.get("flutter_version", detected)
            if required != detected:
                raise ValueError(
                    f"Flutter {required} required, found {detected}. Select it using --flutter-sdk."
                )
            settings["flutter_version"] = detected
            cfg = Config(
                project_name=settings["name"],
                platforms=settings["platforms"],
                org=settings["org"],
                channel="stable",
                output_dir=destination.parent,
                template=settings["template"],
                ios_language=settings.get("ios_language", "swift"),
                android_language=settings.get("android_language", "kotlin"),
                flutter_update_mode="skip",
                dry_run=False,
                verbose=verbose,
                flutter_location=executable.parent.parent,
                architecture=settings["architecture"],
                database="sqlite" if features["persistence"] else "none",
                testing=settings["testing"],
                e2e_testing=settings["e2e_testing"],
                auth_provider="firebase" if features["authentication"] else "none",
                cloud_database=settings.get("cloud_database", "none"),
                notifications_provider=settings.get("notifications_provider", "none"),
                flutter_version=detected,
                managed=True,
                offline=features["offline"],
                sentry=features["sentry"],
            )
            destination.mkdir(exist_ok=False)
            ProjectCreator(cfg).create_project()
            if cfg.template == "app":
                ProjectBootstrap(cfg).bootstrap_project()
            resolved["luff_version"] = version("everydaydevops-luff")
            (destination / ".luff.yaml").write_text(
                yaml.safe_dump(resolved, sort_keys=False), encoding="utf-8"
            )
    except (ValueError, OSError, FlutterSetupError, subprocess.SubprocessError) as exc:
        emit(
            {"status": "failed", "destination": str(destination), "message": str(exc)},
            output_format,
        )
        ctx.exit(1)
    emit(
        {"status": "created", "destination": str(destination), "manifest": resolved},
        output_format,
    )


@luff.command()
@click.option("--dir", "directory", default=".", type=click.Path(path_type=Path))
@click.option("--flutter-sdk", type=click.Path(path_type=Path))
@click.option("--device", help="Run integration tests on this device")
@click.option("--skip-builds", is_flag=True)
@click.option(
    "--format", "output_format", type=click.Choice(["text", "json"]), default="text"
)
@click.pass_context
def verify(
    ctx: click.Context,
    directory: Path,
    flutter_sdk: Path | None,
    device: str | None,
    skip_builds: bool,
    output_format: str,
) -> None:
    """Run Flutter quality gates without provisioning a machine."""
    from .verification import verify_project

    with redirect_stdout(sys.stderr):
        result = verify_project(directory.resolve(), flutter_sdk, device, skip_builds)
    if output_format == "text":
        for check in result["checks"]:
            click.echo(f"{check['name']}: {check['status']} {check['detail']}".rstrip())
    else:
        emit(result, output_format)
    if result["status"] != "passed":
        ctx.exit(1)


@luff.command()
@click.option("--dir", "directory", type=click.Path(path_type=Path))
def skills(directory: Path | None) -> None:
    """List packaged skills or copy them into an agent's skill directory."""
    package = distribution("everydaydevops-luff")
    sources = sorted(
        Path(str(package.locate_file(entry))).resolve()
        for entry in package.files or ()
        if entry.parts[-5:-2] == ("share", "luff", "skills")
        and entry.name == "SKILL.md"
    )
    if not sources:
        root = Path(__file__).resolve().parent.parent / "skills"
        sources = sorted(root.glob("flutter-*/SKILL.md"))
    if not sources:
        raise click.ClickException("This installation contains no Luff skills")
    if directory is None:
        for source in sources:
            click.echo(source)
        return
    try:
        payloads = {
            directory / source.parent.name / "SKILL.md": source.read_bytes()
            for source in sources
        }
        for target in payloads:
            if target.exists() or target.is_symlink():
                raise click.ClickException(f"Skill already exists: {target}")
        with ExitStack() as rollback:
            for target, content in payloads.items():
                target.parent.mkdir(parents=True, exist_ok=True)
                with target.open("xb") as output:
                    rollback.callback(target.unlink, missing_ok=True)
                    output.write(content)
            rollback.pop_all()
    except OSError as exc:
        raise click.ClickException(f"Could not install Luff skills: {exc}") from exc
    for target in payloads:
        click.echo(target)


def main() -> None:
    arguments = sys.argv[1:]
    structured = "--format=json" in arguments or any(
        pair == ("--format", "json") for pair in zip(arguments, arguments[1:])
    )
    if not structured:
        luff()
        return
    try:
        result = luff.main(args=arguments, standalone_mode=False)
    except click.ClickException as exc:
        emit({"status": "invalid", "message": exc.format_message()}, "json")
        raise SystemExit(exc.exit_code) from exc
    raise SystemExit(result)
