# Install Luff

Use Python 3.12 or newer. The [everydaydevops-luff distribution](https://pypi.org/project/everydaydevops-luff/) is available on PyPI. Install it with any of these commands.

```sh
uv tool install everydaydevops-luff
pipx install everydaydevops-luff
python -m pip install everydaydevops-luff
```

Run `luff --version` and `flutter-setup --help`. Flutter is a separate prerequisite. Put the approved SDK on PATH or pass `--flutter-sdk /path/to/flutter` to Luff. To evaluate an unpublished build, install the wheel from the CI artifact into an isolated environment with `uv tool install ./everydaydevops_luff-3.0.0-py3-none-any.whl`.

Both the legacy and current distributions install the `flutter_setup` Python package and the `flutter-setup` command. Use a new environment, or uninstall the legacy package before installing Luff. If both have already been installed into one environment, remove both and reinstall Luff. The compatibility command retains the original provisioning and append behavior. Use `luff create` for project creation with an installed SDK.

See [agent workflows](agents.md) and the [reference application](reference-app.md).
