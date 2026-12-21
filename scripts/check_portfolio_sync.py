#!/usr/bin/env python3
"""Verify GitHub Releases, PyPI packages, and Official MCP Registry stay aligned with Profile READMEs."""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.request
from pathlib import Path

OWNER = "Jasonatafricanow"
ROOT = Path(__file__).resolve().parents[1]

RELEASE_REPOS = [
    "MR-Mem",
    "miband11-personal-terminal",
    "Agent-WorkBench",
    "Statebar-mcp",
    "facetide-mcp",
    "Nutrition-Tracker-MCP",
    "Mind-Runtime",
]

PYPI_PACKAGES = {
    "MR-Mem": "mr-mem",
    "Statebar-mcp": "statebar-mcp",
    "facetide-mcp": "facetide-mcp",
}

MCP_REGISTRY_SERVERS = {
    "MR-Mem": "mr-mem",
    "Statebar-mcp": "statebar-mcp",
    "facetide-mcp": "facetide-mcp",
    "Nutrition-Tracker-MCP": "nutrition-tracker-mcp",
}


def fetch_json(url: str, *, github: bool = False) -> dict:
    headers = {"User-Agent": "Jasonatafricanow-portfolio-sync-check"}
    if github:
        headers["Accept"] = "application/vnd.github+json"
        token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
        if token:
            headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> int:
    readmes = {
        name: (ROOT / name).read_text(encoding="utf-8")
        for name in ("README.md", "README.zh-CN.md")
    }
    errors: list[str] = []

    for repo in RELEASE_REPOS:
        rel = fetch_json(
            f"https://api.github.com/repos/{OWNER}/{repo}/releases/latest",
            github=True,
        )
        tag = rel["tag_name"]
        ver = tag.lstrip("v")

        for fname, text in readmes.items():
            pattern = re.compile(
                rf"\*\*\[{re.escape(repo)}\]\([^)]+\)\*\*[^\n]*`{re.escape(tag)}`"
            )
            if not pattern.search(text):
                errors.append(
                    f"{fname}: missing aligned row for {repo} at {tag}"
                )

        if repo in PYPI_PACKAGES:
            pkg = PYPI_PACKAGES[repo]
            pypi_ver = fetch_json(f"https://pypi.org/pypi/{pkg}/json")["info"]["version"]
            if pypi_ver != ver:
                errors.append(f"PyPI {pkg}: live={pypi_ver} != GitHub release {tag}")

        if repo in MCP_REGISTRY_SERVERS:
            srv = MCP_REGISTRY_SERVERS[repo]
            reg = fetch_json(
                f"https://registry.modelcontextprotocol.io/v0.1/servers/"
                f"io.github.{OWNER}%2F{srv}/versions/latest"
            )
            reg_ver = reg.get("server", reg).get("version")
            if reg_ver != ver:
                errors.append(f"Official MCP Registry {srv}: live={reg_ver} != GitHub release {tag}")

        print(f"OK  {repo:28s} release={tag}")

    if errors:
        print("\nDRIFT DETECTED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("\nAll portfolio Releases, PyPI packages, MCP Registry entries, and Profile READMEs are aligned.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
