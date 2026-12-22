# Jiasen Wang

[简体中文](README.zh-CN.md) · Contact: [JSCSR.Moz@gmail.com](mailto:JSCSR.Moz@gmail.com) · [Architecture Journey](ARCHITECTURE-JOURNEY.md) · [9 Engineering Case Studies](docs/CASE-STUDIES.md)

[![Official MCP Registry](https://img.shields.io/badge/Official%20MCP%20Registry-5%20Live-0A66C2?style=flat-square)](https://registry.modelcontextprotocol.io/v0.1/servers?search=Jasonatafricanow)
[![PyPI](https://img.shields.io/badge/PyPI-3%20Packages%20Live-3775A9?style=flat-square&logo=pypi&logoColor=white)](https://pypi.org/user/jiasenwang/)
[![M8ven Verified Publisher](https://img.shields.io/badge/M8ven-Verified%20Publisher%20%C2%B7%206%20Live-059669?style=flat-square)](https://m8ven.ai/publisher/jasonatafricanow)
[![Glama Claimed](https://img.shields.io/badge/Glama-4%20Claimed%20MCPs-2563EB?style=flat-square)](https://glama.ai/mcp/servers/@Jasonatafricanow/MR-Mem)

**Systems architect building authority-first AI infrastructure, wearable telemetry, and transactional software.**

Every repository here — across a **5-layer local-first personal AI stack**, an **end-to-end retail commerce suite**, and **native C++/Swift/Rust system forks** — applies one structural discipline: **decouple unreliable edges and probabilistic models from deterministic state authority.**

---

## The System Landscape — 17 Repositories, One Architecture

<p align="center">
  <img src="assets/system-landscape.svg" alt="Systematic Engineering Landscape: 5-layer local-first personal AI stack (L0–L4), transactional commerce track, and C++/Swift/Rust systems forks" width="960">
</p>

<sub>Every layer in Track 1 runs standalone and composes into one local-first host via Docker Compose in <a href="https://github.com/Jasonatafricanow/Agent-WorkBench">Agent-WorkBench</a>. Track 2 shows the exact same authority discipline proved in physical retail before AI. Full cross-line narrative: <a href="ARCHITECTURE-JOURNEY.md">ARCHITECTURE-JOURNEY.md</a>.</sub>

---

## Deep-Dive Proof Points (Two Flagships)

Architecture diagrams are cheap unless the bottom layers hold up under real benchmarks, noisy sensors, and strict cost budgets. Two repositories show the engineering depth end-to-end:

### 1. [MR-Mem](https://github.com/Jasonatafricanow/MR-Mem) [![PyPI](https://img.shields.io/pypi/v/mr-mem?style=flat-square&color=3775A9&label=)](https://pypi.org/project/mr-mem/) — L2 Long-Term Semantic Authority

Raw human messages stay immutable in local SQLite WAL; compiled semantic blocks (**SB**s) act only as lightweight pointers back to exact original quotes — eliminating summary drift, silent overwrites, and forget leaks.

| AML 2026 Cycle 2 (Full Track) | Zero-Leak Forgetting & Abstention | Raw Input Corpus Cost |
| :---: | :---: | :---: |
| **`59.78`** · **1.44 pts off OS #1** (`61.22`) · **4.54 pts off #2** (`64.32`) · **D1/D2 tied #4** | **`18 / 18`** co-located `[REDACTED]` · `Abstain F1 = 0.957` | **¥135** (~¥0.45/1M) across **~300M raw input corpus tokens** (`32` sources, `6,000+` instances) |

<p align="center">
  <a href="https://github.com/Jasonatafricanow/MR-Mem">
    <img src="https://raw.githubusercontent.com/Jasonatafricanow/MR-Mem/main/docs/images/truespan-vs-rag.svg" alt="Lossy summary RAG vs MR-Mem TrueSpan raw SQLite WAL authority with bidirectional pointers" width="840">
  </a>
</p>

### 2. [miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal) [![Release](https://img.shields.io/github/v/release/Jasonatafricanow/miband11-personal-terminal?style=flat-square&color=0284C7&label=)](https://github.com/Jasonatafricanow/miband11-personal-terminal/releases) — L1 Wearable Sovereignty & AI Closed Loop

Strictly **non-destructive & 100% reversible** on stock Xiaomi Smart Band 11 firmware (`4.100.161`, zero flashing/rooting): direct `SPPv2` Bluetooth bridge, hidden `10 ms` beat-to-beat IBI & `1 Hz` motion extraction, illness-aware adaptive SpO2, pure-Python Lua/LVGL watchface compiler + 4 Vela QuickApps, and a 3-tool governed **`miband-mcp`**.

| Non-Destructive Hardware | Clinical PSG Sleep Audit | Governed AI Loop |
| :---: | :---: | :---: |
| **Zero Flash** · stock FW `4.100.161` · 8-year lossless vault | **305.4 h** dual PSG benchmarks (Walch 2019 + SLPDB) | **3-Tool `miband-mcp`** · 6-layer guardrails · **187 tests** |

<p align="center">
  <a href="https://github.com/Jasonatafricanow/miband11-personal-terminal">
    <img src="https://raw.githubusercontent.com/Jasonatafricanow/miband11-personal-terminal/main/docs/screenshots/hero-watchface.png" alt="Personal Hub custom Lua/LVGL watchface on stock Xiaomi Smart Band 11 firmware" width="760">
  </a>
</p>

---

## One Invariant, Six Isomorphic Boundaries

Across every layer above, the repositories are not disconnected side projects — each solves the same systems problem (**who owns state authority, what may be derived, and when recovery stays legal**) at a different abstraction boundary:

| Layer | Core Systems Tension | Boundary Contract | Repositories & Real Post-Mortems |
| :--- | :--- | :--- | :--- |
| **L0 · Inference Plane** | Provider rate limits & mid-stream drops corrupt responses | Credential-scoped health; fallback is legal **only before the first client chunk emits** | **[AutoRoute-Gateway](https://github.com/Jasonatafricanow/AutoRoute-Gateway)** · **[LocalModelService](https://github.com/Jasonatafricanow/LocalModelService)** · [Case 6](docs/CASE-STUDIES.md#6-where-fallback-stops-being-legal-in-a-stream) |
| **L1 · Physical Edge** | Vendor clouds lock raw wearable data & burn battery | Zero-flash stock `SPPv2` bridge → local SQLite vault + 6-layer guardrails & owner-certified memory writeback | **[miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal)** · [PSG Audit](https://github.com/Jasonatafricanow/miband11-personal-terminal/blob/main/docs/PSG_VALIDATION_REPORT.md) |
| **L2 · Authority Kernel** | LLM summaries drift, hide conflicts & leak forgotten facts | **Long-term** (`MR-Mem`): raw SQLite WAL is authority, blocks stay pointers. **Now** (`Statebar`): models propose, Python reconciler + sleep-aligned biological day decide | **[MR-Mem](https://github.com/Jasonatafricanow/MR-Mem)** · **[Statebar-mcp](https://github.com/Jasonatafricanow/Statebar-mcp)** · **[LCE](https://github.com/Jasonatafricanow/LCE-Longitudinal-Cognition-Engine)** · [Cases 1–5, 7](docs/CASE-STUDIES.md) |
| **L3 · Control Plane** | Multi-agent writes & retries race or leave half-committed turns | SQLite `BEGIN IMMEDIATE` task/delegation ledger (`ADR-0003`) + explicit commit/abort turn recovery | **[Agent-WorkBench](https://github.com/Jasonatafricanow/Agent-WorkBench)** · **[Mind-Runtime](https://github.com/Jasonatafricanow/Mind-Runtime)** · **[MR-Habitat](https://github.com/Jasonatafricanow/MR-Habitat)** · [Case 8](docs/CASE-STUDIES.md#8-a-rule-that-held-only-because-of-sqlites-lock) |
| **L4 · Domain Surfaces** | AI apps silently overwrite user records or fabricate scores | Revisions over overwrites, photo estimates need approval (`Nutrition`), AI drafts 7+2 but **only the user scores** (`facetide`), no source span = no merge (`Atlas`) | **[Nutrition-Tracker-MCP](https://github.com/Jasonatafricanow/Nutrition-Tracker-MCP)** · **[facetide-mcp](https://github.com/Jasonatafricanow/facetide-mcp)** · **[Atlas](https://github.com/Jasonatafricanow/Atlas)** |
| **Track 2 · Commerce** | Offline checkouts, retries & dirty CSVs corrupt inventory | Row-locked inventory & integer money, offline `client_ref` idempotency, receiver-owned migration admission | **[TradingWEB](https://github.com/Jasonatafricanow/TradingWEB)** · **[TradingWEB-POS](https://github.com/Jasonatafricanow/TradingWEB-POS)** · **[ShopifyDataBridge](https://github.com/Jasonatafricanow/ShopifyDataBridge)** · [Case 9](docs/CASE-STUDIES.md#9-an-offline-sale-is-a-fact-not-a-request) |

---

## Standardized MCP Protocol Surface

Five standalone layers of the stack expose standard **MCP stdio / OCI** contracts — live on **Official MCP Registry**, **PyPI** (OIDC Trusted Publishing), **M8ven Verified Publisher**, and **Glama**:

| Layer | Server | Version | Contract Role | Registry & Trust Links |
| :---: | --- | :---: | --- | --- |
| **L2** | **[MR-Mem](https://github.com/Jasonatafricanow/MR-Mem)** | [![PyPI](https://img.shields.io/pypi/v/mr-mem?style=flat-square&color=3775A9&label=)](https://pypi.org/project/mr-mem/) | Long-term source-backed memory (`add / search / session_search / sleep / purge`) | [PyPI](https://pypi.org/project/mr-mem/) · [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Fmr-mem/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/mr-mem) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/MR-Mem) |
| **L2** | **[Statebar-mcp](https://github.com/Jasonatafricanow/Statebar-mcp)** | [![PyPI](https://img.shields.io/pypi/v/statebar-mcp?style=flat-square&color=3775A9&label=)](https://pypi.org/project/statebar-mcp/) | Zero-dep short-lived current state (reconciler + sleep-aligned biological day) | [PyPI](https://pypi.org/project/statebar-mcp/) · [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Fstatebar-mcp/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/statebar-mcp) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/Statebar-mcp) |
| **L1** | **[miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal)** | [![Release](https://img.shields.io/github/v/release/Jasonatafricanow/miband11-personal-terminal?style=flat-square&color=0284C7&label=)](https://github.com/Jasonatafricanow/miband11-personal-terminal/releases) | 3-tool wearable telemetry & guarded intervention (`query / memory / intervene`) | [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Fmiband-mcp/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/miband11-personal-terminal) · [1-Cmd Demo](https://github.com/Jasonatafricanow/miband11-personal-terminal/blob/main/docs/AI_AGENT_CLOSED_LOOP.md) |
| **L4** | **[facetide-mcp](https://github.com/Jasonatafricanow/facetide-mcp)** | [![PyPI](https://img.shields.io/pypi/v/facetide-mcp?style=flat-square&color=3775A9&label=)](https://pypi.org/project/facetide-mcp/) | Evidence-backed periodic reflection (3-tool loop + 4-view workbench) | [PyPI](https://pypi.org/project/facetide-mcp/) · [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Ffacetide-mcp/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/facetide-mcp) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/facetide-mcp) |
| **L4** | **[Nutrition-Tracker-MCP](https://github.com/Jasonatafricanow/Nutrition-Tracker-MCP)** | [![Release](https://img.shields.io/github/v/release/Jasonatafricanow/Nutrition-Tracker-MCP?style=flat-square&color=0284C7&label=)](https://github.com/Jasonatafricanow/Nutrition-Tracker-MCP/releases) | Household SQLite nutrition ledger (2-tool everyday contract + dashboard) | [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Fnutrition-tracker-mcp/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/nutrition-tracker-mcp) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/Nutrition-Tracker-MCP) |

---

## Complete Archive — Verification Matrix, Timeline & Systems Forks

<details>
<summary><strong>Full Portfolio &amp; Verification Matrix (15 Original Repositories by Layer)</strong></summary>

<br>

| Layer | Repository | Stage | Verified Evidence & Honest Open Boundaries |
| :---: | --- | --- | --- |
| **L2** | **[MR-Mem](https://github.com/Jasonatafricanow/MR-Mem)** | Production sidecar | AML 2026 **59.78** (1.44 pts off OS #1 `61.22`, 4.54 pts off #2 `64.32`, D1/D2 tied #4; ¥135 across ~300M raw input corpus tokens on one 7.8 GB VM); TrueSpan (`Abstain F1=0.957`, `18/18` zero-leak redaction, `17.8×` search P50 speedup, `span_assets`, `session_search`, `defer_compile`, `export_timeline`, `>110×` `project_tree`), `quality`/`privacy` CI green, PyPI + Official Registry + Glama + M8ven Live; Path B in silent observation |
| **L2** | **[Statebar-mcp](https://github.com/Jasonatafricanow/Statebar-mcp)** | Daily use | Zero-dep MCP stdio + REST short-lived state, strict admission + TTL pruning + `/v1/signals`, sleep-aware biological day, **375 tests** (`CI` + wheel cold-start gate green), PyPI + Official Registry + Glama + M8ven Live |
| **L2** | **[LCE](https://github.com/Jasonatafricanow/LCE-Longitudinal-Cognition-Engine)** | Research v1 closed | 139 tests, no-future / negative controls & retained negative results; active longitudinal work continues inside MR-Mem |
| **L1** | **[miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal)** | Daily personal use | Zero-cloud Mi Band 11 (`4.100.161`) SPPv2 Kotlin bridge + Sleep v2.1 (305.4 h dual PSG audit) + adaptive SmartSpO2 + Pro Sports v3 + Clinical Ledger RBAC + 3-tool `miband-mcp`; **187 tests** (`CI` green), Official Registry + M8ven Live; 48–72 h clean battery baseline in progress |
| **L3** | **[Agent-WorkBench](https://github.com/Jasonatafricanow/Agent-WorkBench)** | Daily deployed backend | SQLite `BEGIN IMMEDIATE` Schema v31 task/event/delegation authority (`ADR-0003`), MR-Mem `task_memory_links` & `pipeline_export_timeline`, Statebar DND bridge, 5-view dashboard, Docker Compose hub, **463 offline tests** (`quality` CI green), M8ven Live |
| **L3** | **[Mind-Runtime](https://github.com/Jasonatafricanow/Mind-Runtime)** | Research harness | Persistent Soul/Body boundary, commit/abort turn recovery, Observation Window, pinned `MR-Mem` (`quality` / `semantic-delta-host` / `historical-tools` CI green); live causal experience-to-behavior validation open |
| **L3** | **[MR-Habitat](https://github.com/Jasonatafricanow/MR-Habitat)** | Bounded 3D prototype | Procedural spatial presence driven by mock events (`CI` green); intentionally projection-only |
| **L4** | **[facetide-mcp](https://github.com/Jasonatafricanow/facetide-mcp)** | Tested MCP + workbench | Compact 3-tool periodic reflection contract + 4-view `facetide-web` + read-only MR-Mem export adapter (`Python CI` green); PyPI + Official Registry + Glama + M8ven `Code + Sandbox + Live` |
| **L4** | **[Nutrition-Tracker-MCP](https://github.com/Jasonatafricanow/Nutrition-Tracker-MCP)** | Daily household use | 2-tool everyday MCP contract + opt-in packs + fridge/pantry shelf-life & supplement CRUD + SQLite dashboard, **183 tests** across Node 22/24 CI & tarball cold-start gate; Official Registry + Glama + M8ven Live |
| **L4** | **[Atlas](https://github.com/Jasonatafricanow/Atlas)** | Data-free corpus framework | Offline SQLite graph, entity index, pre-commit leak scanner (`leak-scan` CI green), read-only MR-Mem reader |
| **L0** | **[AutoRoute-Gateway](https://github.com/Jasonatafricanow/AutoRoute-Gateway)** | Infrastructure | Multi-provider/credential LLM routing (`provider != credential != model`), Gate D 10/10 acceptance (`CI` green) |
| **L0** | **[LocalModelService](https://github.com/Jasonatafricanow/LocalModelService)** | Infrastructure | Local-first FastAPI OpenAI-compatible Ollama wrapper, loopback-by-default auth & sessions (`CI` green) |
| **T2** | **[TradingWEB](https://github.com/Jasonatafricanow/TradingWEB)** | Operational engineering | Storefront & ops backend: row-locked inventory, integer minor-unit money, RBAC/audit, POS & migration contracts (`CI` green) |
| **T2** | **[TradingWEB-POS](https://github.com/Jasonatafricanow/TradingWEB-POS)** | Feature-complete client | Offline-first Android POS (`client_ref` idempotency, atomic returns, shift cash audit); first frame `333 → 274.5 ms`, APK `-59.3%` |
| **T2** | **[ShopifyDataBridge](https://github.com/Jasonatafricanow/ShopifyDataBridge)** | Migration boundary | Authenticated CSV migration sender preserving stable Shopify source IDs with receiver-owned admission (`CI` green) |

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
| **Nov** | AML 2026 official leaderboard **59.78** (1.44 pts off OS #1, D1/D2 tied #4); built & deployed `Agent-WorkBench` and `facetide-mcp` |
| **Dec** | Shipped `miband11-personal-terminal` (SPPv2, Sleep v2.1 + 305.4 h PSG audit, adaptive SmartSpO2, Pro Sports v3, 4 QuickApps, Clinical Ledger RBAC & 3-tool MCP), `MR-Mem` TrueSpan (`span_assets`, `session_search`, abstention gate, zero-leak redaction), `Agent-WorkBench` Schema v31, plus PyPI OIDC (3 packages), Official MCP Registry (5 live), Glama (4 claimed), and M8ven Verified Publisher (6 live) |

</details>

<details>
<summary><strong>Native Systems Forks &amp; Upstream Contributions (deskflow · trove)</strong></summary>

<br>

Two retained public forks carry substantive systems engineering extensions built for daily production use:

| Fork (Upstream) | Stack | Key Improvements & Upstream Links |
| --- | --- | --- |
| **[deskflow](https://github.com/Jasonatafricanow/deskflow/tree/perf/png-clipboard-opt)** (`deskflow/deskflow`, `perf/png-clipboard-opt`) | C++ · Win32 · OpenSSL TLS 1.3 | **Low-latency Win32 clipboard & large-file transfer** (+3.2k LOC C++ + unit tests): direct **PNG clipboard passthrough** (zlib L1, delayed DIB, 64 KB TLS writes) + **hybrid Win32 file transfer** (inline `<= 50 MiB`, ephemeral local TLS 1.3 LAN server with `CF_HDROP` delayed rendering for `> 50 MiB` — zero bytes transferred until `Ctrl+V`). |
| **[trove](https://github.com/Jasonatafricanow/trove)** (`RAINAZE/trove`, +18 commits on `main`) | Swift · Metal · Rust · Docker | **5-phase architecture extension** ([`CHANGELOG.md`](https://github.com/Jasonatafricanow/trove/blob/main/CHANGELOG.md)): unified `StorageProvider` for **SMB NAS, WebDAV, and Google Drive** with bounded LRU cache; **External GPU Taxonomy & Tagging Workbench** (Docker GPU worker + Colab L4 hot-backup + vLLM `guided_json`, native macOS UI); disguised animated WebP/GIF/APNG/AVIF support & Xcode 16.4 / Swift 6.1 fixes. Upstream PRs: [`RAINAZE/trove#1`](https://github.com/RAINAZE/trove/pull/1), [`RAINAZE/trove#2`](https://github.com/RAINAZE/trove/pull/2). |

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
