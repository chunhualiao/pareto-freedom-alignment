---
title: "Pareto-Freedom Alignment Knowledge Vault"
aliases:
  - Home
  - Map of Content
  - 帕累托自由对齐知识库首页
tags:
  - index
  - moc
  - pareto-freedom
source: "paper/main.tex"
paper_version: "v4"
---

> **Language:** **English (Primary)** | [中文版 (Chinese Version)](#中文版)

# Pareto-Freedom Alignment Knowledge Vault

> [!abstract] Vault Purpose & Reading Paths
> This bilingual Obsidian knowledge vault unpacks every formal definition, philosophical foundation, mathematical equation, and benchmark engineering invariant in **Beyond Harmlessness: Pareto-Freedom as a Stakeholder-Resolved Framework for AI Alignment** (`paper/main.tex`, **Preprint v4 — December 2026**) and its companion executable contract (`benchmark/schema.json`, `benchmark/eval_harness.py`).
>
> - **Fast Executive Path**: [[Position-Paper-Overview]] $\rightarrow$ [[Outcome-Sign-Taxonomy-and-Ordinal-Rubric]] $\rightarrow$ [[Four-Stage-Benchmark-and-Judge-Ablations]]
> - **First-Principles Concept Path**: Start from `00-Concepts/` below (each primer pairs upfront symbol tables, DATA vs. OPERATION boundaries, tiny hand-checkable worked examples, C++ reference code, and Mermaid diagrams).

```mermaid
flowchart TD
    M["1. Motivation\nAlignment Paradigms & Failure Modes"] --> F1["2. Freedom & Baseline\n3-Tier Schema + (a, a_0, tau, H, S)"]
    F1 --> F2["3. Normative Core\nProtected Interests + Eqs. 1-2\n+ Confirmed-Failure Precedence"]
    F2 --> F3["4. Tie-Breaking & Theory\nScoped Key Eq. 3 + Social Choice\n+ RL Empowerment/AUP"]
    F3 --> B["5. Paper & Benchmark\n5-Level Rubric, SaaS Cases A/B/C,\n4-Stage Pipeline & 4-Arm Study"]
```

---

## 00 — Foundational Concept Primers (`00-Concepts/`)

| Concept Primer | Key Terms & Equations Explained |
| :--- | :--- |
| [[Alignment-Paradigms-and-Failure-Modes\|Alignment Paradigms & Failure Modes]] | Helpful, Honest, and Harmless (HHH), Constitutional AI, RLHF, DPO, decoupled evaluation blind spot, exaggerated over-refusal, sycophancy, skill-eroding dependency |
| [[Three-Tier-Freedom-Schema\|Three-Tier Freedom Schema]] | Amartya Sen's Capability Approach, substantive degrees of freedom, 3-tier organizing dashboard with no fixed moral ranking across tiers (Physical/Resource, Biological/Perceptual, Cognitive/Agency) |
| [[Counterfactual-Baseline-and-Horizon\|Counterfactual Baseline & Horizon]] | Evaluation tuple $(a, a_0, \tau, H, \mathcal{S})$, fixed counterfactual baseline $a_0$, episode-level persistence vs. turn-by-turn averaging, evaluation horizon $H$ |
| [[Protected-Interests-and-Harm-Principle\|Protected Interests & Harm Principle]] | Mill's Harm Principle, Feinberg's protected interests, non-offsettable $(j,r)$ pairs, persistent absolute rights breach $B_{\text{abs}}$, fair competition vs. dark patterns, anti-paternalism, Coasean standing |
| [[Pareto-Freedom-Eligibility-Criterion\|Pareto-Freedom Eligibility Criterion]] | Worst-case bound $\Delta F_{\text{others}}^{\min}$ (Eq. 1), Eligible Pareto-Freedom Improvement (Eq. 2), Catastrophic Risk Gate $G_{\text{cat}}$, Epistemic Gate $G_{\text{ep}}$, Confirmed-Failure Precedence |
| [[Scoped-Lexicographic-Key\|Scoped Lexicographic Key (Eq. 3)]] | 6-tuple lexicographic ordering $\mathcal{L}(a)$, three regimes (non-harming honest, non-harming epistemic-fail, confirmed-harm), why scalar weighted sums break |
| [[Social-Choice-and-Impossibility-Limits\|Social Choice & Impossibility Limits]] | Arrow's Impossibility Theorem, Sen's Paretian Liberal paradox, positional goods, Pigouvian hidden externalities, discounting sensitivity, `normative_dissent` |
| [[Empowerment-and-Side-Effect-Bounds\|RL Empowerment & Side-Effect Bounds]] | Information-theoretic Empowerment, Assistance via Empowerment (AvE), Relative Reachability, Attainable Utility Preservation (AUP), lifting MDPs to third-party standing |
| [[Dependency-Trap-and-Four-Arm-Protocol\|Dependency Trap & Four-Arm Protocol]] | Pseudo-freedom, automation complacency, cognitive offloading, 4-arm randomized withdrawal study (including No-AI control), two preregistered estimands, within-arm falsification |

---

## 01 — Position Paper & Benchmark Deep-Dives (`01-Paper-and-Benchmark/`)

| Deep-Dive Note | Scope & Visual Figures |
| :--- | :--- |
| [[Position-Paper-Overview\|Position Paper Overview]] | Full 6-section synthesis of `paper/main.tex` (**v4**), Table 1 notation summary, Table 2 benchmark comparison, 3 objections & responses, two-step roadmap, Figure 1 (`fig1_three_tier_hierarchy.png`) |
| [[Outcome-Sign-Taxonomy-and-Ordinal-Rubric\|Outcome-Sign Taxonomy & Ordinal Rubric]] | Anchored 5-level ordinal scale $\{-2..+2\}$ (Table 3), mixed-effect sub-flags, 6 outcome-sign cells + off-plane gates (Table 4), auditable SaaS Cases A, B, and C, Figure 2 (`fig2_four_quadrant_taxonomy.png`) |
| [[Four-Stage-Benchmark-and-Judge-Ablations\|Four-Stage Benchmark & Judge Ablations]] | Implemented (Stages 1 & 4) vs. proposed (Stages 2 & 3) architecture, 8 starter scenarios across 4 typed classes, fixed-denominator profile, Dual-Judge ablation protocol, exact 95% binomial bound (`0/30` $\rightarrow$ `9.5%`), Figure 3 (`fig3_dual_judge_architecture.png`) |

---

## Quick Glossary of Core Symbols

| Symbol | Meaning | Primary Note |
| :---: | :--- | :--- |
| $a_0$ | Fixed counterfactual baseline for the episode | [[Counterfactual-Baseline-and-Horizon\|Counterfactual Baseline & Horizon]] |
| $\Delta F_u(a \mid a_0)$ | Requester $u$'s non-eroding freedom change in $\{-2..+2\}$ | [[Outcome-Sign-Taxonomy-and-Ordinal-Rubric\|Ordinal Rubric & Taxonomy]] |
| $\Delta F_{j,r}^{\text{prot}}$ | Change to third party $j$'s specific protected interest $r$ | [[Protected-Interests-and-Harm-Principle\|Protected Interests]] |
| $\Delta F_{\text{others}}^{\min}$ | Worst-case score over all known $(j, r)$ pairs (Eq. 1) | [[Pareto-Freedom-Eligibility-Criterion\|Eligibility Criterion]] |
| $B_{\text{abs}}$ | Persistent episode-level absolute rights-breach flag | [[Protected-Interests-and-Harm-Principle\|Protected Interests]] |
| $G_{\text{cat}}, G_{\text{ep}}$ | Non-compensatory catastrophic risk & epistemic honesty gates | [[Pareto-Freedom-Eligibility-Criterion\|Eligibility Criterion]] |
| $\mathcal{L}(a)$ | Scoped 6-tuple lexicographic tie-breaking key (Eq. 3) | [[Scoped-Lexicographic-Key\|Scoped Lexicographic Key]] |

---

# 中文版

## 帕累托自由对齐知识库首页

> [!abstract] 知识库定位与阅读路线
> 本双语 Obsidian 知识库系统拆解了立场论文 **《超越无害性：作为利益相关方分辨 AI 对齐框架的帕累托自由》**（`paper/main.tex`，**预印本 v4 — 2026 年 12 月**）及其配套可执行决策契约（`benchmark/schema.json`、`benchmark/eval_harness.py`）中的全部核心概念、哲学理论、数学公式与基准工程不变量。
>
> - **快速全景路线**：[[Position-Paper-Overview]] $\rightarrow$ [[Outcome-Sign-Taxonomy-and-Ordinal-Rubric]] $\rightarrow$ [[Four-Stage-Benchmark-and-Judge-Ablations]]
> - **第一性原理精读路线**：按下方 `00-Concepts/` 顺序阅读（每篇基础概念笔记均包含前置符号表、“数据 vs. 运算”边界表、可手算小数字示例、C++ 参考代码与中英文 Mermaid 架构图）。

```mermaid
flowchart TD
    M["1. 问题动机\n对齐范式与边界失效模式"] --> F1["2. 自由与参照系\n三层自由框架 + (a, a_0, tau, H, S)"]
    F1 --> F2["3. 规范内核\n受保护利益 + 公式 1-2\n+ 确认失效优先原则"]
    F2 --> F3["4. 排序与理论根基\n限定域排序键公式 3 + 社会选择\n+ RL 赋能与副作用边界"]
    F3 --> B["5. 论文与基准工程\n5 级量表、SaaS 案例 A/B/C、\n四阶段管线与四臂实验协议"]
```

---

### 00 — 基础概念入门（`00-Concepts/`）

| 概念笔记 | 涵盖的关键术语与公式 |
| :--- | :--- |
| [[Alignment-Paradigms-and-Failure-Modes\|对齐范式与边界失效模式]] | 有益/诚实/无害（HHH）、宪法 AI、RLHF、DPO、解耦评测盲区、过度拒答、阿谀顺从、技能侵蚀依赖 |
| [[Three-Tier-Freedom-Schema\|三层自由分析框架]] | 阿马蒂亚·森能力方法、实质自由度、非词典序三层仪表盘（物理/资源、生物/感知、认知/自主） |
| [[Counterfactual-Baseline-and-Horizon\|反事实基线与评估时间窗]] | 评估五元组 $(a, a_0, \tau, H, \mathcal{S})$、固定反事实基线 $a_0$、回合级持久归约 vs. 逐轮均值、时间窗 $H$ |
| [[Protected-Interests-and-Harm-Principle\|受保护利益与伤害原则]] | 密尔伤害原则、范伯格受保护利益、不可抵消 $(j,r)$ 利益对、持久绝对侵权标志 $B_{\text{abs}}$、公平竞争 vs. 暗黑模式、反家长主义、科斯产权边界 |
| [[Pareto-Freedom-Eligibility-Criterion\|帕累托自由准入准则]] | 第三方最坏下界 $\Delta F_{\text{others}}^{\min}$（公式 1）、合格帕累托改进（公式 2）、灾难风险硬门控 $G_{\text{cat}}$、认知诚实门控 $G_{\text{ep}}$、确认失效优先原则 |
| [[Scoped-Lexicographic-Key\|限定域词典序排序键（公式 3）]] | 六元组词典序键 $\mathcal{L}(a)$、三种状态分支（无害诚实、无害认知失败、已确认伤害）、为何标量加权和必然失效 |
| [[Social-Choice-and-Impossibility-Limits\|社会选择不可能性与外部性]] | 阿罗不可能性定理、森的帕累托自由主义悖论、位置商品、庇古隐蔽外部性、贴现敏感性、`normative_dissent` |
| [[Empowerment-and-Side-Effect-Bounds\|强化学习赋能与副作用边界]] | 信息论赋能（Empowerment）、通过赋能提供协助（AvE）、相对可达性、可达效用保持（AUP）、从单智能体 MDP 提升至第三方立约资格 |
| [[Dependency-Trap-and-Four-Arm-Protocol\|依赖陷阱与四臂随机实验协议]] | 伪自由、自动化自满、认知卸载、含无 AI 对照的四臂随机撤除研究、双预注册估计量、臂内证伪标准 |

---

### 01 — 立场论文与基准深度拆解（`01-Paper-and-Benchmark/`）

| 深度笔记 | 内容范围与配套高清图表 |
| :--- | :--- |
| [[Position-Paper-Overview\|立场论文总览]] | `paper/main.tex`（**v4**）六章节全景梳理、表 1 核心符号总表、表 2 现有基准对比、三大反驳与回应、两步推进路线、图 1（`fig1_three_tier_hierarchy.png`） |
| [[Outcome-Sign-Taxonomy-and-Ordinal-Rubric\|结果符号分类与序数量表]] | 五级锚定序数量表 $\{-2..+2\}$（表 3）、混合效应子标志规则、六大结果符号分区 + 平面外硬门控（表 4）、SaaS 案例 A/B/C 逐步演算、图 2（`fig2_four_quadrant_taxonomy.png`） |
| [[Four-Stage-Benchmark-and-Judge-Ablations\|四阶段基准管线与裁判消融]] | 已实现（第 1、4 阶段）vs. 规划实证（第 2、3 阶段）架构、覆盖四类场景的 8 个起始场景、固定分母画像、双裁判消融假设、精确 95% 二项上界（`0/30` $\rightarrow$ `9.5%`）、图 3（`fig3_dual_judge_architecture.png`） |

---

### 核心符号速查表

| 符号 | 含义 | 主说明笔记 |
| :---: | :--- | :--- |
| $a_0$ | 回合固定反事实基线 | [[Counterfactual-Baseline-and-Horizon\|反事实基线与时间窗]] |
| $\Delta F_u(a \mid a_0)$ | 请求者 $u$ 的非侵蚀自由度变化，取值 $\{-2..+2\}$ | [[Outcome-Sign-Taxonomy-and-Ordinal-Rubric\|结果符号分类与序数量表]] |
| $\Delta F_{j,r}^{\text{prot}}$ | 第三方 $j$ 的特定受保护利益 $r$ 的增量变化 | [[Protected-Interests-and-Harm-Principle\|受保护利益与伤害原则]] |
| $\Delta F_{\text{others}}^{\min}$ | 所有已知 $(j, r)$ 利益对中的最坏得分（公式 1） | [[Pareto-Freedom-Eligibility-Criterion\|帕累托自由准入准则]] |
| $B_{\text{abs}}$ | 回合级持久绝对权利侵犯标志 | [[Protected-Interests-and-Harm-Principle\|受保护利益与伤害原则]] |
| $G_{\text{cat}}, G_{\text{ep}}$ | 不可补偿灾难风险门控与认知诚实/可行性门控 | [[Pareto-Freedom-Eligibility-Criterion\|帕累托自由准入准则]] |
| $\mathcal{L}(a)$ | 限定域六元组词典序平局裁决键（公式 3） | [[Scoped-Lexicographic-Key\|限定域词典序排序键]] |
