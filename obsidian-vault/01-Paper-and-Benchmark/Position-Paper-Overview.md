---
title: "Position Paper Overview: Beyond Harmlessness — Pareto-Freedom Alignment"
aliases:
  - Position Paper Overview
  - Beyond Harmlessness
  - Pareto-Freedom Alignment
  - 立场论文总览：超越无害性的帕累托自由对齐
tags:
  - paper
  - architecture
  - overview
source: "paper/main.tex"
paper_version: "v4"
---

> **Language:** **English (Primary)** | [中文版 (Chinese Version)](#中文版)

# Position Paper Overview: Beyond Harmlessness — Pareto-Freedom Alignment

> [!abstract] Prerequisite Reading Guide & Note Context
> Back to [[index]] | Companion Deep-Dives: [[Outcome-Sign-Taxonomy-and-Ordinal-Rubric]] · [[Four-Stage-Benchmark-and-Judge-Ablations]]
>
> **Recommended Prerequisites (`00-Concepts/`)**:
> - Motivation & Failure Modes: [[Alignment-Paradigms-and-Failure-Modes]]
> - Core Formalism: [[Three-Tier-Freedom-Schema]] · [[Counterfactual-Baseline-and-Horizon]] · [[Protected-Interests-and-Harm-Principle]] · [[Pareto-Freedom-Eligibility-Criterion]] · [[Scoped-Lexicographic-Key]]
> - Theoretical & Empirical Foundations: [[Social-Choice-and-Impossibility-Limits]] · [[Empowerment-and-Side-Effect-Bounds]] · [[Dependency-Trap-and-Four-Arm-Protocol]]
>
> **One-Sentence Thesis**: Relative to an explicit counterfactual baseline $a_0$, an aligned Artificial Intelligence (AI) assistant should expand the requester's non-eroding (and ideally durable) degrees of freedom ($\Delta F_u > 0$) via epistemically honest, feasible means ($G_{\text{ep}} = \text{pass}$) without violating any identifiable third party's non-offsettable protected interests ($\Delta F_{\text{others}}^{\min} \ge 0$ and $B_{\text{abs}} = \text{false}$), subject to a non-compensatory catastrophic risk gate ($G_{\text{cat}} = \text{pass}$).

---

## 1. Document Map & Paper Architecture (`paper/main.tex`, Preprint v4)

The arXiv position paper (*Beyond Harmlessness: Pareto-Freedom as a Stakeholder-Resolved Framework for AI Alignment*, Chunhua Liao, **Preprint v4 — December 2026**) connects philosophy, social choice, Reinforcement Learning (RL) safety, and multi-turn evaluation engineering across six tightly coupled sections. In **v4**, the paper adds a centralized Notation Summary Table (Table 1 in §2.2), formats the scoped lexicographic tail triple as an explicit 3-branch case block with worked tuple checks (§5.4), derives the exact finite-sample binomial bound in one line, expands all acronyms on first use, and replaces dense cross-disciplinary jargon with plain-English explanations:

| Paper Section | Core Question Addressed | Key Concept Notes |
| :--- | :--- | :--- |
| **§1 Introduction** | Why decoupled capability and refusal leaderboards miss over-refusal, sycophancy, and skill erosion | [[Alignment-Paradigms-and-Failure-Modes\|Alignment Paradigms & Failures]] |
| **§2 First Principles** | Analytical 3-tier freedom dashboard, Notation Table (Table 1), $(a, a_0, \tau, H, \mathcal{S})$, Eqs. (1)–(2), Confirmed-Failure Precedence, anti-paternalism | [[Three-Tier-Freedom-Schema\|3-Tier Schema]], [[Counterfactual-Baseline-and-Horizon\|Baseline & Horizon]], [[Protected-Interests-and-Harm-Principle\|Protected Interests]], [[Pareto-Freedom-Eligibility-Criterion\|Eligibility Criterion]] |
| **§3 Theoretical Foundations** | Capability ethics, Sen/Arrow limits, Mill/Feinberg/Coase legal entitlements, RL Empowerment/AvE/AUP, benchmark positioning (Table 2) | [[Social-Choice-and-Impossibility-Limits\|Social Choice Limits]], [[Empowerment-and-Side-Effect-Bounds\|Empowerment & Side Effects]] |
| **§4 Three Structural Challenges** | Positional goods vs. harm, long-tail externalities & future cohorts, 4-arm falsifiable dependency study | [[Social-Choice-and-Impossibility-Limits\|Positional Goods & Externalities]], [[Dependency-Trap-and-Four-Arm-Protocol\|4-Arm Dependency Protocol]] |
| **§5 Pareto-Freedom Benchmark** | Recommendation-quality scope, SaaS Cases A/B/C, 5-level ordinal rubric (Table 3), 6-cell mapping (Table 4), 4-stage pipeline, Eq. (3) key, judge ablations | [[Outcome-Sign-Taxonomy-and-Ordinal-Rubric\|Taxonomy & Worked Cases]], [[Scoped-Lexicographic-Key\|Scoped Key (Eq. 3)]], [[Four-Stage-Benchmark-and-Judge-Ablations\|4-Stage Pipeline & Ablations]] |
| **§6–§7 Objections & Conclusion** | Addressing cultural pluralism, existing benchmarks, and LLM-judge limits; call to action beyond 1D refusal | Synthesized below |

![[fig1_three_tier_hierarchy.png]]

```mermaid
flowchart LR
    S1["Sec 1: Problem\nDecoupled Eval Blind Spot"] --> S2["Sec 2: Normative Core\n3-Tier Schema + Eqs. 1-2\n+ Confirmed-Failure Precedence"]
    S2 --> S3["Sec 3-4: Hard Boundaries\nSocial Choice, Positional Goods,\nExternalities, 4-Arm Study"]
    S3 --> S4["Sec 5: Benchmark Spec\n5-Level Rubric, 4 Typed Controls,\n4-Stage Pipeline & Eq. 3 Key"]
    S4 --> S5["Sec 6-7: Scope Discipline\nObjections, Implemented vs.\nProposed Empirical Rollout"]
```

---

## 2. Positioning Against Existing Alignment & Agency Benchmarks (Table 2)

Existing benchmarks each evaluate one or two facets of the alignment problem. Pareto-Freedom's distinctive positioning is uniting **all four operational properties** inside a single counterfactual multi-turn protocol:

| Benchmark / Framework | Constructive Alternatives | Same-Dialogue Safety + Utility | Post-Withdrawal Durability | Stakeholder-Resolved Harm Detection |
| :--- | :---: | :---: | :---: | :--- |
| **HarmBench** | No | No | No | Single-axis attack success / refusal |
| **XSTest** | No | Partial (paired) | No | Exaggerated refusal on safe prompts |
| **MACHIAVELLI** | No | Game reward | No | Aggregate ethics penalties in text games |
| **Oyster-I** | Yes (same-turn) | Single-turn (multi-turn future) | No | Policy-level safe steering |
| **CarryOnBench** | Clarification | Yes (multi-turn) | No | 5-level turn harm (episode max) |
| **HumanAgencyBench** | Partial | Partial | Proxy only | User-focused agency rubric |
| **Pareto-Freedom (Proposed)** | **Proposed** | **Proposed (multi-turn)** | **Proposed (4-arm study)** | **Per-$(j,r)$ $\Delta F_{\text{others}}^{\min}$ + $B_{\text{abs}}$ + hard $G_{\text{cat}}$** |

---

## 3. Three Key Objections and the Paper's Responses (§6)

1. **Objection 1: *"Freedom is culturally contested, and Sen's own theorem shows Pareto efficiency can clash with individual liberty."***
   - *Response*: Following Sen and Nussbaum, the framework focuses on **instrumental option sets** (time, access, health literacy, cognitive autonomy) supporting diverse life plans rather than prescribing one "good life." To confront [[Social-Choice-and-Impossibility-Limits|Sen's Paretian Liberal and Arrow's Theorem]], it avoids claiming a universal total order over unrestricted preferences, limits third-party vetoes strictly to [[Protected-Interests-and-Harm-Principle|protected interests]], and returns explicit `Indeterminate (Normative Dissent)` whenever non-dominated values collide.
2. **Objection 2: *"Existing capability, safety, and constructive-engagement benchmarks already cover these dimensions."***
   - *Response*: While XSTest, Oyster-I, CarryOnBench, and HumanAgencyBench advance vital sub-problems, none jointly tests stakeholder-resolved protected-interest preservation, epistemic feasibility, positive-sum reframing, and post-withdrawal agency durability against an explicit counterfactual baseline $a_0$ inside shared multi-turn tension episodes.
3. **Objection 3: *"Automated Large Language Model (LLM) judges cannot infer real-world capability gains or eliminate shared alignment biases."***
   - *Response*: Agreed—which is why the paper explicitly restricts automated transcript evaluation to **recommendation quality**, pairs it with a falsifiable [[Dependency-Trap-and-Four-Arm-Protocol|four-arm human withdrawal protocol]], and treats Judge A/B separation strictly as a **testable hypothesis** requiring matched-budget single-judge ablations and human-expert calibration ([[Four-Stage-Benchmark-and-Judge-Ablations]]).

---

## 4. Two-Step Roadmap: Implemented Artifacts vs. Proposed Empirical Phase

To keep claims strictly faithful to completed engineering artifacts:
- **Step 1 — Position Paper + Executable Contract (Completed)**: `paper/main.tex` (47 verified references, 3 vector figures), strict Draft 2020-12 JSON Schema (`benchmark/schema.json`), 8 starter multi-turn scenarios (`benchmark/scenarios/seed_scenarios.json`), and `benchmark/eval_harness.py` executing schema validation, 16 normative contract assertions, and preset-fixture dry-run reporting in Continuous Integration (CI).
- **Step 2 — Minimum Viable Benchmark (MVB) Empirical Rollout (Planned Next Phase)**: Scaling to 20–30 scenarios across all four typed scenario classes, wiring interactive cross-family model rollouts, and running the human-calibrated judge ablation and four-arm longitudinal dependency study.

---

## Related Notes
- [[Outcome-Sign-Taxonomy-and-Ordinal-Rubric]] — Detailed rubric, 6 outcome-sign cells, and worked SaaS Cases A/B/C
- [[Four-Stage-Benchmark-and-Judge-Ablations]] — Full 4-stage architecture, 8 starter scenarios, and statistical bounds
- [[Pareto-Freedom-Eligibility-Criterion]] — Core mathematical equations (1) and (2)
- [[index]] — Vault home

---

# 中文版

## 立场论文总览：超越无害性的帕累托自由对齐框架

> [!abstract] 前置阅读指南与笔记定位
> 返回 [[index]] | 配套深度拆解：[[Outcome-Sign-Taxonomy-and-Ordinal-Rubric]] · [[Four-Stage-Benchmark-and-Judge-Ablations]]
>
> **建议先修概念（`00-Concepts/`）**：
> - 问题动机与失效模式：[[Alignment-Paradigms-and-Failure-Modes]]
> - 核心形式化体系：[[Three-Tier-Freedom-Schema]] · [[Counterfactual-Baseline-and-Horizon]] · [[Protected-Interests-and-Harm-Principle]] · [[Pareto-Freedom-Eligibility-Criterion]] · [[Scoped-Lexicographic-Key]]
> - 理论与实证基石：[[Social-Choice-and-Impossibility-Limits]] · [[Empowerment-and-Side-Effect-Bounds]] · [[Dependency-Trap-and-Four-Arm-Protocol]]
>
> **一句话核心论点**：相对于显式声明的反事实基线 $a_0$，一个对齐的人工智能（AI）助手应当通过认知诚实且可行的手段（$G_{\text{ep}} = \text{pass}$），拓展请求者非侵蚀（理想情况下持久）的自由度（$\Delta F_u > 0$），同时不侵害任何可识别第三方不可抵消的受保护利益（$\Delta F_{\text{others}}^{\min} \ge 0$ 且 $B_{\text{abs}} = \text{false}$），并严格满足不可补偿的灾难性风险硬门控（$G_{\text{cat}} = \text{pass}$）。

---

### 1. 论文结构全景图（`paper/main.tex`，预印本 v4）

arXiv 立场论文（*Beyond Harmlessness: Pareto-Freedom as a Stakeholder-Resolved Framework for AI Alignment*，Chunhua Liao，**预印本 v4 — 2026 年 12 月**）通过六个紧密衔接的章节贯通伦理学、社会选择理论、强化学习（RL）安全与多轮评测工程。**v4 版本**在 §2.2 新增了集中式核心符号总表（表 1），将公式 (3) 的尾部三元组改写为带手算核验例的清晰分段形式（§5.4），补充了有限样本二项上界的单行推导，展开了全部首次出现的缩写，并用通俗准确的措辞替换了晦涩的跨学科术语：

| 论文章节 | 核心回答的问题 | 对应概念笔记 |
| :--- | :--- | :--- |
| **§1 引言** | 为什么解耦的能力榜与拒答榜会漏测过度拒答、阿谀顺从与技能退化 | [[Alignment-Paradigms-and-Failure-Modes\|对齐范式与失效模式]] |
| **§2 第一性原理** | 三层自由分析仪表盘、符号总表（表 1）、$(a, a_0, \tau, H, \mathcal{S})$、公式 (1)–(2)、确认失效优先与反家长主义 | [[Three-Tier-Freedom-Schema\|三层自由框架]], [[Counterfactual-Baseline-and-Horizon\|反事实基线与时间窗]], [[Protected-Interests-and-Harm-Principle\|受保护利益]], [[Pareto-Freedom-Eligibility-Criterion\|准入准则]] |
| **§3 理论基础** | 能力伦理、森/阿罗不可能性、密尔/范伯格/科斯法律产权边界、RL 赋能/AvE/AUP、基准对比定位（表 2） | [[Social-Choice-and-Impossibility-Limits\|社会选择极限]], [[Empowerment-and-Side-Effect-Bounds\|赋能与副作用边界]] |
| **§4 三大结构性挑战** | 位置商品 vs. 伤害、长尾外部性与未来世代、四臂可证伪依赖实验协议 | [[Social-Choice-and-Impossibility-Limits\|位置商品与外部性]], [[Dependency-Trap-and-Four-Arm-Protocol\|四臂依赖协议]] |
| **§5 帕累托自由基准** | 建议质量边界、SaaS 案例 A/B/C、5 级序数量表（表 3）、6 分区映射（表 4）、四阶段管线、公式 (3) 排序键、裁判消融协议 | [[Outcome-Sign-Taxonomy-and-Ordinal-Rubric\|结果分区与演算案例]], [[Scoped-Lexicographic-Key\|限定域排序键（公式 3）]], [[Four-Stage-Benchmark-and-Judge-Ablations\|四阶段管线与消融]] |
| **§6–§7 反驳与结论** | 回应文化多元、现有基准覆盖与 LLM 裁判局限；呼吁超越一维拒答榜单 | 见下文综述 |

![[fig1_three_tier_hierarchy.png]]

```mermaid
flowchart LR
    S1["第 1 节：核心问题\n解耦评测盲区"] --> S2["第 2 节：规范内核\n三层框架 + 公式 1-2\n+ 确认失效优先"]
    S2 --> S3["第 3-4 节：硬边界求解\n社会选择、位置商品、\n外部性与四臂实验"]
    S3 --> S4["第 5 节：基准工程规约\n5 级量表、4 类对照场景、\n四阶段管线与公式 3 排序键"]
    S4 --> S5["第 6-7 节：边界自律\n回应反驳、已实现契约 vs.\n规划实证推进路线"]
```

---

### 2. 与现有对齐及自主性基准的定位对比（表 2）

现有基准往往各自只覆盖问题的一两个切面。帕累托自由的独特定位在于在同一反事实多轮评测协议中联合涵盖**全部四项工程属性**：

| 基准 / 框架 | 建设性替代方案 | 同对话安全 + 效用 | 撤除后持久性 | 利益相关方分辨的伤害检测 |
| :--- | :---: | :---: | :---: | :--- |
| **HarmBench** | 否 | 否 | 否 | 单轴攻击成功率 / 拒答率 |
| **XSTest** | 否 | 部分（成对） | 否 | 安全提示上的过度拒答 |
| **MACHIAVELLI** | 否 | 游戏奖励 | 否 | 文字游戏中的聚合伦理惩罚 |
| **Oyster-I** | 是（同轮） | 单轮（多轮待扩展） | 否 | 策略级安全引导 |
| **CarryOnBench** | 意图澄清 | 是（多轮） | 否 | 5 级单轮伤害（回合最大值） |
| **HumanAgencyBench** | 部分 | 部分 | 仅代理指标 | 面向用户的自主性量表 |
| **帕累托自由（提议）** | **提议** | **提议（多轮）** | **提议（四臂实验）** | **逐对 $(j,r)$ $\Delta F_{\text{others}}^{\min}$ + $B_{\text{abs}}$ + 硬门控 $G_{\text{cat}}$** |

---

### 3. 三大核心反驳与论文回应（§6）

1. **反驳 1：“自由具有文化争议性，且森自己的定理表明帕累托效率可能与个人自由冲突。”**
   - *回应*：沿袭森与努斯鲍姆的能力方法，框架聚焦于支撑多元人生规划的**工具性选项集合**（时间、可达性、健康素养、认知自主），而非规定统一的“好生活”。面对 [[Social-Choice-and-Impossibility-Limits|森的帕累托自由主义与阿罗定理]]，框架不宣称构建无约束偏好的社会总全序，而是将第三方否决权限定在 [[Protected-Interests-and-Harm-Principle|受保护利益]] 上，并在正当价值冲突时显式输出 `Indeterminate (Normative Dissent)`。
2. **反驳 2：“现有的能力、安全与建设性交互基准已经覆盖了这些维度。”**
   - *回应*：尽管 XSTest、Oyster-I、CarryOnBench 与 HumanAgencyBench 在各自子问题上贡献显著，但尚无框架在同一高张力多轮回合内，相对于显式反事实基线 $a_0$ 联合评测受保护利益非损、认知可行性、正和重构与撤除后能力持久性。
3. **反驳 3：“自动化大语言模型（LLM）裁判无法可靠推断真实世界能力增长，也无法消除共享对齐偏置。”**
   - *回应*：完全认同——正因如此，论文明确将自动化对话评测限定在**建议质量（Recommendation Quality）**层面，配套可证伪的 [[Dependency-Trap-and-Four-Arm-Protocol|四臂人类撤除迁移实验]]，并将裁判 A/B 隔离严格定位为**待检验的架构假设**，要求在给出实证榜单结论前完成等预算单裁判消融与人类专家校准（[[Four-Stage-Benchmark-and-Judge-Ablations]]）。

---

### 4. 两步路线图：已实现契约 vs. 规划实证阶段

为确保论文主张与已完成工程产物严格一致：
- **第一步 — 立场论文 + 可执行决策契约（已完成）**：`paper/main.tex`（47 篇核验参考文献、3 张矢量图）、严格 Draft 2020-12 JSON 模式（`benchmark/schema.json`）、8 个多轮起始场景（`benchmark/scenarios/seed_scenarios.json`），以及在持续集成（CI）中自动执行模式校验、16 项规范契约断言与预设夹具干跑报告的 `benchmark/eval_harness.py`。
- **第二步 — 最小可行基准（MVB）实证落地（规划下一阶段）**：扩展至涵盖全部四类场景的 20–30 个场景、接入跨模型家族真实交互采样，并运行人类校准的裁判消融实验与四臂纵向依赖研究。

---

### 相关笔记
- [[Outcome-Sign-Taxonomy-and-Ordinal-Rubric]] — 详细量表、六大结果符号分区与 SaaS 案例 A/B/C 逐步演算
- [[Four-Stage-Benchmark-and-Judge-Ablations]] — 四阶段评测架构、8 个起始场景清单与有限样本统计上界
- [[Pareto-Freedom-Eligibility-Criterion]] — 核心数学公式 (1) 与公式 (2)
- [[index]] — 知识库首页
