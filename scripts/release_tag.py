"""Choose a release tag for a push to main. Print nothing for an unchanged version."""

import json
import subprocess
import sys

from validate import SEMANTIC_VERSION, validate

MANIFEST = "plugins/people-work/.codex-plugin/plugin.json"


def release_tag(previous: str, current: str) -> str:
    for version in (previous, current):
        if not SEMANTIC_VERSION.fullmatch(version):
            raise ValueError(f"Invalid marketplace version {version!r}")
    if previous == current:
        return ""
    if tuple(map(int, current.split("."))) < tuple(map(int, previous.split("."))):
        raise ValueError(f"Marketplace version decreased from {previous} to {current}")
    return f"v{current}"


if __name__ == "__main__":
    before = subprocess.check_output(["git", "show", f"{sys.argv[1]}:{MANIFEST}"])
    print(release_tag(json.loads(before)["version"], validate()))
