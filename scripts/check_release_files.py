"""Verify that index files for a release match the preserved distributions."""

import argparse
import hashlib
import json
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import urlopen


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("index", choices=("pypi.org", "test.pypi.org"))
    parser.add_argument("version")
    parser.add_argument("--complete", action="store_true")
    args = parser.parse_args()
    path = f"https://{args.index}/pypi/everydaydevops-luff/{args.version}/json"
    expected = {
        file.name: hashlib.sha256(file.read_bytes()).hexdigest()
        for file in Path("dist").iterdir()
        if file.is_file()
    }
    if not expected:
        raise SystemExit("Expected verified distributions under dist/")
    try:
        with urlopen(path, timeout=15) as response:
            files = json.load(response)["urls"]
    except HTTPError as exc:
        if exc.code != 404:
            raise
        files = []
    actual = {file["filename"]: file["digests"]["sha256"] for file in files}
    conflicts = [
        name for name, digest in actual.items() if expected.get(name) != digest
    ]
    if conflicts:
        raise SystemExit(
            f"Index contains distributions outside this release: {conflicts}"
        )
    if args.complete and expected != actual:
        raise SystemExit("The index is missing one or more verified distributions")


if __name__ == "__main__":
    main()
