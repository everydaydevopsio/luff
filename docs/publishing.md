# Publishing Luff

The workflow is `publish.yml`. It runs on `main` by explicit dispatch, tests and validates distribution metadata, and publishes the same downloaded artifacts that passed wheel verification. The production environment requires approval. Public package publication carries no long-lived API token.

Create both GitHub environments before registering publishers. Restrict both to `main` and require a designated reviewer on `pypi`. Verify the protection is active and use the GitHub Actions approval UI for production. For this repository the designated reviewer is Mark Callen.

Create pending GitHub Actions trusted publishers from the authenticated account’s Publishing page on each package index. Use these exact values.

| Setting | TestPyPI | PyPI |
| --- | --- | --- |
| Project name | everydaydevops-luff | everydaydevops-luff |
| GitHub owner | everydaydevopsio | everydaydevopsio |
| Repository | luff | luff |
| Workflow filename | publish.yml | publish.yml |
| Environment | testpypi | pypi |

See [PyPI's pending publisher instructions](https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/).

After the release stack is approved and merged, dispatch with `destination=release`. One run builds the artifacts, verifies them from TestPyPI, then waits for the production environment approval. Approve only after reviewing the successful TestPyPI installation job. Production reuses the same artifact even if main advances. Use `destination=testpypi` for an index-only trial with a separate validation version.

```sh
gh workflow run publish.yml --ref main -f version=3.0.0 -f destination=release
```

If an upload is interrupted, rerun the failed jobs of the same workflow run. The upload checks the registry's SHA-256 hashes before skipping files that are already present, and index verification checks all published files.
