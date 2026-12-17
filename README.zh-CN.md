# Jiasen Wang

[English](README.md) · 联系方式：[JSCSR.Moz@gmail.com](mailto:JSCSR.Moz@gmail.com)

[![Official MCP Registry](https://img.shields.io/badge/Official%20MCP%20Registry-4%20Servers-0A66C2)](https://registry.modelcontextprotocol.io/v0.1/servers?search=Jasonatafricanow)
[![M8ven Verified Publisher](https://img.shields.io/badge/M8ven-Verified%20Publisher%20%C2%B7%205%20Live-059669)](https://m8ven.ai/publisher/jasonatafricanow)
[![Glama Claimed](https://img.shields.io/badge/Glama-4%20Claimed%20MCPs-2563EB)](https://glama.ai/mcp/servers/@Jasonatafricanow/MR-Mem)

**AI-native 系统架构、Agent 基础设施与基础研究**，同时做**端到端的业务软件交付**。

两条线都围绕同一个问题：**有状态的系统如何在失败、重试和时间流逝中守住权威、溯源和恢复**。
这些仓库不靠更长的提示词或更松的抽象来代替契约，而是把概率性的生成和确定性的状态变更分开。

> **只看一个仓库，就看 [MR-Mem](https://github.com/Jasonatafricanow/MR-Mem/blob/main/README.zh-CN.md)**（AML 2026 第二轮 Full 赛道综合 **59.78** / 第 **26** 名，记忆治理 D1/D2 **并列第 4**，全程仅耗 **¥135**；现已演进至 `TrueSpan v0.4.4` 含零输出拒答门与同段遗忘脱敏）——或看 **[miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal)**（无云小米手环 11 个人终端：SPPv2 蓝牙直连、10 ms IBI / 1 Hz 腕动 HMM 睡眠校准经 220.4 h 临床 PSG 验证、以及极简 3 工具 `miband-mcp`）。
>
> **只看一份文档，就看[工程案例集](docs/CASE-STUDIES.zh-CN.md)**：九个短案例，每个讲清问题、当时的判断、证据和纠正。

MR-Mem 做的事，用一个例子说（消息是编的，字段名是真实的）：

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

这些仓库里的术语：**SB**＝语义块，一件正在聊的事 · **Line**＝这件事随时间怎么推进 · **段**＝Line 上已经结束的一截，只总结一次 · **Path A**＝MR-Mem 把结束的线程作为 Line 交给 LCE · **Path B**＝LCE 自己从语义块里长出 Line。

---

## 这个作品集想证明什么

| 能力 | 去哪里看 | 一条证据 |
| --- | --- | --- |
| **架构设计** | [MR-Mem ADR-0001](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/ADR-0001-SIDECAR-MEMORY-BOUNDARY.md) · [AutoRoute-Gateway](https://github.com/Jasonatafricanow/AutoRoute-Gateway#request-flow) · [Agent-WorkBench ADR](https://github.com/Jasonatafricanow/Agent-WorkBench/tree/main/docs) | 所有仓库共用一条规则：原文是权威，模型产出只是投影。流式 fallback 只在客户端看到第一个片段之前合法（[案例 6](docs/CASE-STUDIES.zh-CN.md#6-流式输出里fallback-在哪一刻失去合法性)）。 |
| **对 AI 系统的理解** | [MR-Mem 结果与成本](https://github.com/Jasonatafricanow/MR-Mem#aml-2026-results-and-cost) · [技术报告](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/TECHNICAL_REPORT.md) | 理解一次、不再重读：实际 ¥135，开发期估算 ¥3,000–5,000（[案例 7](docs/CASE-STUDIES.zh-CN.md#7-135-跑完-3-亿-token-的评测)）。助手自己说的话不算事实（[案例 1](docs/CASE-STUDIES.zh-CN.md#1-助手的计划被当成了事实)）。 |
| **发现并纠正错误** | [MR-Mem 开发日志](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/DEVLOG.md) · [LCE：流水线为什么改](https://github.com/Jasonatafricanow/LCE-Longitudinal-Cognition-Engine#why-the-pipeline-changed) | 复盘发现读出层丢了原话：证据召回 51.8% → 89.4%（[案例 2](docs/CASE-STUDIES.zh-CN.md#2-设计这么写读出却那么做)）。一个 CI 全绿的重写在审计后被放弃（[案例 4](docs/CASE-STUDIES.zh-CN.md#4-放弃一个-ci-全绿的重写)）。 |
| **诚实地测量** | [MR-Mem 技术报告 §3.7](https://github.com/Jasonatafricanow/MR-Mem/blob/main/docs/TECHNICAL_REPORT.md) · [LCE](https://github.com/Jasonatafricanow/LCE-Longitudinal-Cognition-Engine) | 先测出答题噪声（同一读出 59.5 对 57.2），每组比较答两遍；没有结论的实验如实记为 NO-CONCLUSION（[案例 3](docs/CASE-STUDIES.zh-CN.md#3-在答题噪声里做测量)）。 |

## 仓库之间的关系

```mermaid
flowchart TB
  subgraph T2["第二条线 · 商业交付"]
    direction TB
    TW["<b>TradingWEB</b><br/>店面与运营后台"]
    POS["TradingWEB-POS<br/>离线优先 POS"]
    SDB["ShopifyDataBridge<br/>迁移发送端"]
    POS --> TW
    SDB --> TW
  end
  subgraph T1["第一条线 · AI-native 系统"]
    direction TB
    WB["Agent-WorkBench<br/>任务、事件、委派"]
    MRM["<b>MR-Mem</b>（从这里开始）<br/>以原文为权威的语义记忆"]
    LCE["LCE<br/>纵向认知研究"]
    MR["Mind-Runtime<br/>Agent 状态运行时"]
    SB["Statebar-mcp<br/>短时当前状态"]
    GW["AutoRoute-Gateway<br/>LLM 路由与 fallback"]
    LMS["LocalModelService<br/>本地推理"]
    MB["<b>miband11-personal-terminal</b><br/>无云小米手环 11 · SPPv2 · 3 工具 MCP"]
    APPS["facetide-mcp · Atlas ·<br/>Nutrition-Tracker-MCP · MR-Habitat<br/>本地优先应用"]
    WB -->|有边界的上下文| MRM
    MR -->|记忆子系统抽出为| MRM
    MRM -->|Line 供给| LCE
    MR -.->|当前状态| SB
    GW -.->|本地上游| LMS
    MB -->|作用域隔离健康记忆| MRM
    MB -.->|实时观测事件| SB
    APPS -.->|facetide：可选只读适配器| MRM
  end
```

实线是已实现的连接，虚线是可选或进行中的集成。图表示所有权边界，不代表它们是一个整体部署。

---

## 2026 交付时间线

从 5 月起每个月都有交付。默认分支提交看起来少，是因为本地的长历史在发布前被 squash，或者放在 `archive/*` 分支上。

| 月份 | 交付 |
| --- | --- |
| 5 月 | TradingWEB 一周内从 v0.3 做到 v0.5（权限、认证、多 SKU、调拨、批量导入导出）；ShopifyDataBridge、LocalModelService 开始 |
| 6 月 | TradingWEB 设计系统、后台重构、支付校验、Shopify 导入接收端 |
| 7 月 | TradingWEB-POS 分 14 个任务完成（07-11 → 07-25）：离线同步状态机、原子退换货、PIN、审批、班次现金审计 |
| 8 月 | POS 性能优化（首帧 333 → 274.5 ms，APK 小 59.3%）；Statebar `v0.1.0-rc1`；AutoRoute-Gateway 通过 Gate D 验收；Mind-Runtime 公开；08-30 收口 11 个仓库 |
| 9 月 | LCE `v1.0.0`（09-09，139 个测试）；MR-Mem 从 Mind-Runtime 拆出 |
| 10 月 | AML 2026 参赛版本冻结；Nutrition-Tracker-MCP、Atlas 开始 |
| 11 月 | AML 榜单 59.78（第 26 名，D1/D2 并列第 4）；Agent-WorkBench 搭建并部署 |
| 12 月 | **miband11-personal-terminal `v2.2.0`**（无云小米手环 11 SPPv2 Kotlin 无头桥、10 ms 逐拍 IBI / 1 Hz 腕动 HMM 睡眠校准并完成 PhysioNet Walch 2019 31 例 / 220.4 h 临床 PSG 交叉验证、Lua/LVGL 自定义表盘与 4 套 Vela 快应用、3 工具 `miband-mcp` 与 6 重护栏闭环）；**MR-Mem TrueSpan `v0.4.1 → v0.4.4`**（零输出 `gemini-decision-1` 拒答门 `Abstain F1=0.957` / `SLQ-60` 读出省 `32.3%` token、`Real-30` 压缩 `93.36%` 上下文、同段遗忘 `[REDACTED]` `18/18` 零泄露、三锁并发搜索 P50 提速 `17.8x`）；**4 个 MCP 仓全员上架 Official MCP Registry**（GHCR OCI + OIDC）并完成 **Glama** 认领，**5 个仓接入 M8ven Verified Publisher** 实时重扫 |

## 第一条线：AI-native 系统

**记忆、认知与状态权威**

- **[MR-Mem](https://github.com/Jasonatafricanow/MR-Mem)**：原文是事实权威，对话被编译成可追溯的语义块（SB）、Line 和 LCE 段；每个派生摘要都能追回原文。
- **[Mind-Runtime](https://github.com/Jasonatafricanow/Mind-Runtime)**：跨轮次、跨重启的 Agent 状态运行时；模型可以提议，持久状态只由运行时代码写入；支持提交/回滚和重启恢复。
- **[LCE](https://github.com/Jasonatafricanow/LCE-Longitudinal-Cognition-Engine)**：从语义块编译和修订长期轨迹，不允许派生结构把自己当成新证据；保留负结果和负对照。
- **[Statebar-mcp](https://github.com/Jasonatafricanow/Statebar-mcp)**：MCP + REST 的短时当前状态服务，用来源校验和确定性对账防止“聊到”被当成“发生”。

**工作流协调与模型基础设施**

- **[Agent-WorkBench](https://github.com/Jasonatafricanow/Agent-WorkBench)**：面向多 Agent 宿主的 SQL 任务、承诺、渐进委派和唤醒事件工作台。
- **[AutoRoute-Gateway](https://github.com/Jasonatafricanow/AutoRoute-Gateway)**：按能力过滤的多供应商、多凭证 LLM 网关，区分流式提交前后的 fallback 语义。
- **[LocalModelService](https://github.com/Jasonatafricanow/LocalModelService)**：围绕 Ollama 的本地优先推理服务，提供 OpenAI 兼容接口。

**本地优先的 Agent 应用与穿戴边缘系统**

- **[miband11-personal-terminal](https://github.com/Jasonatafricanow/miband11-personal-terminal)**：无云小米手环 11 个人终端与本地 AI 健康数字孪生管线（`v2.2.0`），涵盖零依赖 Kotlin SPPv2 蓝牙直连、10 ms IBI / 1 Hz 腕动 HMM 睡眠校准（经 220.4 h 临床 PSG 验证）、Lua/LVGL 表盘与 4 套 Vela 快应用、Health Connect v2 同步及 3 工具 `miband-mcp` 主动干预闭环。
- **[facetide-mcp](https://github.com/Jasonatafricanow/facetide-mcp)**：有证据支撑的个人反思 MCP 服务（精简 3 工具契约，已上架 Official MCP Registry 并通过 M8ven 沙盒验证）和四视图 Web 工作台。
- **[Atlas](https://github.com/Jasonatafricanow/Atlas)**：不含数据的个人文本语料框架：基于证据的抽取、离线 SQLite 图、实体消解。
- **[Nutrition-Tracker-MCP](https://github.com/Jasonatafricanow/Nutrition-Tracker-MCP)**：Agent 优先的家庭营养与健康 SQLite 账本（已上架 Official MCP Registry `v5.6.0`），支持极简 2 工具日常契约与可追溯修订。
- **[MR-Habitat](https://github.com/Jasonatafricanow/MR-Habitat)**：3D Agent 在场感原型。

## 第二条线：商业系统交付

- **[TradingWEB](https://github.com/Jasonatafricanow/TradingWEB)**：店面与运营后台，统一线上订单、门店销售、库存和支付。
- **[TradingWEB-POS](https://github.com/Jasonatafricanow/TradingWEB-POS)**：离线优先的移动 POS，用幂等键同步，适配扫码枪和打印机。
- **[ShopifyDataBridge](https://github.com/Jasonatafricanow/ShopifyDataBridge)**：Shopify CSV 迁移发送端，写入由接收端负责。

成熟度和每个仓库的验证范围见英文版的 [Maturity & Verification Matrix](README.md#maturity--verification-matrix)；两条线的设计演变见 [Architecture Notes](ARCHITECTURE-JOURNEY.md)。

## 工程理念

> **为原始问题而建，而不是为可用的最大能力而建。**

1. **先有契约，再谈能力。** 在 AI-native 软件里多生成一层很便宜；证明一次状态变更、一道准入或一个恢复边界确有必要，系统才可靠。
2. **不确定的事就让它保持不确定。** 返回 `unknown`、拒绝弱证据、暴露流式失败，都比让一个顺手的猜测跨重启留存更安全。
3. **恢复语义决定设计。** 重试、离线队列、中断的运行、来源修订和回放测试，揭示状态到底意味着什么。
4. **用更强的模型重新检验抽象。** 模型能力翻倍时，脆弱的提示词脚手架应该消失，而保护事实权威、可审计和可回滚的边界必须留下。
