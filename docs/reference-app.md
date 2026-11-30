# Create an iPhone and iPad field notebook

The example brief is a local-first Flutter field notebook for iPhone and iPad that uses a responsive Material interface and SQLite, with no cloud dependencies. [The manifest](examples/field-notebook.yaml) selects that profile, SDK and project shape. The generated skeleton contains starter content. Build the notebook’s domain and storage behavior as separate application work.

Install the release-candidate wheel in an isolated environment, then run the following from a disposable directory with Flutter 3.50.1 on PATH.

```sh
cp /path/to/luff/docs/examples/field-notebook.yaml ./field-notebook.yaml
luff create --config field-notebook.yaml --dry-run --format json
luff create --config field-notebook.yaml --non-interactive --format json
luff verify --dir field_notebook --format json
```

On a Linux validation host, pass both `--platforms ios --platforms linux` to preview and create. Linux can compile the desktop target and run analysis and tests. The iOS simulator build requires macOS and Xcode. Supply a configured device with `--device` to run integration tests.
