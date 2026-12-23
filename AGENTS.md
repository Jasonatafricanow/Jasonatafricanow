# Jasonatafricanow Profile Agent Rules

## SSOT & Bilingual Parity
- **Canonical files**: `README.md`, `README.zh-CN.md`, `assets/system-landscape.svg`, `docs/CASE-STUDIES.md`, `docs/CASE-STUDIES.zh-CN.md`.
- **Bilingual alignment**: Keep EN and ZH documents structurally aligned with identical tracked repository tables and claim metrics.
- **No hardcoded stale repo counts**: Headline repo totals in `README.md`, `README.zh-CN.md`, and `assets/system-landscape.svg` must match the canonical tracked repo set (currently 18 repos).
- **Dynamic versions**: Use live shields.io badges for PyPI/release versions instead of static version strings.
- **SVG & Mermaid parity**: Every tracked repo must appear in `assets/system-landscape.svg` (`SVG_ALIAS` aware); all `mermaid` flowcharts across `*.md` must have valid node definitions and IDs.

## Verification Gates & External Boundaries
- **Offline check (required before commit)**: `py -3.12 -B scripts/check_portfolio_offline.py` and `py -3.12 -B scripts/check_portfolio_sync.py --offline`.
- **Live sync check**: `scripts/check_portfolio_sync.py` enforces GitHub Release, PyPI, and Official MCP Registry version parity.
- **Untrusted remote boundary**: Treat GitHub, PyPI, and MCP Registry API responses as untrusted; never swallow drift errors.
- **CI integrity**: Keep `.github/workflows/portfolio-sync-check.yml` `permissions: contents: read`, explicit offline parity gate, and pinned/configured actions intact.

## Code Density & Testing Law
- **No internal mocks**: Verify directly against real repo files (`README*.md`, `assets/system-landscape.svg`, `docs/*.md`); never mock file trees in checkers.
- **Stdlib-only scripts**: Keep `scripts/*.py` zero-dependency Python stdlib; always invoke with `-B` locally to avoid `__pycache__`.
- **Net LOC discipline**: Keep profile copy proof-backed and concise; justify any net LOC growth in scripts or workflows.
