# Engineering Case Studies

[中文版](CASE-STUDIES.zh-CN.md) · [Back to profile](../README.md)

Nine short cases taken from the repositories' own technical reports, development logs and
ADRs. Each follows the same shape: **the problem → the judgment I made → the evidence →
what went wrong → how it was corrected**. Every number links to where it was recorded.

| # | Case | Mainly shows |
|---|---|---|
| 1 | [The assistant's plan became a "fact"](#1-the-assistants-plan-became-a-fact) | AI understanding |
| 2 | [The design said one thing, the readout did another](#2-the-design-said-one-thing-the-readout-did-another) | Error correction |
| 3 | [Measuring through answer noise](#3-measuring-through-answer-noise) | AI evaluation |
| 4 | [Dropping a rewrite that passed CI](#4-dropping-a-rewrite-that-passed-ci) | Architecture judgment |
| 5 | [Recognising a sentence is not authorising a state change](#5-recognising-a-sentence-is-not-authorising-a-state-change) | Architecture, error correction |
| 6 | [Where fallback stops being legal in a stream](#6-where-fallback-stops-being-legal-in-a-stream) | Architecture |
| 7 | [¥135 for a 300M-token benchmark](#7-135-for-a-300m-token-benchmark) | AI understanding, architecture |
| 8 | [A rule that held only because of SQLite's lock](#8-a-rule-that-held-only-because-of-sqlites-lock) | Architecture, error correction |
| 9 | [An offline sale is a fact, not a request](#9-an-offline-sale-is-a-fact-not-a-request) | Architecture, error correction |

---

## 1. The assistant's plan became a "fact"

**Repository:** [MR-Mem](https://github.com/Jasonatafricanow/MR-Mem) ·
**Source:** [technical report §3.1](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/TECHNICAL_REPORT.md) (Chinese)

```mermaid
flowchart LR
  A["Assistant prepares<br/>talking points"] --> B["Compiler marks them<br/>'happened, confirmed'"]
  B --> C["Readout: assistant<br/>blocks dominate"]
  C --> D["Answer: plan<br/>reported as fact"]:::bad
  A2["Assistant block"] --> B2["One line: 'Agent told the person'<br/>under the person's step"]
  P["Person reports outcome"] --> S["Matter settled"]:::good
  B2 -. "not enough to settle" .-x S
  classDef bad fill:#fde2e1,stroke:#c0392b,color:#7b241c
  classDef good fill:#e3f4e8,stroke:#2e7d4f,color:#1b4d31
```
*Top: how the failure happened. Bottom: who may settle a fact after the fix.*

**Problem.** The memory system lost most "should refuse" questions. Asked what was discussed
in a call with HR on 14 June (the call never covered it), it answered with a list of
benefits. That list was the talking points the *assistant* had prepared for the call.

**Judgment.** This was not a retrieval bug but a question of semantic authority: the compiler
marked facts and explanations stated by the assistant as "happened, confirmed", and those
blocks dominated the readout, so the answering model took a plan for an event.

**Correction.**
- Assistant blocks only record *what it gave and for which of the person's matters*; the
  content stays in the source, reachable by index.
- In the readout an assistant block shows one line, attached under the person's step it
  answered, labelled "Agent told the person".
- A matter is settled only when the person reports the outcome, not when the assistant says so.

**Result.** That question was answered correctly in every configuration; refusal scores went
from 25 back to 50–75, and event-order scores rose from single digits to 20–37.

**Why it matters.** In an agent system the model's own output is the most convenient
evidence and the least trustworthy. The fix was to change *who is allowed to be an
authority*, not to add a filter.

---

## 2. The design said one thing, the readout did another

**Repository:** [MR-Mem](https://github.com/Jasonatafricanow/MR-Mem) ·
**Source:** [BENCHMARKS.md](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/BENCHMARKS.md#1-official-aml-2026-round-2-leaderboard--cost),
[technical report §5.2](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/TECHNICAL_REPORT.md)

```mermaid
xychart-beta
  title "Gold evidence present as original words in the readout"
  x-axis ["BEAM 100K, submitted", "BEAM 100K, after fix", "PersonaMem-v2, submitted", "PersonaMem-v2, after fix"]
  y-axis "%" 0 --> 100
  bar [51.8, 89.4, 65.9, 98.2]
```

**Problem.** After the AML 2026 run (59.78 overall, rank 26), explicit-recall scores were
lower than the design should have produced.

**Judgment.** Instead of tuning prompts, I audited the frozen design against what actually
shipped, item by item. The report lists six places where the implementation drifted from the
design. The largest: semantic blocks were meant to arrive *with the exact source words they
point to*, but blocks reached through Lines or stretch summaries carried no source words at all.

**Evidence.** Nine in ten gold evidence items reached the readout, but only four in ten as
original words; the rest arrived only as a summary.

**Correction.** Blocks now return with the words they point to. Compilation and cost are
unchanged.

| Local public data | Submitted | After fix |
|---|---|---|
| BEAM 100K held-out: gold evidence present as original words | 51.8% | **89.4%** |
| PersonaMem-v2 32K: same | 65.9% | **98.2%** |

The README states plainly that this is evidence recall, not answer score.

---

## 3. Measuring through answer noise

**Repositories:** [MR-Mem](https://github.com/Jasonatafricanow/MR-Mem),
[LCE](https://github.com/Jasonatafricanow/LCE-Longitudinal-Cognition-Engine) ·
**Sources:** [MR-Mem technical report §3.7](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/TECHNICAL_REPORT.md),
[MR-Mem DEVLOG](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/DEVLOG.md),
[LCE: why the pipeline changed](https://github.com/Jasonatafricanow/LCE-Longitudinal-Cognition-Engine#why-the-pipeline-changed)

```mermaid
flowchart LR
  C["One change"] --> L["Re-run only the<br/>layer that changed"]
  L --> T["Answer twice,<br/>same time window"]
  T --> M{"Targeted questions changed<br/>by the change's mechanism?"}
  M -->|yes| K["Keep"]:::good
  M -->|no, only the total moved| N["Treat as noise"]
  M -->|mixed| X["Record NO-CONCLUSION"]:::warn
  classDef good fill:#e3f4e8,stroke:#2e7d4f,color:#1b4d31
  classDef warn fill:#fff4d6,stroke:#b7791f,color:#744210
```

**Problem.** LLM-judged scores move on their own. The same readout, unchanged, scored 59.5
and then 57.2 a few hours later; answered twice, 14 of 60 questions flipped. Several
"regressions" were inside that range.

**Judgment and rules that followed.**
- Every comparison is answered twice and averaged, and run in the same time window.
- A change counts only if the questions it targets change *by its mechanism*, not because
  the total moved.
- Re-run only the layer that changed, so randomness from earlier layers does not leak in.
- A 40-question dev set gave conclusions that broke on new questions, so a held-out set was
  added, and the report notes when that set stopped being independent.
- In LCE, letting one model both discover and judge trends was circular. Temporal cutoffs,
  replay and negative controls were added so later evidence cannot support earlier claims.

**Honest outcomes are kept.** A controlled Point experiment (MR-Mem PR #16, 116 requests,
answers locked before inference) was recorded as **NO-CONCLUSION**: fewer confirmed errors
but more uncertain ones. "Fewer errors is not the same as fixed."

---

## 4. Dropping a rewrite that passed CI

**Repository:** [MR-Mem](https://github.com/Jasonatafricanow/MR-Mem) ·
**Source:** [DEVLOG, PR #18 and #20](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/DEVLOG.md)

```mermaid
flowchart LR
  R["PR #18: rewrite from scratch"] --> G["Local CI green"]
  G --> A{"Independent audit"}
  A -->|"re-invents a state machine<br/>splits the read authority"| D["Abandon PR #18"]:::bad
  D --> P["PR #20: port the existing<br/>Mind Runtime core"]
  P --> B["AML branch"] --> M["main"]:::good
  classDef bad fill:#fde2e1,stroke:#c0392b,color:#7b241c
  classDef good fill:#e3f4e8,stroke:#2e7d4f,color:#1b4d31
```

**Problem.** PR #18 implemented canonical → Thread → LCE projection and the search interface
from scratch. Local CI was green.

**Judgment.** An independent audit found that it re-invented a state machine, widened how
Threads accumulate support, and split what had been a single read authority. Green tests did
not make it right. It also turned out that Mind Runtime had already implemented the mature
Thread → Path A composition in September.

**Correction.** PR #18 was abandoned and the existing core was ported instead (PR #20). The
log records every unmerged PR and why it was dropped, and each deleted branch is kept under
an `archive/` tag.

**Why it matters.** Knowing when *not* to merge your own working code is an architecture
skill. The cost of two parallel state machines appears months later, not in CI.

---

## 5. Recognising a sentence is not authorising a state change

**Repository:** [Statebar-mcp](https://github.com/Jasonatafricanow/Statebar-mcp) ·
**Sources:** [README](https://github.com/Jasonatafricanow/Statebar-mcp#why-the-extra-reconciliation-step-exists),
[architecture notes §4](../ARCHITECTURE-JOURNEY.md#4-statebar-language-understanding-was-not-state-authority)

```mermaid
flowchart LR
  T["Talk about sleep<br/>e.g. 'couldn't sleep last night'"] --> O["Observation candidate"]
  O --> A["Semantic admission<br/>checks source message and type"]
  A --> R["Deterministic reconciliation"] --> S["Canonical state"]:::good
  T -. "old path: regex match" .-> X["state = sleeping"]:::bad
  classDef bad fill:#fde2e1,stroke:#c0392b,color:#7b241c
  classDef good fill:#e3f4e8,stroke:#2e7d4f,color:#1b4d31
```

**Problem.** A current-state service set the user to `sleeping` when they only *talked
about* sleep.

**Judgment.** Another regex exception would fix the symptom, not the authority model. Text
should produce an observation *candidate*; only admission and deterministic reconciliation
may change canonical state.

```text
text → observation candidate → semantic admission → deterministic reconciliation → canonical state
```

**Correction.** Sleep and wake candidates are now checked against the original message and
its source type before they may update state, and the regression is covered by tests.

**Why it matters.** The same rule, *recognition is not authorization*, became a central
invariant of Mind Runtime and MR-Mem.

---

## 6. Where fallback stops being legal in a stream

**Repository:** [AutoRoute-Gateway](https://github.com/Jasonatafricanow/AutoRoute-Gateway) ·
**Sources:** [README](https://github.com/Jasonatafricanow/AutoRoute-Gateway#request-flow),
[architecture notes §3](../ARCHITECTURE-JOURNEY.md#3-autoroute-gateway-failure-semantics-became-explicit)

```mermaid
sequenceDiagram
  participant C as Client
  participant G as Gateway
  participant A as Upstream A
  participant B as Upstream B
  C->>G: streaming request
  G->>A: try A
  A--xG: fails before any chunk
  Note over G: not committed yet: fallback is legal
  G->>B: try B
  B-->>C: chunks...
  Note over C,G: first chunk reached the client = commit point
  B--xG: fails mid-stream
  G-->>C: PARTIAL_STREAM_FAILURE (no silent switch)
```

**Problem.** A multi-provider LLM gateway has to fall back when an upstream fails. With
streaming, a naive fallback can splice two different generations into a response that never
existed.

**Judgment.**
- Split concepts that naive gateways merge: `provider ≠ credential ≠ model ≠ health`.
  One key can be rate-limited while another is fine.
- Filter by capability *before* scoring candidates.
- Define a commit point: before the first client-visible chunk, fallback is legal; after it,
  surface `PARTIAL_STREAM_FAILURE` instead of switching silently.

**Correction after audit.** A later review found real defects in the first public release.
The fix normalised nullable SQLite scope keys, stopped role-only stream events from closing
the fallback window early, isolated the optional Codex CLI executor, and turned that CLI
fallback **off by default**. Each fix has a regression test.

---

## 7. ¥135 for a 300M-token benchmark

**Repository:** [MR-Mem](https://github.com/Jasonatafricanow/MR-Mem) ·
**Source:** [BENCHMARKS.md: AML 2026 results and cost](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/BENCHMARKS.md#1-official-aml-2026-round-2-leaderboard--cost)

```mermaid
flowchart LR
  subgraph W["Write path (once per window)"]
    M["Raw messages"] --> K["Compiler: 2 calls per window,<br/>closes at natural breakpoints"]
    K --> S[("Blocks + stretch summaries<br/>(gist only, pointers to source)")]
  end
  subgraph R["Search path (per question)"]
    Q["Question"] --> H["BM25 + vectors<br/>(embeddings cached by hash)"]
    H --> F["Follow the index"] --> O["Readout with source words"]
  end
  S --> F
  M --> H
```
*No compiler model is called at search time; what was understood once is not understood again.*

**Problem.** The AML 2026 Full track covers 6,000+ instances and ~300M raw input corpus tokens (non-cached). The development
estimate for compiling it was ¥3,000–5,000.

**Judgment.** Cost should come from structure, not from doing less:
- What is understood once is not understood again: understanding is stored at compile time,
  and Search hands over those products instead of re-reading raw text per question.
- A block carries the gist; numbers, code and steps stay in the source, reached by index.
  On the BEAM held-out set, 660k input tokens produced 40k output tokens.
- Windows close at natural breakpoints, two compiler calls each.
- Search calls no compiler model, and embeddings are cached by text hash.

**Result.** About **¥135** in total (compiler ≈ ¥130, embeddings ≈ ¥5; ~¥0.45 per 1M raw input tokens) on a free 7.8 GB
cloud instance, 31 h 39 min. Overall **59.78** (top-tier cluster: 1.44 pts off open-source #1 `61.22`, 4.54 pts off #2 `64.32`); memory-governance D1 and D2 both tied
4th. The configuration is public on
[`feat/aml-20261013`](https://github.com/Jasonatafricanow/MR-Mem/tree/feat/aml-20261013).

---

## 8. A rule that held only because of SQLite's lock

**Repository:** [Agent-WorkBench](https://github.com/Jasonatafricanow/Agent-WorkBench) ·
**Source:** [ADR-0004](https://github.com/Jasonatafricanow/Agent-WorkBench/blob/main/docs/ADR-0004-DB-ENFORCED-CONCURRENCY-INVARIANTS.md), [PostgreSQL reproduction script](https://github.com/Jasonatafricanow/Agent-WorkBench/blob/main/scripts/pg_write_skew_repro.py), [PR #12](https://github.com/Jasonatafricanow/Agent-WorkBench/pull/12)

```mermaid
flowchart LR
  A["Claimer A: any live Run?"] -->|"no"| LA["lease event 1"]
  B["Claimer B: any live Run?"] -->|"no (A not committed)"| LB["lease event 2"]
  LA --> X["2 background Runs"]:::bad
  LB --> X
  X --> F["Fix: partial unique index<br/>one lease per workspace"]
  F --> O["Second lease refused<br/>by the database"]:::good
  classDef bad fill:#fde2e1,stroke:#c0392b,color:#7b241c
  classDef good fill:#e3f4e8,stroke:#2e7d4f,color:#1b4d31
```

**Problem.** "One background Run per workspace", command idempotency and outbox claims were all
written as *check, then write*. A reviewer asked what happens on PostgreSQL. The rules were
correct only because SQLite's `BEGIN IMMEDIATE` queues every writer.

**Judgment.** A rule that the application states but the database's lock enforces is a hidden
dependency. Reasoning about it was not enough, so I had it reproduced on a real PostgreSQL 16
under READ COMMITTED, with two claimers released together:

| Case | Old pattern | New pattern |
|---|---|---|
| Two dispatchers claim at once | 2 Runs | 1 |
| Same idempotency key in parallel | caller gets a unique-violation error | stored result |
| Two workers claim one message | sent twice | once |

**Correction.** The database now holds the rule: a partial unique index (one background lease per
workspace), the claim inside a savepoint so a conflict does not discard earlier updates, the
receipt claimed first with `ON CONFLICT DO NOTHING`, and every outbox update guarded on
`status='pending'`. Legacy double leases are resolved on migration (oldest kept, the rest marked
for a human check, nothing re-sent). Five of the new tests fail on the old code. Two rounds of
independent review found real gaps (a swallowed error, the PostgreSQL transaction-abort trap);
the ADR lists what still relies on SQLite.

**Why it matters.** Moving to another database should not silently break a rule. Putting it
where the data lives makes it a fact, not a convention.

---

## 9. An offline sale is a fact, not a request

**Repositories:** [TradingWEB](https://github.com/Jasonatafricanow/TradingWEB) +
[TradingWEB-POS](https://github.com/Jasonatafricanow/TradingWEB-POS) ·
**Source:** [server PR #17 and ADR-0001](https://github.com/Jasonatafricanow/TradingWEB/pull/17), [till PR #9](https://github.com/Jasonatafricanow/TradingWEB-POS/pull/9)

```mermaid
flowchart LR
  S["Offline sale<br/>(goods handed over)"] --> Q["Till queue"]
  Q --> R{"Replay: stock short?"}
  R -->|"before"| X["Order + payment rolled back,<br/>till parks it: sale lost"]:::bad
  R -->|"after"| B["Booked; store stock goes negative"]:::good
  B --> T["inventory_shortfall task<br/>for a person"]
  classDef bad fill:#fde2e1,stroke:#c0392b,color:#7b241c
  classDef good fill:#e3f4e8,stroke:#2e7d4f,color:#1b4d31
```

**Problem.** A till sells offline and replays the sale later. If stock had run out meanwhile, the
server rolled back the order and payment, and the till parked the sale with only a manual delete.
The money was taken and the goods were gone, but the sale was not in the books.

**Judgment.** The replay was treated as a new request. It is a record of something that already
happened: refusing it does not bring the goods back, it only makes the books wrong. So the
answer is compensation, not rollback, with the accepted risk written down (offline mode could be
used to skip a stock check).

**Correction.**
- Replays carry `origin: offline_replay` and the sale time. Stock may go negative on the store's
  own row, never the shared warehouse row, and a shortfall task is opened per item.
- These two fields are excluded from the idempotency hash, so a counter attempt that timed out and
  its later replay are the same sale.
- A device clock running ahead is clamped and flagged, not refused.
- The till never drops a refused sale: it is retried, waits for the right cashier, or is kept as
  `needs_reconcile`.

**What review caught.** Two rounds of independent AI review found more than ten issues, such as a
new till dead-ending against an old server and two lines of one item overwriting each other's
task. My own review found one they all missed: I had written that either side could ship first.
The server must ship first. On upgrade the till replays its backlog of parked oversold sales at
once; against an old server they are refused again and land in a state that batch sync skips,
so each one would need a manual retry.

---

*How this was built.* Much of the code was written with AI coding assistants under my
direction; commit trailers record where. Each case links the log or review where the
decision (what counts as authority, what to measure, what to drop) was written down at the
time, so it can be checked rather than taken on trust.
