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

After the release stack is approved and merged, dispatch TestPyPI first. Verify the indexed installation and reference app on supported runners before dispatching production. Record the successful TestPyPI workflow run ID. Production must run for the same commit and downloads the verified distributions from that run. A maintainer must approve the `pypi` deployment in GitHub Actions. Check that the version does not already appear in a tag or on the target index.

```sh
gh workflow run publish.yml --ref main -f version=3.0.0 -f destination=testpypi
gh workflow run publish.yml --ref main -f version=3.0.0 -f destination=pypi -f test_run_id=TEST_RUN_ID
```
