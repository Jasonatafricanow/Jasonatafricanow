# Jiasen Wang

[简体中文](README.zh-CN.md) · Contact: [JSCSR.Moz@gmail.com](mailto:JSCSR.Moz@gmail.com)

[![Official MCP Registry](https://img.shields.io/badge/Official%20MCP%20Registry-5%20Live-0A66C2?style=flat-square)](https://registry.modelcontextprotocol.io/v0.1/servers?search=Jasonatafricanow)
[![PyPI](https://img.shields.io/badge/PyPI-3%20Packages%20Live-3775A9?style=flat-square&logo=pypi&logoColor=white)](https://pypi.org/user/jiasenwang/)
[![M8ven Verified Publisher](https://img.shields.io/badge/M8ven-Verified%20Publisher%20%C2%B7%206%20Live-059669?style=flat-square)](https://m8ven.ai/publisher/jasonatafricanow)
[![Glama Claimed](https://img.shields.io/badge/Glama-4%20Claimed%20MCPs-2563EB?style=flat-square)](https://glama.ai/mcp/servers/@Jasonatafricanow/MR-Mem)

**AI-native system architecture, local-first agent infrastructure & wearable telemetry** alongside **end-to-end transactional software delivery.**

One engineering question runs through every repository here: **how stateful systems preserve authority, provenance, and recovery across failures, retries, and time** — separating probabilistic model generation from deterministic state transitions.

---

## Start Here — Two Flagship Systems

### 1. [MR-Mem](https://github.com/Jasonatafricanow/MR-Mem) [![PyPI](https://img.shields.io/pypi/v/mr-mem?style=flat-square&color=3775A9&label=)](https://pypi.org/project/mr-mem/) — Local-First, Source-Backed Semantic Memory

Raw human messages stay the factual authority in local SQLite WAL; compiled semantic blocks (**SB**s) act only as traceable pointers back to exact original quotes — zero silent overwrite, zero black-box RAG.

| AML 2026 Cycle 2 (Full Track) | Zero-Leak Forgetting | Raw Input Corpus Cost |
| :---: | :---: | :---: |
| **`59.78`** · **1.44 pts off OS #1** (`61.22`) · **4.54 pts off #2** (`64.32`) · **D1/D2 tied #4** | **`18 / 18`** co-located `[REDACTED]` · `Abstain F1 = 0.957` | **¥135** (~¥0.45/1M) across **~300M raw input corpus tokens** (`32` sources, `6,000+` instances) |

<p align="center">
  <a href="https://github.com/Jasonatafricanow/MR-Mem">
    <img src="https://raw.githubusercontent.com/Jasonatafricanow/MR-Mem/main/docs/images/truespan-vs-rag.svg" alt="Lossy summary RAG vs MR-Mem TrueSpan raw SQLite WAL authority with bidirectional pointers" width="820">
  </a>
</p>

### 2. [miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal) [![Release](https://img.shields.io/github/v/release/Jasonatafricanow/miband11-personal-terminal?style=flat-square&color=0284C7&label=)](https://github.com/Jasonatafricanow/miband11-personal-terminal/releases) — Cloud-Free Mi Band 11 Terminal & AI Health Pipeline

Strictly **non-destructive & 100% reversible** on stock Xiaomi Smart Band 11 firmware (`4.100.161`, zero flashing/rooting): direct `SPPv2` Bluetooth bridge, hidden `10 ms` beat-to-beat IBI & `1 Hz` motion extraction, adaptive illness-aware SpO2, pure-Python Lua/LVGL watchface compiler + 4 Vela QuickApps, and a 3-tool governed **`miband-mcp`** server.

| Non-Destructive Hardware | Clinical PSG Sleep Audit | Governed AI Loop |
| :---: | :---: | :---: |
| **Zero Flash** · stock FW `4.100.161` · 8-year lossless vault | **305.4 h** dual PSG benchmarks (Walch 2019 + SLPDB) | **3-Tool `miband-mcp`** · 6-layer guardrails · **187 tests** |

<p align="center">
  <a href="https://github.com/Jasonatafricanow/miband11-personal-terminal">
    <img src="https://raw.githubusercontent.com/Jasonatafricanow/miband11-personal-terminal/main/docs/screenshots/hero-watchface.png" alt="Personal Hub custom Lua/LVGL watchface on stock Xiaomi Smart Band 11 firmware" width="760">
  </a>
</p>

> **Prefer real engineering post-mortems?** Read **[Engineering Case Studies](docs/CASE-STUDIES.md)** — nine concise cases documenting a real failure, the judgment made, the evidence, and what was corrected.

---

## Published MCP Ecosystem

All standalone MCP servers are distributed via **Official MCP Registry** (OIDC + GHCR OCI), **PyPI** (OIDC Trusted Publishing for all Python servers), **Glama** (`License A`), and **M8ven Verified Publisher**:

| Server | Version | Purpose | Registry & Trust Links |
| --- | :---: | --- | --- |
| **[MR-Mem](https://github.com/Jasonatafricanow/MR-Mem)** | [![PyPI](https://img.shields.io/pypi/v/mr-mem?style=flat-square&color=3775A9&label=)](https://pypi.org/project/mr-mem/) | Source-backed semantic memory (`memory_add/search/session_search/sleep/discover/purge`) | [PyPI](https://pypi.org/project/mr-mem/) · [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Fmr-mem/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/mr-mem) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/MR-Mem) |
| **[facetide-mcp](https://github.com/Jasonatafricanow/facetide-mcp)** | [![PyPI](https://img.shields.io/pypi/v/facetide-mcp?style=flat-square&color=3775A9&label=)](https://pypi.org/project/facetide-mcp/) | Evidence-backed personal reflection (3-tool loop + 4-view workbench) | [PyPI](https://pypi.org/project/facetide-mcp/) · [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Ffacetide-mcp/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/facetide-mcp) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/facetide-mcp) |
| **[Statebar-mcp](https://github.com/Jasonatafricanow/Statebar-mcp)** | [![PyPI](https://img.shields.io/pypi/v/statebar-mcp?style=flat-square&color=3775A9&label=)](https://pypi.org/project/statebar-mcp/) | Zero-dep short-lived current state (deterministic reconciler + biological day) | [PyPI](https://pypi.org/project/statebar-mcp/) · [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Fstatebar-mcp/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/statebar-mcp) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/Statebar-mcp) |
| **[Nutrition-Tracker-MCP](https://github.com/Jasonatafricanow/Nutrition-Tracker-MCP)** | [![Release](https://img.shields.io/github/v/release/Jasonatafricanow/Nutrition-Tracker-MCP?style=flat-square&color=0284C7&label=)](https://github.com/Jasonatafricanow/Nutrition-Tracker-MCP/releases) | Agent-first household SQLite nutrition ledger (2-tool everyday contract + dashboard) | [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Fnutrition-tracker-mcp/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/nutrition-tracker-mcp) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/Nutrition-Tracker-MCP) |
| **[miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal)** | [![Release](https://img.shields.io/github/v/release/Jasonatafricanow/miband11-personal-terminal?style=flat-square&color=0284C7&label=)](https://github.com/Jasonatafricanow/miband11-personal-terminal/releases) | Embedded 3-tool wearable telemetry MCP (`miband.query / memory / intervene`) | [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Fmiband-mcp/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/miband11-personal-terminal) · [1-Cmd Demo](https://github.com/Jasonatafricanow/miband11-personal-terminal/blob/main/docs/AI_AGENT_CLOSED_LOOP.md) |

---

## System Architecture Map

```mermaid
flowchart TB
  subgraph T1["Track 1 · AI-Native Personal Stack & Wearable Edge"]
    direction TB
    WB["<b>Agent-WorkBench</b><br/>SQL task authority · delegation · wake ledger"]
    MRM["<b>MR-Mem</b><br/>source-backed semantic memory · TrueSpan"]
    LCE["LCE<br/>longitudinal cognition research"]
    MR["Mind-Runtime<br/>cognitive & affective harness"]
    SB["Statebar-mcp<br/>deterministic current state"]
    MB["<b>miband11-personal-terminal</b><br/>cloud-free Mi Band 11 · SPPv2 · HMM sleep · 3-tool MCP"]
    APPS["facetide-mcp · Nutrition-Tracker-MCP ·<br/>Atlas · MR-Habitat"]
    INFRA["AutoRoute-Gateway · LocalModelService<br/>LLM routing, fallback & local inference"]
    WB -->|scoped grants| MRM
    MR -->|memory extracted into| MRM
    MRM -->|Lines feed| LCE
    MR -.->|current state| SB
    MB -->|scoped health memory & purge| MRM
    MB -->|live observations| SB
    APPS -.->|read-only export & health hooks| MRM
  end
  subgraph T2["Track 2 · Transactional Commerce Delivery"]
    direction TB
    TW["<b>TradingWEB</b><br/>storefront & operations backend"]
    POS["TradingWEB-POS<br/>offline-first Android POS"]
    SDB["ShopifyDataBridge<br/>migration sender"]
    POS --> TW
    SDB --> TW
  end
```

<sub>Solid arrows indicate implemented contracts; dotted arrows indicate optional adapters or in-progress boundaries. Each repository runs standalone or composes via Docker Compose in `Agent-WorkBench`.</sub>

---

## What This Portfolio Demonstrates

| Capability | Where to Look | Concrete Evidence |
| --- | --- | --- |
| **System & Boundary Design** | [MR-Mem ADR-0001](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/ADR-0001-SIDECAR-MEMORY-BOUNDARY.md) · [AutoRoute-Gateway](https://github.com/Jasonatafricanow/AutoRoute-Gateway#request-flow) · [Agent-WorkBench ADRs](https://github.com/Jasonatafricanow/Agent-WorkBench/tree/main/docs) | One invariant everywhere: raw source is authority, model output is a projection. Streaming fallback stops being legal the moment the first client chunk emits ([Case 6](docs/CASE-STUDIES.md#6-where-fallback-stops-being-legal-in-a-stream)). |
| **AI Cost & Retrieval Economics** | [MR-Mem Results & Cost](https://github.com/Jasonatafricanow/MR-Mem#aml-2026-results-and-cost) · [Technical Report](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/TECHNICAL_REPORT.md) | Compile once, never re-read: **¥135** actual full-track spend vs. ¥3,000–5,000 estimate ([Case 7](docs/CASE-STUDIES.md#7-135-for-a-300m-token-benchmark)). Assistant verbosity is never admitted as user fact ([Case 1](docs/CASE-STUDIES.md#1-the-assistants-plan-became-a-fact)). |
| **Root-Cause Auditing & Restraint** | [MR-Mem DEVLOG](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/DEVLOG.md) · [LCE](https://github.com/Jasonatafricanow/LCE-Longitudinal-Cognition-Engine#why-the-pipeline-changed) | Post-mortem caught dropped source spans (evidence recall `51.8% → 89.4%`, [Case 2](docs/CASE-STUDIES.md#2-the-design-said-one-thing-the-readout-did-another)); abandoned a CI-green rewrite after audit ([Case 4](docs/CASE-STUDIES.md#4-dropping-a-rewrite-that-passed-ci)). |
| **Honest Measurement** | [MR-Mem Report §3.7](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/TECHNICAL_REPORT.md) · [PSG Validation](https://github.com/Jasonatafricanow/miband11-personal-terminal/blob/main/docs/PSG_VALIDATION_REPORT.md) | Measured answer-model variance (`59.5 vs 57.2` on identical readout, [Case 3](docs/CASE-STUDIES.md#3-measuring-through-answer-noise)); 31-fold LOSO audit on 220.4 h clinical PSG openly documents awake over-smoothing and firmware limits. |

---

## Full Portfolio, Timeline & Forks

<details>
<summary><strong>Portfolio &amp; Verification Matrix (15 Repositories)</strong></summary>

<br>

Each repository maintains explicit maturity labels and open boundaries based on verifiable repository evidence:

| Repository | Layer | Stage | Verified Evidence & Open Boundaries |
| --- | --- | --- | --- |
| **[MR-Mem](https://github.com/Jasonatafricanow/MR-Mem)** | Memory & State | Production sidecar | AML 2026 **59.78** (1.44 pts off OS #1 `61.22`, 4.54 pts off #2 `64.32`, D1/D2 tied #4; ¥135 across ~300M raw input corpus tokens on one 7.8 GB VM); TrueSpan (`Abstain F1=0.957`, `18/18` zero-leak redaction, `17.8×` search P50 speedup, `span_assets`, `session_search`, `defer_compile`, `export_timeline` & `>110×` `project_tree`), `quality` & `privacy` CI green, PyPI + Official Registry + Glama + M8ven Live; Path B active inspiration in silent observation |
| **[miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal)** | Wearable Edge | Daily personal use | Zero-cloud Mi Band 11 (`4.100.161`) SPPv2 Kotlin bridge + Sleep v2.1 (305.4 h dual PSG audit) + adaptive SmartSpO2 + Pro Sports v3 + multi-user Clinical Ledger RBAC + 3-tool `miband-mcp`; **187 tests** (`CI` green); 48–72 h clean battery baseline in progress |
| **[Agent-WorkBench](https://github.com/Jasonatafricanow/Agent-WorkBench)** | Coordination | Daily deployed backend | SQLite `BEGIN IMMEDIATE` Schema v31 task/event/delegation authority (`ADR-0003`), MR-Mem `task_memory_links` & `pipeline_export_timeline`, Statebar DND bridge, 5-view dashboard, **463 offline tests** (`quality` CI green), M8ven Live |
| **[Statebar-mcp](https://github.com/Jasonatafricanow/Statebar-mcp)** | Memory & State | Daily use | Zero-dep MCP stdio + REST short-lived state, strict admission + TTL pruning + `/v1/signals`, sleep-aware biological day, **375 tests** (`CI` + wheel cold-start gate green), PyPI + Official Registry + Glama + M8ven Live |
| **[facetide-mcp](https://github.com/Jasonatafricanow/facetide-mcp)** | Local-First App | Tested MCP + workbench | Compact 3-tool periodic reflection contract + 4-view `facetide-web` + read-only MR-Mem export adapter (`Python CI` green); PyPI + Official Registry + Glama + M8ven `Code + Sandbox + Live` |
| **[Nutrition-Tracker-MCP](https://github.com/Jasonatafricanow/Nutrition-Tracker-MCP)** | Local-First App | Daily household use | 2-tool everyday MCP contract + opt-in packs + fridge/pantry shelf-life & supplement CRUD + SQLite dashboard, **183 tests** across Node 22/24 CI & tarball cold-start gate; Official Registry + Glama + M8ven Live |
| **[Mind-Runtime](https://github.com/Jasonatafricanow/Mind-Runtime)** | Memory & State | Research harness | Persistent Soul/Body boundary, commit/abort turn recovery, Observation Window, pinned `MR-Mem` (`quality` / `semantic-delta-host` / `historical-tools` CI green); live causal experience-to-behavior validation open |
| **[LCE](https://github.com/Jasonatafricanow/LCE-Longitudinal-Cognition-Engine)** | Memory & State | Research v1 closed | 139 tests, no-future / negative controls & retained negative results; active longitudinal work continues inside MR-Mem |
| **[AutoRoute-Gateway](https://github.com/Jasonatafricanow/AutoRoute-Gateway)** | Model Infra | Infrastructure | Multi-provider/credential LLM routing (`provider != credential != model`), Gate D 10/10 acceptance (`CI` green) |
| **[LocalModelService](https://github.com/Jasonatafricanow/LocalModelService)** | Model Infra | Infrastructure | Local-first FastAPI OpenAI-compatible Ollama wrapper, loopback-by-default auth & sessions (`CI` green) |
| **[Atlas](https://github.com/Jasonatafricanow/Atlas)** | Local-First App | Data-free corpus framework | Offline SQLite graph, entity index, pre-commit leak scanner (`leak-scan` CI green), read-only MR-Mem reader |
| **[MR-Habitat](https://github.com/Jasonatafricanow/MR-Habitat)** | Prototype | Bounded 3D prototype | Procedural spatial presence driven by mock events (`CI` green); intentionally projection-only |
| **[TradingWEB](https://github.com/Jasonatafricanow/TradingWEB)** | Track 2 Commerce | Operational engineering | Storefront & ops backend: row-locked inventory, integer minor-unit money, RBAC/audit, POS & migration contracts (`CI` green) |
| **[TradingWEB-POS](https://github.com/Jasonatafricanow/TradingWEB-POS)** | Track 2 Commerce | Feature-complete client | Offline-first Android POS (`client_ref` idempotency, atomic returns, shift cash audit); first frame `333 → 274.5 ms`, APK `-59.3%` |
| **[ShopifyDataBridge](https://github.com/Jasonatafricanow/ShopifyDataBridge)** | Track 2 Commerce | Migration boundary | Authenticated CSV migration sender preserving stable Shopify source IDs with receiver-owned admission (`CI` green) |

</details>

<details>
<summary><strong>2026 Delivery Timeline (May – Dec)</strong></summary>

<br>

Shipped continuously every month since May 2026 (earlier local histories were squashed or archived before public release):

| Month | Key Shipped Milestones |
| --- | --- |
| **May** | `TradingWEB` v0.3 → v0.5 in one week (RBAC, auth, multi-SKU, transfers, bulk import/export); started `ShopifyDataBridge` & `LocalModelService` |
| **Jun** | `TradingWEB` design system, back-office rebuild, payment verification, Shopify import receiver |
| **Jul** | `TradingWEB-POS` delivered in 14 tasks (07-11 → 07-25): offline sync state machine, atomic returns, PIN approvals, shift cash audit |
| **Aug** | POS perf pass (first frame `333 → 274.5 ms`, ARM64 APK `-59.3%`); `Statebar` v0.1.0-rc1; `AutoRoute-Gateway` Gate D 10/10; `Mind-Runtime` published; 11-repo closeout |
| **Sep** | `LCE v1.0.0` engineering closure (139 tests); `MR-Mem` extracted as standalone sidecar from `Mind-Runtime` |
| **Oct** | Frozen AML 2026 submission (`feat/aml-20261013`); launched `Nutrition-Tracker-MCP` & `Atlas` |
| **Nov** | AML 2026 official leaderboard **59.78** (#26, D1/D2 tied #4); built & deployed `Agent-WorkBench` and `facetide-mcp` |
| **Dec** | Shipped `miband11-personal-terminal` (SPPv2, Sleep v2.1 + 305.4 h PSG audit, adaptive SmartSpO2, Pro Sports v3, 4 QuickApps, Clinical Ledger RBAC & 3-tool MCP), `MR-Mem` TrueSpan (`span_assets`, `session_search`, abstention gate, zero-leak redaction), `Agent-WorkBench` Schema v31, plus PyPI OIDC (3 packages), Official MCP Registry + Glama (4 servers), and M8ven Verified Publisher (5 live repos) |

</details>

<details>
<summary><strong>Open-Source Forks &amp; Upstream Contributions (trove · deskflow)</strong></summary>

<br>

Two retained public forks carry substantive systems engineering extensions built for daily personal production use:

| Fork (Upstream) | Stack | Key Fork Improvements & Upstream Links |
| --- | --- | --- |
| **[trove](https://github.com/Jasonatafricanow/trove)** (`RAINAZE/trove`, +18 commits on `main`) | Swift · Metal · Rust · Docker | **5-phase architecture extension** ([`CHANGELOG.md`](https://github.com/Jasonatafricanow/trove/blob/main/CHANGELOG.md)): unified `StorageProvider` for **SMB NAS, WebDAV, and Google Drive** with bounded LRU cache; **External GPU Taxonomy & Tagging Workbench** (Docker GPU worker + Colab L4 hot-backup + vLLM `guided_json`, native macOS UI); disguised animated WebP/GIF/APNG/AVIF support & Xcode 16.4 / Swift 6.1 fixes. Upstream PRs: [`RAINAZE/trove#1`](https://github.com/RAINAZE/trove/pull/1), [`RAINAZE/trove#2`](https://github.com/RAINAZE/trove/pull/2). |
| **[deskflow](https://github.com/Jasonatafricanow/deskflow/tree/perf/png-clipboard-opt)** (`deskflow/deskflow`, `perf/png-clipboard-opt`) | C++ · Win32 · OpenSSL TLS 1.3 | **Low-latency Win32 clipboard & large-file transfer** (+3.2k LOC C++ + unit tests): direct **PNG clipboard passthrough** (zlib L1, delayed DIB, 64 KB TLS writes) + **hybrid Win32 file transfer** (inline `<= 50 MiB`, ephemeral local TLS 1.3 LAN server with `CF_HDROP` delayed rendering for `> 50 MiB` — zero bytes transferred until `Ctrl+V`). |

</details>

---

## Core Invariants & Engineering Philosophy

```text
temporary work  != committed effect
parsed input    != admitted state
candidate       != accepted state
retrieval       != authority
projection      != source of truth
```

> **Build for the original problem, not for the maximum available capability.**

1. **Contracts before capability.** Generating another layer in AI-native software is cheap; proving a state transition, admission gate, or recovery boundary is necessary is what makes a system dependable.
2. **Keep uncertain things uncertain.** Returning `unknown`, rejecting weak evidence, or surfacing a partial failure beats letting a convenient guess persist across restarts.
3. **Recovery semantics define the design.** Retries, offline queues, interrupted runs, source revisions, and replay tests reveal what state truly means — across both physical POS checkouts and long-lived agents.
4. **Revalidate abstractions against stronger models.** If models double in capability tomorrow, brittle prompt scaffolding should vanish while boundaries protecting factual authority, auditability, and rollback must hold.

Further reading: **[Architecture Notes Across Two Project Lines](ARCHITECTURE-JOURNEY.md)** · **[9 Engineering Case Studies](docs/CASE-STUDIES.md)**.
