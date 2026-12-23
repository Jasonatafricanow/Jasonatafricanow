# Jiasen Wang

[English](README.md) · 联系方式：[JSCSR.Moz@gmail.com](mailto:JSCSR.Moz@gmail.com) · [系统架构演进笔记](ARCHITECTURE-JOURNEY.md) · [9 个真实工程案例](docs/CASE-STUDIES.zh-CN.md) · [LLM 阅读导览 (`llms.txt`)](llms.txt)

[![Official MCP Registry](https://img.shields.io/badge/Official%20MCP%20Registry-5%20Live-0A66C2?style=flat-square)](https://registry.modelcontextprotocol.io/v0.1/servers?search=Jasonatafricanow)
[![PyPI](https://img.shields.io/badge/PyPI-3%20Packages%20Live-3775A9?style=flat-square&logo=pypi&logoColor=white)](https://pypi.org/user/jiasenwang/)
[![M8ven Verified Publisher](https://img.shields.io/badge/M8ven-Verified%20Publisher%20%C2%B7%206%20Live-059669?style=flat-square)](https://m8ven.ai/publisher/jasonatafricanow)
[![Glama Claimed](https://img.shields.io/badge/Glama-4%20Claimed%20MCPs-2563EB?style=flat-square)](https://glama.ai/mcp/servers/@Jasonatafricanow/MR-Mem)

**以“状态权威与边界契约”为核心的 AI-Native 系统架构师——构建本地优先 AI 基础设施、穿戴边缘终端、认知记忆应用、事务型商业系统与跨端系统改造。**

这 20 个仓（18 个原创工程项目 + 2 个深度系统改造 Fork）并非零散的副业项目，而是**同一套系统工程范式**在四条维度上的完整展开（**5 层本地优先个人 AI 栈 L0–L4 + 统一移动/Web 控制面与认知游戏基座 + 端到端商业事务与离线 POS + 跨端桌面传输与 GPU 媒体系统改造**）：**把不可靠边缘与概率性模型能力，同确定性事实权威彻底解耦。**

---

## 系统化开发版图：20 个仓库，一套分层架构

> **公开仓库口径说明**：账号下共 **21 个 GitHub 公开仓库** = **18 个原创工程项目** + **2 个深度原生系统 Fork**（`deskflow`、`trove`）+ **1 个 Profile 主页仓**（`Jasonatafricanow`，即本页）。下方架构版图映射全部 **20 个工程代码仓**（18 原创 + 2 Fork）。

<p align="center">
  <img src="assets/system-landscape.svg" alt="系统化开发版图：20 个仓库涵盖 5 层本地优先个人 AI 系统栈（L0–L4）、统一移动/Web 控制面、认知游戏验证基座、事务型商业交付线与底层跨端系统改造" width="960">
</p>

<sub>主线（Track 1）的每一层均可独立运行；核心 7 仓服务端在 <a href="https://github.com/Jasonatafricanow/Agent-WorkBench">Agent-WorkBench</a> 中通过 Docker Compose 一键编排为常驻本地宿主，边缘穿戴、移动端与认知应用按需接入。商业线（Track 2）展示了这套状态权威范式在实体零售场景中的先行验证，原生系统 Fork 则把同样的边界与通路治理思路延伸到跨机剪贴板/文件传输与远程 GPU 媒体索引场景。完整演进见 <a href="ARCHITECTURE-JOURNEY.md">ARCHITECTURE-JOURNEY.md</a>。</sub>

### 核心实证速览（首屏直达，无需展开折叠）

| 验证维度 | 公开可复核实证 |
| :--- | :--- |
| **离线单测与 CI 规模** | 下方验证矩阵 14 个已计套组合计 **`6,800+` 项已验证离线测试**——其中 **[Mind-Runtime](https://github.com/Jasonatafricanow/Mind-Runtime)** 独占 **`3,524+` 项采集单测**（3 条绿灯 CI 工作流：`quality` / `semantic-delta-host` / `historical-tools`），其余覆盖 `MR-Mem`（`761` Python + `5` JS SDK）、`Agent-WorkBench`（`532`）、`Statebar-mcp`（`379`）、`LCE`（`360`）、`Atlas`（`207`）、`miband11`（`201`）、`LocalModelService`（`192`）、`Nutrition-Tracker-MCP`（`186`）、`home-console`（`149`）、`HomeHub-Android`（`126+`）、`facetide-mcp`（`81`）、`ShopifyDataBridge`（`79`）与 `Greystone-Manor`（`25`），另有 `AutoRoute-Gateway`、`MR-Habitat`、`TradingWEB`、`TradingWEB-POS` 的 CI 自动化套件。**全部 18 个原创公开仓 CI 全绿**（不混算 `deskflow`/`trove` 两个 Fork 的上游 macOS 签名/Runner 工作流）。 |
| **单仓独立 vs 七仓组合** | 主线（Track 1）每个仓库均支持**零兄弟仓、零云端密钥约 30 秒独立启动**（如 `uvx --from mr-mem mr-mem-mcp`、`workdesk serve`、`Agent-WorkBench/deploy/compose.example.yaml`）；仅可选的 **7 仓 NAS 整栈编排**（`Agent-WorkBench/deploy/compose.stack.yaml`）按需串联兄弟服务。 |
| **官方收录与 M8ven 认证** | **Official MCP Registry**（`5` 仓 Live）· **PyPI OIDC**（`3` 包）· **Glama**（`4` 仓认领）· **M8ven Verified Publisher**（`6` 仓 Live）：**零安全告警 · 每次 Push 实时复核**（Emerging `B` 评级仅反映新仓 Star 数量，而非代码或安全缺陷）。 |

---

## 深水区工程实证（三大旗舰代表作）

架构图只有落到公开榜单、真实硬件噪声、复杂交互约束与严苛成本里才算算数：

### 1. [MR-Mem](https://github.com/Jasonatafricanow/MR-Mem/blob/main/README.zh-CN.md) [![PyPI](https://img.shields.io/pypi/v/mr-mem?style=flat-square&color=3775A9&label=)](https://pypi.org/project/mr-mem/) — L2 长时语义记忆权威内核（`TrueSpan`）

原始对话留在本地 SQLite WAL 作为唯一事实权威；编译产出的语义块（**SB**）只充当轻量双向指针。**明确区分两个独立演进代际：**
- **一代 AML 2026 冻结快照（[`feat/aml-20261013`](https://github.com/Jasonatafricanow/MR-Mem/tree/feat/aml-20261013)）**：在 **6 项公开记录的赛程约束（handicaps）** 下跑出 **`59.78`**（**#26**），全赛 `~3 亿` 原始输入语料 token 总花费仅 **¥135**。
- **二代 `main` 主线（`TrueSpan v0.4.6+`，赛后新增 `+299` commits / `+132k` LOC）**：在实测证伪 HyDE、跨编码器重排与破坏性块重写后，转向单层原子切片 + 本地 ONNX 零分布几何检索，并做到**查询期 0 次 LLM 调用**。

| 一代 AML 2026 冻结快照（`feat/aml-20261013`） | 二代 `main`（`TrueSpan v0.4.6+`，赛后演进） | 治理契约与极致成本 |
| :---: | :---: | :---: |
| **`59.78`**（**#26**，含 **6 项公开赛程约束** · 第一梯队密集区：距开源第 1 `61.22` 仅 **`1.44` 分** · 距总榜第 2 `64.32` 仅 **`4.54` 分** · **D1/D2 并列第 4**） | 赛后 **`+299` commits / `+132k` LOC** · `SLQ-60` 双盲 **`82.76%` vs `69.64%`**（`0/60` 过时污染）· `Real-30 (n=3)` 上下文压缩 **`93.36%`**（`28.4k` vs `428k`） | **`18 / 18`** `[REDACTED]` 零泄露 · `Abstain F1: 0.957` · Mode A 内联编译 **`-93.75%`** LLM 调用 · **¥135** / `~3 亿` 原始输入语料 token |

<p align="center">
  <a href="https://github.com/Jasonatafricanow/MR-Mem/blob/main/README.zh-CN.md">
    <img src="https://raw.githubusercontent.com/Jasonatafricanow/MR-Mem/main/docs/images/truespan-vs-rag.svg" alt="有损摘要 RAG 与 MR-Mem TrueSpan 本地 SQLite WAL 原文溯源对比" width="840">
  </a>
</p>

### 2. [miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal/blob/main/README.zh-CN.md) [![Release](https://img.shields.io/github/v/release/Jasonatafricanow/miband11-personal-terminal?style=flat-square&color=0284C7&label=)](https://github.com/Jasonatafricanow/miband11-personal-terminal/releases) — L1 物理穿戴主权与 AI 健康闭环

基于小米手环 11 原厂固件（`4.100.161`），**零硬刷、零破坏、100% 可恢复官方状态**：零依赖 `SPPv2` 蓝牙直连、无额外耗电拆包 `10 ms` 逐拍 IBI 与 `1 Hz` 腕动、自适应生病预警血氧、纯 Python Lua/LVGL 表盘编译器 + 4 套 Vela 快应用，以及 6 重护栏保护的 3 工具 **`miband-mcp`**。

| 零破坏硬件主权 | 双临床 PSG 睡眠验证 | 治理型 AI 闭环 |
| :---: | :---: | :---: |
| **零刷机** · 原厂 `4.100.161` · 8 年三端无损主库 | **305.4 h** 双 PSG 基准（Walch 2019 + SLPDB） | **3 工具 `miband-mcp`** · 6 重护栏 · **201 项单测** |

<p align="center">
  <a href="https://github.com/Jasonatafricanow/miband11-personal-terminal/blob/main/README.zh-CN.md">
    <img src="https://raw.githubusercontent.com/Jasonatafricanow/miband11-personal-terminal/main/docs/screenshots/hero-watchface.png" alt="小米手环 11 个人中枢晨雾瓷白自定义表盘" width="760">
  </a>
</p>

### 3. [Greystone-Manor](https://github.com/Jasonatafricanow/Greystone-Manor/blob/main/README.zh-CN.md) [![Release](https://img.shields.io/github/v/release/Jasonatafricanow/Greystone-Manor?style=flat-square&color=0284C7&label=)](https://github.com/Jasonatafricanow/Greystone-Manor/releases) — L4 认知记忆游戏基座参考实现

证明 `MR-Mem` + `Mind-Runtime` 远不止于聊天 RAG：一款纯本地可玩的本格推理游戏（`v0.2.0`），**6 名嫌疑人严格物理隔离（`per_user` 独立 SQLite 分片）**，进程内接入 **`Mind-Runtime` + `ActionArbiter`** 驱动嫌疑人自主行动，每一句谎言、认知修正、红笔指证与不可逆黑笔涂黑全部直接运行在真实 `MR-Mem` 治理原语（`after` / `updates` / `contradicts` / `forgets` / `as_of` / `sleep_prepare`）之上，并配内置双页签 **`MR-Mem` + `Mind-Runtime` X-Ray** 实时透视图谱。

| 多租户记忆与心智底座 | 实时可观测性与延迟 | 自动化与盲测验证 |
| :---: | :---: | :---: |
| **6 物理隔离 SQLite 分片** + 进程内 `Mind-Runtime` 与 `ActionArbiter` · 零修改上游 · 中英实时切换 | **`< 40 ms`** 内置状态感知引擎（可选挂本地 Ollama）· 双页签 **`MR-Mem` + `Mind-Runtime` X-Ray** + `as_of` | **16 + 9** 真 `MR-Mem` 与 `Mind-Runtime` 对抗回归 · Chromium 盲玩压测 |

<p align="center">
  <a href="https://github.com/Jasonatafricanow/Greystone-Manor/blob/main/README.zh-CN.md">
    <img src="https://raw.githubusercontent.com/Jasonatafricanow/Greystone-Manor/main/docs/screenshots/zh_demo_redaction_xray.gif" alt="灰石庄园实机演示：封口黑笔涂黑证词实时触发 MR-Mem 不可逆 forgets 墓碑与 as_of 时间轴回溯" width="840">
  </a>
</p>

---

## 同一条铁律，在六个层级上的同构落地

展开到全盘视角，这 20 个仓并非互相割裂的副业——每一层都在回答同一个本质问题：**谁拥有状态权威、什么只是派生投影、重试与回滚在哪一刻依然合法**：

| 架构层级 | 核心系统矛盾 | 划下的边界契约 | 对应仓库与真实踩坑案例 |
| :--- | :--- | :--- | :--- |
| **L0 · 模型与推理底座** | 多供应商限流、流式中断污染输出 | 凭据级健康隔离；流式 fallback **仅在首个客户端分片发出前合法** | **[AutoRoute-Gateway](https://github.com/Jasonatafricanow/AutoRoute-Gateway)** · **[LocalModelService](https://github.com/Jasonatafricanow/LocalModelService)** · [案例 6](docs/CASE-STUDIES.zh-CN.md#6-流式输出里fallback-在哪一刻失去合法性) |
| **L1 · 物理边缘与感知** | 原厂云端锁死原始传感器且血氧狂掉电 | 零刷机 `SPPv2` 直连夺回原始数据主权 + 6 重安全护栏与 Owner 签发记忆回滚 | **[miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal)** · [PSG 临床验证](https://github.com/Jasonatafricanow/miband11-personal-terminal/blob/main/docs/PSG_VALIDATION_REPORT.md) |
| **L2 · 双态权威内核** | 摘要覆盖事实、矛盾被抹平、遗忘泄露 | **长时记忆**（`MR-Mem`）：SQLite WAL 原文是权威，语义块只是指针；**短时态**（`Statebar`）：模型只提案，Python 对账 + 睡眠生物日裁决 | **[MR-Mem](https://github.com/Jasonatafricanow/MR-Mem)** · **[Statebar-mcp](https://github.com/Jasonatafricanow/Statebar-mcp)** · **[LCE](https://github.com/Jasonatafricanow/LCE-Longitudinal-Cognition-Engine)** · [案例 1–5, 7](docs/CASE-STUDIES.zh-CN.md) |
| **L3 · 编排与控制面** | 多 Agent 并发写竞争、中断留下半提交状态 | SQLite `BEGIN IMMEDIATE` 任务/委派权威（`ADR-0003` / `ADR-0004`）+ 显式提交/回滚轮次边界 | **[Agent-WorkBench](https://github.com/Jasonatafricanow/Agent-WorkBench)** · **[Mind-Runtime](https://github.com/Jasonatafricanow/Mind-Runtime)** · **[MR-Habitat](https://github.com/Jasonatafricanow/MR-Habitat)** · [案例 8](docs/CASE-STUDIES.zh-CN.md#8-只因-sqlite-的锁才成立的规则) |
| **L4 · 入口网关、领域与认知应用** | 移动端书签割裂、浏览器暴露密钥、AI 覆写记录或代打分 | 单令牌 + 扫码授权与局域网/Tailscale 容灾（`HomeHub-Android`）；fail-closed 局域网控制面与共享实时队列（`home-console`）；修订与拍照确认（`Nutrition`）；AI 起草 7+2、**只有人能打分**（`facetide`）；宣纸图谱 + 封存原文册（`Atlas`）；6 分片认知推理基座（`Greystone-Manor`） | **[HomeHub-Android](https://github.com/Jasonatafricanow/HomeHub-Android)** · **[home-console](https://github.com/Jasonatafricanow/home-console)** · **[Nutrition-Tracker-MCP](https://github.com/Jasonatafricanow/Nutrition-Tracker-MCP)** · **[facetide-mcp](https://github.com/Jasonatafricanow/facetide-mcp)** · **[Atlas](https://github.com/Jasonatafricanow/Atlas)** · **[Greystone-Manor](https://github.com/Jasonatafricanow/Greystone-Manor)** |
| **Track 2 · 商业事务** | 门店断网成交、重试扣重、脏 CSV 污染库存 | 行锁库存与整数分位金额、离线 `client_ref` 幂等、接收端独占准入写入权 | **[TradingWEB](https://github.com/Jasonatafricanow/TradingWEB)** · **[TradingWEB-POS](https://github.com/Jasonatafricanow/TradingWEB-POS)** · **[ShopifyDataBridge](https://github.com/Jasonatafricanow/ShopifyDataBridge)** · [案例 9](docs/CASE-STUDIES.zh-CN.md#9-离线销售是事实不是请求) |

---

## 对外暴露的标准化 MCP 协议面

系统栈的 L1、L2、L4 共有 5 个独立层对外提供标准 **MCP stdio / OCI** 契约——全部上架 **Official MCP Registry**（`5` 仓），Python 服务全量接入 **PyPI OIDC**（`3` 包），接入 **Glama**（`4` 仓认领）与 **M8ven Verified Publisher**（`6` 仓 Live：下表 `5` 个 MCP 服务端 + **[Agent-WorkBench](https://m8ven.ai/mcp/jasonatafricanow/agent-workbench)**；零安全告警 · 每次 Push 实时复核，Emerging `B` 评级仅反映新仓 Star 数量而非缺陷）：

| 分层 | 服务 | 最新版本 | 协议职责 | 机构收录与验证 |
| :---: | --- | :---: | --- | --- |
| **L2** | **[MR-Mem](https://github.com/Jasonatafricanow/MR-Mem)** | [![PyPI](https://img.shields.io/pypi/v/mr-mem?style=flat-square&color=3775A9&label=)](https://pypi.org/project/mr-mem/) | 长时原文溯源记忆（`add / search / session_search / sleep / purge`） | [PyPI](https://pypi.org/project/mr-mem/) · [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Fmr-mem/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/mr-mem) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/MR-Mem) |
| **L2** | **[Statebar-mcp](https://github.com/Jasonatafricanow/Statebar-mcp)** | [![PyPI](https://img.shields.io/pypi/v/statebar-mcp?style=flat-square&color=3775A9&label=)](https://pypi.org/project/statebar-mcp/) | 零依赖短时当前状态层（确定性对账 + 睡眠生物日语义时间） | [PyPI](https://pypi.org/project/statebar-mcp/) · [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Fstatebar-mcp/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/statebar-mcp) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/Statebar-mcp) |
| **L1** | **[miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal)** | [![Release](https://img.shields.io/github/v/release/Jasonatafricanow/miband11-personal-terminal?style=flat-square&color=0284C7&label=)](https://github.com/Jasonatafricanow/miband11-personal-terminal/releases) | 穿戴体征与主动健康 3 工具 MCP（`query / memory / intervene`） | [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Fmiband-mcp/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/miband11-personal-terminal) · [一键演示](https://github.com/Jasonatafricanow/miband11-personal-terminal/blob/main/docs/AI_AGENT_CLOSED_LOOP.md) |
| **L4** | **[facetide-mcp](https://github.com/Jasonatafricanow/facetide-mcp)** | [![PyPI](https://img.shields.io/pypi/v/facetide-mcp?style=flat-square&color=3775A9&label=)](https://pypi.org/project/facetide-mcp/) | 证据驱动的周期个人反思（极简 3 工具闭环 + 四视图工作台） | [PyPI](https://pypi.org/project/facetide-mcp/) · [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Ffacetide-mcp/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/facetide-mcp) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/facetide-mcp) |
| **L4** | **[Nutrition-Tracker-MCP](https://github.com/Jasonatafricanow/Nutrition-Tracker-MCP)** | [![Release](https://img.shields.io/github/v/release/Jasonatafricanow/Nutrition-Tracker-MCP?style=flat-square&color=0284C7&label=)](https://github.com/Jasonatafricanow/Nutrition-Tracker-MCP/releases) | 家庭营养与健康 SQLite 账本（极简 2 工具契约 + 本地看板） | [Official Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Jasonatafricanow%2Fnutrition-tracker-mcp/versions/latest) · [M8ven](https://m8ven.ai/mcp/jasonatafricanow/nutrition-tracker-mcp) · [Glama](https://glama.ai/mcp/servers/@Jasonatafricanow/Nutrition-Tracker-MCP) |

---

## 工程治理与反熵增实践

**AI 编码 Agent 负责高倍速实现，人类架构师负责状态不变量、失败语义与对抗式验收**——详见 **[9 个真实工程案例](docs/CASE-STUDIES.zh-CN.md)** 中记录的真实线上踩坑、误判与并发竞态。高频率 AI-Native 开发如果没有硬门禁兜底很快就会熵增失控，因此全部 20 个仓库统一执行四条工程纪律：

- **多 Agent 控制面与独立对抗审查**：跨会话任务契约、交付物修订与审批统一走 `Agent-WorkBench`（`ADR-0003` 五级渐进委派 + 分级只读自动审核），告别散落聊天记录的临时协同。
- **全仓反熵增棘轮与代码信息密度**：通过 `AGENTS.md` 规范、单调收紧的 Ruff/mypy/ESLint 基线、行数与圈复杂度上限及零空 `catch` 门禁，确保**全部 18 个原创公开仓 CI 持续全绿**（与 `deskflow`、`trove` 两个上游改造 Fork 的跨平台工作流明确区分）。
- **默认无隐私泄露与离线可复现**：核心框架与个人数据物理隔离、提交前与 CI 强制漏泄扫描（`Atlas`）、全部演示均支持零云端密钥 30 秒本地起跑，并公开安全审计与加固提交记录。
- **反过拟合实证纪律**：如实保留负结果（`LCE`、`MR-Mem`），及时叫停在盲测中失效的启发式补丁，评测直接跑在真实生产内核而非影子 Mock 上。

---

## 完整档案：全量验证矩阵、交付时间线与底层改造

<details>
<summary><strong>全量仓库与验证矩阵（18 个原创仓库，按架构层级归类）</strong></summary>

<br>

| 层级 | 仓库 | 当前阶段 | 公开验证证据与坦诚边界 |
| :---: | --- | --- | --- |
| **L2** | **[MR-Mem](https://github.com/Jasonatafricanow/MR-Mem)** | 生产 sidecar | AML 2026 **59.78**（**#26**，第一梯队密集区：距开源第 1 `61.22` 仅 `1.44` 分、距总榜第 2 `64.32` 仅 `4.54` 分、D1/D2 并列第 4；**¥135** 跑完 `~3 亿` 原始输入语料 token）；二代 TrueSpan（`SLQ-60` 盲测 `82.76%` / `0/60` 过时、`Real-30 (n=3)` 压缩 `93.36%`、Mode A 内联 `-93.75%` 编译调用、拒答 `F1=0.957`、`18/18` 零泄露脱敏、`17.8×` 并发提速、`>110×` `project_tree`），**761 Python + 5 JS SDK 单测**（`quality`/`privacy` CI 全绿），PyPI + 官方注册表 + Glama + M8ven Live |
| **L2** | **[Statebar-mcp](https://github.com/Jasonatafricanow/Statebar-mcp)** | 日常使用 | 零依赖 MCP stdio + REST 短时状态、严格准入 + 宿主提取提案 + TTL 清理 + `/v1/signals`、睡眠生物日、**379 单测**（`CI` + Wheel 冷启动门禁全绿）、PyPI + 官方注册表 + Glama + M8ven Live |
| **L2** | **[LCE](https://github.com/Jasonatafricanow/LCE-Longitudinal-Cognition-Engine)** | v1 工程封板 | **360 单测**（`verify.py` / `pytest`）、无未来泄露与负对照验证、保留负结果；后续纵向能力并入 `MR-Mem` 演进 |
| **L1** | **[miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal)** | 每日实机自用 | 无云小米手环 11（`4.100.161`）SPPv2 手机桥 + 睡眠 v2.1（305.4 h 双临床 PSG 验证）+ 自适应 SmartSpO2 + 运动 v3 + WatchFace V2 + 4 套快应用 + 多用户 Clinical Ledger RBAC + 3 工具 `miband-mcp`；**201 单测**（`CI` 全绿），官方注册表 + M8ven Live |
| **L3** | **[Agent-WorkBench](https://github.com/Jasonatafricanow/Agent-WorkBench)** | 每日部署控制面 | SQLite `BEGIN IMMEDIATE` Schema v33（`v0.3.1`）任务/事件/渐进委派权威（`ADR-0003` / `ADR-0004` / `ADR-0008` `git worktree` 隔离）、`MR-Mem` `task_memory_links` 与 `pipeline_export_timeline`、Statebar DND 桥接、五视图看板、核心 7 仓 Docker Compose 总控入口、**532 离线单测**（`463` 核心 + `53` 宿主 + `16` Node；`quality` CI 全绿）、M8ven Live |
| **L3** | **[Mind-Runtime](https://github.com/Jasonatafricanow/Mind-Runtime)** | 活跃运行时（`v0.3.4`） | 持久化 Soul/Body 边界、提交/回滚恢复、跨重启主动投递账本、只读观察窗、双模接入 `MR-Mem v0.4.6`、**3,524+ 单测**（`quality` / `semantic-delta-host` / `historical-tools` CI 全绿） |
| **L3** | **[MR-Habitat](https://github.com/Jasonatafricanow/MR-Habitat)** | 有界 3D 原型 | 实时 TTL 语义事件驱动的轻量化 3D 空间在场实验（`CI` 全绿）；刻意保持纯投影边界 |
| **L4** | **[HomeHub-Android](https://github.com/Jasonatafricanow/HomeHub-Android)** | 每日主力移动端（`v1.5.21`） | 5-Tab 原生 Jetpack Compose 客户端 + 单入口 Python 网关 `nas-gateway`（`v1.3.4`）：单 Owner Token + CameraX 扫码挑战登录、局域网 ↔ Tailscale 自动容灾、原生 SSE 智能体对话、Mihomo 代理控制、应用内 noVNC、Health Connect + BLE 手环桥、4 款桌面小组件与 fnOS FPK 门户包（`CI` 全绿：100+ Android + 26 网关单测） |
| **L4** | **[home-console](https://github.com/Jasonatafricanow/home-console)** | 每日局域网控制面 | Fail-closed Next.js 16 多身份实时对话与 9 模块运维台：与 Telegram 共享实时会话队列、掩码热更 `models.json`、服务端加密保险柜、只读 SQLite StateBar/MR-Mem `/forget` 与 Mihomo YAML 自动备份校验、**149 单测**（`CI` 全绿） |
| **L4** | **[Greystone-Manor](https://github.com/Jasonatafricanow/Greystone-Manor)** | 可玩参考实现（`v0.2.0`） | 进程内真实 `MR-Mem` + `Mind-Runtime`（`MR`）+ `ActionArbiter` 认知推理游戏基座：6 物理隔离 SQLite 分片、`after`/`updates`/`contradicts`/`forgets`、`[REDACTED]` + `as_of` 双页签 X-Ray 抽屉、`A → A'` 毁证守恒、`< 40 ms` 内置引擎（可选挂本地 Ollama）、中英双语实时切换、**16 + 9** 真 `MR-Mem`/`MR` 回归校验（`CI` 全绿） |
| **L4** | **[facetide-mcp](https://github.com/Jasonatafricanow/facetide-mcp)** | 已测 MCP + 工作台 | 极简 3 工具个人反思契约 + 四视图 `facetide-web` + 只读 MR-Mem v0.2 导出适配、**81 单测**（`Python CI` 全绿）；PyPI + 官方注册表 + Glama + M8ven Live |
| **L4** | **[Nutrition-Tracker-MCP](https://github.com/Jasonatafricanow/Nutrition-Tracker-MCP)** | 家庭日常使用 | 2 工具日常契约 + 可选家庭包 + 两步拍照审批 + 可追溯修订 + SQLite 看板、**186 单测**（Node 22/24 多时区 CI + Tarball 冷启动门禁全绿）；官方注册表 + Glama + M8ven Live |
| **L4** | **[Atlas](https://github.com/Jasonatafricanow/Atlas)** | 无数据语料与原文册 | 证据门禁离线 SQLite 图谱、完整宣纸多透镜界面（`original.html` + SHA-256 `Sealed Folio` 原文册）、MR-Mem 只读读取器、**178 Python + 29 UI 单测** + `quality-and-leak-scan` 零泄漏 CI 全绿 |
| **L0** | **[AutoRoute-Gateway](https://github.com/Jasonatafricanow/AutoRoute-Gateway)** | 基础设施 | 多供应商/多凭证路由（`provider != credential != model`）、流式硬提交边界、Gate D 10/10 验收（`CI` 全绿） |
| **L0** | **[LocalModelService](https://github.com/Jasonatafricanow/LocalModelService)** | 基础设施 | 面向 Ollama 的本地优先 FastAPI OpenAI 兼容层、fail-closed 回环鉴权与按主隔离会话、**192 单测**（`CI` 全绿） |
| **T2** | **[TradingWEB](https://github.com/Jasonatafricanow/TradingWEB)** | 生产向工程 | 统一线上商城与运营后台（EN/ZH/PT）：行锁库存、整数分位金额、RBAC/审计、POS 与迁移准入契约（`CI` 全绿） |
| **T2** | **[TradingWEB-POS](https://github.com/Jasonatafricanow/TradingWEB-POS)** | 功能完备客户端 | 离线优先 React Native/Expo POS（`client_ref` 幂等、`offline_replay` 成交事实回放、原子退货、班次审计）；首帧 `333 → 274.5 ms`，APK `-59.3%`（`CI` 全绿） |
| **T2** | **[ShopifyDataBridge](https://github.com/Jasonatafricanow/ShopifyDataBridge)** | 迁移边界 | 保留稳定 Shopify 源 ID 的鉴权 CSV 迁移发送端，写入完全由接收端把关、**79 单测**（`CI` 全绿） |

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
| **9 月** | `LCE v1.0.0` 工程封板；`MR-Mem` 从 `Mind-Runtime` 独立拆出 |
| **10 月** | AML 2026 参赛版本冻结（`feat/aml-20261013`）；启动 `Nutrition-Tracker-MCP` 与 `Atlas` |
| **11 月** | AML 2026 公开榜 **59.78**（距开源第 1 仅 `1.44` 分、D1/D2 并列第 4）；搭建并部署 `Agent-WorkBench` 与 `facetide-mcp` |
| **12 月** | 交付二代 `MR-Mem` TrueSpan（`v0.4.6`）、`miband11-personal-terminal`（`v2.5.1`，SPPv2 + 睡眠 v2.1 / 305.4 h PSG + 自适应 SmartSpO2 + 3 工具 MCP）、`HomeHub-Android`（`v1.5.21`，统一中枢网关 + 扫码登录 + 5-Tab Compose 原生客户端）、`home-console`（fail-closed 局域网控制面与实时对话台，149 单测）、`Greystone-Manor`（`v0.2.0`：`MR-Mem` + `Mind-Runtime` + `ActionArbiter`）、`Agent-WorkBench`（`v0.3.1` Schema v33 / `ADR-0008`，532 单测）、`Mind-Runtime`（`v0.3.4`），完成 PyPI OIDC（3 包）、Official MCP Registry（5 仓 Live）、Glama（4 仓认领）、M8ven（6 仓监控）与全仓反熵增加固 |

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

延伸阅读：**[系统架构演进笔记](ARCHITECTURE-JOURNEY.md)** · **[九个工程案例集](docs/CASE-STUDIES.zh-CN.md)**。
