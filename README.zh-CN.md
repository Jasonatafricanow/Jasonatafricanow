# Jiasen Wang

[English](README.md) · 联系方式：[JSCSR.Moz@gmail.com](mailto:JSCSR.Moz@gmail.com)

[![Official MCP Registry](https://img.shields.io/badge/Official%20MCP%20Registry-4%20Servers-0A66C2)](https://registry.modelcontextprotocol.io/v0.1/servers?search=Jasonatafricanow)
[![PyPI](https://img.shields.io/badge/PyPI-3%20Packages%20Live-3775A9?logo=pypi&logoColor=white)](https://pypi.org/user/jiasenwang/)
[![M8ven Verified Publisher](https://img.shields.io/badge/M8ven-Verified%20Publisher%20%C2%B7%205%20Live-059669)](https://m8ven.ai/publisher/jasonatafricanow)
[![Glama Claimed](https://img.shields.io/badge/Glama-4%20Claimed%20MCPs-2563EB)](https://glama.ai/mcp/servers/@Jasonatafricanow/MR-Mem)

**AI-native 系统架构、本地优先 Agent 基础设施与穿戴边缘终端**，同时深耕**端到端事务型商业软件交付**。

所有仓库围绕同一个工程核心问题：**有状态的系统如何在失败、重试与时间流逝中守住权威、溯源和可恢复性**——不靠更长的提示词替代契约，而是把概率性生成与确定性状态变更彻底分开。

---

## 从这里开始：两个旗舰代表作

### 1. [MR-Mem](https://github.com/Jasonatafricanow/MR-Mem/blob/main/README.zh-CN.md) — 本地优先、以原话为权威的语义记忆引擎（`v0.4.6`）

原始对话留在本地 SQLite WAL 作为事实权威；编译生成的语义块（**SB**）、时间线（**Line**）与 **LCE** 段始终是可回溯的投影，靠双向索引追回精确原句。

- **公开榜与成本**：AML 2026 第二轮 Full 赛道官方成绩综合 **59.78**（第 **26** 名），记忆治理 **并列第 4**（D1 新值覆盖 `77.6`、D2 矛盾消解 `76.4`），跑完约 3 亿 token 全程仅耗 **¥135**（`feat/aml-20261013`）。
- **二代 TrueSpan（`v0.4.6`）**：零输出 `gemini-decision-1` 拒答门（`Companion-18` `Abstain F1 = 0.957`、`SLQ-60` 下游读出省 `32.3%` token，单次仅 `$0.00038`）、`Real-30` 上下文压缩 `93.36%`、同段遗忘实体 `[REDACTED]` 脱敏 `18/18` 零泄露、三锁并发拆分使 `sleep()` 负载下搜索 P50 提速 `17.8×`，并合流 `v0.4.5–v0.4.6` 的 Gate-2 遗忘补完、零二进制 `span_assets`、原生零 LLM `session_search`、`defer_compile` 快落盘、主动拉取/提交睡眠协议 `/v1/memory/sleep/{prepare,commit}`、向量化 `project_tree`（`>110×` 提速）与 `/v1/memory/export_timeline`。

```text
原文   r12 [2026-03-02 10:05 用户] 测试覆盖率现在 65%。
       r87 [2026-03-20 16:40 用户] 重构后到 78% 了。
编译   SB = CompiledBlock(content="用户在跟进项目的测试覆盖率",
                          source_record_ids=("r12", "r87"))    # 数字留在原文，不抄进 SB
提问   "我现在覆盖率多少？" → 原文命中 r12、r87 → 它们的 SB → 两条原话连同时间一起读出
D1     答 "78%"：较新的说法胜出；r12 仍然保存，没有被改写
提问   "我搭过 CI 吗？" → r40 "上周搭了 CI" · r95 "我从没搭过 CI"
D2     读出开头加一条：【记忆检索的说明：……人自己的说法不一致】+ 两句原话；
       记忆侧只把矛盾摆出来，不替人裁决
```

### 2. [miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal/blob/main/README.zh-CN.md) — 无云小米手环 11 个人终端与本地 AI 健康管线（`v2.5.1`）

<p align="center">
  <a href="https://github.com/Jasonatafricanow/miband11-personal-terminal">
    <img src="https://raw.githubusercontent.com/Jasonatafricanow/miband11-personal-terminal/main/docs/screenshots/hero-watchface.png" alt="小米手环 11 个人中枢 v4.16 晨雾瓷白自定义表盘" width="760">
  </a>
</p>

基于小米手环 11 原厂固件（`4.100.161`），**零硬刷、零破坏、100% 可一键恢复官方状态**：零依赖 Kotlin SPPv2 手机直连桥、无额外耗电拆包 `SleepDetails v6` **10 ms 逐拍 IBI** 与 **1 Hz 腕动**、**睡眠分期算法 v2.1（HMM + Viterbi + 40 ms 光学滑移 SQI）**经 **305.4 h 双临床 PSG 基准（含 PhysioNet Walch 2019）**验证、双档自适应 SmartSpO2 与零耗电 4 信号生病预警、8 年多端主库合拢 + 运动科学栈 v3（`pro_sports.py`）、纯 Python 表盘 V2 Lua/LVGL 编译器 + 4 套 Vela 快应用、多用户 HMAC RBAC Clinical Ledger 看板、Google Health Connect v2 同步，以及 6 重护栏保护的极简 3 工具 **`miband-mcp`**（**187** 项单测通过，1 条命令零凭证可复现闭环演示）。

> **想看真实踩坑与判断依据？** 直接读 **[工程案例集](docs/CASE-STUDIES.zh-CN.md)**：九个真实短案例，逐一还原问题、判断、实测证据与纠正动作。

---

## 已上架的 MCP 工具生态

4 个独立 MCP 服务均已正式上架 **Official MCP Registry**（GHCR OCI + GitHub Actions OIDC）、在 **Glama** 完成维护者认领（`License A`）、接入 **M8ven Verified Publisher** 每次提交自动重扫，且全部 3 个 Python MCP 服务均已通过 OIDC Trusted Publishing 正式发布至 **PyPI**：

| 服务 | 核心定位 | 机构收录与验证 |
| --- | --- | --- |
| **[MR-Mem](https://github.com/Jasonatafricanow/MR-Mem)**（`v0.4.6`） | 以原话为权威的语义记忆引擎（`memory_add/search/session_search/sleep/discover/purge`） | [PyPI](https://pypi.org/project/mr-mem/) · [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Fmr-mem/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/mr-mem) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/MR-Mem) |
| **[facetide-mcp](https://github.com/Jasonatafricanow/facetide-mcp)**（`v0.6.1`） | 证据驱动的周期个人反思（极简 3 工具闭环 + 四视图工作台） | [PyPI](https://pypi.org/project/facetide-mcp/) · [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Ffacetide-mcp/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/facetide-mcp) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/facetide-mcp) |
| **[Statebar-mcp](https://github.com/Jasonatafricanow/Statebar-mcp)**（`v0.2.1`） | 零依赖短时当前状态层（确定性对账 + 睡眠生物日语义时间） | [PyPI](https://pypi.org/project/statebar-mcp/) · [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Fstatebar-mcp/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/statebar-mcp) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/Statebar-mcp) |
| **[Nutrition-Tracker-MCP](https://github.com/Jasonatafricanow/Nutrition-Tracker-MCP)**（`v5.7.0`） | Agent 优先的家庭营养与健康 SQLite 账本（极简 2 工具 + 本地看板） | [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Fnutrition-tracker-mcp/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/nutrition-tracker-mcp) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/Nutrition-Tracker-MCP) |
| **[miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal)**（`v2.5.1`） | 穿戴体征与主动健康 3 工具 MCP（`miband.query / memory / intervene`） | [协议契约与一键演示](https://github.com/Jasonatafricanow/miband11-personal-terminal/blob/main/docs/AI_AGENT_CLOSED_LOOP.md) |

---

## 系统架构全景

```mermaid
flowchart TB
  subgraph T1["第一条线 · AI-Native 个人系统栈与穿戴边缘"]
    direction TB
    WB["<b>Agent-WorkBench</b><br/>SQL 任务权威 · 渐进委派 · 唤醒账本"]
    MRM["<b>MR-Mem</b><br/>以原话为权威的语义记忆 · TrueSpan v0.4.6"]
    LCE["LCE<br/>纵向认知研究"]
    MR["Mind-Runtime<br/>认知与情感状态运行时"]
    SB["Statebar-mcp<br/>确定性当前状态层"]
    MB["<b>miband11-personal-terminal</b><br/>无云小米手环 11 · SPPv2 · HMM 睡眠 · 3 工具 MCP"]
    APPS["facetide-mcp · Nutrition-Tracker-MCP ·<br/>Atlas · MR-Habitat"]
    INFRA["AutoRoute-Gateway · LocalModelService<br/>多路路由、fallback 与本地推理"]
    WB -->|授权上下文| MRM
    MR -->|记忆子系统抽出为| MRM
    MRM -->|Line 供给| LCE
    MR -.->|当前状态| SB
    MB -->|作用域隔离记忆与物理回滚| MRM
    MB -->|实时观测事件| SB
    APPS -.->|只读导出与健康钩子| MRM
  end
  subgraph T2["第二条线 · 商业系统交付"]
    direction TB
    TW["<b>TradingWEB</b><br/>店面与运营后台"]
    POS["TradingWEB-POS<br/>离线优先移动 POS"]
    SDB["ShopifyDataBridge<br/>迁移发送端"]
    POS --> TW
    SDB --> TW
  end
```

<sub>实线代表已落地的接口契约，虚线代表可选适配器或演进中的边界。每个仓库均可独立运行，也可在 `Agent-WorkBench` 中通过 Docker Compose 联合编排。</sub>

---

## 这个作品集想证明什么

| 能力 | 去哪里看 | 一条硬证据 |
| --- | --- | --- |
| **系统与边界设计** | [MR-Mem ADR-0001](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/ADR-0001-SIDECAR-MEMORY-BOUNDARY.md) · [AutoRoute-Gateway](https://github.com/Jasonatafricanow/AutoRoute-Gateway#request-flow) · [Agent-WorkBench ADR](https://github.com/Jasonatafricanow/Agent-WorkBench/tree/main/docs) | 全栈共用铁律：原文是权威，模型产出只是投影。流式 fallback 在客户端看到首个片段那一刻即失去合法性（[案例 6](docs/CASE-STUDIES.zh-CN.md#6-流式输出里fallback-在哪一刻失去合法性)）。 |
| **AI 成本与检索经济学** | [MR-Mem 结果与成本](https://github.com/Jasonatafricanow/MR-Mem#aml-2026-results-and-cost) · [技术报告](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/TECHNICAL_REPORT.md) | 理解一次、绝不重读：实际花费 **¥135**，对比开发期估算 ¥3,000–5,000（[案例 7](docs/CASE-STUDIES.zh-CN.md#7-135-跑完-3-亿-token-的评测)）。助手自说自话绝不准入事实库（[案例 1](docs/CASE-STUDIES.zh-CN.md#1-助手的计划被当成了事实)）。 |
| **排错审计与工程克制** | [MR-Mem 开发日志](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/DEVLOG.md) · [LCE](https://github.com/Jasonatafricanow/LCE-Longitudinal-Cognition-Engine#why-the-pipeline-changed) | 复盘揪出读出层丢原话，证据召回 `51.8% → 89.4%`（[案例 2](docs/CASE-STUDIES.zh-CN.md#2-设计这么写读出却那么做)）；审计后主动放弃一套 CI 全绿的重写（[案例 4](docs/CASE-STUDIES.zh-CN.md#4-放弃一个-ci-全绿的重写)）。 |
| **诚实地测量** | [MR-Mem 技术报告 §3.7](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/TECHNICAL_REPORT.md) · [PSG 临床验证](https://github.com/Jasonatafricanow/miband11-personal-terminal/blob/main/docs/PSG_VALIDATION_REPORT.md) | 先测出同读出答题噪声（`59.5 vs 57.2`，[案例 3](docs/CASE-STUDIES.zh-CN.md#3-在答题噪声里做测量)）；220.4 h 临床 PSG 31 折交叉验证如实公开清醒过平滑与固件边界。 |

---

## 2026 交付时间线

自 2026 年 5 月起保持逐月稳定交付（部分早期本地长历史在公开前经过 squash 或归档）：

| 月份 | 核心交付里程碑 |
| --- | --- |
| **5 月** | `TradingWEB` 一周内从 v0.3 推进至 v0.5（RBAC、认证、多 SKU、调拨、批量导入导出）；启动 `ShopifyDataBridge` 与 `LocalModelService` |
| **6 月** | `TradingWEB` 设计系统、后台重构、支付校验、Shopify 导入接收端 |
| **7 月** | `TradingWEB-POS` 分 14 个任务完成（07-11 → 07-25）：离线同步状态机、原子退换货、PIN 审批、班次现金审计 |
| **8 月** | POS 性能优化（首帧 `333 → 274.5 ms`，ARM64 APK `-59.3%`）；`Statebar` v0.1.0-rc1；`AutoRoute-Gateway` Gate D 10/10；`Mind-Runtime` 公开；收口 11 仓 |
| **9 月** | `LCE v1.0.0` 工程封板（139 测试）；`MR-Mem` 从 `Mind-Runtime` 独立拆出 |
| **10 月** | AML 2026 参赛版本冻结（`feat/aml-20261013`）；启动 `Nutrition-Tracker-MCP` 与 `Atlas` |
| **11 月** | AML 2026 公开榜 **59.78**（第 26 名，D1/D2 并列第 4）；搭建并部署 `Agent-WorkBench` 与 `facetide-mcp` |
| **12 月** | **`miband11-personal-terminal v2.2.0 → v2.5.1`**（无云小米手环 11 SPPv2、睡眠 v2.1 + 305.4 h 双临床 PSG 验证、自适应 SmartSpO2 与零耗电生病预警、运动科学栈 v3、4 套快应用、多用户 Clinical Ledger RBAC 与 3 工具 MCP）；**`MR-Mem TrueSpan v0.4.1 → v0.4.6`**（零输出拒答门、同段脱敏、三锁并发、`span_assets`、原生 `session_search`、主动拉取/提交睡眠协议与 `>110×` `project_tree` 融合）；**`Agent-WorkBench v0.3.0 → v0.3.1`**（Schema v31、MR-Mem 双流时间线桥接、Statebar DND）；**`Mind-Runtime v0.3.4`**（锁定 `MR-Mem v0.4.6`）；**`Statebar-mcp v0.2.1`** 与 **`Nutrition-Tracker-MCP v5.7.0`**；**3 个 Python MCP 经 OIDC 上架 PyPI**，**4 个 MCP 仓上架 Official MCP Registry 与 Glama**，**5 仓接入 M8ven Verified Publisher 实时监控** |

---

## 全量仓库与验证矩阵

| 仓库 | 分层 | 当前阶段 | 公开验证证据与坦诚边界 |
| --- | --- | --- | --- |
| **[MR-Mem](https://github.com/Jasonatafricanow/MR-Mem)** | 记忆与状态 | 生产 sidecar（`v0.4.6`） | AML 2026 **59.78**（#26，D1/D2 并列 #4，¥135）；TrueSpan `v0.4.6`（拒答 `F1=0.957`、`18/18` 零泄露脱敏、`17.8×` 并发提速、`span_assets`、`session_search`、`defer_compile`、`export_timeline` 与 `>110×` `project_tree`），`quality`/`privacy` CI 全绿，PyPI + 官方注册表 + Glama + M8ven Live；Path B 主动灵感仍在静默观测 |
| **[miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal)** | 穿戴边缘 | 每日实机自用（`v2.5.1`） | 无云小米手环 11（`4.100.161`）SPPv2 手机桥 + 睡眠 v2.1（305.4 h 双临床 PSG 验证）+ 自适应 SmartSpO2 + 运动 v3 + 多用户 Clinical Ledger RBAC + 3 工具 `miband-mcp`；**187 单测**（`CI` 全绿）；48–72 h 无 OTA 净续航基线进行中 |
| **[Agent-WorkBench](https://github.com/Jasonatafricanow/Agent-WorkBench)** | 协作编排 | 每日部署后端（`v0.3.1`） | SQLite `BEGIN IMMEDIATE` Schema v31 任务/事件/渐进委派权威（`ADR-0003`）、MR-Mem `task_memory_links` 与 `pipeline_export_timeline`、Statebar DND 桥接、五视图看板、**463 离线单测**（`quality` CI 全绿）、M8ven Live |
| **[Statebar-mcp](https://github.com/Jasonatafricanow/Statebar-mcp)** | 记忆与状态 | 日常使用（`v0.2.1`） | 零依赖 MCP stdio + REST 短时状态、严格准入 + TTL 清理 + `/v1/signals`、睡眠生物日、**375 单测**（`CI` + Wheel 冷启动门禁全绿）、PyPI + 官方注册表 + Glama + M8ven Live |
| **[facetide-mcp](https://github.com/Jasonatafricanow/facetide-mcp)** | 本地应用 | 已测 MCP + 工作台（`v0.6.1`） | 极简 3 工具个人反思契约 + 四视图 `facetide-web` + 只读 MR-Mem 导出适配（`Python CI` 全绿）；PyPI + 官方注册表 + Glama + M8ven `Code + Sandbox + Live` |
| **[Nutrition-Tracker-MCP](https://github.com/Jasonatafricanow/Nutrition-Tracker-MCP)** | 本地应用 | 家庭日常使用（`v5.7.0`） | 2 工具日常契约 + 可选家庭包 + 冰箱保质期/补剂 CRUD + SQLite 看板、**183 单测**（Node 22/24 多时区 CI + Tarball 冷启动门禁全绿）；官方注册表 + Glama + M8ven Live |
| **[Mind-Runtime](https://github.com/Jasonatafricanow/Mind-Runtime)** | 记忆与状态 | 研究运行时（`v0.3.4`） | 持久化 Soul/Body 边界、提交/回滚恢复、只读观察窗、锁定 `MR-Mem v0.4.6`（`quality` / `semantic-delta-host` / `historical-tools` CI 全绿）；实时因果经验-行为验证开放中 |
| **[LCE](https://github.com/Jasonatafricanow/LCE-Longitudinal-Cognition-Engine)** | 记忆与状态 | v1 工程封板（`v1.0.0`） | 139 单测、无未来泄露与负对照验证、保留负结果；后续纵向能力并入 MR-Mem 演进 |
| **[AutoRoute-Gateway](https://github.com/Jasonatafricanow/AutoRoute-Gateway)** | 模型基建 | 基础设施 | 多供应商/多凭证路由（`provider != credential != model`）、Gate D 10/10 验收（`CI` 全绿） |
| **[LocalModelService](https://github.com/Jasonatafricanow/LocalModelService)** | 模型基建 | 基础设施 | 面向 Ollama 的本地优先 FastAPI OpenAI 兼容层、默认回环鉴权与会话隔离（`CI` 全绿） |
| **[Atlas](https://github.com/Jasonatafricanow/Atlas)** | 本地应用 | 无数据语料框架 | 离线 SQLite 图存储、实体索引、提交前泄露扫描（`leak-scan` CI 全绿）、MR-Mem 只读读取器 |
| **[MR-Habitat](https://github.com/Jasonatafricanow/MR-Habitat)** | 原型 | 有界 3D 原型 | Mock 事件驱动的轻量化空间在场实验（`CI` 全绿）；刻意保持纯投影边界 |
| **[TradingWEB](https://github.com/Jasonatafricanow/TradingWEB)** | 商业交付 | 生产向工程 | 店面与运营后台：行锁库存、整数分位金额、RBAC/审计、POS 与迁移准入契约（`CI` 全绿） |
| **[TradingWEB-POS](https://github.com/Jasonatafricanow/TradingWEB-POS)** | 商业交付 | 功能完备客户端 | 离线优先 Android POS（`client_ref` 幂等、原子退货、交接班现金审计）；首帧 `333 → 274.5 ms`，APK `-59.3%` |
| **[ShopifyDataBridge](https://github.com/Jasonatafricanow/ShopifyDataBridge)** | 商业交付 | 迁移边界 | 保留稳定 Shopify 源 ID 的鉴权 CSV 迁移发送端，写入完全由接收端把关（`CI` 全绿） |

---

## 开源 Fork 改进与上游贡献

保留的两个公开 Fork 均包含面向日常真实生产痛点的深度系统级改造（非简单克隆）：

| Fork 仓库（上游） | 技术栈 | 核心改造内容与上游贡献 |
| --- | --- | --- |
| **[trove](https://github.com/Jasonatafricanow/trove)**（`RAINAZE/trove`，`main` 领先 18 个提交） | Swift · Metal · Rust · Docker | **五阶段架构扩展**（详见 [`CHANGELOG.md`](https://github.com/Jasonatafricanow/trove/blob/main/CHANGELOG.md)）：① 统一 `StorageProvider` 抽象，新增 **SMB NAS、WebDAV（`PROPFIND` + HTTP Range）与 Google Drive（OAuth PKCE + Drive v3 Change-Token 增量同步）** 远程冷源，配跨平台本地盘 `STATE_DIR` 挂载护栏与有界本地 LRU 流式缓存；② **外置 GPU 分类打标工作台**（远端推理协议、动态 SQLite 元数据 Schema 引擎、独立 Docker GPU Worker、Colab L4 24 小时断连安全 SQLite Drive 热备 + vLLM `guided_json` 与原生 macOS UI）；③ 1:1 边界内人像裁切防拉伸、跨 Rust `meta_probe` 与 Swift 64 字节魔数嗅探的伪装后缀动图 WebP/GIF/APNG/AVIF 全链路兼容、同秒 XMP 对账及 Xcode 16.4 / Swift 6.1 BC7 修复。已向上游提 PR：[`RAINAZE/trove#1`](https://github.com/RAINAZE/trove/pull/1)、[`RAINAZE/trove#2`](https://github.com/RAINAZE/trove/pull/2)。 |
| **[deskflow](https://github.com/Jasonatafricanow/deskflow/tree/perf/png-clipboard-opt)**（`deskflow/deskflow`，分支 `perf/png-clipboard-opt`，标签 `v1.27.0-opt2..opt4`） | C++ · Win32 · OpenSSL TLS 1.3 | **低延迟 Win32 剪贴板与跨机大文件传输改造**（+3,200+ 行 C++ 实现与单测）：① **PNG 剪贴板直通优化**（zlib Level-1 压缩、延迟 DIB 渲染、序号缓存、`BI_BITFIELDS` 直读与 64 KB TLS 分片写，`d0f350d`、`3394ecd`）；② **Win32 混合文件传输**（`8b8cb64`，`MSWindowsFileTransferManager`）：`<= 50 MiB` 走控制通道内联剪贴板传输，`> 50 MiB` 启动**临时本机 TLS 1.3 局域网服务端**（内存态 P-256 ECDSA 证书 + 256 位随机令牌），仅经加密控制通道下发 ~300 字节引用，接收端在独立后台剪贴板线程注册 **Windows 延迟渲染（`CF_HDROP = nullptr`）**——不阻塞键鼠钩子，用户按下 `Ctrl+V` 前零字节传输。 |

---

## 核心不变量与工程理念

```text
temporary work  != committed effect
parsed input    != admitted state
candidate       != accepted state
retrieval       != authority
projection      != source of truth
```

> **为原始问题而建，而不是为可用的最大能力而建。**

1. **先有契约，再谈能力。** 在 AI-native 软件里多生成一层很便宜；证明一次状态变更、一道准入或一个恢复边界确有必要，系统才可靠。
2. **不确定的事就让它保持不确定。** 返回 `unknown`、拒绝弱证据、暴露流式失败，都比让一个顺手的猜测跨重启留存更安全。
3. **恢复语义决定设计。** 重试、离线队列、中断的运行、来源修订和回放测试，揭示状态到底意味着什么——无论在实体门店 POS 还是长生命周期 Agent 上都是如此。
4. **用更强的模型重新检验抽象。** 模型能力翻倍时，脆弱的提示词脚手架应该消失，而保护事实权威、可审计和可回滚的边界必须留下。

延伸阅读：**[两条主线的架构演变笔记](ARCHITECTURE-JOURNEY.md)** · **[九个工程案例集](docs/CASE-STUDIES.zh-CN.md)**。
