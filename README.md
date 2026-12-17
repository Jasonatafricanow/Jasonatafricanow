# Jiasen Wang

[中文](README.zh-CN.md) · Contact: [JSCSR.Moz@gmail.com](mailto:JSCSR.Moz@gmail.com)

[![Official MCP Registry](https://img.shields.io/badge/Official%20MCP%20Registry-4%20Servers-0A66C2)](https://registry.modelcontextprotocol.io/v0.1/servers?search=Jasonatafricanow)
[![M8ven Verified Publisher](https://img.shields.io/badge/M8ven-Verified%20Publisher%20%C2%B7%205%20Live-059669)](https://m8ven.ai/publisher/jasonatafricanow)
[![Glama Claimed](https://img.shields.io/badge/Glama-4%20Claimed%20MCPs-2563EB)](https://glama.ai/mcp/servers/@Jasonatafricanow/MR-Mem)

**AI-native system architecture, agent infrastructure & foundational research** alongside **end-to-end operational software delivery**.

My work centers on a single question across both tracks: **how stateful systems preserve authority, provenance, and recovery across failures, retries, and time**. Rather than treating larger prompts or looser abstractions as substitutes for contracts, these repositories separate probabilistic generation from deterministic state transitions.

> **If you read one repository, read [MR-Mem](https://github.com/Jasonatafricanow/MR-Mem)** (AML 2026 Round 2 Full track: **59.78** overall / **#26**, **tied #4** on D1 & D2 memory governance for **¥135**; now `TrueSpan v0.4.4` with zero-output abstention gate & co-located forget redaction) — or **[miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal)** (cloud-free Mi Band 11 personal terminal, SPPv2 direct Bluetooth, 10 ms IBI / 1 Hz motion HMM sleep calibration audited on 220.4 h clinical PSG, and 3-tool `miband-mcp`).
>
> **If you read one document, read the [Engineering Case Studies](docs/CASE-STUDIES.md)**: nine short cases of a problem, the judgment made, the evidence, and what was corrected.

What MR-Mem does, in one example (messages made up; field names are the real ones):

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

Terms used in these repos: **SB** = semantic block, one matter being talked about · **Line** = how that matter moved on over time · **stretch** = a finished piece of a Line, summarized once · **Path A** = MR-Mem hands finished threads to LCE as Lines · **Path B** = LCE grows Lines itself from the semantic blocks.

---

## What This Portfolio Shows

| Ability | Where to look | One piece of evidence |
| --- | --- | --- |
| **Architecture design** | [MR-Mem ADR-0001](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/ADR-0001-SIDECAR-MEMORY-BOUNDARY.md) · [AutoRoute-Gateway](https://github.com/Jasonatafricanow/AutoRoute-Gateway#request-flow) · [Agent-WorkBench ADRs](https://github.com/Jasonatafricanow/Agent-WorkBench/tree/main/docs) | One rule across every repo: the source is the authority, model output is a projection. Streaming fallback is legal only before the first client-visible chunk ([case 6](docs/CASE-STUDIES.md#6-where-fallback-stops-being-legal-in-a-stream)). |
| **Understanding AI systems** | [MR-Mem results and cost](https://github.com/Jasonatafricanow/MR-Mem#aml-2026-results-and-cost) · [technical report](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/TECHNICAL_REPORT.md) | Compile once, never re-read: ¥135 against a ¥3,000–5,000 estimate ([case 7](docs/CASE-STUDIES.md#7-135-for-a-300m-token-benchmark)). The assistant's own words are not facts ([case 1](docs/CASE-STUDIES.md#1-the-assistants-plan-became-a-fact)). |
| **Finding and correcting errors** | [MR-Mem DEVLOG](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/DEVLOG.md) · [LCE: why the pipeline changed](https://github.com/Jasonatafricanow/LCE-Longitudinal-Cognition-Engine#why-the-pipeline-changed) | A post-mortem found the readout dropped source words: evidence recall 51.8% → 89.4% ([case 2](docs/CASE-STUDIES.md#2-the-design-said-one-thing-the-readout-did-another)). A rewrite with green CI was abandoned after audit ([case 4](docs/CASE-STUDIES.md#4-dropping-a-rewrite-that-passed-ci)). |
| **Measuring honestly** | [MR-Mem report §3.7](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/TECHNICAL_REPORT.md) · [LCE](https://github.com/Jasonatafricanow/LCE-Longitudinal-Cognition-Engine) | Answer noise measured (same readout: 59.5 vs 57.2), every comparison answered twice; an inconclusive experiment kept as NO-CONCLUSION ([case 3](docs/CASE-STUDIES.md#3-measuring-through-answer-noise)). |

## How the Repositories Fit Together

```mermaid
flowchart TB
  subgraph T2["Track 2 · Commerce delivery"]
    direction TB
    TW["<b>TradingWEB</b><br/>storefront and operations backend"]
    POS["TradingWEB-POS<br/>offline-first POS"]
    SDB["ShopifyDataBridge<br/>migration sender"]
    POS --> TW
    SDB --> TW
  end
  subgraph T1["Track 1 · AI-native systems"]
    direction TB
    WB["Agent-WorkBench<br/>tasks, events, delegation"]
    MRM["<b>MR-Mem</b> (start here)<br/>source-backed semantic memory"]
    LCE["LCE<br/>longitudinal cognition research"]
    MR["Mind-Runtime<br/>agent state harness"]
    SB["Statebar-mcp<br/>short-lived current state"]
    GW["AutoRoute-Gateway<br/>LLM routing and fallback"]
    LMS["LocalModelService<br/>local inference"]
    MB["<b>miband11-personal-terminal</b><br/>cloud-free Mi Band 11 · SPPv2 · 3-tool MCP"]
    APPS["facetide-mcp · Atlas ·<br/>Nutrition-Tracker-MCP · MR-Habitat<br/>local-first applications"]
    WB -->|bounded context| MRM
    MR -->|memory subsystem extracted into| MRM
    MRM -->|Lines feed| LCE
    MR -.->|current state| SB
    GW -.->|local upstream| LMS
    MB -->|scoped health memory & state| MRM
    MB -.->|live observations| SB
    APPS -.->|facetide: optional read-only adapter| MRM
  end
```

Solid arrows are implemented links; dotted arrows are optional or in-progress integrations. The diagram shows ownership boundaries, not one monolithic deployment.

---

## Delivery Timeline (2026)

Shipped every month since May. Default branches look short because long local histories were squashed or kept on `archive/*` branches before publishing.

| Month | Delivered |
| --- | --- |
| May | TradingWEB from v0.3 to v0.5 in one week (roles, auth, multi-SKU, transfers, bulk import/export); ShopifyDataBridge and LocalModelService started |
| Jun | TradingWEB design system, back-office rebuild, payment verification, Shopify import receiver |
| Jul | TradingWEB-POS built as 14 tasks (07-11 → 07-25): offline sync state machine, atomic returns, PIN, approvals, shift cash audit |
| Aug | POS performance pass (first frame 333 → 274.5 ms, APK −59.3%); Statebar `v0.1.0-rc1`; AutoRoute-Gateway passes Gate D; Mind-Runtime published; 11 repositories closed out on 08-30 |
| Sep | LCE `v1.0.0` (09-09, 139 tests); MR-Mem split out of Mind-Runtime |
| Oct | AML 2026 submission frozen; Nutrition-Tracker-MCP and Atlas started |
| Nov | AML leaderboard 59.78 (#26, D1/D2 tied #4); Agent-WorkBench built and deployed |
| Dec | **miband11-personal-terminal `v2.2.0`** (cloud-free Mi Band 11 SPPv2 Kotlin bridge, 10 ms IBI / 1 Hz motion HMM sleep calibration audited on PhysioNet Walch 2019 N=31 / 220.4 h PSG, Lua/LVGL watchface & 4 Vela QuickApps, 3-tool `miband-mcp` with 6-layer guardrails); **MR-Mem TrueSpan `v0.4.1 → v0.4.4`** (zero-output `gemini-decision-1` abstention gate `F1=0.957` / `-32.3%` readout tokens at `$0.00038`/query, `Real-30` `93.36%` context compression, `18/18` zero-leak co-located redaction, `17.8x` concurrent search P50 speedup); **4 MCP servers** published to **Official MCP Registry** (GHCR OCI + OIDC) & **Glama** (`author:claimed`), **5 repos** verified live on **M8ven** |

## Core Invariants

Across commerce backends, offline clients, LLM gateways, and persistent agent memory, the same architectural boundaries recur:

```text
temporary work      != committed effect
parsed input        != admitted state
candidate           != accepted state
retrieval           != authority
projection          != source of truth
```

In the AI/agent architecture, execution and authority are explicitly partitioned across independent boundaries rather than collapsed into a single loop:

```text
External events ──▶ Agent-WorkBench SQL (tasks, events, timers, delegation)
                         │
                 durable wake event
                         ▼
                Existing Agent Host (Sessions, Runs, tool permissions)
                         │
          optional bounded context (read-only / gated)
                 ┌───────┴───────┐
                 ▼               ▼
           Mind Runtime        MR-Mem
       (cognitive/affective   (source-backed semantic
        state & wake intent)   memory, Lines & LCE)
```

This diagram defines **ownership boundaries**, not a claim that every repository runs as one monolithic production deployment. The first cross-repository contracts are merged (`MR-Mem` [PR #22](https://github.com/Jasonatafricanow/MR-Mem/pull/22) scoped host adapter, `Mind-Runtime` [PR #67](https://github.com/Jasonatafricanow/Mind-Runtime/pull/67) event/run boundary), but live end-to-end wiring between WorkBench, MR-Mem and Mind-Runtime is still in progress. Several repositories also began prior to their public Git history and were released as cleaned baselines.

---

## Track 1 — MR & AI-Native Systems

### Memory, Cognition & State Authority

- **[MR-Mem](https://github.com/Jasonatafricanow/MR-Mem)** — Source-backed semantic memory system that keeps raw messages as factual authority and compiles conversations into traceable semantic blocks (**SBs**), **Lines**, and **LCE** stretches (`cause → who → when → what → outcome`). Every derived summary resolves back to exact source spans. Official AML 2026 Round 2 Full track score: **59.78** (**#26** overall, **tied #4** on D1/D2 governance) on [`feat/aml-20261013`](https://github.com/Jasonatafricanow/MR-Mem/tree/feat/aml-20261013); post-competition readout fixes on `main` raised local BEAM 100K and PersonaMem-v2 original-word evidence recall.
- **[Mind-Runtime](https://github.com/Jasonatafricanow/Mind-Runtime)** — Cognitive and affective runtime harness separating **Soul** (evidence admission, appraisal, affect, relationships, cognitive wake intent, bounded `DecisionContext`) from the Host **Body** (planning, tool permissions, execution). Implements SQLite persistence, isolated runtime bindings, commit/abort turn recovery, and a read-only Observation Window.
- **[LCE — Longitudinal Cognition Engine](https://github.com/Jasonatafricanow/LCE-Longitudinal-Cognition-Engine)** — Research-engineering engine for compiling and revising longitudinal trajectories and Baselines from accumulated semantic blocks without allowing derived structures to self-authorize as new evidence. Built around falsifiable research questions, no-future evaluation, negative controls, and retained negative results.
- **[Statebar-mcp](https://github.com/Jasonatafricanow/Statebar-mcp)** — Lightweight short-lived current-state service (MCP + REST) using source validation, semantic time, deterministic reconciliation, lifecycle rules, and anti-self-pollution boundaries so casual conversation mentions do not overwrite canonical state.

### Workflow Coordination & Model Infrastructure

- **[Agent-WorkBench](https://github.com/Jasonatafricanow/Agent-WorkBench)** — Standalone SQL-backed task, commitment, progressive-delegation (`ADR-0003`), and wake-event workbench for multi-agent hosts. Uses `BEGIN IMMEDIATE` transactions, `expected_version` optimistic locking, requester isolation, a five-view read-only work/life dashboard, and a `pi-workbot` host layer while keeping `MR-Mem` semantic context behind explicit authorization grants.
- **[AutoRoute-Gateway](https://github.com/Jasonatafricanow/AutoRoute-Gateway)** — Capability-aware multi-provider and multi-credential LLM gateway enforcing `provider != credential != model`, capability filtering before scoring, credential-scoped health, and strict pre-commit vs. post-commit streaming fallback semantics.
- **[LocalModelService](https://github.com/Jasonatafricanow/LocalModelService)** — Local-first FastAPI inference service around Ollama exposing OpenAI-compatible chat/streaming/vision/tool APIs, bearer-authenticated owner-partitioned sessions, loopback-by-default binding, and WhatsApp/installer-USB appliance adapters.

### Applied Local-First Agent Workbenches & Hardware Edge

- **[miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal)** — Cloud-free Xiaomi Smart Band 11 personal terminal & local-first AI health pipeline (`v2.2.0`): zero-dependency Kotlin SPPv2 direct Bluetooth bridge, `SleepDetails v6` 10 ms beat-to-beat IBI + 1 Hz motion extraction, HMM + Viterbi sleep calibration audited on PhysioNet Walch (2019, N=31 / 220.4 h clinical PSG), custom Lua/LVGL watchface + 4 Vela QuickApps, Health Connect v2 sync, and a zero-dependency 3-tool MCP server (`miband-mcp`) wired to MR-Mem & Statebar-MCP behind 6-layer safety guardrails.
- **[facetide-mcp](https://github.com/Jasonatafricanow/facetide-mcp)** — Local-first MCP server (compact 3-tool core reflection contract, Official MCP Registry + M8ven Sandbox Verified) and 4-view web workbench (`facetide-web`) for evidence-backed periodic personal reflection, with an optional read-only `MR-Mem` export adapter.
- **[Atlas](https://github.com/Jasonatafricanow/Atlas)** — Data-free personal text corpus framework with SQLite offline graph storage, entity resolution, pre-send leak-prevention hooks, static lens UI, and a read-only `MR-Mem` reader.
- **[Nutrition-Tracker-MCP](https://github.com/Jasonatafricanow/Nutrition-Tracker-MCP)** — Local-first, Agent-first household nutrition and health ledger backed by SQLite (Official MCP Registry `v5.6.0`), supporting attributed estimates, audit-backed corrections, a compact 2-tool everyday MCP contract with opt-in household packs, and an explicit trusted-household NAS boundary.
- **[MR-Habitat](https://github.com/Jasonatafricanow/MR-Habitat)** — Bounded 3D spatial agent-presence experiment projecting runtime activity into a lightweight environment using procedural assets and mock events without granting the visualization cognition ownership.

---

## Track 2 — TradingWEB (Operational Delivery & Commerce)

End-to-end production-oriented engineering shaped by real store workflows, hardware constraints, payment callbacks, and first-user iteration:

- **[TradingWEB](https://github.com/Jasonatafricanow/TradingWEB)** — Full-stack storefront and operations backend unifying online orders, store sales, inventory row locks, integer minor-unit money calculation, RBAC/audit logs, POS contracts, and migration admission under a single transactional server authority.
- **[TradingWEB-POS](https://github.com/Jasonatafricanow/TradingWEB-POS)** — Offline-first mobile POS client using `client_ref` idempotency keys, hardware scanner/printer adapter boundaries, and explicit local-pending vs. server-committed state separation so network retries never duplicate orders.
- **[ShopifyDataBridge](https://github.com/Jasonatafricanow/ShopifyDataBridge)** — Shopify CSV migration sender that parses, sanitizes, maps stable Shopify source IDs, and submits authenticated envelopes to TradingWEB-owned validation and admission endpoints without direct target-database ownership.

---

## Maturity & Verification Matrix

Each repository maintains its own verification surface and explicit limitations. Maturity labels reflect observable repository evidence rather than uniform production readiness.

| Repository | Track | Stage | Public Evidence & Boundaries |
| --- | --- | --- | --- |
| **[MR-Mem](https://github.com/Jasonatafricanow/MR-Mem)** | Track 1 | Production sidecar / research (`v0.4.4`) | AML 2026 Round 2 official score **59.78** (**#26**, **tied #4** D1/D2 governance, ¥135); Gen-2 TrueSpan `v0.4.4` with `gemini-decision-1` abstention gate (`Abstain F1=0.957`, `-32.3%` SLQ-60 readout tokens), `18/18` zero-leak co-located redaction, `17.8x` concurrent search P50 speedup, Official MCP Registry (`v0.4.4`) + Glama + M8ven Live, `quality` & `privacy` CI green; Path B active inspiration in silent observation |
| **[miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal)** | Track 1 | In daily personal use (`v2.2.0`) | Cloud-free Mi Band 11 (`4.100.161`) SPPv2 Kotlin bridge + NAS SQLite + Health Connect v2 + `miband-mcp` 3-tool server; **106 passing tests**, PhysioNet Walch 2019 (N=31 / 220.4 h) clinical PSG 31-fold LOSO audit; 48–72 h OTA-free phone-master battery baseline & multi-sport outdoor GPS verification in progress |
| **[Mind-Runtime](https://github.com/Jasonatafricanow/Mind-Runtime)** | Track 1 | Research harness / pre-production | Persistent SQLite state, runtime bindings, restart/certification suites, read-only Observation Window; `quality` CI green on `main`; WorkBench event vs. Host Run boundary merged ([PR #67](https://github.com/Jasonatafricanow/Mind-Runtime/pull/67)); live causal experience-to-behavior validation remains open |
| **[LCE](https://github.com/Jasonatafricanow/LCE-Longitudinal-Cognition-Engine)** | Track 1 | Research engineering, v1 closed | Engineering closure tagged `v1.0.0` on 2026-09-09 with 139 tests ([release record](https://github.com/Jasonatafricanow/LCE-Longitudinal-Cognition-Engine/blob/master/docs/releases/v1/LCE_V1_RELEASE_RECORD.md)); later LCE work continues inside MR-Mem (Path A); `scripts/verify.py`, trajectory runtime Path B, no-future / negative controls, retained negative results, Public Verification CI; external empirical validation remains open |
| **[Statebar-mcp](https://github.com/Jasonatafricanow/Statebar-mcp)** | Track 1 | Complete, in daily use (`v0.2.0`) | Acceptance D1–D12 passed; **346 passing tests** (`CI` + wheel cold-start gate green); zero-dependency MCP stdio + REST with deterministic reconciliation, sleep-aware semantic time, and synonym/symptom dedup; listed on Official MCP Registry, Glama & M8ven Live |
| **[Agent-WorkBench](https://github.com/Jasonatafricanow/Agent-WorkBench)** | Track 1 | Deployed daily backend (`v0.2.1`) | Modular `workdesk` SQLite backend, progressive delegation (`ADR-0003`), 5-view dashboard, and multi-device host bridges on `main` with **329 passing offline tests** (`quality` CI green); M8ven Live Verified Publisher |
| **[AutoRoute-Gateway](https://github.com/Jasonatafricanow/AutoRoute-Gateway)** | Track 1 | Infrastructure project | Capability filtering, credential-scoped health, pre/post-commit stream fallback, `pytest` suite (`CI` green); [Gate D acceptance](https://github.com/Jasonatafricanow/AutoRoute-Gateway/blob/main/docs/ACCEPTANCE_GATE_D.md) 10/10 against a live five-upstream chain (2026-08-16) |
| **[LocalModelService](https://github.com/Jasonatafricanow/LocalModelService)** | Track 1 | Infrastructure project | OpenAI-compatible + native chat/streaming endpoints, owner-partitioned sessions, auth/bind regressions (`CI` green); installer/WhatsApp modules remain prototype scope |
| **[facetide-mcp](https://github.com/Jasonatafricanow/facetide-mcp)** | Track 1 | Tested local-first MCP + workbench (`v0.6.1`) | Compact 3-tool MCP server, 4-view `facetide-web` workbench, read-only `MR-Mem` export adapter (`Python CI` green); Official MCP Registry + Glama + M8ven `Code + Sandbox + Live` Verified |
| **[Atlas](https://github.com/Jasonatafricanow/Atlas)** | Track 1 | Data-free corpus framework | Offline M1/M2 SQLite graph storage, entity index, static lens UI, read-only `MR-Mem` reader, pre-commit leak scanner (`leak-scan` CI green) |
| **[Nutrition-Tracker-MCP](https://github.com/Jasonatafricanow/Nutrition-Tracker-MCP)** | Track 1 | In daily household use (`v5.6.0`) | Compact 2-tool everyday MCP contract + opt-in household packs, SQLite dashboard, **182 passing tests** across multi-timezone Node 22/24 CI & tarball cold-start gate; Official MCP Registry + Glama + M8ven Live |
| **[MR-Habitat](https://github.com/Jasonatafricanow/MR-Habitat)** | Track 1 | Product prototype | Bounded 3D prototype driven by mock activity events (`CI` green); live `Mind-Runtime` wiring intentionally unbuilt |
| **[TradingWEB](https://github.com/Jasonatafricanow/TradingWEB)** | Track 2 | Operational engineering | Transactional order/payment/inventory backend, unit + browser + migration checks (`quality gate` & `verification` green); live payment integration & public demo remain outside public CI |
| **[TradingWEB-POS](https://github.com/Jasonatafricanow/TradingWEB-POS)** | Track 2 | Feature-complete client | Built as 14 tasks in 2026-07: offline-first sync with `client_ref` idempotency, atomic returns, PIN and approvals, shift cash audit, hardware adapters (quality gate green); Android first-frame median 333 → 274.5 ms over 20 interleaved cold starts and ARM64 APK −59.3% ([report](https://github.com/Jasonatafricanow/TradingWEB-POS/blob/main/docs/performance/2026-08-09-low-end-android-results.md)); 2–3 GB tablets and a live [single-store pilot](https://github.com/Jasonatafricanow/TradingWEB-POS/blob/main/docs/单店试点验收清单.md) not yet run |
| **[ShopifyDataBridge](https://github.com/Jasonatafricanow/ShopifyDataBridge)** | Track 2 | Migration boundary | Authenticated CSV sender preserving Shopify source IDs with receiver-owned validation (`CI` green) |

---

## Focus & Engineering Philosophy

> **Build for the original problem, not for the maximum available capability.**

1. **Contracts before capability.** Generating another layer in AI-native software is cheap; proving that a state transition, admission gate, or recovery boundary is necessary is what makes a system dependable.
2. **Keep uncertain things uncertain.** Returning `unknown`, rejecting weak evidence, or surfacing a partial-stream failure is safer than letting a convenient guess persist across restarts.
3. **Recovery semantics define the design.** Retries, offline queues, interrupted runs, source revisions, and replay tests reveal what state truly means—across both physical-store POS checkouts and long-lived agents.
4. **Revalidate abstractions against stronger models.** If a foundation model doubles in capability tomorrow, brittle prompt scaffolding should disappear, while boundaries protecting factual authority, auditability, and rollback must hold.

For a deeper cross-track walkthrough of how these invariants evolved across both lines of work, see **[Architecture Notes Across Two Project Lines](ARCHITECTURE-JOURNEY.md)**.
