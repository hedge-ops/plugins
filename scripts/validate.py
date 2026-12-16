#!/usr/bin/env python3
"""Validate the People Work marketplace and its two plugin entries."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parent.parent
HOSTED_PLUGIN = REPOSITORY_ROOT / "plugins" / "people-work"
LOCAL_PLUGIN = REPOSITORY_ROOT / "plugins" / "people-work-local"
MCP_URL = "https://mcp.people-work.io/"
ICON = Path("assets/people-work-icon.png")
ONBOARDING_SKILL = Path("skills/get-started/SKILL.md")
SEMANTIC_VERSION = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$")


def read_json(path: Path) -> dict:
    result = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(result, dict):
        raise ValueError(f"Expected a JSON object in {path}")
    return result


def validate_marketplace(path: Path, *, codex: bool) -> None:
    marketplace = read_json(path)
    if marketplace.get("name") != "hedge-ops":
        raise ValueError(f"Expected the hedge-ops marketplace in {path}")
    entries = marketplace["plugins"]
    expected = {
        plugin.name: f"./plugins/{plugin.name}" for plugin in (HOSTED_PLUGIN, LOCAL_PLUGIN)
    }
    sources = {}
    for entry in entries:
        source = entry["source"]
        if codex:
            if source.get("source") != "local":
                raise ValueError(f"Expected a local repository path in {path}")
            source = source["path"]
        sources[entry["name"]] = source
    if sources != expected or len(entries) != len(expected):
        raise ValueError(f"Expected exactly one hosted and one local entry in {path}")


def validate_plugin(root: Path, expected_server: dict) -> str:
    versions = set()
    for client in ("codex", "claude"):
        path = root / f".{client}-plugin/plugin.json"
        manifest = read_json(path)
        if manifest.get("name") != root.name:
            raise ValueError(f"Expected plugin name {root.name} in {path}")
        if manifest.get("mcpServers") != "./.mcp.json":
            raise ValueError(f"Expected {path} to use ./.mcp.json")
        version = manifest.get("version")
        if not isinstance(version, str) or not SEMANTIC_VERSION.fullmatch(version):
            raise ValueError(f"Invalid plugin version in {path}: {version!r}")
        versions.add(version)
        if client == "codex":
            for field in ("composerIcon", "logo"):
                if manifest["interface"].get(field) != f"./{ICON.as_posix()}":
                    raise ValueError(f"Expected {field} to use the packaged icon in {path}")
            if root == HOSTED_PLUGIN and manifest.get("skills") != "./skills/":
                raise ValueError(f"Expected {path} to declare the packaged skills")
    if len(versions) != 1:
        raise ValueError(f"Codex and Claude versions differ for {root.name}")

    config = read_json(root / ".mcp.json")
    if config != {"mcpServers": {"people": expected_server}}:
        raise ValueError(f"Unexpected MCP configuration for {root.name}")
    if not (root / ICON).read_bytes():
        raise ValueError(f"Expected a non-empty icon in {root}")
    return versions.pop()


def validate() -> str:
    validate_marketplace(REPOSITORY_ROOT / ".agents/plugins/marketplace.json", codex=True)
    validate_marketplace(REPOSITORY_ROOT / ".claude-plugin/marketplace.json", codex=False)

    hosted_version = validate_plugin(HOSTED_PLUGIN, {"type": "http", "url": MCP_URL})
    local_version = validate_plugin(LOCAL_PLUGIN, {"command": "people", "args": ["mcp"]})
    if hosted_version != local_version:
        raise ValueError("Hosted and local plugin versions must match the marketplace release")

    skill = (HOSTED_PLUGIN / ONBOARDING_SKILL).read_text(encoding="utf-8")
    frontmatter = skill.split("---\n", 2)
    if len(frontmatter) != 3 or not all(part.strip() for part in frontmatter[1:]):
        raise ValueError("The Getting Started skill needs front matter and instructions")
    if len((HOSTED_PLUGIN / "README.md").read_text(encoding="utf-8").split()) < 40:
        raise ValueError("The hosted plugin needs a README of at least 40 words")
    if (HOSTED_PLUGIN / "LICENSE").read_bytes() != (REPOSITORY_ROOT / "LICENSE").read_bytes():
        raise ValueError("The hosted plugin must include the repository license")
    return hosted_version


def main() -> int:
    try:
        version = validate()
    except (OSError, KeyError, TypeError, AttributeError, ValueError) as error:
        print(f"People Work marketplace validation failed: {error}", file=sys.stderr)
        return 1

    print(f"People Work marketplace {version} is valid for Codex and Claude Code")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
