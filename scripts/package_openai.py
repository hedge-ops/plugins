#!/usr/bin/env python3
"""Build the OpenAI submission ZIP from the hosted People Work plugin."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from validate import HOSTED_PLUGIN, ICON, MCP_URL, ONBOARDING_SKILL, validate

PACKAGE_FILES = (
    Path(".codex-plugin/plugin.json"),
    ICON,
    ONBOARDING_SKILL,
    Path("README.md"),
    Path("LICENSE"),
)


def openai_mcp_configuration() -> bytes:
    # OpenAI's Codex-format ZIP takes the URL without Claude's transport field.
    origin = MCP_URL.rstrip("/")
    configuration = {
        "mcpServers": {
            "people": {
                "url": MCP_URL,
                "extensions": {
                    "com.openai": {
                        "auth": {
                            "type": "oauth",
                            "authorizationUrl": f"{origin}/authorize",
                            "tokenUrl": f"{origin}/token",
                            "client": {"mode": "cimd"},
                        }
                    }
                },
            }
        }
    }
    return (json.dumps(configuration, indent=2) + "\n").encode("utf-8")


def build(output: Path) -> None:
    # Package only the declared files, with stable timestamps and permissions.
    files = {path.as_posix(): (HOSTED_PLUGIN / path).read_bytes() for path in PACKAGE_FILES}
    files[".mcp.json"] = openai_mcp_configuration()
    output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output, "w", compression=ZIP_DEFLATED) as archive:
        for name, content in sorted(files.items()):
            entry = ZipInfo(name)
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, content, compress_type=ZIP_DEFLATED)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Path to the OpenAI submission ZIP")
    parser.add_argument("--tag", help="Require this Git tag to match the plugin version")
    args = parser.parse_args()

    try:
        version = validate()
        if args.tag is not None and args.tag != f"v{version}":
            raise ValueError(f"Expected release tag v{version}, got {args.tag}")
        build(args.output)
    except (OSError, KeyError, TypeError, AttributeError, ValueError) as error:
        parser.exit(1, f"Could not package People Work for OpenAI: {error}\n")

    print(f"Built People Work {version} OpenAI package at {args.output}")


if __name__ == "__main__":
    main()
