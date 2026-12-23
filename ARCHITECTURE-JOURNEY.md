# Architecture Notes Across Project Lines

## What is connected, and what is not

The 20 public repositories span one local-first personal AI & wearable stack (L0–L4, including unified mobile/web control surfaces), one operational retail commerce suite, and two native systems forks:

```text
Track 1 — 5-Layer Local-First Personal AI Stack          Track 2 — Operational Commerce
L0  AutoRoute-Gateway · LocalModelService                 TradingWEB (storefront + ERP)
L1  miband11-personal-terminal (SPPv2 + PSG + MCP)        ├─ TradingWEB-POS (offline till)
L2  MR-Mem (TrueSpan WAL) · Statebar-mcp · LCE            └─ ShopifyDataBridge (CSV sender)
L3  Agent-WorkBench (SQL control plane)
    Mind-Runtime (Soul/Body) · MR-Habitat (3D)            Native Systems Forks
L4  HomeHub-Android · home-console (mobile/web ops)       deskflow (Win32 clipboard / TLS 1.3)
    Nutrition-Tracker-MCP · facetide-mcp                  trove (remote storage / GPU vision)
    Atlas (multi-lens + Sealed Folio)
    Greystone-Manor (epistemic game harness)
```

This is **not** a claim that the commerce repositories evolved into the AI repositories or share a single package lineage. Rather, independent engineering systems kept exposing the same class of boundary question:

```text
What is temporary?
What is committed?
Who owns the authoritative state?
When is retry still semantically legal?
What may be derived without becoming source truth?
```

Each layer in Track 1 runs standalone; the core 7-repository server suite composes into a self-hosted personal host via Docker Compose in [Agent-WorkBench](https://github.com/Jasonatafricanow/Agent-WorkBench) (`deploy/compose.stack.yaml`), while edge, mobile, and cognitive surfaces attach on demand.

---

## 1. Product systems: state matters before AI

The commerce projects show the engineering pattern before it became "AI architecture."

### TradingWEB

A storefront can be built as pages plus APIs; a business system cannot. Products, variants, inventory, customers, orders, payments, refunds, RBAC, audit logs, and fulfillment create state transitions shared by four clients (storefront, admin, POS, and CSV importer). Money uses integer minor units; payment completion, row-locked inventory allocation, coupon redemption, and timeline writes share one MySQL 8 transaction.

### TradingWEB POS

A physical store makes reliability concrete: requests fail after cash changes hands, Wi-Fi drops, clients retry, and scanners/printers behave unpredictably. `client_ref` enforces idempotent handoff across retries, and offline sales replay as committed facts (`origin: offline_replay`) that open manager reconciliation tasks on stock shortfalls instead of dropping revenue ([ADR-0001](https://github.com/Jasonatafricanow/TradingWEB/blob/main/docs/adr/ADR-0001-offline-sale-is-a-fact.md)).

### ShopifyDataBridge

A parseable CSV row is not automatically valid target truth. After an audit removed direct database writes, DataBridge acts strictly as an authenticated sender preserving stable Shopify IDs while TradingWEB's idempotent receiver owns validation, transactions, and reconciliation.

---

## 2. L0 — Inference plane: models as replaceable infrastructure

### LocalModelService

Applications should not couple directly to a local Ollama process. Wrapping local inference behind a fail-closed, OpenAI-compatible FastAPI surface (loopback-only by default, bearer-authenticated tools, owner-partitioned sessions) ensures replaceable compute never owns business state.

<a id="3-autoroute-gateway-failure-semantics-became-explicit"></a>
### AutoRoute-Gateway

Once multiple providers and keys exist, naive gateways collapse `provider = model = credential = health`. Splitting credential-scoped health, filtering by capability *before* scoring, and enforcing a hard streaming commit boundary (**pre-commit fallback is legal; post-commit failure surfaces `PARTIAL_STREAM_FAILURE`**) keeps failure semantics honest.

---

## 3. L1 — Physical edge: reclaiming raw wearable telemetry

### miband11-personal-terminal

Stock wearable ecosystems lock raw files in vendor clouds, drop stages on `<3 h` naps, inflate micro-arousals into long fake-wake blocks, and offer no safe local interface for personal AI agents.

Built **100% non-destructively** on stock Xiaomi Smart Band 11 firmware (`4.100.161`, zero flashing/rooting), this layer reclaims raw binary telemetry over direct Bluetooth (`SPPv2`), extracts hidden `10 ms` beat-to-beat IBI and `1 Hz` wrist motion, validates sleep calibration against **305.4 hours of clinical PSG** (PhysioNet Walch 2019 + SLPDB), runs illness-aware adaptive SpO2 scheduling, compiles custom Lua/LVGL watchfaces + 4 Vela QuickApps, and exposes a **3-tool governed MCP server (`miband-mcp`)** with 6 post-reasoning safety guardrails and physical `/v1/memory/purge` rollback.

---

## 4. L2 — Dual-horizon state & memory authority kernel

<a id="4-statebar-language-understanding-was-not-state-authority"></a>
### Statebar MCP: language understanding is not state authority

Temporary states (just woke up, tentative afternoon plan, feeling unwell) do not belong in long-term memory. Early failures showed that discussing *about* sleep could falsely admit a `sleeping` state. Rather than patching regexes, Statebar enforces:

```text
text / interaction -> observation candidate -> semantic/source admission -> deterministic reconciler -> SQLite snapshot
```

Plan windows and snapshot labels align to the user's **sleep-cut biological day** rather than midnight; host-extracted observations eliminate double LLM inference while keeping deterministic write authority in Python (`378` offline tests).

### MR-Mem: from Gen-1 AML competition to Gen-2 TrueSpan (`v0.4.6`)

Retrieving lossy summaries creates silent drift and forget leaks. [MR-Mem](https://github.com/Jasonatafricanow/MR-Mem) keeps raw human messages immutable in local SQLite WAL and treats compiled semantic blocks (**SB**s) strictly as lightweight bidirectional pointers to exact source quotes.

- **Gen-1 AML 2026 Cycle 2**: **59.78** overall (**#26**; tight top tier: `1.44` pts off open-source #1 `61.22`, `4.54` pts off #2 `64.32`, **tied #4** on D1/D2 memory governance), compiled across **~300M raw input corpus tokens** for **¥135** on a single 7.8 GB VM.
- **Gen-2 TrueSpan architecture**: After empirically disproving HyDE, cross-encoder rerankers, destructive single-block rewrites, and hard truncation, TrueSpan consolidated on single-layer atomic spans with local ONNX zero-distribution geometry and **zero query-time LLM calls**.
- **Production admission & empirical results**: Mode A host-inline proposals cut compile LLM calls by **`93.75%`** (`96.3%` fast-path admission); `SLQ-60` blind evaluation reached **`82.76%` vs `69.64%`** (`0/60` stale pollution); `Real-30 (n=3)` achieved **`93.36%` context compression** (`28.4k` vs `428k`); co-located redaction passed **`18/18`** with zero leakage (`Abstain F1 = 0.957`); concurrent search sped up **`17.8×`**.

### LCE: isolating longitudinal research

Experimental clustering and longitudinal projections were separated into [LCE](https://github.com/Jasonatafricanow/LCE-Longitudinal-Cognition-Engine) (`360` tests, v1 engineering closure) so derived structures never acquire implicit factual authority. Negative results remain explicitly preserved; active longitudinal capabilities now continue inside `MR-Mem`.

---

## 5. L3 — Multi-agent control plane & cognitive runtime

### Mind Runtime (`v0.3.4`)

[Mind-Runtime](https://github.com/Jasonatafricanow/Mind-Runtime) (`3,524+` collected tests) separates the **Soul** (probabilistic model proposing changes) from the **Body** (deterministic Python code owning SQLite facts, state, intents, checkpoints, and a cross-restart proactive delivery ledger). Turns commit or abort atomically, restart validation reconstructs bindings deterministically, the Observation Window stays strictly read-only, and `MR-Mem v0.4.6` plugs in cleanly via inline `<mr_mem_proposal>` fast paths or a `TrueSpan` HTTP sidecar.

### Agent-WorkBench (`v0.3.1`, Schema `v33`)

When an agent session ends, business work continues. [Agent-WorkBench](https://github.com/Jasonatafricanow/Agent-WorkBench) (`532` offline tests: `463` Python core + `53` wake-runner + `16` Node host) puts tasks, deadlines, dependencies, deliverables, approvals, `git worktree` isolation ([ADR-0008](https://github.com/Jasonatafricanow/Agent-WorkBench/blob/main/docs/ADR-0008-WORKTREE-ISOLATION-AND-LIVE-OBSERVABILITY.md)), and **5-level progressive delegation** ([ADR-0003](https://github.com/Jasonatafricanow/Agent-WorkBench/blob/main/docs/ADR-0003-PROGRESSIVE-DELEGATION.md)) under one SQL authority:

```text
external event / timer -> WorkBench SQL (tasks, approvals, delegation, outbox)
                       -> durable wake event -> Agent Host (sessions, runs, tools)
                       -> MR-Mem work memory (task_memory_links / pipeline_export_timeline)
                       -> Statebar DND awareness + 5-view read-only dashboard
```

Four concurrency invariants that initially held only under SQLite's single-writer lock were reproduced on PostgreSQL and promoted to database constraints ([ADR-0004](https://github.com/Jasonatafricanow/Agent-WorkBench/blob/main/docs/ADR-0004-DB-ENFORCED-CONCURRENCY-INVARIANTS.md)). WorkBench also provides the sibling-repo Docker Compose orchestration entry point (`deploy/compose.stack.yaml`) uniting the 7-repository suite.

### MR Habitat

[MR-Habitat](https://github.com/Jasonatafricanow/MR-Habitat) tests spatial agent presence in a lightweight React Three Fiber room driven by TTL semantic events — deliberately projection-only with zero credentials or write authority, so it remains disposable without touching cognition.

---

## 6. L4 — Unified control surfaces, bounded domain apps & epistemic verification

- **[HomeHub-Android](https://github.com/Jasonatafricanow/HomeHub-Android)** (`v1.5.21`, unified `nas-gateway` `v1.3.4`): 5-tab Jetpack Compose hub and single-entry reverse-proxy gateway — one Owner Token + CameraX QR challenge login, automatic LAN ↔ Tailscale failover, native SSE chat, Mihomo proxy exits, in-app noVNC overlay, Health Connect + BLE bridge, 4 widgets, and zero downstream secrets exposed to mobile WebViews.
- **[home-console](https://github.com/Jasonatafricanow/home-console)** (`149` tests): Fail-closed Next.js 16 LAN control plane and live multi-agent chat console sharing the same live session queue as Telegram, with masked `models.json` hot-reload, server-side encrypted vault direct-input, read-only SQLite telemetry projections, MR-Mem `/forget` purge coordination, and validated Mihomo YAML backups.
- **[Nutrition-Tracker-MCP](https://github.com/Jasonatafricanow/Nutrition-Tracker-MCP)** (`186` tests): Compresses everyday nutrition tracking to 2 MCP tools (3 read + 6 write intents), enforces two-step photo staging/approval, preserves revision history over overwrites, and keeps missing days `unknown`.
- **[facetide-mcp](https://github.com/Jasonatafricanow/facetide-mcp)** (`81` tests): Compresses periodic life reflection to 3 tools (`context` / `draft` / `confirm`); the host LLM organizes sourced observations across 7 domains + 2 axes, while **only the human owner** assigns satisfaction ratings and "enough" boundaries.
- **[Atlas](https://github.com/Jasonatafricanow/Atlas)** (`178` Python + `29` UI tests): Data-free corpus framework with strict evidence grounding (fabricated citations reject automatically), pre-commit/CI leak scanning, full multi-lens paper UI (`original.html` + SHA-256 `Sealed Folio`), and a read-only `MR-Mem` reader.
- **[Greystone-Manor](https://github.com/Jasonatafricanow/Greystone-Manor)** (`v0.2.0`, `16 + 9` real `MR-Mem` & `Mind-Runtime` checks): Playable local detective game harness proving `MR-Mem` primitives (`per_user` 6-shard isolation, bitemporal `as_of`, `updates`, dual-active `contradicts`, irreversible `forgets` + `[REDACTED]`, and `sleep_prepare`) paired with in-process `Mind-Runtime` & `ActionArbiter` can directly power complex game mechanics instead of brittle long-context prompt roleplay.

---

## The common design pattern

| Domain | Candidate / temporary | Authority / committed |
| --- | --- | --- |
| Migration (`ShopifyDataBridge`) | parsed CSV row | receiver-admitted target transaction (`TradingWEB`) |
| Retail POS (`TradingWEB-POS`) | local queued offline sale | idempotent `client_ref` order / `offline_replay` fact |
| LLM routing (`AutoRoute-Gateway`) | scored candidate upstream | post-commit response stream (no silent splice) |
| Wearable edge (`miband11`) | raw sensor packet / LLM suggestion | SQLite vault + 6-layer guarded intervention + owner-approved memory |
| Current state (`Statebar-mcp`) | extracted text observation | admitted, reconciled biological-day state |
| Long-term memory (`MR-Mem`) | semantic block / vector candidate | immutable raw SQLite WAL + verified governance edges |
| Cognitive runtime (`Mind-Runtime`) | model reply / `<mr_mem_proposal>` | committed turn state & idempotent proactive ledger |
| Multi-agent work (`Agent-WorkBench`) | incoming request / agent proposal | SQL task version, evidence-gated transition & delegation ceiling |
| Control surfaces (`HomeHub-Android`, `home-console`) | browser/WebView session / unverified QR scan | single-token HttpOnly gateway cookie, SHA-256 owner header & server-side secret injection |
| Domain apps (`Nutrition`, `facetide`, `Atlas`) | photo draft / 7+2 draft / LLM extraction | user-confirmed record / user rating / hash-grounded merge |
| Game harness (`Greystone-Manor`) | dialogue turn / world tick | 6 isolated `MR-Mem` tenant shards + deterministic `A -> A'` world state |

---

## Integration & governance status (2026-12)

Across the public suite:
- All **5 MCP servers** (`MR-Mem`, `Statebar-mcp`, `miband-mcp`, `facetide-mcp`, `Nutrition-Tracker-MCP`) are published on the Official MCP Registry (`3` Python packages automated via PyPI OIDC).
- Cross-repository contracts (`MR-Mem` ↔ `Mind-Runtime` / `Agent-WorkBench` / `facetide-mcp` / `Atlas` / `Greystone-Manor` / `miband-mcp`, plus `Statebar-mcp` ↔ `Agent-WorkBench` / `Nutrition-Tracker-MCP`) are verified by offline unit/contract suites and packaged end-to-end via Docker Compose (`Agent-WorkBench/deploy/compose.stack.yaml`).
- Every owned public repository enforces `AGENTS.md` anti-entropy rules, deterministic offline verification, and explicit honesty about open boundaries (such as high-concurrency load benchmarks, cross-process SQLite writer arbitration, or third-party clinical/hardware certification).
