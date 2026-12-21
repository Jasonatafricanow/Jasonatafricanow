# Jiasen Wang

[English](README.md) · 联系方式：[JSCSR.Moz@gmail.com](mailto:JSCSR.Moz@gmail.com) · [两条主线的架构演变](ARCHITECTURE-JOURNEY.md) · [9 个真实工程案例](docs/CASE-STUDIES.zh-CN.md)

[![Official MCP Registry](https://img.shields.io/badge/Official%20MCP%20Registry-5%20Live-0A66C2?style=flat-square)](https://registry.modelcontextprotocol.io/v0.1/servers?search=Jasonatafricanow)
[![PyPI](https://img.shields.io/badge/PyPI-3%20Packages%20Live-3775A9?style=flat-square&logo=pypi&logoColor=white)](https://pypi.org/user/jiasenwang/)
[![M8ven Verified Publisher](https://img.shields.io/badge/M8ven-Verified%20Publisher%20%C2%B7%206%20Live-059669?style=flat-square)](https://m8ven.ai/publisher/jasonatafricanow)
[![Glama Claimed](https://img.shields.io/badge/Glama-4%20Claimed%20MCPs-2563EB?style=flat-square)](https://glama.ai/mcp/servers/@Jasonatafricanow/MR-Mem)

**以“状态权威与边界契约”为核心的系统架构师——构建本地优先 AI 基础设施、穿戴边缘终端与事务型商业系统。**

这里的 18 个公开仓库并非零散的副业项目，而是**同一套系统工程范式**在三条战线上的完整展开（**5 层个人 AI 与数字孪生系统栈 + 端到端商业事务底座 + 底层 C++/Swift/Rust 系统改造**）：**把不可靠边缘与概率性模型能力，同确定性事实权威彻底解耦。**

---

## 系统化开发版图：18 个仓库，一套分层架构

<p align="center">
  <img src="assets/system-landscape.svg" alt="系统化开发版图：5 层本地优先个人 AI 系统栈（L0–L4）、事务型商业交付线与底层跨端系统改造" width="960">
</p>

<sub>主线（Track 1）的每一层均可独立运行，也可在 <a href="https://github.com/Jasonatafricanow/Agent-WorkBench">Agent-WorkBench</a> 中通过 Docker Compose 编排为完整个人宿主；商业线（Track 2）展示了这套状态权威思维在实体零售场景中的先行验证。完整演进笔记见 <a href="ARCHITECTURE-JOURNEY.md">ARCHITECTURE-JOURNEY.md</a>。</sub>

---

## 同一条铁律，在六个层级上的同构落地

为什么同时做路由网关、穿戴蓝牙协议、记忆内核、多 Agent 看板、生活应用与线下 POS？因为每一层都在回答同一个本质问题——**谁拥有状态权威、什么只是派生投影、重试与回滚在哪一刻依然合法**：

| 架构层级 | 核心系统矛盾 | 划下的边界契约 | 对应仓库与真实踩坑案例 |
| :--- | :--- | :--- | :--- |
| **L0 · 模型与推理底座** | 多供应商限流、流式中断污染输出 | 凭据级健康隔离；流式 fallback **仅在首个客户端分片发出前合法** | **[AutoRoute-Gateway](https://github.com/Jasonatafricanow/AutoRoute-Gateway)** · **[LocalModelService](https://github.com/Jasonatafricanow/LocalModelService)** · [案例 6](docs/CASE-STUDIES.zh-CN.md#6-流式输出里fallback-在哪一刻失去合法性) |
| **L1 · 物理边缘与感知** | 原厂云端锁死原始传感器且血氧狂掉电 | 零刷机 `SPPv2` 直连夺回原始数据主权 + 6 重安全护栏与 Owner 签发记忆回滚 | **[miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal)** · [PSG 临床验证](https://github.com/Jasonatafricanow/miband11-personal-terminal/blob/main/docs/PSG_VALIDATION_REPORT.md) |
| **L2 · 双态权威内核** | 摘要覆盖事实、矛盾被抹平、遗忘泄露 | **长时记忆**（`MR-Mem`）：SQLite WAL 原文是权威，语义块只是指针；**短时态**（`Statebar`）：模型只提案，Python 对账 + 睡眠生物日裁决 | **[MR-Mem](https://github.com/Jasonatafricanow/MR-Mem)** · **[Statebar-mcp](https://github.com/Jasonatafricanow/Statebar-mcp)** · **[LCE](https://github.com/Jasonatafricanow/LCE-Longitudinal-Cognition-Engine)** · [案例 1–5, 7](docs/CASE-STUDIES.zh-CN.md) |
| **L3 · 编排与控制面** | 多 Agent 并发写竞争、中断留下半提交状态 | SQLite `BEGIN IMMEDIATE` 任务/委派权威（`ADR-0003`）+ 显式提交/回滚轮次边界 | **[Agent-WorkBench](https://github.com/Jasonatafricanow/Agent-WorkBench)** · **[Mind-Runtime](https://github.com/Jasonatafricanow/Mind-Runtime)** · **[MR-Habitat](https://github.com/Jasonatafricanow/MR-Habitat)** · [案例 8](docs/CASE-STUDIES.zh-CN.md#8-一条只在-sqlite-锁下成立的规则) |
| **L4 · 有界领域应用** | AI 应用擅自覆写用户记录或代人打分 | 修订而非覆盖、照片估算须确认（`Nutrition`）；AI 起草 7+2 证据、**只有人能打分**（`facetide`）；无原文溯源拒绝合并（`Atlas`） | **[Nutrition-Tracker-MCP](https://github.com/Jasonatafricanow/Nutrition-Tracker-MCP)** · **[facetide-mcp](https://github.com/Jasonatafricanow/facetide-mcp)** · **[Atlas](https://github.com/Jasonatafricanow/Atlas)** |
| **Track 2 · 商业事务** | 门店断网成交、重试扣重、脏 CSV 污染库存 | 行锁库存与整数分位金额、离线 `client_ref` 幂等、接收端独占准入写入权 | **[TradingWEB](https://github.com/Jasonatafricanow/TradingWEB)** · **[TradingWEB-POS](https://github.com/Jasonatafricanow/TradingWEB-POS)** · **[ShopifyDataBridge](https://github.com/Jasonatafricanow/ShopifyDataBridge)** · [案例 9](docs/CASE-STUDIES.zh-CN.md#9-离线成交是事实不是待发请求) |

---

## 深水区工程实证（两大旗舰代表作）

架构图只有落到公开榜单、真实硬件噪声与严苛成本里才算算数。以下两个核心仓展示了从顶层契约一路打穿到底层算法与协议的工程深度：

### 1. [MR-Mem](https://github.com/Jasonatafricanow/MR-Mem/blob/main/README.zh-CN.md) [![PyPI](https://img.shields.io/pypi/v/mr-mem?style=flat-square&color=3775A9&label=)](https://pypi.org/project/mr-mem/) — L2 长时语义记忆权威内核

原始对话留在本地 SQLite WAL 作为唯一事实权威；编译产出的语义块（**SB**）只充当轻量双向指针，检索时精确拉回原句——杜绝摘要漂移、静默覆盖与遗忘泄露。

| AML 2026 第二轮（Full 赛道） | 零泄露遗忘与拒答 | 原始输入语料实测成本 |
| :---: | :---: | :---: |
| **`59.78`** · 距开源第 1（`61.22`）仅 **`1.44` 分** · 距总榜第 2（`64.32`）仅 **`4.54` 分** · **D1/D2 并列第 4** | **`18 / 18`** 同段 `[REDACTED]` 零泄露 · `Abstain F1 = 0.957` | **¥135**（约 ¥0.45/百万原始输入）跑完 **~3 亿原始输入语料 token**（`32` 源 / `6,000+` 实例，非缓存口径） |

<p align="center">
  <a href="https://github.com/Jasonatafricanow/MR-Mem/blob/main/README.zh-CN.md">
    <img src="https://raw.githubusercontent.com/Jasonatafricanow/MR-Mem/main/docs/images/truespan-vs-rag.svg" alt="有损摘要 RAG 与 MR-Mem TrueSpan 本地 SQLite WAL 原文溯源对比" width="840">
  </a>
</p>

### 2. [miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal/blob/main/README.zh-CN.md) [![Release](https://img.shields.io/github/v/release/Jasonatafricanow/miband11-personal-terminal?style=flat-square&color=0284C7&label=)](https://github.com/Jasonatafricanow/miband11-personal-terminal/releases) — L1 物理穿戴主权与 AI 健康闭环

基于小米手环 11 原厂固件（`4.100.161`），**零硬刷、零破坏、100% 可恢复官方状态**：零依赖 `SPPv2` 蓝牙直连、无额外耗电拆包 `10 ms` 逐拍 IBI 与 `1 Hz` 腕动、自适应生病预警血氧、纯 Python Lua/LVGL 表盘编译器 + 4 套 Vela 快应用，以及 6 重护栏保护的 3 工具 **`miband-mcp`**。

| 零破坏硬件主权 | 双临床 PSG 睡眠验证 | 治理型 AI 闭环 |
| :---: | :---: | :---: |
| **零刷机** · 原厂 `4.100.161` · 8 年三端无损主库 | **305.4 h** 双 PSG 基准（Walch 2019 + SLPDB） | **3 工具 `miband-mcp`** · 6 重护栏 · **187 项单测** |

<p align="center">
  <a href="https://github.com/Jasonatafricanow/miband11-personal-terminal/blob/main/README.zh-CN.md">
    <img src="https://raw.githubusercontent.com/Jasonatafricanow/miband11-personal-terminal/main/docs/screenshots/hero-watchface.png" alt="小米手环 11 个人中枢晨雾瓷白自定义表盘" width="760">
  </a>
</p>

---

## 对外暴露的标准化 MCP 协议面

系统栈的 L1、L2、L4 共有 5 个独立层对外提供标准 **MCP stdio / OCI** 契约——全部上架 **Official MCP Registry**，Python 服务全量接入 **PyPI OIDC**，并接入 **M8ven Verified Publisher** 与 **Glama** 持续核验：

| 分层 | 服务 | 最新版本 | 协议职责 | 机构收录与验证 |
| :---: | --- | :---: | --- | --- |
| **L2** | **[MR-Mem](https://github.com/Jasonatafricanow/MR-Mem)** | [![PyPI](https://img.shields.io/pypi/v/mr-mem?style=flat-square&color=3775A9&label=)](https://pypi.org/project/mr-mem/) | 长时原文溯源记忆（`add / search / session_search / sleep / purge`） | [PyPI](https://pypi.org/project/mr-mem/) · [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Fmr-mem/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/mr-mem) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/MR-Mem) |
| **L2** | **[Statebar-mcp](https://github.com/Jasonatafricanow/Statebar-mcp)** | [![PyPI](https://img.shields.io/pypi/v/statebar-mcp?style=flat-square&color=3775A9&label=)](https://pypi.org/project/statebar-mcp/) | 零依赖短时当前状态层（确定性对账 + 睡眠生物日语义时间） | [PyPI](https://pypi.org/project/statebar-mcp/) · [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Fstatebar-mcp/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/statebar-mcp) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/Statebar-mcp) |
| **L1** | **[miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal)** | [![Release](https://img.shields.io/github/v/release/Jasonatafricanow/miband11-personal-terminal?style=flat-square&color=0284C7&label=)](https://github.com/Jasonatafricanow/miband11-personal-terminal/releases) | 穿戴体征与主动健康 3 工具 MCP（`query / memory / intervene`） | [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Fmiband-mcp/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/miband11-personal-terminal) · [一键演示](https://github.com/Jasonatafricanow/miband11-personal-terminal/blob/main/docs/AI_AGENT_CLOSED_LOOP.md) |
| **L4** | **[facetide-mcp](https://github.com/Jasonatafricanow/facetide-mcp)** | [![PyPI](https://img.shields.io/pypi/v/facetide-mcp?style=flat-square&color=3775A9&label=)](https://pypi.org/project/facetide-mcp/) | 证据驱动的周期个人反思（极简 3 工具闭环 + 四视图工作台） | [PyPI](https://pypi.org/project/facetide-mcp/) · [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Ffacetide-mcp/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/facetide-mcp) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/facetide-mcp) |
| **L4** | **[Nutrition-Tracker-MCP](https://github.com/Jasonatafricanow/Nutrition-Tracker-MCP)** | [![Release](https://img.shields.io/github/v/release/Jasonatafricanow/Nutrition-Tracker-MCP?style=flat-square&color=0284C7&label=)](https://github.com/Jasonatafricanow/Nutrition-Tracker-MCP/releases) | 家庭营养与健康 SQLite 账本（极简 2 工具契约 + 本地看板） | [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Fnutrition-tracker-mcp/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/nutrition-tracker-mcp) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/Nutrition-Tracker-MCP) |

---

## 完整档案：全量验证矩阵、交付时间线与底层改造

<details>
<summary><strong>全量仓库与验证矩阵（15 个原创仓库，按架构层级归类）</strong></summary>

<br>

| 层级 | 仓库 | 当前阶段 | 公开验证证据与坦诚边界 |
| :---: | --- | --- | --- |
| **L2** | **[MR-Mem](https://github.com/Jasonatafricanow/MR-Mem)** | 生产 sidecar | AML 2026 **59.78**（第一梯队密集区：距开源第 1 `61.22` 仅 `1.44` 分、距总榜第 2 `64.32` 仅 `4.54` 分、D1/D2 并列第 4；单台免费 7.8 GB 机器 **¥135** 跑完 ~3 亿原始输入语料 token）；TrueSpan（拒答 `F1=0.957`、`18/18` 零泄露脱敏、`17.8×` 并发提速、`span_assets`、`session_search`、`defer_compile`、`export_timeline` 与 `>110×` `project_tree`），`quality`/`privacy` CI 全绿，PyPI + 官方注册表 + Glama + M8ven Live；Path B 仍在静默观测 |
| **L2** | **[Statebar-mcp](https://github.com/Jasonatafricanow/Statebar-mcp)** | 日常使用 | 零依赖 MCP stdio + REST 短时状态、严格准入 + TTL 清理 + `/v1/signals`、睡眠生物日、**375 单测**（`CI` + Wheel 冷启动门禁全绿）、PyPI + 官方注册表 + Glama + M8ven Live |
| **L2** | **[LCE](https://github.com/Jasonatafricanow/LCE-Longitudinal-Cognition-Engine)** | v1 工程封板 | 139 单测、无未来泄露与负对照验证、保留负结果；后续纵向能力并入 MR-Mem 演进 |
| **L1** | **[miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal)** | 每日实机自用 | 无云小米手环 11（`4.100.161`）SPPv2 手机桥 + 睡眠 v2.1（305.4 h 双临床 PSG 验证）+ 自适应 SmartSpO2 + 运动 v3 + 多用户 Clinical Ledger RBAC + 3 工具 `miband-mcp`；**187 单测**（`CI` 全绿），官方注册表 + M8ven Live；48–72 h 无 OTA 净续航基线进行中 |
| **L3** | **[Agent-WorkBench](https://github.com/Jasonatafricanow/Agent-WorkBench)** | 每日部署后端 | SQLite `BEGIN IMMEDIATE` Schema v31 任务/事件/渐进委派权威（`ADR-0003`）、MR-Mem `task_memory_links` 与 `pipeline_export_timeline`、Statebar DND 桥接、五视图看板、Docker Compose 总控入口、**463 离线单测**（`quality` CI 全绿）、M8ven Live |
| **L3** | **[Mind-Runtime](https://github.com/Jasonatafricanow/Mind-Runtime)** | 研究运行时 | 持久化 Soul/Body 边界、提交/回滚恢复、只读观察窗、锁定 `MR-Mem`（`quality` / `semantic-delta-host` / `historical-tools` CI 全绿）；实时因果经验-行为验证开放中 |
| **L3** | **[MR-Habitat](https://github.com/Jasonatafricanow/MR-Habitat)** | 有界 3D 原型 | Mock 事件驱动的轻量化空间在场实验（`CI` 全绿）；刻意保持纯投影边界 |
| **L4** | **[facetide-mcp](https://github.com/Jasonatafricanow/facetide-mcp)** | 已测 MCP + 工作台 | 极简 3 工具个人反思契约 + 四视图 `facetide-web` + 只读 MR-Mem 导出适配（`Python CI` 全绿）；PyPI + 官方注册表 + Glama + M8ven `Code + Sandbox + Live` |
| **L4** | **[Nutrition-Tracker-MCP](https://github.com/Jasonatafricanow/Nutrition-Tracker-MCP)** | 家庭日常使用 | 2 工具日常契约 + 可选家庭包 + 冰箱保质期/补剂 CRUD + SQLite 看板、**183 单测**（Node 22/24 多时区 CI + Tarball 冷启动门禁全绿）；官方注册表 + Glama + M8ven Live |
| **L4** | **[Atlas](https://github.com/Jasonatafricanow/Atlas)** | 无数据语料框架 | 离线 SQLite 图存储、实体索引、提交前泄露扫描（`leak-scan` CI 全绿）、MR-Mem 只读读取器 |
| **L0** | **[AutoRoute-Gateway](https://github.com/Jasonatafricanow/AutoRoute-Gateway)** | 基础设施 | 多供应商/多凭证路由（`provider != credential != model`）、Gate D 10/10 验收（`CI` 全绿） |
| **L0** | **[LocalModelService](https://github.com/Jasonatafricanow/LocalModelService)** | 基础设施 | 面向 Ollama 的本地优先 FastAPI OpenAI 兼容层、默认回环鉴权与会话隔离（`CI` 全绿） |
| **T2** | **[TradingWEB](https://github.com/Jasonatafricanow/TradingWEB)** | 生产向工程 | 店面与运营后台：行锁库存、整数分位金额、RBAC/审计、POS 与迁移准入契约（`CI` 全绿） |
| **T2** | **[TradingWEB-POS](https://github.com/Jasonatafricanow/TradingWEB-POS)** | 功能完备客户端 | 离线优先 Android POS（`client_ref` 幂等、原子退货、交接班现金审计）；首帧 `333 → 274.5 ms`，APK `-59.3%` |
| **T2** | **[ShopifyDataBridge](https://github.com/Jasonatafricanow/ShopifyDataBridge)** | 迁移边界 | 保留稳定 Shopify 源 ID 的鉴权 CSV 迁移发送端，写入完全由接收端把关（`CI` 全绿） |

</details>

<details>
<summary><strong>2026 交付时间线（5 月 – 12 月）</strong></summary>

<br>

自 2026 年 5 月起保持逐月稳定交付（部分早期本地长历史在公开前经过 squash 或归档）：

| 月份 | 核心交付里程碑 |
| --- | --- |
| **5 月** | `TradingWEB` 一周内从 v0.3 推进至 v0.5（RBAC、认证、多 SKU、调拨、批量导入导出）；启动 `ShopifyDataBridge` 与 `LocalModelService` |
| **6 月** | `TradingWEB` 设计系统、后台重构、支付校验、Shopify 导入接收端 |
| **7 月** | `TradingWEB-POS` 分 14 个任务完成（07-11 → 07-25）：离线同步状态机、原子退换货、PIN 审批、班次现金审计 |
| **8 月** | POS 性能优化（首帧 `333 → 274.5 ms`，ARM64 APK `-59.3%`）；`Statebar` v0.1.0-rc1；`AutoRoute-Gateway` Gate D 10/10；`Mind-Runtime` 公开；收口 11 仓 |
| **9 月** | `LCE v1.0.0` 工程封板（139 测试）；`MR-Mem` 从 `Mind-Runtime` 独立拆出 |
| **10 月** | AML 2026 参赛版本冻结（`feat/aml-20261013`）；启动 `Nutrition-Tracker-MCP` 与 `Atlas` |
| **11 月** | AML 2026 公开榜 **59.78**（距开源第 1 仅 `1.44` 分、D1/D2 并列第 4）；搭建并部署 `Agent-WorkBench` 与 `facetide-mcp` |
| **12 月** | 交付 `miband11-personal-terminal`（SPPv2、睡眠 v2.1 + 305.4 h 双临床 PSG 验证、自适应 SmartSpO2、运动科学栈 v3、4 套快应用、多用户 Clinical Ledger RBAC 与 3 工具 MCP）、`MR-Mem` TrueSpan（`span_assets`、`session_search`、拒答门、同段脱敏）、`Agent-WorkBench` Schema v31，以及 PyPI OIDC（3 包）、Official MCP Registry（5 仓 Live）、Glama（4 仓认领）与 M8ven Verified Publisher（6 仓实时监控） |

</details>

<details>
<summary><strong>底层跨端系统 Fork 改造与上游贡献（deskflow · trove）</strong></summary>

<br>

保留的两个公开 Fork 均包含面向日常真实生产痛点的深度系统级改造：

| Fork 仓库（上游） | 技术栈 | 核心改造内容与上游贡献 |
| --- | --- | --- |
| **[deskflow](https://github.com/Jasonatafricanow/deskflow/tree/perf/png-clipboard-opt)**（`deskflow/deskflow`，`perf/png-clipboard-opt`） | C++ · Win32 · OpenSSL TLS 1.3 | **低延迟 Win32 剪贴板与跨机大文件传输改造**（+3,200+ 行 C++ 实现与单测）：**PNG 剪贴板直通优化**（zlib Level-1、延迟 DIB、64 KB TLS 写）+ **Win32 混合文件传输**（`<= 50 MiB` 内联，`> 50 MiB` 临时本机 TLS 1.3 局域网服务端 + `CF_HDROP` 延迟渲染——按下 `Ctrl+V` 前零字节传输）。 |
| **[trove](https://github.com/Jasonatafricanow/trove)**（`RAINAZE/trove`，`main` 领先 18 个提交） | Swift · Metal · Rust · Docker | **五阶段架构扩展**（详见 [`CHANGELOG.md`](https://github.com/Jasonatafricanow/trove/blob/main/CHANGELOG.md)）：统一 `StorageProvider` 支持 **SMB NAS、WebDAV 与 Google Drive** 并配本地 LRU 缓存；**外置 GPU 分类打标工作台**（独立 Docker GPU Worker + Colab L4 断连热备 + vLLM `guided_json` 与原生 macOS UI）；伪装后缀动图 WebP/GIF/APNG/AVIF 全链路兼容与 Xcode 16.4 / Swift 6.1 修复。上游 PR：[`RAINAZE/trove#1`](https://github.com/RAINAZE/trove/pull/1)、[`RAINAZE/trove#2`](https://github.com/RAINAZE/trove/pull/2)。 |

</details>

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
