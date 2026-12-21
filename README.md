# Jiasen Wang

[简体中文](README.zh-CN.md) · Contact: [JSCSR.Moz@gmail.com](mailto:JSCSR.Moz@gmail.com)

[![Official MCP Registry](https://img.shields.io/badge/Official%20MCP%20Registry-4%20Servers-0A66C2)](https://registry.modelcontextprotocol.io/v0.1/servers?search=Jasonatafricanow)
[![PyPI](https://img.shields.io/badge/PyPI-3%20Packages%20Live-3775A9?logo=pypi&logoColor=white)](https://pypi.org/user/jiasenwang/)
[![M8ven Verified Publisher](https://img.shields.io/badge/M8ven-Verified%20Publisher%20%C2%B7%205%20Live-059669)](https://m8ven.ai/publisher/jasonatafricanow)
[![Glama Claimed](https://img.shields.io/badge/Glama-4%20Claimed%20MCPs-2563EB)](https://glama.ai/mcp/servers/@Jasonatafricanow/MR-Mem)

**AI-native system architecture, local-first agent infrastructure & wearable telemetry** alongside **end-to-end transactional software delivery.**

One core engineering question runs through every repository here: **how stateful systems preserve authority, provenance, and recovery across failures, retries, and time** — separating probabilistic model generation from deterministic state transitions.

---

## Start Here — Two Flagship Systems

### 1. [MR-Mem](https://github.com/Jasonatafricanow/MR-Mem) — Local-First, Source-Backed Semantic Memory (`v0.4.6`)

Raw human messages stay the factual authority in SQLite WAL; compiled semantic blocks (**SB**s), **Lines**, and **LCE** stretches stay traceable projections with bidirectional pointers back to exact original spans.

- **Public benchmark & cost**: Official AML 2026 Round 2 Full track **59.78** overall (**#26**), **tied #4** on memory governance (D1 override `77.6`, D2 contradiction `76.4`), at **¥135** total spend across ~300M tokens (`feat/aml-20261013`).
- **Gen-2 TrueSpan (`v0.4.6`)**: Zero-output `gemini-decision-1` abstention gate (`Abstain F1 = 0.957` on `Companion-18`, `-32.3%` readout tokens on `SLQ-60` at `$0.00038`/query), `Real-30` `93.36%` context compression, `18/18` zero-leak co-located `[REDACTED]` forgetting, `17.8×` concurrent search P50 speedup under `sleep()` load, plus `v0.4.5–v0.4.6` Gate-2 forget closure, zero-binary `span_assets`, native zero-LLM `session_search`, `defer_compile` fast WAL persist, pull/commit `/v1/memory/sleep/{prepare,commit}`, vectorized `>110×` `project_tree` fusion, and `/v1/memory/export_timeline`.

```text
raw      r12 [2026-03-02 10:05 Person] Test coverage is at 65% now.
         r87 [2026-03-20 16:40 Person] Up to 78% after the refactor.
compile  SB = CompiledBlock(content="Person tracks the project's test coverage",
                            source_record_ids=("r12", "r87"))    # numbers stay in the raw text
ask      "What is my test coverage now?" → raw hits r12, r87 → their SB → both lines, with times
D1       answer "78%": the newer statement wins; r12 is still stored, nothing was overwritten
ask      "Have I ever set up CI?" → r40 "I set up CI last week" · r95 "I've never set up CI"
D2       readout opens with "[Note from the memory search: … the person's own messages disagree]"
         + both quotes; memory shows the conflict and does not pick a winner
```

### 2. [miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal) — Cloud-Free Mi Band 11 Terminal & AI Health Pipeline (`v2.5.1`)

<p align="center">
  <a href="https://github.com/Jasonatafricanow/miband11-personal-terminal">
    <img src="https://raw.githubusercontent.com/Jasonatafricanow/miband11-personal-terminal/main/docs/screenshots/hero-watchface.png" alt="Personal Hub v4.16 custom Lua/LVGL watchface on stock Xiaomi Smart Band 11 firmware" width="760">
  </a>
</p>

Strictly **non-destructive & 100% reversible** on stock Mi Band 11 firmware (`4.100.161`, zero flashing/rooting): zero-dependency Kotlin SPPv2 Bluetooth bridge, hidden `SleepDetails v6` **10 ms beat-to-beat IBI** & **1 Hz motion** extraction, **Sleep Staging v2.1 (HMM + Viterbi + 40 ms optical-slip SQI)** audited on **305.4 h dual clinical PSG benchmarks (including PhysioNet Walch 2019)**, dual-tier adaptive SmartSpO2 with zero-drain 4-signal illness vigilance, 8-year multi-device archive + Pro Sports v3 (`pro_sports.py`), pure-Python WatchFace V2 Lua/LVGL compiler + 4 Vela QuickApps, multi-user HMAC RBAC Clinical Ledger UI, Health Connect v2 sync, and a 3-tool **`miband-mcp`** server behind 6-layer guardrails (**`187` passing tests**, 1-command zero-API-key demo).

> **Prefer real engineering post-mortems?** Read **[Engineering Case Studies](docs/CASE-STUDIES.md)** — nine concise cases documenting a real failure, the judgment made, the evidence, and what was corrected.

---

## Published MCP Ecosystem

All four standalone MCP servers are live on the **Official MCP Registry** (GHCR OCI + GitHub Actions OIDC), claimed on **Glama** (`License A`), continuously re-verified on every push via **M8ven Verified Publisher**, and all three Python servers are published to **PyPI** via OIDC Trusted Publishing:

| Server | Purpose | Registry & Trust Links |
| --- | --- | --- |
| **[MR-Mem](https://github.com/Jasonatafricanow/MR-Mem)** (`v0.4.6`) | Source-backed semantic memory (`memory_add/search/session_search/sleep/discover/purge`) | [PyPI](https://pypi.org/project/mr-mem/) · [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Fmr-mem/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/mr-mem) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/MR-Mem) |
| **[facetide-mcp](https://github.com/Jasonatafricanow/facetide-mcp)** (`v0.6.1`) | Evidence-backed personal reflection (compact 3-tool loop + 4-view workbench) | [PyPI](https://pypi.org/project/facetide-mcp/) · [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Ffacetide-mcp/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/facetide-mcp) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/facetide-mcp) |
| **[Statebar-mcp](https://github.com/Jasonatafricanow/Statebar-mcp)** (`v0.2.1`) | Zero-dep short-lived current state (deterministic reconciliation + biological day) | [PyPI](https://pypi.org/project/statebar-mcp/) · [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Fstatebar-mcp/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/statebar-mcp) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/Statebar-mcp) |
| **[Nutrition-Tracker-MCP](https://github.com/Jasonatafricanow/Nutrition-Tracker-MCP)** (`v5.7.0`) | Agent-first household SQLite nutrition ledger (2-tool everyday contract + dashboard) | [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Fnutrition-tracker-mcp/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/nutrition-tracker-mcp) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/Nutrition-Tracker-MCP) |
| **[miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal)** (`v2.5.1`) | Embedded 3-tool wearable telemetry MCP (`miband.query / memory / intervene`) | [MCP Spec & 1-Command Demo](https://github.com/Jasonatafricanow/miband11-personal-terminal/blob/main/docs/AI_AGENT_CLOSED_LOOP.md) |

---

## System Architecture Map

```mermaid
flowchart TB
  subgraph T1["Track 1 · AI-Native Personal Stack & Wearable Edge"]
    direction TB
    WB["<b>Agent-WorkBench</b><br/>SQL task authority · delegation · wake ledger"]
    MRM["<b>MR-Mem</b><br/>source-backed semantic memory · TrueSpan v0.4.6"]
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

## 2026 Delivery Timeline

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
| **Dec** | **`miband11-personal-terminal v2.2.0 → v2.5.1`** (cloud-free Mi Band 11 SPPv2, Sleep v2.1 + 305.4 h dual PSG audit, adaptive SmartSpO2 & illness vigilance, Pro Sports v3, 4 QuickApps, multi-user Clinical Ledger RBAC & 3-tool MCP); **`MR-Mem TrueSpan v0.4.1 → v0.4.6`** (abstention gate, co-located redaction, three-lock concurrency, `span_assets`, native `session_search`, pull/commit sleep protocol & `>110×` `project_tree` fusion); **`Agent-WorkBench v0.3.0 → v0.3.1`** (Schema v31, MR-Mem timeline bridge, Statebar DND); **`Mind-Runtime v0.3.4`** (pinned `MR-Mem v0.4.6`); **`Statebar-mcp v0.2.1`** & **`Nutrition-Tracker-MCP v5.7.0`**; **3 Python MCPs live on PyPI via OIDC**, **4 MCPs published to Official MCP Registry & Glama**, **5 repos M8ven Verified Publisher Live** |

---

## Portfolio & Verification Matrix

Each repository maintains explicit maturity labels and open boundaries based on verifiable repository evidence:

| Repository | Layer | Stage | Verified Evidence & Open Boundaries |
| --- | --- | --- | --- |
| **[MR-Mem](https://github.com/Jasonatafricanow/MR-Mem)** | Memory & State | Production sidecar (`v0.4.6`) | AML 2026 **59.78** (#26, D1/D2 tied #4, ¥135); TrueSpan `v0.4.6` (`Abstain F1=0.957`, `18/18` zero-leak redaction, `17.8×` search P50 speedup, `span_assets`, `session_search`, `defer_compile`, `export_timeline` & `>110×` `project_tree`), `quality` & `privacy` CI green, PyPI + Official Registry + Glama + M8ven Live; Path B active inspiration in silent observation |
| **[miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal)** | Wearable Edge | Daily personal use (`v2.5.1`) | Zero-cloud Mi Band 11 (`4.100.161`) SPPv2 Kotlin bridge + Sleep v2.1 (305.4 h dual PSG audit) + adaptive SmartSpO2 + Pro Sports v3 + multi-user Clinical Ledger RBAC + 3-tool `miband-mcp`; **187 tests** (`CI` green); 48–72 h clean battery baseline in progress |
| **[Agent-WorkBench](https://github.com/Jasonatafricanow/Agent-WorkBench)** | Coordination | Daily deployed backend (`v0.3.1`) | SQLite `BEGIN IMMEDIATE` Schema v31 task/event/delegation authority (`ADR-0003`), MR-Mem `task_memory_links` & `pipeline_export_timeline`, Statebar DND bridge, 5-view dashboard, **463 offline tests** (`quality` CI green), M8ven Live |
| **[Statebar-mcp](https://github.com/Jasonatafricanow/Statebar-mcp)** | Memory & State | Daily use (`v0.2.1`) | Zero-dep MCP stdio + REST short-lived state, strict admission + TTL pruning + `/v1/signals`, sleep-aware biological day, **346 tests** (`CI` + wheel cold-start gate green), PyPI + Official Registry + Glama + M8ven Live |
| **[facetide-mcp](https://github.com/Jasonatafricanow/facetide-mcp)** | Local-First App | Tested MCP + workbench (`v0.6.1`) | Compact 3-tool periodic reflection contract + 4-view `facetide-web` + read-only MR-Mem export adapter (`Python CI` green); PyPI + Official Registry + Glama + M8ven `Code + Sandbox + Live` |
| **[Nutrition-Tracker-MCP](https://github.com/Jasonatafricanow/Nutrition-Tracker-MCP)** | Local-First App | Daily household use (`v5.7.0`) | 2-tool everyday MCP contract + opt-in packs + fridge/pantry shelf-life & supplement CRUD + SQLite dashboard, **183 tests** across Node 22/24 CI & tarball cold-start gate; Official Registry + Glama + M8ven Live |
| **[Mind-Runtime](https://github.com/Jasonatafricanow/Mind-Runtime)** | Memory & State | Research harness (`v0.3.4`) | Persistent Soul/Body boundary, commit/abort turn recovery, Observation Window, pinned `MR-Mem v0.4.6` (`quality` / `semantic-delta-host` / `historical-tools` CI green); live causal experience-to-behavior validation open |
| **[LCE](https://github.com/Jasonatafricanow/LCE-Longitudinal-Cognition-Engine)** | Memory & State | Research v1 closed (`v1.0.0`) | 139 tests, no-future / negative controls & retained negative results; active longitudinal work continues inside MR-Mem |
| **[AutoRoute-Gateway](https://github.com/Jasonatafricanow/AutoRoute-Gateway)** | Model Infra | Infrastructure | Multi-provider/credential LLM routing (`provider != credential != model`), Gate D 10/10 acceptance (`CI` green) |
| **[LocalModelService](https://github.com/Jasonatafricanow/LocalModelService)** | Model Infra | Infrastructure | Local-first FastAPI OpenAI-compatible Ollama wrapper, loopback-by-default auth & sessions (`CI` green) |
| **[Atlas](https://github.com/Jasonatafricanow/Atlas)** | Local-First App | Data-free corpus framework | Offline SQLite graph, entity index, pre-commit leak scanner (`leak-scan` CI green), read-only MR-Mem reader |
| **[MR-Habitat](https://github.com/Jasonatafricanow/MR-Habitat)** | Prototype | Bounded 3D prototype | Procedural spatial presence driven by mock events (`CI` green); intentionally projection-only |
| **[TradingWEB](https://github.com/Jasonatafricanow/TradingWEB)** | Track 2 Commerce | Operational engineering | Storefront & ops backend: row-locked inventory, integer minor-unit money, RBAC/audit, POS & migration contracts (`CI` green) |
| **[TradingWEB-POS](https://github.com/Jasonatafricanow/TradingWEB-POS)** | Track 2 Commerce | Feature-complete client | Offline-first Android POS (`client_ref` idempotency, atomic returns, shift cash audit); first frame `333 → 274.5 ms`, APK `-59.3%` |
| **[ShopifyDataBridge](https://github.com/Jasonatafricanow/ShopifyDataBridge)** | Track 2 Commerce | Migration boundary | Authenticated CSV migration sender preserving stable Shopify source IDs with receiver-owned admission (`CI` green) |

---

## Open-Source Forks & Upstream Contributions

Two retained public forks carry substantive systems engineering extensions built for daily personal production use (rather than cosmetic copies):

| Fork (Upstream) | Stack | Key Fork Improvements & Upstream Links |
| --- | --- | --- |
| **[trove](https://github.com/Jasonatafricanow/trove)** (`RAINAZE/trove`, +18 commits on `main`) | Swift · Metal · Rust · Docker | **5-phase architecture extension** ([`CHANGELOG.md`](https://github.com/Jasonatafricanow/trove/blob/main/CHANGELOG.md)): (1) unified `StorageProvider` for **SMB NAS, WebDAV (`PROPFIND` + HTTP Range), and Google Drive (OAuth PKCE + Change-Token sync)** with cross-platform local-only `STATE_DIR` mount guard & bounded LRU media cache; (2) **External GPU Taxonomy & Tagging Workbench** (remote inference protocol, dynamic SQLite schema engine, standalone Docker GPU worker + Colab L4 24h-safe SQLite Drive hot-backup + vLLM `guided_json`, native macOS UI); (3) 1:1 in-bounds face crop fix, disguised/fake-extension animated WebP/GIF/APNG/AVIF support across Rust `meta_probe` & Swift 64-byte magic-header sniffer, same-tick XMP reconcile, and Xcode 16.4 / Swift 6.1 BC7 fixes. Upstream PRs: [`RAINAZE/trove#1`](https://github.com/RAINAZE/trove/pull/1), [`RAINAZE/trove#2`](https://github.com/RAINAZE/trove/pull/2). |
| **[deskflow](https://github.com/Jasonatafricanow/deskflow/tree/perf/png-clipboard-opt)** (`deskflow/deskflow`, branch `perf/png-clipboard-opt`, tags `v1.27.0-opt2..opt4`) | C++ · Win32 · OpenSSL TLS 1.3 | **Low-latency Win32 clipboard & large-file transfer** (+3.2k LOC C++ + unit tests): (1) direct **PNG clipboard passthrough** with zlib level-1 compression, delayed DIB rendering, sequence caching, direct `BI_BITFIELDS` reading, and 64 KB TLS socket writes (`d0f350d`, `3394ecd`); (2) **hybrid Win32 file transfer** (`8b8cb64`, `MSWindowsFileTransferManager`): inline clipboard transfer for `<= 50 MiB` and an **ephemeral local TLS 1.3 LAN server** (in-memory P-256 ECDSA cert + 256-bit random token) with **Windows delayed rendering (`CF_HDROP = nullptr`)** on a dedicated clipboard thread for `> 50 MiB` — zero hook blocking and zero LAN bytes transferred until `Ctrl+V`. |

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
