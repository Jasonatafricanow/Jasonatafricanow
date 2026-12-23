# Jiasen Wang

[简体中文](README.zh-CN.md) · Contact: [JSCSR.Moz@gmail.com](mailto:JSCSR.Moz@gmail.com) · [Architecture Journey](ARCHITECTURE-JOURNEY.md) · [9 Engineering Case Studies](docs/CASE-STUDIES.md) · [LLM Guide (`llms.txt`)](llms.txt)

[![Official MCP Registry](https://img.shields.io/badge/Official%20MCP%20Registry-5%20Live-0A66C2?style=flat-square)](https://registry.modelcontextprotocol.io/v0.1/servers?search=Jasonatafricanow)
[![PyPI](https://img.shields.io/badge/PyPI-3%20Packages%20Live-3775A9?style=flat-square&logo=pypi&logoColor=white)](https://pypi.org/user/jiasenwang/)
[![M8ven Verified Publisher](https://img.shields.io/badge/M8ven-Verified%20Publisher%20%C2%B7%206%20Live-059669?style=flat-square)](https://m8ven.ai/publisher/jasonatafricanow)
[![Glama Claimed](https://img.shields.io/badge/Glama-4%20Claimed%20MCPs-2563EB?style=flat-square)](https://glama.ai/mcp/servers/@Jasonatafricanow/MR-Mem)

**AI-native systems architect building authority-first personal AI infrastructure, wearable telemetry, epistemic cognitive applications, transactional commerce, and cross-platform systems.**

Every repository here — spanning a **5-layer local-first personal AI stack (L0–L4)**, an **epistemic game engine demo**, an **end-to-end retail commerce & offline POS suite**, and **cross-platform desktop & GPU media system forks** — enforces one structural discipline: **decouple unreliable edges and probabilistic models from deterministic state authority.**

---

## The System Landscape — 20 Repositories, One Architecture

> **Public repository accounting:** **21 public GitHub repositories** = **18 original engineering projects** + **2 substantive native forks** (`deskflow`, `trove`) + **1 profile repository** (`Jasonatafricanow`, this page). The landscape diagram below maps all **20 code repositories** (18 original + 2 forks).

<p align="center">
  <img src="assets/system-landscape.svg" alt="Systematic Engineering Landscape: 20 repositories across 5-layer local-first personal AI stack (L0–L4), unified mobile/web control surfaces, cognitive game harness, transactional commerce track, and cross-platform desktop & GPU media forks" width="960">
</p>

<sub>Every layer in Track 1 runs standalone; the core 7-repository server suite composes into an always-on local-first host via Docker Compose in <a href="https://github.com/Jasonatafricanow/Agent-WorkBench">Agent-WorkBench</a>, while edge, mobile, and cognitive surfaces attach on demand. Track 2 proves the same state-authority discipline in physical retail, and the native forks extend cross-device desktop transport and remote-storage / GPU-accelerated media workflows. Full narrative: <a href="ARCHITECTURE-JOURNEY.md">ARCHITECTURE-JOURNEY.md</a>.</sub>

### Verified Engineering Snapshot (At a Glance)

| Proof Dimension | Verified Evidence (Outside `<details>`) |
| :--- | :--- |
| **Offline Tests & CI** | **`6,800+` verified offline tests** across the 14 counted suites in the matrix below — led by **[Mind-Runtime](https://github.com/Jasonatafricanow/Mind-Runtime)** (**`3,524+` collected tests**, 3 green CI workflows: `quality`, `semantic-delta-host`, `historical-tools`), `MR-Mem` (`761` Python + `5` JS SDK), `Agent-WorkBench` (`532`), `Statebar-mcp` (`379`), `LCE` (`360`), `Atlas` (`207`), `miband11` (`201`), `LocalModelService` (`192`), `Nutrition-Tracker-MCP` (`186`), `home-console` (`149`), `HomeHub-Android` (`126+`), `facetide-mcp` (`81`), `ShopifyDataBridge` (`79`), and `Greystone-Manor` (`25`), plus CI-tested suites in `AutoRoute-Gateway`, `MR-Habitat`, `TradingWEB`, and `TradingWEB-POS`. **All 18 original public repositories are CI green** (distinct from upstream macOS signing/runner workflows on the 2 forks `deskflow`/`trove`). |
| **Standalone vs. Composed** | Every Track 1 repo boots **standalone in ~30s** with **zero sibling checkouts and zero cloud API keys** (e.g., `uvx --from mr-mem mr-mem-mcp`, `workdesk serve`, or `Agent-WorkBench/deploy/compose.example.yaml`); only the optional **7-repo NAS host compose** (`Agent-WorkBench/deploy/compose.stack.yaml`) wires sibling services together. |
| **Registries & M8ven Trust** | **Official MCP Registry** (`5` live) · **PyPI OIDC** (`3` packages) · **Glama** (`4` claimed) · **M8ven Verified Publisher** (`6` live): **zero security findings · live re-verified on push** (M8ven's Emerging `B` tier reflects new-repo star count, not code or security defects). |

---

## Deep-Dive Proof Points (Three Flagships)

Architecture diagrams are cheap unless the bottom layers hold up under public benchmarks, noisy hardware sensors, real gameplay constraints, and strict cost budgets:

### 1. [MR-Mem](https://github.com/Jasonatafricanow/MR-Mem) [![PyPI](https://img.shields.io/pypi/v/mr-mem?style=flat-square&color=3775A9&label=)](https://pypi.org/project/mr-mem/) — L2 Long-Term Semantic Authority (`TrueSpan`)

Raw human messages stay immutable in local SQLite WAL; compiled semantic blocks (**SB**s) act only as lightweight bidirectional pointers back to exact original quotes. **Two distinct milestones are kept explicitly separate:**
- **Gen-1 AML 2026 frozen snapshot ([`feat/aml-20261013`](https://github.com/Jasonatafricanow/MR-Mem/tree/feat/aml-20261013))**: scored **`59.78`** (**#26**) under **6 documented competition handicaps** at **¥135** total spend across `~300M` raw input corpus tokens.
- **Gen-2 `main` (`TrueSpan v0.4.6+`, `+299` commits / `+132k` LOC post-AML)**: after empirically disproving HyDE, cross-encoder rerankers, and destructive block rewrites, moved to single-layer atomic spans with local ONNX zero-distribution geometry and **zero query-time LLM calls**.

| Gen-1 AML 2026 Frozen (`feat/aml-20261013`) | Gen-2 `main` (`TrueSpan v0.4.6+`, Post-AML) | Governance & Cost Efficiency |
| :---: | :---: | :---: |
| **`59.78`** (**#26** under **6 documented competition handicaps** · tight top tier: **1.44 pts off OS #1** `61.22` · **4.54 pts off #2** `64.32` · **D1/D2 tied #4**) | **`+299` commits / `+132k` LOC** post-AML · **`82.76%` vs `69.64%`** on `SLQ-60` blind (`0/60` stale pollution) · **`93.36%`** context compression on `Real-30 (n=3)` (`28.4k` vs `428k`) | **`18 / 18`** `[REDACTED]` zero-leak · `Abstain F1: 0.957` · Mode A inline **`-93.75%`** compile LLM calls · **¥135** / `~300M` raw input corpus tokens |

<p align="center">
  <a href="https://github.com/Jasonatafricanow/MR-Mem">
    <img src="https://raw.githubusercontent.com/Jasonatafricanow/MR-Mem/main/docs/images/truespan-vs-rag.svg" alt="Lossy summary RAG vs MR-Mem TrueSpan raw SQLite WAL authority with bidirectional pointers" width="840">
  </a>
</p>

### 2. [miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal) [![Release](https://img.shields.io/github/v/release/Jasonatafricanow/miband11-personal-terminal?style=flat-square&color=0284C7&label=)](https://github.com/Jasonatafricanow/miband11-personal-terminal/releases) — L1 Wearable Sovereignty & AI Closed Loop

Strictly **non-destructive & 100% reversible** on stock Xiaomi Smart Band 11 firmware (`4.100.161`, zero flashing/rooting): direct `SPPv2` Bluetooth bridge, hidden `10 ms` beat-to-beat IBI & `1 Hz` motion extraction, illness-aware adaptive SpO2, pure-Python Lua/LVGL watchface compiler + 4 Vela QuickApps, and a 3-tool governed **`miband-mcp`**.

| Non-Destructive Hardware | Clinical PSG Sleep Audit | Governed AI Loop |
| :---: | :---: | :---: |
| **Zero Flash** · stock FW `4.100.161` · 8-year lossless multi-vendor vault | **305.4 h** dual clinical PSG benchmarks (Walch 2019 + SLPDB) | **3-Tool `miband-mcp`** · 6-layer guardrails · **201 tests** |

<p align="center">
  <a href="https://github.com/Jasonatafricanow/miband11-personal-terminal">
    <img src="https://raw.githubusercontent.com/Jasonatafricanow/miband11-personal-terminal/main/docs/screenshots/hero-watchface.png" alt="Personal Hub custom Lua/LVGL watchface on stock Xiaomi Smart Band 11 firmware" width="760">
  </a>
</p>

### 3. [Greystone-Manor](https://github.com/Jasonatafricanow/Greystone-Manor) [![Release](https://img.shields.io/github/v/release/Jasonatafricanow/Greystone-Manor?style=flat-square&color=0284C7&label=)](https://github.com/Jasonatafricanow/Greystone-Manor/releases) — L4 Epistemic Cognitive Game Harness

Built to prove `MR-Mem` + `Mind-Runtime` go far beyond chat RAG: a playable local detective mystery (`v0.2.0`) where **6 suspects share zero global context** (`per_user` SQLite shards), an in-process **`Mind-Runtime` + `ActionArbiter`** drives autonomous suspect actions, and every lie, belief revision, contradiction, and permanent black-pen redaction executes directly on live `MR-Mem` governance primitives (`after`, `updates`, `contradicts`, `forgets`, `as_of`, `sleep_prepare`) — inspectable live via an embedded dual-tab **`MR-Mem` + `Mind-Runtime` X-Ray** drawer.

| Multi-Tenant Memory + Mind Substrate | Real-Time Observability & Speed | Automated & Playtest Rigor |
| :---: | :---: | :---: |
| **6 isolated SQLite shards** + in-process `Mind-Runtime` & `ActionArbiter` · zero upstream patches · `zh`/`en` live switch | **`< 40 ms`** built-in state-aware engine (+ optional local Ollama) · dual-tab **`MR-Mem` + `Mind-Runtime` X-Ray** + `as_of` | **16 + 9** real `MR-Mem` & `Mind-Runtime` adversarial checks · Chromium blind playtests |

<p align="center">
  <a href="https://github.com/Jasonatafricanow/Greystone-Manor">
    <img src="https://raw.githubusercontent.com/Jasonatafricanow/Greystone-Manor/main/docs/screenshots/en_demo_redaction_xray.gif" alt="Greystone Manor live demo: Censor black-pen redaction triggering irreversible MR-Mem forgets tombstones and as_of time-travel" width="840">
  </a>
</p>

---

## One Invariant, Six Isomorphic Boundaries

Across every layer above, these 20 repositories are not disconnected side projects — each solves the same systems problem (**who owns state authority, what may be derived, and when recovery stays legal**) at a different abstraction boundary:

| Layer | Core Systems Tension | Boundary Contract | Repositories & Real Post-Mortems |
| :--- | :--- | :--- | :--- |
| **L0 · Inference Plane** | Provider rate limits & mid-stream drops corrupt responses | Credential-scoped health; fallback is legal **only before the first client chunk emits** | **[AutoRoute-Gateway](https://github.com/Jasonatafricanow/AutoRoute-Gateway)** · **[LocalModelService](https://github.com/Jasonatafricanow/LocalModelService)** · [Case 6](docs/CASE-STUDIES.md#6-where-fallback-stops-being-legal-in-a-stream) |
| **L1 · Physical Edge** | Vendor clouds lock raw wearable data & burn battery | Zero-flash stock `SPPv2` bridge → local SQLite vault + 6-layer guardrails & owner-certified memory writeback | **[miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal)** · [PSG Audit](https://github.com/Jasonatafricanow/miband11-personal-terminal/blob/main/docs/PSG_VALIDATION_REPORT.md) |
| **L2 · Authority Kernel** | LLM summaries drift, hide conflicts & leak forgotten facts | **Long-term** (`MR-Mem`): raw SQLite WAL is authority, blocks stay pointers. **Now** (`Statebar`): models propose, Python reconciler + sleep-aligned biological day decide | **[MR-Mem](https://github.com/Jasonatafricanow/MR-Mem)** · **[Statebar-mcp](https://github.com/Jasonatafricanow/Statebar-mcp)** · **[LCE](https://github.com/Jasonatafricanow/LCE-Longitudinal-Cognition-Engine)** · [Cases 1–5, 7](docs/CASE-STUDIES.md) |
| **L3 · Control Plane** | Multi-agent writes & retries race or leave half-committed turns | SQLite `BEGIN IMMEDIATE` task/delegation ledger (`ADR-0003` / `ADR-0004`) + explicit commit/abort turn recovery | **[Agent-WorkBench](https://github.com/Jasonatafricanow/Agent-WorkBench)** · **[Mind-Runtime](https://github.com/Jasonatafricanow/Mind-Runtime)** · **[MR-Habitat](https://github.com/Jasonatafricanow/MR-Habitat)** · [Case 8](docs/CASE-STUDIES.md#8-a-rule-that-held-only-because-of-sqlites-lock) |
| **L4 · Surfaces, Gateways & Cognitive Apps** | AI apps leak tokens, overwrite records, fake scores, or split queues | Single-token + QR gateway & LAN/Tailscale failover (`HomeHub-Android`), fail-closed LAN control plane & shared live queue (`home-console`), revisions & photo approval (`Nutrition`), user-only scoring (`facetide`), Sealed Folio (`Atlas`), 6-shard epistemic game harness (`Greystone-Manor`) | **[HomeHub-Android](https://github.com/Jasonatafricanow/HomeHub-Android)** · **[home-console](https://github.com/Jasonatafricanow/home-console)** · **[Nutrition-Tracker-MCP](https://github.com/Jasonatafricanow/Nutrition-Tracker-MCP)** · **[facetide-mcp](https://github.com/Jasonatafricanow/facetide-mcp)** · **[Atlas](https://github.com/Jasonatafricanow/Atlas)** · **[Greystone-Manor](https://github.com/Jasonatafricanow/Greystone-Manor)** |
| **Track 2 · Commerce** | Offline checkouts, retries & dirty CSVs corrupt inventory | Row-locked inventory & integer money, offline `client_ref` idempotency, receiver-owned migration admission | **[TradingWEB](https://github.com/Jasonatafricanow/TradingWEB)** · **[TradingWEB-POS](https://github.com/Jasonatafricanow/TradingWEB-POS)** · **[ShopifyDataBridge](https://github.com/Jasonatafricanow/ShopifyDataBridge)** · [Case 9](docs/CASE-STUDIES.md#9-an-offline-sale-is-a-fact-not-a-request) |

---

## Standardized MCP Protocol Surface

Five standalone layers expose standard **MCP stdio / OCI** contracts — live on **Official MCP Registry** (`5` servers), **PyPI** (OIDC Trusted Publishing, `3` packages), **Glama** (`4` claimed), and **M8ven Verified Publisher** (`6` live: the `5` MCP servers below plus **[Agent-WorkBench](https://m8ven.ai/mcp/jasonatafricanow/agent-workbench)**; zero security findings · live re-verified on push; Emerging `B` tier reflects new-repo star count, not defects):

| Layer | Server | Version | Contract Role | Registry & Trust Links |
| :---: | --- | :---: | --- | --- |
| **L2** | **[MR-Mem](https://github.com/Jasonatafricanow/MR-Mem)** | [![PyPI](https://img.shields.io/pypi/v/mr-mem?style=flat-square&color=3775A9&label=)](https://pypi.org/project/mr-mem/) | Long-term source-backed memory (`add / search / session_search / sleep / purge`) | [PyPI](https://pypi.org/project/mr-mem/) · [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Fmr-mem/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/mr-mem) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/MR-Mem) |
| **L2** | **[Statebar-mcp](https://github.com/Jasonatafricanow/Statebar-mcp)** | [![PyPI](https://img.shields.io/pypi/v/statebar-mcp?style=flat-square&color=3775A9&label=)](https://pypi.org/project/statebar-mcp/) | Zero-dep short-lived current state (reconciler + sleep-aligned biological day) | [PyPI](https://pypi.org/project/statebar-mcp/) · [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Fstatebar-mcp/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/statebar-mcp) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/Statebar-mcp) |
| **L1** | **[miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal)** | [![Release](https://img.shields.io/github/v/release/Jasonatafricanow/miband11-personal-terminal?style=flat-square&color=0284C7&label=)](https://github.com/Jasonatafricanow/miband11-personal-terminal/releases) | 3-tool wearable telemetry & guarded intervention (`query / memory / intervene`) | [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Fmiband-mcp/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/miband11-personal-terminal) · [1-Cmd Demo](https://github.com/Jasonatafricanow/miband11-personal-terminal/blob/main/docs/AI_AGENT_CLOSED_LOOP.md) |
| **L4** | **[facetide-mcp](https://github.com/Jasonatafricanow/facetide-mcp)** | [![PyPI](https://img.shields.io/pypi/v/facetide-mcp?style=flat-square&color=3775A9&label=)](https://pypi.org/project/facetide-mcp/) | Evidence-backed periodic reflection (3-tool loop + 4-view workbench) | [PyPI](https://pypi.org/project/facetide-mcp/) · [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Ffacetide-mcp/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/facetide-mcp) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/facetide-mcp) |
| **L4** | **[Nutrition-Tracker-MCP](https://github.com/Jasonatafricanow/Nutrition-Tracker-MCP)** | [![Release](https://img.shields.io/github/v/release/Jasonatafricanow/Nutrition-Tracker-MCP?style=flat-square&color=0284C7&label=)](https://github.com/Jasonatafricanow/Nutrition-Tracker-MCP/releases) | Household SQLite nutrition ledger (2-tool everyday contract + dashboard) | [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Fnutrition-tracker-mcp/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/nutrition-tracker-mcp) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/Nutrition-Tracker-MCP) |

---

## How I Build & Govern Software

**AI coding agents accelerate implementation; human architecture owns state invariants, failure semantics, and adversarial verification** — see **[9 Engineering Case Studies](docs/CASE-STUDIES.md)** for concrete bugs, false positives, and concurrency races caught in real runs. High-velocity AI-native engineering fails without mechanical guardrails, so all 20 repositories follow four explicit disciplines:

- **Multi-Agent Control Plane & Independent Review**: Cross-session task state, deliverables, and approvals run through `Agent-WorkBench` (`ADR-0003` progressive delegation + risk-tiered read-only review), rather than ad-hoc chat logs.
- **Anti-Entropy Ratchets & Code Density**: Repositories enforce `AGENTS.md` contracts, monotonic Ruff/mypy/ESLint baselines, LOC/complexity caps, and zero empty `catch` blocks — keeping **all 18 original public repositories CI green** (separate from upstream fork workflows in `deskflow`/`trove`).
- **Privacy & Leak-Safe by Construction**: Data-free core repos, automated pre-commit & CI leak scanning (`Atlas`), clean-room synthetic demos that boot in 30s with zero cloud keys, and explicit security hardening commits (`AutoRoute-Gateway`, `LocalModelService`, `ShopifyDataBridge`).
- **Empirical Anti-Overfitting Discipline**: Negative experimental results are retained rather than erased (`LCE`, `MR-Mem`); heuristic patches that fail blind generalization are halted and verified directly against real kernels instead of shadow mocks.

---

## Complete Archive — Verification Matrix, Timeline & Systems Forks

<details>
<summary><strong>Full Portfolio &amp; Verification Matrix (18 Original Repositories by Layer)</strong></summary>

<br>

| Layer | Repository | Stage | Verified Evidence & Honest Open Boundaries |
| :---: | --- | --- | --- |
| **L2** | **[MR-Mem](https://github.com/Jasonatafricanow/MR-Mem)** | Production sidecar | AML 2026 **59.78** (**#26**; tight top tier: 1.44 pts off OS #1 `61.22`, 4.54 pts off #2 `64.32`, D1/D2 tied #4; ¥135 across ~300M raw input corpus tokens); Gen-2 TrueSpan (`SLQ-60` `82.76%` / `0/60` stale, `Real-30 (n=3)` `93.36%` compression, Mode A `-93.75%` LLM compile calls, `Abstain F1=0.957`, `18/18` zero-leak redaction, `17.8×` search P50 speedup, `>110×` `project_tree`), **761 Python + 5 JS SDK tests** (`quality`/`privacy` CI green), PyPI + Official Registry + Glama + M8ven Live |
| **L2** | **[Statebar-mcp](https://github.com/Jasonatafricanow/Statebar-mcp)** | Daily use | Zero-dep MCP stdio + REST short-lived state, strict admission + host-extracted observations + TTL pruning + `/v1/signals`, sleep-aligned biological day, **379 tests** (`CI` + wheel cold-start gate green), PyPI + Official Registry + Glama + M8ven Live |
| **L2** | **[LCE](https://github.com/Jasonatafricanow/LCE-Longitudinal-Cognition-Engine)** | Research v1 closed | **360 tests** (`verify.py` / `pytest`), no-future / negative controls & retained negative results; active longitudinal work continues inside `MR-Mem` |
| **L1** | **[miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal)** | Daily personal use | Zero-cloud Mi Band 11 (`4.100.161`) SPPv2 Kotlin bridge + Sleep v2.1 (305.4 h dual PSG audit) + adaptive SmartSpO2 + Pro Sports v3 + WatchFace V2 + 4 Vela QuickApps + Clinical Ledger RBAC + 3-tool `miband-mcp`; **201 tests** (`CI` green), Official Registry + M8ven Live |
| **L3** | **[Agent-WorkBench](https://github.com/Jasonatafricanow/Agent-WorkBench)** | Daily deployed control plane | SQLite `BEGIN IMMEDIATE` Schema v33 (`v0.3.1`) task/event/delegation authority (`ADR-0003`, `ADR-0004`, `ADR-0008` `git worktree` isolation), `MR-Mem` `task_memory_links` & `pipeline_export_timeline`, Statebar DND bridge, 5-view dashboard, core 7-repo Docker Compose hub, **532 offline tests** (`463` core + `53` host + `16` Node; `quality` CI green), M8ven Live |
| **L3** | **[Mind-Runtime](https://github.com/Jasonatafricanow/Mind-Runtime)** | Active runtime (`v0.3.4`) | Persistent Soul/Body boundary, commit/abort turn recovery, cross-restart proactive delivery ledger, read-only Observation Window, dual-mode `MR-Mem v0.4.6` integration, **3,524+ collected tests** (`quality` / `semantic-delta-host` / `historical-tools` CI green) |
| **L3** | **[MR-Habitat](https://github.com/Jasonatafricanow/MR-Habitat)** | Bounded 3D prototype | Procedural spatial presence driven by TTL semantic events (`CI` green); intentionally projection-only |
| **L4** | **[HomeHub-Android](https://github.com/Jasonatafricanow/HomeHub-Android)** | Daily mobile hub (`v1.5.21`) | 5-Tab Jetpack Compose client + unified Python `nas-gateway` (`v1.3.4`): 1 Owner Token + CameraX QR challenge login, automatic LAN ↔ Tailscale failover, native SSE agent chat, Mihomo proxy control, in-app noVNC overlay, Health Connect + BLE bridge, 4 home-screen widgets & fnOS FPK (`CI` green: 100+ Android + 26 gateway tests) |
| **L4** | **[home-console](https://github.com/Jasonatafricanow/home-console)** | Daily LAN control plane | Fail-closed Next.js 16 multi-agent chat & 9-module ops console: shared Telegram live queue, masked hot-reload `models.json`, server-side encrypted vault, RO SQLite StateBar/MR-Mem `/forget` & Mihomo YAML rollback backups, **149 tests** (`CI` green) |
| **L4** | **[Greystone-Manor](https://github.com/Jasonatafricanow/Greystone-Manor)** | Playable reference demo (`v0.2.0`) | In-process `MR-Mem` + `Mind-Runtime` (`MR`) + `ActionArbiter` cognitive detective game harness: 6 isolated SQLite shards, `after`/`updates`/`contradicts`/`forgets`, `[REDACTED]` + `as_of` dual-tab X-Ray drawer, `A -> A'` conservation, `< 40 ms` built-in engine (+ local Ollama), `zh`/`en` live UI, **16 + 9** real `MR-Mem` / `MR` invariant checks (`CI` green) |
| **L4** | **[facetide-mcp](https://github.com/Jasonatafricanow/facetide-mcp)** | Tested MCP + workbench | Compact 3-tool periodic reflection contract + 4-view `facetide-web` + read-only MR-Mem v0.2 export adapter, **81 tests** (`Python CI` green); PyPI + Official Registry + Glama + M8ven Live |
| **L4** | **[Nutrition-Tracker-MCP](https://github.com/Jasonatafricanow/Nutrition-Tracker-MCP)** | Daily household use | 2-tool everyday MCP contract + opt-in packs + two-step photo approval + audited revisions + SQLite dashboard, **186 tests** across Node 22/24 CI & tarball cold-start gate; Official Registry + Glama + M8ven Live |
| **L4** | **[Atlas](https://github.com/Jasonatafricanow/Atlas)** | Data-free corpus & folio UI | Evidence-gated offline SQLite graph, full multi-lens paper UI (`original.html` + SHA-256 `Sealed Folio`), read-only MR-Mem reader, **178 Python + 29 UI tests** + zero-leak `quality-and-leak-scan` CI green |
| **L0** | **[AutoRoute-Gateway](https://github.com/Jasonatafricanow/AutoRoute-Gateway)** | Infrastructure | Multi-provider/credential LLM routing (`provider != credential != model`), hard stream response-commit boundary, Gate D 10/10 acceptance (`CI` green) |
| **L0** | **[LocalModelService](https://github.com/Jasonatafricanow/LocalModelService)** | Infrastructure | Local-first FastAPI OpenAI-compatible Ollama boundary, fail-closed loopback auth & owner-partitioned sessions, **192 tests** (`CI` green) |
| **T2** | **[TradingWEB](https://github.com/Jasonatafricanow/TradingWEB)** | Operational engineering | Unified storefront & ERP backend (EN/ZH/PT): row-locked inventory, integer minor-unit money, RBAC/audit, POS & migration contracts (`CI` green) |
| **T2** | **[TradingWEB-POS](https://github.com/Jasonatafricanow/TradingWEB-POS)** | Feature-complete client | Offline-first React Native/Expo POS (`client_ref` idempotency, `offline_replay` facts, atomic returns, shift audit); first frame `333 → 274.5 ms`, APK `-59.3%` (`CI` green) |
| **T2** | **[ShopifyDataBridge](https://github.com/Jasonatafricanow/ShopifyDataBridge)** | Migration boundary | Authenticated CSV migration sender preserving stable Shopify source IDs with receiver-owned writes, **79 tests** (`CI` green) |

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
| **Sep** | `LCE v1.0.0` engineering closure; `MR-Mem` extracted as standalone sidecar from `Mind-Runtime` |
| **Oct** | Frozen AML 2026 submission (`feat/aml-20261013`); launched `Nutrition-Tracker-MCP` & `Atlas` |
| **Nov** | AML 2026 official leaderboard **59.78** (1.44 pts off OS #1, D1/D2 tied #4); built & deployed `Agent-WorkBench` and `facetide-mcp` |
| **Dec** | Shipped Gen-2 `MR-Mem` TrueSpan (`v0.4.6`), `miband11-personal-terminal` (`v2.5.1`, SPPv2 + Sleep v2.1 / 305.4 h PSG + adaptive SmartSpO2 + 3-tool MCP), `HomeHub-Android` (`v1.5.21`, unified NAS gateway + QR login + 5-tab Compose client), `home-console` (fail-closed LAN control plane & live chat, 149 tests), `Greystone-Manor` (`v0.2.0`: `MR-Mem` + `Mind-Runtime` + `ActionArbiter`), `Agent-WorkBench` (`v0.3.1` Schema v33 / `ADR-0008`, 532 tests), `Mind-Runtime` (`v0.3.4`), PyPI OIDC (3 packages), Official MCP Registry (5 live), Glama (4 claimed), M8ven Verified Publisher (6 live), and cross-repo anti-entropy hardening |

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

Further reading: **[Architecture Notes Across Project Lines](ARCHITECTURE-JOURNEY.md)** · **[9 Engineering Case Studies](docs/CASE-STUDIES.md)**.
