# 工程案例集

[English](CASE-STUDIES.md) · [返回主页](../README.zh-CN.md)

九个短案例，素材全部来自各仓库自己的技术报告、开发日志和 ADR。每个案例同一个结构：
**问题 → 我的判断 → 证据 → 哪里错了 → 怎么改的**。每个数字都链接到它最初的记录。

| # | 案例 | 主要体现 |
|---|---|---|
| 1 | [助手的计划被当成了事实](#1-助手的计划被当成了事实) | AI 理解 |
| 2 | [设计这么写，读出却那么做](#2-设计这么写读出却那么做) | 纠错 |
| 3 | [在答题噪声里做测量](#3-在答题噪声里做测量) | AI 评测 |
| 4 | [放弃一个 CI 全绿的重写](#4-放弃一个-ci-全绿的重写) | 架构判断 |
| 5 | [认出一句话，不等于授权一次状态变更](#5-认出一句话不等于授权一次状态变更) | 架构、纠错 |
| 6 | [流式输出里，fallback 在哪一刻失去合法性](#6-流式输出里fallback-在哪一刻失去合法性) | 架构 |
| 7 | [¥135 跑完 3 亿 token 的评测](#7-135-跑完-3-亿-token-的评测) | AI 理解、架构 |
| 8 | [只因 SQLite 的锁才成立的规则](#8-只因-sqlite-的锁才成立的规则) | 架构、纠错 |
| 9 | [离线销售是事实，不是请求](#9-离线销售是事实不是请求) | 架构、纠错 |

---

## 1. 助手的计划被当成了事实

**仓库：** [MR-Mem](https://github.com/Jasonatafricanow/MR-Mem) ·
**出处：** [技术报告 §3.1](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/TECHNICAL_REPORT.md)

```mermaid
flowchart LR
  A["助手准备话术"] --> B["编译器标成<br/>“已发生、已确认”"]
  B --> C["读出：助手的<br/>语义块占多数"]
  C --> D["答题：把计划<br/>当成了事实"]:::bad
  A2["助手的语义块"] --> B2["只留一行“Agent told the person”<br/>挂在人的步骤下面"]
  P["人报告了结果"] --> S["这件事才算落定"]:::good
  B2 -. "不足以落定" .-x S
  classDef bad fill:#fde2e1,stroke:#c0392b,color:#7b241c
  classDef good fill:#e3f4e8,stroke:#2e7d4f,color:#1b4d31
```
*上：错误是怎么发生的。下：修正后，谁有资格让一件事落定。*

**问题。** 记忆系统在“应当拒答”的题上大量失分。问“6 月 14 日和 HR 的电话谈了什么”
（原文里根本没谈），系统答出一串福利条目，那其实是助手为这通电话准备的话术。

**判断。** 这不是检索问题，而是语义权威问题：编译规则把助手陈述的事实和解释标成“已发生、已确认”，
读出时助手的语义块占多数，答题模型把计划当成了经过。

**修正。**
- 助手的语义块只写“它给了什么、为人的哪件事给的”，具体内容留在原文，靠索引取。
- 读出时助手的语义块只取一行，挂在它回应的那个人的步骤下面，标 “Agent told the person”。
- 只有人报告了结果才算落定；助手这么说不算。

**效果。** 那道题在所有配置下都答对；拒答从 25 回到 50–75，事件顺序题从个位数升到 20–37。

**意义。** 在 Agent 系统里，模型自己的输出是最顺手、也最不可信的证据。修法是改变“谁有资格当权威”，而不是多加一层过滤。

---

## 2. 设计这么写，读出却那么做

**仓库：** [MR-Mem](https://github.com/Jasonatafricanow/MR-Mem) ·
**出处：** [README](https://github.com/Jasonatafricanow/MR-Mem/blob/main/README.zh-CN.md)、
[技术报告 §5.2](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/TECHNICAL_REPORT.md)

```mermaid
xychart-beta
  title "标准证据以原话出现在读出中的比例"
  x-axis ["BEAM 100K 参赛版", "BEAM 100K 修正后", "PersonaMem-v2 参赛版", "PersonaMem-v2 修正后"]
  y-axis "%" 0 --> 100
  bar [51.8, 89.4, 65.9, 98.2]
```

**问题。** AML 2026 正式评测（综合 59.78，第 26 名）之后，显式召回分低于设计应有的水平。

**判断。** 不去调提示词，而是逐条对照冻结的设计和实际上线的实现。报告列出了六处实现偏离设计的地方。
最大的一处：语义块本应带着它指向的原文一起给出，但经 Line 或段摘要找到的语义块一条原文都不带。

**证据。** 九成标准证据到了读出层，但只有四成是原话，其余只以概括出现。

**修正。** 语义块现在带着它指向的原话返回；编译和成本不变。

| 本地公开数据 | 参赛版本 | 修正后 |
|---|---|---|
| BEAM 100K 留出集：标准证据以原话出现在读出中的比例 | 51.8% | **89.4%** |
| PersonaMem-v2 32K：同上 | 65.9% | **98.2%** |

README 里明确写了：这是证据召回，不是答题分数。

---

## 3. 在答题噪声里做测量

**仓库：** [MR-Mem](https://github.com/Jasonatafricanow/MR-Mem)、
[LCE](https://github.com/Jasonatafricanow/LCE-Longitudinal-Cognition-Engine) ·
**出处：** [MR-Mem 技术报告 §3.7](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/TECHNICAL_REPORT.md)、
[MR-Mem 开发日志](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/DEVLOG.md)、
[LCE：流水线为什么改](https://github.com/Jasonatafricanow/LCE-Longitudinal-Cognition-Engine#why-the-pipeline-changed)

```mermaid
flowchart LR
  C["一个改动"] --> L["只重跑<br/>改动的那一层"]
  L --> T["答两遍，<br/>同一时段"]
  T --> M{"针对的题是否<br/>按机制变化？"}
  M -->|是| K["保留"]:::good
  M -->|否，只是总分动了| N["视为噪声"]
  M -->|有好有坏| X["记为 NO-CONCLUSION"]:::warn
  classDef good fill:#e3f4e8,stroke:#2e7d4f,color:#1b4d31
  classDef warn fill:#fff4d6,stroke:#b7791f,color:#744210
```

**问题。** 由模型判分的成绩会自己漂。同一份读出一字不改，隔几小时重答，60 题从 59.5 变成 57.2；
答两遍，60 题里 14 题前后不同。几次“改了反而掉分”其实都在这个范围内。

**判断和随之定下的规则。**
- 每组比较答两遍取平均，并且放在同一时段跑。
- 一个改动算有效，要看它针对的题是否按它的机制变了，而不只看总分。
- 改哪一层只重跑哪一层，不让前面层的随机性混进比较。
- 40 题的开发集得出的结论换题就不成立，于是加了留出集，并在报告里注明它何时不再独立。
- LCE 里，让同一个模型既发现趋势又评判趋势是循环论证，于是加了时间截断、回放和负对照，后来的证据不能支持更早的结论。

**如实保留结果。** 一次 Point 对照实验（MR-Mem PR #16，116 次请求，标准答案在推理前锁定）
被记为 **NO-CONCLUSION**：确认的错误少了，不确定的多了。“错误少不等于修好了。”

---

## 4. 放弃一个 CI 全绿的重写

**仓库：** [MR-Mem](https://github.com/Jasonatafricanow/MR-Mem) ·
**出处：** [开发日志：PR #18 与 #20](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/DEVLOG.md)

```mermaid
flowchart LR
  R["PR #18：从零重写"] --> G["本地 CI 全绿"]
  G --> A{"独立审计"}
  A -->|"重造状态机<br/>拆散读权威"| D["放弃 PR #18"]:::bad
  D --> P["PR #20：移植 Mind Runtime<br/>已有核心"]
  P --> B["AML 分支"] --> M["main"]:::good
  classDef bad fill:#fde2e1,stroke:#c0392b,color:#7b241c
  classDef good fill:#e3f4e8,stroke:#2e7d4f,color:#1b4d31
```

**问题。** PR #18 从零实现了 canonical → Thread → LCE 投影和检索接口，本地 CI 全绿。

**判断。** 独立审计发现它重造了状态机、扩大了 Thread 的支撑累积、拆散了原本统一的读权威。
测试全绿不代表设计正确。随后又发现 Mind Runtime 在 9 月已经实现了成熟的 Thread → Path A 组合。

**修正。** 放弃 PR #18，改为移植已有核心（PR #20）。开发日志逐个记下每个没合入的 PR 和放弃原因，
每个删除的分支都保留在 `archive/` 标签上。

**意义。** 知道什么时候不合并自己写好的代码，本身就是架构能力。两套并行状态机的代价会在几个月后出现，而不是在 CI 里。

---

## 5. 认出一句话，不等于授权一次状态变更

**仓库：** [Statebar-mcp](https://github.com/Jasonatafricanow/Statebar-mcp) ·
**出处：** [README](https://github.com/Jasonatafricanow/Statebar-mcp#why-the-extra-reconciliation-step-exists)、
[架构笔记 §4](../ARCHITECTURE-JOURNEY.md#4-statebar-language-understanding-was-not-state-authority)

```mermaid
flowchart LR
  T["聊到睡觉<br/>例如“昨晚没睡好”"] --> O["观察候选"]
  O --> A["语义准入<br/>核对原始消息和来源类型"]
  A --> R["确定性对账"] --> S["规范状态"]:::good
  T -. "旧路径：正则命中" .-> X["状态 = sleeping"]:::bad
  classDef bad fill:#fde2e1,stroke:#c0392b,color:#7b241c
  classDef good fill:#e3f4e8,stroke:#2e7d4f,color:#1b4d31
```

**问题。** 当前状态服务在用户只是“聊到睡觉”时，把状态设成了 `sleeping`。

**判断。** 再加一条正则例外只能修症状，修不了权威模型。文本只应产生观察候选；只有准入和确定性对账才能改动规范状态。

```text
文本 → 观察候选 → 语义准入 → 确定性对账 → 规范状态
```

**修正。** 睡眠和醒来的候选在更新状态前，要对照原始消息和来源类型核验；这个回归有测试覆盖。

**意义。** “识别不等于授权”这条规则，后来成了 Mind Runtime 和 MR-Mem 的核心不变量。

---

## 6. 流式输出里，fallback 在哪一刻失去合法性

**仓库：** [AutoRoute-Gateway](https://github.com/Jasonatafricanow/AutoRoute-Gateway) ·
**出处：** [README](https://github.com/Jasonatafricanow/AutoRoute-Gateway#request-flow)、
[架构笔记 §3](../ARCHITECTURE-JOURNEY.md#3-autoroute-gateway-failure-semantics-became-explicit)

```mermaid
sequenceDiagram
  participant C as 客户端
  participant G as 网关
  participant A as 上游 A
  participant B as 上游 B
  C->>G: 流式请求
  G->>A: 先试 A
  A--xG: 还没输出就失败
  Note over G: 尚未提交：可以切换
  G->>B: 改试 B
  B-->>C: 输出片段……
  Note over C,G: 客户端收到第一个片段 = 提交点
  B--xG: 中途失败
  G-->>C: PARTIAL_STREAM_FAILURE（不悄悄换上游）
```

**问题。** 多供应商 LLM 网关在上游失败时要切换。流式输出下，简单切换可能把两段不同的生成拼成一个从未存在过的回答。

**判断。**
- 拆开常被混为一谈的概念：`provider ≠ credential ≠ model ≠ health`，一个密钥限流不代表另一个也不行。
- 先按能力过滤，再给候选打分。
- 定义提交点：客户端看到第一个片段之前可以切换；之后报 `PARTIAL_STREAM_FAILURE`，不悄悄换上游。

**审计后的修正。** 后来的审查发现首个公开版本有真实缺陷。修复内容：统一可空的 SQLite 作用域键，
防止只有角色的流事件提前关闭 fallback 窗口，隔离可选的 Codex CLI 执行器，并把这条 CLI fallback **默认关闭**。每项都有回归测试。

---

## 7. ¥135 跑完 3 亿 token 的评测

**仓库：** [MR-Mem](https://github.com/Jasonatafricanow/MR-Mem) ·
**出处：** [BENCHMARKS.md：AML 2026 结果与成本](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/BENCHMARKS.md#1-official-aml-2026-round-2-leaderboard--cost)

```mermaid
flowchart LR
  subgraph W["写入路径（每个窗口一次）"]
    M["原始消息"] --> K["编译器：每窗两次调用，<br/>在自然断点收口"]
    K --> S[("语义块 + 段摘要<br/>（只存要点和原文指针）")]
  end
  subgraph R["检索路径（每道题）"]
    Q["问题"] --> H["BM25 + 向量<br/>（向量按哈希缓存）"]
    H --> F["沿索引取原文"] --> O["带原话的读出"]
  end
  S --> F
  M --> H
```
*检索时不调用编译模型；理解过一次就不再重新理解。*

**问题。** AML 2026 Full 赛道有 6,000 多个实例、约 3 亿原始输入语料 token（非缓存口径）；开发期估算编译成本 ¥3,000–5,000。

**判断。** 成本应来自结构，而不是少做事：
- 理解过一次就不再重新理解：理解在编译时存下，检索时交出这些产物，而不是每道题让模型重读原文。
- 语义块只装要点；数字、代码、步骤留在原文，靠索引取。BEAM 留出集上 66 万输入 token 只产出 4 万输出 token。
- 窗口在自然断点收口，每窗两次编译调用。
- 检索不调用编译模型，向量按文本哈希缓存。

**结果。** 总花费约 **¥135**（编译约 ¥130、向量约 ¥5，约 ¥0.45/百万原始输入），在一台 7.8 GB 内存的免费云实例上跑了 31 小时 39 分。
综合 **59.78**（第一梯队密集区：距开源第 1 `61.22` 仅 `1.44` 分、距总榜第 2 `64.32` 仅 `4.54` 分）；记忆治理 D1、D2 均并列第 4。配置公开在
[`feat/aml-20261013`](https://github.com/Jasonatafricanow/MR-Mem/tree/feat/aml-20261013)。

---

## 8. 只因 SQLite 的锁才成立的规则

**仓库：** [Agent-WorkBench](https://github.com/Jasonatafricanow/Agent-WorkBench) ·
**出处：** [ADR-0004](https://github.com/Jasonatafricanow/Agent-WorkBench/blob/main/docs/ADR-0004-DB-ENFORCED-CONCURRENCY-INVARIANTS.md)、[PostgreSQL 复现脚本](https://github.com/Jasonatafricanow/Agent-WorkBench/blob/main/scripts/pg_write_skew_repro.py)、[PR #12](https://github.com/Jasonatafricanow/Agent-WorkBench/pull/12)

```mermaid
flowchart LR
  A["领取者 A：有在跑的任务吗？"] -->|"没有"| LA["领取事件 1"]
  B["领取者 B：有在跑的任务吗？"] -->|"没有（A 尚未提交）"| LB["领取事件 2"]
  LA --> X["两个后台任务同时在跑"]:::bad
  LB --> X
  X --> F["修复：部分唯一索引<br/>每个工作区最多一条"]
  F --> O["第二次领取被<br/>数据库拒绝"]:::good
  classDef bad fill:#fde2e1,stroke:#c0392b,color:#7b241c
  classDef good fill:#e3f4e8,stroke:#2e7d4f,color:#1b4d31
```

**问题。** 「每个工作区只跑一个后台任务」、命令幂等、发件箱领取，写法都是「先查、再写」。评审问换成 PostgreSQL 会怎样。这些规则之所以成立，只是因为 SQLite 的 `BEGIN IMMEDIATE` 让所有写入排队。

**判断。** 规则写在应用里、靠数据库的锁来保证，这是隐式依赖。光靠推理不够，所以在真实的 PostgreSQL 16（READ COMMITTED）上让两个领取者同时出发，做了复现：

| 场景 | 旧写法 | 新写法 |
|---|---|---|
| 两个调度器同时领取 | 2 个任务 | 1 个 |
| 同一幂等键并发提交 | 调用方收到唯一约束错误 | 拿到已存结果 |
| 两个 worker 领同一条消息 | 发两次 | 一次 |

**纠正。** 让数据库自己守规则：部分唯一索引（每个工作区最多一条后台租约）；领取放进 SAVEPOINT，冲突时不丢掉前面的更新；回执先用 `ON CONFLICT DO NOTHING` 占位；发件箱的每次更新都带 `status='pending'` 条件。历史上已有的重复租约在迁移时处理（保留最早一条，其余交人工核对，不自动重发）。新测试里有 5 个在旧代码上失败。两轮独立评审找出了真问题（错误被吞掉、PostgreSQL 事务中止陷阱）；ADR 里列出了仍依赖 SQLite 的地方。

**为什么重要。** 换数据库不应该悄悄打破规则。把规则放在数据所在的地方，它才是事实，而不是约定。

---

## 9. 离线销售是事实，不是请求

**仓库：** [TradingWEB](https://github.com/Jasonatafricanow/TradingWEB) +
[TradingWEB-POS](https://github.com/Jasonatafricanow/TradingWEB-POS) ·
**出处：** [服务端 PR #17 与 ADR-0001](https://github.com/Jasonatafricanow/TradingWEB/pull/17)、[收银端 PR #9](https://github.com/Jasonatafricanow/TradingWEB-POS/pull/9)

```mermaid
flowchart LR
  S["离线销售<br/>（货已交出）"] --> Q["收银端队列"]
  Q --> R{"补传时库存不足？"}
  R -->|"修复前"| X["订单和付款回滚，<br/>收银端搁置：这笔销售丢了"]:::bad
  R -->|"修复后"| B["照常入账，门店库存可为负"]:::good
  B --> T["inventory_shortfall<br/>待办交给人处理"]
  classDef bad fill:#fde2e1,stroke:#c0392b,color:#7b241c
  classDef good fill:#e3f4e8,stroke:#2e7d4f,color:#1b4d31
```

**问题。** 收银端离线卖出，之后再补传。如果这期间库存已经不够，服务端会把订单和付款一起回滚，收银端把这笔单搁置，只能手动删除。钱收了、货给了，账上却没有这笔。

**判断。** 补传被当成了新请求。它其实是一件已经发生的事：拒收不会让货回来，只会让账不对。所以用补偿代替回滚，并把接受的风险写下来（有人可能借离线模式绕过库存检查）。

**纠正。**
- 补传带 `origin: offline_replay` 和收银时刻。库存只在门店自己的行上扣成负数，不碰线上共用的仓库行，并按商品开一条差额待办。
- 这两个字段不参与幂等哈希，所以超时的现场请求和之后的补传算同一笔。
- 设备时钟偏快时截断并打标记，而不是拒单。
- 收银端不会丢掉任何被拒的单：要么重试，要么等对应的收银员，要么保留为 `needs_reconcile`。

**评审抓到了什么。** 两轮独立 AI 评审找出了十多处问题，比如新收银端连旧服务端会卡死、同一商品两行会互相覆盖待办。我自己评审时发现了它们都漏掉的一条：我原来写「两边哪个先发都行」，其实必须先发服务端。收银端升级时会立刻重放积压的超卖单；如果服务端还是旧版，这批单会再次被拒，落入批量同步会跳过的状态，只能逐单手动重试。

---

*这些项目是怎么做出来的。* 很多代码由 AI 编程助手按我的方向编写，提交记录里有标注。
每个案例都链接了当时写下决定（什么算权威、测什么、放弃什么）的日志或评审，可以去核对，不必只信这里的说法。
