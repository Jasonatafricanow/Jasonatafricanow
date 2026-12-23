#!/usr/bin/env python3
"""Verify GitHub Releases, PyPI packages, and Official MCP Registry stay aligned,
and confirm Profile READMEs reference every tracked repository (with live version badges)."""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_portfolio_offline import check_offline_parity, load_readmes  # noqa: E402

OWNER = "Jasonatafricanow"

RELEASE_REPOS = [
    "MR-Mem",
    "miband11-personal-terminal",
    "Greystone-Manor",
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
    "miband11-personal-terminal": "miband-mcp",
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
    readmes = load_readmes(ROOT)
    errors: list[str] = check_offline_parity(ROOT, readmes)
    repos = () if "--offline" in sys.argv[1:] else RELEASE_REPOS

    for repo in repos:
        rel = fetch_json(
            f"https://api.github.com/repos/{OWNER}/{repo}/releases/latest",
            github=True,
        )
        tag = rel["tag_name"]
        ver = tag.lstrip("v")

        repo_link_re = re.compile(
            rf"\*\*\[{re.escape(repo)}\]\(https://github\.com/{OWNER}/{re.escape(repo)}"
        )
        for fname, text in readmes.items():
            if not repo_link_re.search(text):
                errors.append(f"{fname}: missing portfolio entry for {repo}")

        if repo in PYPI_PACKAGES:
            pkg = PYPI_PACKAGES[repo]
            pypi_ver = fetch_json(f"https://pypi.org/pypi/{pkg}/json")["info"]["version"]
            if pypi_ver != ver:
                errors.append(f"PyPI {pkg}: live={pypi_ver} != GitHub release {tag}")
            badge_snippet = f"img.shields.io/pypi/v/{pkg}"
            for fname, text in readmes.items():
                if badge_snippet not in text:
                    errors.append(f"{fname}: missing dynamic PyPI badge for {pkg}")

        if repo in MCP_REGISTRY_SERVERS:
            srv = MCP_REGISTRY_SERVERS[repo]
            reg = fetch_json(
                f"https://registry.modelcontextprotocol.io/v0.1/servers/"
                f"io.github.{OWNER}%2F{srv}/versions/latest"
            )
            reg_ver = reg.get("server", reg).get("version")
            if reg_ver != ver:
                errors.append(
                    f"Official MCP Registry {srv}: live={reg_ver} != GitHub release {tag}"
                )

        print(f"OK  {repo:28s} release={tag}")

    if errors:
        print("\nDRIFT DETECTED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("\nAll checked portfolio artifacts and Profile READMEs are aligned.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
