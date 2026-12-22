#!/usr/bin/env python3
"""Offline parity checks for Mermaid flowcharts and README/SVG repo counts."""

from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

OWNER = "Jasonatafricanow"
SVG_ALIAS = {"LCE-Longitudinal-Cognition-Engine": "LCE"}
ARROW_RE = re.compile(
    r"\s*(?:-->|==>|-\.->|-\.[^-]+?\.->|-\.[^-]+?\.-x)\s*(?:\|[^|]*\|\s*)?"
)
SHAPED_DEF_RE = re.compile(r"(?<![A-Za-z0-9_])([A-Za-z_][A-Za-z0-9_]*)\s*(?:\[|\{|\()")
VALID_NODE_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*(?:\[.+\]|\{.+\}|\(.+\))$")
BARE_ID_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
CLASS_RE = re.compile(r":::[A-Za-z0-9_-]+$")
REPO_ROW_RE = re.compile(
    rf"^\|\s*(?:\*\*(?:L[0-4]|T2)\*\*\s*\|\s*)?\*\*\[[^\]]+\]\(https://github\.com/{OWNER}/([^)/#]+)",
    re.MULTILINE,
)
EN_TOTAL_RE = re.compile(r"(?<!Original )(\d+)\s+Repositories\b", re.IGNORECASE)
ZH_TOTAL_RE = re.compile(r"(?:(?<!原创)(\d+)\s*个(?:公开)?仓库|这\s*(\d+)\s*个仓)")


def check_mermaid_flowcharts(root: Path) -> list[str]:
    errors: list[str] = []
    for path in sorted(root.rglob("*.md")):
        if ".git" in path.parts:
            continue
        rel = path.relative_to(root).as_posix()
        text = path.read_text(encoding="utf-8")
        for m in re.finditer(r"^```mermaid\s*\n(.*?)^```\s*$", text, re.MULTILINE | re.DOTALL):
            base_line = text[: m.start()].count("\n") + 2
            lines = [(base_line + i, ln.strip()) for i, ln in enumerate(m.group(1).splitlines()) if ln.strip()]
            if not lines or not re.match(r"^(?:flowchart|graph)\b", lines[0][1]):
                continue
            body = [(ln, s) for ln, s in lines[1:] if not s.startswith(("classDef ", "subgraph ", "end", "%%"))]
            defined = {n for _, s in body for n in SHAPED_DEF_RE.findall(s)}
            for lineno, stmt in body:
                parts = ARROW_RE.split(stmt)
                if len(parts) < 2:
                    continue
                for side in parts:
                    for raw in side.split("&"):
                        node = CLASS_RE.sub("", raw.strip()).strip()
                        if not (VALID_NODE_RE.match(node) or (BARE_ID_RE.match(node) and node in defined)):
                            errors.append(f"{rel}:{lineno}: malformed Mermaid node {node!r} in `{stmt}`")
    return errors


def check_repo_count_parity(root: Path, readmes: dict[str, str]) -> list[str]:
    errors: list[str] = []
    svg_raw = (root / "assets" / "system-landscape.svg").read_text(encoding="utf-8")
    svg_texts = ["".join(el.itertext()).strip() for el in ET.fromstring(svg_raw).iter() if el.tag.endswith("text")]
    repo_sets = {fname: set(REPO_ROW_RE.findall(text)) for fname, text in readmes.items()}
    canonical = next(iter(repo_sets.values()))
    for fname, repos in repo_sets.items():
        if repos != canonical:
            errors.append(f"{fname}: README repo set differs ({sorted(repos ^ canonical)})")
    for repo in sorted(canonical):
        needle = SVG_ALIAS.get(repo, repo)
        if not any(t == needle or t.startswith(f"{needle} ") for t in svg_texts):
            errors.append(f"assets/system-landscape.svg: missing repo card label for {repo!r}")
    expected = len(canonical)
    for fname, text in readmes.items():
        pat = ZH_TOTAL_RE if fname.endswith(".zh-CN.md") else EN_TOTAL_RE
        for lineno, line in enumerate(text.splitlines(), start=1):
            for match in pat.finditer(line):
                claimed = int(next(g for g in match.groups() if g is not None))
                if claimed != expected:
                    errors.append(f"{fname}:{lineno}: claims {claimed} repositories, expected {expected}")
    svg_claims = [int(m.group(1)) for m in EN_TOTAL_RE.finditer(svg_raw)]
    if not svg_claims or any(c != expected for c in svg_claims):
        errors.append(f"assets/system-landscape.svg: headline repo count {svg_claims} != {expected}")
    return errors


def load_readmes(root: Path) -> dict[str, str]:
    return {n: (root / n).read_text(encoding="utf-8") for n in ("README.md", "README.zh-CN.md")}


def check_offline_parity(root: Path, readmes: dict[str, str]) -> list[str]:
    return check_mermaid_flowcharts(root) + check_repo_count_parity(root, readmes)


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    errs = check_offline_parity(root, load_readmes(root))
    if errs:
        print("OFFLINE PARITY DRIFT DETECTED:", file=sys.stderr)
        for e in errs:
            print(f"  - {e}", file=sys.stderr)
        raise SystemExit(1)
    print("OK  offline parity aligned.")
