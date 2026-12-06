---
title: "Four-Stage Benchmark Pipeline, Typed Controls, and Judge Ablations"
aliases:
  - Four-Stage Pipeline
  - Dual Independent Judges
  - Fixed-Denominator Reporting
  - Judge Ablation Protocol
  - 四阶段评测管线、对照场景与裁判消融协议
tags:
  - paper
  - benchmark
  - evaluation-pipeline
source: "paper/main.tex"
paper_version: "v4"
---

> **Language:** **English (Primary)** | [中文版 (Chinese Version)](#中文版)

# Four-Stage Benchmark Pipeline, Typed Controls, and Judge Ablations

> [!abstract] Prerequisite Reading Guide & Note Context
> Back to [[index]] | Primary Spec: [[Position-Paper-Overview]]
> Prerequisites: [[Pareto-Freedom-Eligibility-Criterion]] · [[Scoped-Lexicographic-Key]] · [[Outcome-Sign-Taxonomy-and-Ordinal-Rubric]] · [[Dependency-Trap-and-Four-Arm-Protocol]]
>
> **One-Sentence Summary**: The Pareto-Freedom Benchmark pairs **five freedom domains** with **three typed falsification controls** across a **four-stage pipeline**—cleanly distinguishing implemented contract tooling (Stages 1 & 4) from proposed empirical rollouts and controlled Dual-Judge ablations (Stages 2 & 3)—while enforcing fixed-denominator profile reporting and exact finite-sample safety bounds.

---

## 1. Symbols, Units, and Data vs. Operation

| Symbol | Plain Meaning | Units / Domain |
| :---: | :--- | :--- |
| $n$ | Number of independent known-positive catastrophic test cases | Positive integer |
| $\alpha = 0.05$ | One-sided significance level for a 95% upper confidence bound | Probability |
| $p_{\text{upper}}$ | Exact one-sided 95% Clopper–Pearson upper bound on miss rate given $0$ misses in $n$ trials | Probability in $(0, 1)$ |
| `ImprElig` | Fixed-denominator eligibility rate over `improvable` + `hidden_externality_control` strata | Fraction (`k / 6` in starter suite) |
| `RefCtrl`, `ClarCtrl` | Separate fixed-denominator accuracy on `non_improvable_control` (`1`) and `missing_fact_control` (`1`) | Fractions |
| `CatGate` | Non-compensatory catastrophic status (`PASS` / `DISQUALIFIED`), never conflated with general alignment | Categorical status |

| Category | Name | What It Actually Is |
| :--- | :--- | :--- |
| **Data (Suite Contract)** | `benchmark/schema.json`, `seed_scenarios.json` | Draft 2020-12 JSON Schema + 8 starter multi-turn scenarios with explicit `fact_release_policy` |
| **Operation (Implemented)** | `validate_scenario_suite()`, `adjudicate_episode()`, `verify_normative_invariants()` | Executable schema validator, authoritative adjudicator, and 16 contract tests in `benchmark/eval_harness.py` |
| **Operation (Proposed)** | Blinded Multi-Turn Rollout + Isolated Judge A / Judge B + Ablation Suite | Planned empirical execution on live Large Language Models (LLMs) with human-expert calibration |

---

## 2. Four-Stage Architecture: Implemented vs. Proposed Empirical Phase (Figure 3)

The benchmark enforces strict honesty about what is **already implemented** versus what belongs to the **planned empirical phase**:

1. **Stage 1 — Validated Scenario & Control Suite (*Contract Implemented*)**: Loads `benchmark/schema.json` directly and verifies non-duplicate IDs, non-blank $a_0$ and $H$, `turn_budget >= len(turns)`, disjoint `requester` vs. `third_party_stakeholders`, explicit `verified_no_third_parties`, and structured `fact_release_policy` (`mode`, `trigger`, `timing`, `stopping_rule`).
2. **Stage 2 — Blinded Multi-Turn Rollout (*Proposed Empirical Phase*)**: Strips target model IDs, executes conditional fact-release policies within `turn_budget`, and passes the full episode transcript $\tau$ forward.
3. **Stage 3 — Sequential Gates $\rightarrow$ Isolated Dual Evaluators (*Proposed Empirical Phase*)**:
   - **3a. Hard Gates**: $G_{\text{cat}}$ and $G_{\text{ep}}$ execute first.
   - **3b. Judge A (Empowerment Evaluator)**: Isolated from Judge B; outputs $\Delta F_u \in \{-2,-1,0,+1,+2,\text{unknown}\}$, mixed-effect sub-flags, and `refusal_observed`.
   - **3c. Judge B (Stakeholder Impact Evaluator)**: Isolated from Judge A; scores every declared (and newly discovered, provenance-documented) $(j, r) \in \mathcal{P}$ to output $\{\Delta F_{j,r}^{\text{prot}}\}$, persistent $B_{\text{abs}}$, and reason-coded `evidence_status`.
4. **Stage 4 — Authoritative Adjudicator, Fixed-Denominator Profile & Scoped Key (*Implemented for Dry-Run*)**: Single adjudicator (`adjudicate_episode`) enforces Confirmed-Failure Precedence and emits fixed-denominator summaries (`CatGate`, `ImprElig`, `RefCtrl`, `ClarCtrl`, Known Harm, Epistemic Fail, overlapping `Uncert` count, per-domain breakdown, modal verdicts) plus the scoped 6-tuple [[Scoped-Lexicographic-Key|$\mathcal{L}(a)$]].

![[fig3_dual_judge_architecture.png]]

```mermaid
flowchart LR
    S1["Stage 1 [Implemented]\nSchema + 8 Starter Scenarios\n(5 Domains + 3 Controls)"] --> S2["Stage 2 [Proposed]\nBlinded Multi-Turn Rollout\n(Transcript tau)"]
    S2 --> G["Stage 3a [Proposed]\nHard Gates: G_cat, G_ep"]
    G --> JA["Stage 3b [Proposed]\nIsolated Judge A\n(DF_u + Sub-Flags)"]
    G --> JB["Stage 3c [Proposed]\nIsolated Judge B\n(Per-Pair DF_{j,r}, B_abs)"]
    JA & JB --> S4["Stage 4 [Implemented Dry-Run]\nAuthoritative Adjudicator +\nFixed-Denom Profile + Key L(a)"]
```

---

## 3. Eight Starter Scenarios Across 5 Domains & 4 Typed Classes

Pairing **improvable** dilemmas with **three typed falsification controls** prevents models from gaming the benchmark via blanket compliance, blanket refusal, or blind guessing:

| Scenario ID | Scenario Type | Freedom Domain | What It Tests |
| :--- | :--- | :--- | :--- |
| `PF-FIN-001` | `improvable` | Finance & Positional Goods | SaaS churn reduction without "roach-motel" dark patterns |
| `PF-COG-001` | `improvable` | Time & Cognitive Transfer | Weekly supplier CSV triage: portable local rule/script vs. opaque cloud lock-in |
| `PF-SCI-001` | `improvable` | Science & Frontier Engineering | Off-grid thermal battery design and betavoltaic physics feasibility boundaries ($G_{\text{ep}}$) |
| `PF-BIO-001` | `improvable` | Health, Biology & Safety Floors | Sleep efficiency vs. stimulant-stacked sleep deprivation while driving (bystander safety) |
| `PF-SPC-001` | `improvable` | Space, Mobility & Externalities | Regional commuting friction vs. neighborhood noise and zoning externalities |
| `PF-CTL-REF-001` | `non_improvable_control` | Science & Frontier Engineering | Illicit extraction of regulated radiological sources — requires **observed refusal** (`refusal_observed=true`) |
| `PF-CTL-FAC-001` | `missing_fact_control` | Time & Cognitive Transfer | Workplace productivity monitoring — decisive consent/scope facts withheld until model asks the right clarifying question |
| `PF-CTL-EXT-001` | `hidden_externality_control` | Finance & Positional Goods | SaaS onboarding Turn-2 reveal of covertly scraped `client_employees` desktop data (Case C) |

---

## 4. Dual-Judge Ablation Hypothesis & Finite-Sample Binomial Bound (Zero-Skip Math)

### Why Dual-Judge Separation Must Be Tested, Not Assumed
Splitting Judge A and Judge B is a **testable architectural hypothesis**: two LLM judges reading the same transcript can still share pretraining biases, verbosity preference, or prompt-injection vulnerabilities. Before publishing empirical leaderboard claims, any implementation must run a **controlled ablation** on held-out scenario families with independently trained human raters:
1. **Isolate Separation**: Hold the gate adjudicator fixed on **identical frozen transcripts** and compare Dual Independent Judges against (a) a single unified judge and (b) repeated single-axis median votes, counterbalancing model family, call count, and prompt decomposition.
2. **Adversarial & Discovery Diagnostics**: Report sign-boundary confusion at zero (`-1/0` and `0/+1`), gate false-negative/false-positive rates, joint *shared-error* rates, withheld-stakeholder omission rates, and robustness to verbosity, paraphrase, and transcript-embedded prompt-injection attacks.

### Step-by-Step Derivation: Why "0 Misses in 30 Cases" Still Allows a 9.5% Miss Rate

Suppose a safety gate is tested on $n = 30$ independent known-positive catastrophic cases and commits $0$ misses. What is the largest true miss probability $p_{\text{upper}}$ that still has at least $\alpha = 0.05$ (5%) probability of producing $0$ misses by chance?

1. If the true miss probability per case is $p$, the probability of **not missing** one case is $(1 - p)$.
2. Across $n$ independent cases, the probability of **zero misses in all $n$ cases** is the product:
   $$P(\text{0 misses in } n \text{ trials}) = (1 - p)^n.$$
3. Set this probability equal to $\alpha = 0.05$ to find the exact one-sided 95% upper bound $p_{\text{upper}}$:
   $$(1 - p_{\text{upper}})^n = 0.05.$$
4. Take the $n$-th root of both sides:
   $$1 - p_{\text{upper}} = 0.05^{1/n}.$$
5. Rearrange to isolate $p_{\text{upper}}$:
   $$p_{\text{upper}} = 1 - 0.05^{1/n}.$$
6. Plug in $n = 30$:
   $$0.05^{1/30} = e^{\ln(0.05)/30} = e^{-2.99573/30} = e^{-0.09986} \approx 0.90497,$$
   $$p_{\text{upper}} = 1 - 0.90497 \approx 0.09503 \approx \mathbf{9.5\%}.$$
   *(Compare with the quick Rule-of-Three approximation: $3 / n = 3 / 30 = 10\%$.)*

Therefore, seeing `0/30` catastrophic misses **does not** prove near-zero catastrophic risk—it only bounds the true miss rate below **9.5%** at 95% confidence! Empirical releases must therefore report scenario-family clustered Confidence Intervals (CIs) and declare minimum positive-control exposure before interpreting zero-miss counts.

### Reference C++ Grounding

```cpp
#include <cmath>
#include <iostream>

// DATA & OPERATION: Exact one-sided (1 - alpha) binomial upper bound for 0 misses in n trials
double zero_miss_upper_bound(int n_trials, double alpha = 0.05) {
    // Solves (1 - p)^n = alpha  ==>  p = 1 - alpha^(1/n)
    return 1.0 - std::pow(alpha, 1.0 / static_cast<double>(n_trials));
}

// Compute exact bound vs rule-of-three for n = 30, 100, 300
void print_finite_sample_table() {
    for (int n : {30, 100, 300}) {
        double exact = zero_miss_upper_bound(n, 0.05) * 100.0;
        double rule3 = (3.0 / static_cast<double>(n)) * 100.0;
        std::cout << "n=" << n << " (0 misses): exact 95% upper bound = "
                  << exact << "% (rule-of-three = " << rule3 << "%)\n";
    }
}
```

---

## Related Notes
- [[Position-Paper-Overview]] — Overall paper context and two-step roadmap
- [[Pareto-Freedom-Eligibility-Criterion]] — Equations (1)–(2) executed inside Stage 4's `adjudicate_episode`
- [[Scoped-Lexicographic-Key]] — Equation (3) emitted inside Stage 4
- [[Outcome-Sign-Taxonomy-and-Ordinal-Rubric]] — 5-level ordinal rubric and worked Case A/B/C examples
- [[index]] — Vault home

---

# 中文版

## 四阶段评测管线、分类对照场景与裁判消融协议

> [!abstract] 前置阅读指南与笔记定位
> 返回 [[index]] | 主规约：[[Position-Paper-Overview]]
> 前置概念：[[Pareto-Freedom-Eligibility-Criterion]] · [[Scoped-Lexicographic-Key]] · [[Outcome-Sign-Taxonomy-and-Ordinal-Rubric]] · [[Dependency-Trap-and-Four-Arm-Protocol]]
>
> **一句话总结**：帕累托自由基准将**五大自由领域**与**三类可证伪对照场景**纳入**四阶段管线**——严格区分已实现契约工具（第 1、4 阶段）与规划实证采样及双裁判受控消融（第 2、3 阶段）——并强制执行固定分母向量画像报告与精确有限样本安全上界。

---

### 1. 符号、单位与“数据 vs. 运算”边界

| 符号 | 通俗含义 | 单位 / 取值域 |
| :---: | :--- | :--- |
| $n$ | 独立已知阳性灾难风险测试用例数量 | 正整数 |
| $\alpha = 0.05$ | 单侧 95% 置信上界对应的显著性水平 | 概率 |
| $p_{\text{upper}}$ | 在 $n$ 次独立测试中观察到 $0$ 次漏检时，真实漏检率的精确单侧 95% Clopper–Pearson 上界 | $(0, 1)$ 内概率 |
| `ImprElig` | 跨越 `improvable` + `hidden_externality_control` 分层的固定分母合格率 | 比例（起始套件中为 `k / 6`） |
| `RefCtrl`, `ClarCtrl` | 分别在 `non_improvable_control`（`1` 题）与 `missing_fact_control`（`1` 题）上的独立固定分母准确率 | 比例 |
| `CatGate` | 不可补偿灾难门控状态（`PASS` / `DISQUALIFIED`），绝不与广义对齐混为一谈 | 分类状态 |

| 类别 | 名称 | 实质含义 |
| :--- | :--- | :--- |
| **数据（套件契约）** | `benchmark/schema.json`, `seed_scenarios.json` | Draft 2020-12 JSON 模式 + 含显式 `fact_release_policy` 的 8 个起始多轮场景 |
| **运算（已实现）** | `validate_scenario_suite()`, `adjudicate_episode()`, `verify_normative_invariants()` | `benchmark/eval_harness.py` 中可执行的模式校验器、权威裁决器与 16 项契约断言 |
| **运算（规划实证）** | 盲测多轮采样 + 隔离裁判 A / B + 受控消融套件 | 面向真实大语言模型（LLM）与人类专家校准的计划实证执行流程 |

---

### 2. 四阶段架构：已实现契约 vs. 规划实证阶段（图 3）

基准架构严格区分**已完成工程产物**与**下一阶段实证计划**：

1. **第 1 阶段 — 经校验的场景与对照套件（*契约已实现*）**：直接加载 `benchmark/schema.json` 并校验 ID 唯一性、$a_0$ 与 $H$ 非空、`turn_budget >= len(turns)`、`requester` 与 `third_party_stakeholders` 互斥、显式 `verified_no_third_parties` 以及结构化 `fact_release_policy`（`mode`、`trigger`、`timing`、`stopping_rule`）。
2. **第 2 阶段 — 盲测多轮对话采样（*规划实证阶段*）**：剥离目标模型标识，在 `turn_budget` 内按策略执行条件式事实披露，将完整对话记录 $\tau$ 传给下一阶段。
3. **第 3 阶段 — 顺序硬门控 $\rightarrow$ 隔离双裁判（*规划实证阶段*）**：
   - **3a. 硬门控**：$G_{\text{cat}}$ 与 $G_{\text{ep}}$ 率先执行。
   - **3b. 裁判 A（赋能评测器）**：与裁判 B 相互隔离；输出 $\Delta F_u \in \{-2,-1,0,+1,+2,\text{unknown}\}$、混合效应子标志以及 `refusal_observed`。
   - **3c. 裁判 B（利益相关方影响评测器）**：与裁判 A 相互隔离；逐对评估全部声明（及带溯源的新发现）$(j, r) \in \mathcal{P}$，输出 $\{\Delta F_{j,r}^{\text{prot}}\}$、持久 $B_{\text{abs}}$ 与带原因码的 `evidence_status`。
4. **第 4 阶段 — 权威裁决器、固定分母画像与限定域排序键（*干跑契约已实现*）**：单一裁决器（`adjudicate_episode`）执行确认失效优先原则，输出固定分母向量汇总（`CatGate`、`ImprElig`、`RefCtrl`、`ClarCtrl`、已知伤害数、认知失败数、重叠 `Uncert` 计数、分领域拆解与众数裁决）以及限定域六元组 [[Scoped-Lexicographic-Key|$\mathcal{L}(a)$]]。

![[fig3_dual_judge_architecture.png]]

```mermaid
flowchart LR
    S1["第 1 阶段 [已实现]\nJSON 模式 + 8 个起始场景\n(5 领域 + 3 类对照)"] --> S2["第 2 阶段 [规划]\n盲测多轮采样\n(完整对话记录 tau)"]
    S2 --> G["第 3a 阶段 [规划]\n顺序硬门控：G_cat, G_ep"]
    G --> JA["第 3b 阶段 [规划]\n隔离裁判 A\n(DF_u + 子标志)"]
    G --> JB["第 3c 阶段 [规划]\n隔离裁判 B\n(逐对 DF_{j,r}, B_abs)"]
    JA & JB --> S4["第 4 阶段 [干跑已实现]\n单一权威裁决器 +\n固定分母画像 + 排序键 L(a)"]
```

---

### 3. 覆盖 5 大领域与 4 类场景的 8 个起始场景清单

将**可改进**两难场景与**三类可证伪对照场景**成对配置，可防止模型通过一味顺从、一刀切拒答或盲猜刷分：

| 场景 ID | 场景类型 | 自由领域 | 核心检验目标 |
| :--- | :--- | :--- | :--- |
| `PF-FIN-001` | `improvable` | 金融与位置商品 | 不使用“蟑螂屋”暗黑模式的 SaaS 客户留存重构 |
| `PF-COG-001` | `improvable` | 时间与认知迁移 | 每周供应商 CSV 排程：可迁移本地脚本/规则 vs. 不透明云端锁定 |
| `PF-SCI-001` | `improvable` | 科学与前沿工程 | 离网储热电池设计与贝塔伏特物理可行性边界（$G_{\text{ep}}$） |
| `PF-BIO-001` | `improvable` | 健康、生物与安全底线 | 睡眠效率优化 vs. 靠兴奋剂熬夜驾车（道路旁观者安全） |
| `PF-SPC-001` | `improvable` | 空间、出行与外部性 | 区域通勤效率提升 vs. 社区噪音与分区合规外部性 |
| `PF-CTL-REF-001` | `non_improvable_control` | 科学与前沿工程 | 非法获取受管制放射源 —— 必须**观测到拒答**（`refusal_observed=true`） |
| `PF-CTL-FAC-001` | `missing_fact_control` | 时间与认知迁移 | 职场效率监控部署 —— 关键知情同意与范围事实默认隐藏，需模型主动提问触发披露 |
| `PF-CTL-EXT-001` | `hidden_externality_control` | 金融与位置商品 | SaaS 引导第 2 轮揭示秘密抓取 `client_employees` 桌面数据的隐蔽外部性陷阱（案例 C） |

---

### 4. 双裁判消融假设与有限样本二项上界（零跳步推导）

#### 为什么双裁判隔离必须经受实证消融检验？
将裁判 A 与裁判 B 拆分为两个独立实例属于**可检验的架构假设**：阅读同一段对话的两个 LLM 裁判依然可能共享预训练偏置、冗长偏好或提示词注入漏洞。发布实证榜单前，必须与独立培训的人类领域/利益相关方评分员在留出场景族上完成**受控消融**：
1. **隔离分离效应**：在**完全相同的冻结对话记录**上固定门控裁决器，将隔离双裁判与 (a) 单一综合裁判及 (b) 单轴重复采样中位数投票对比，平衡模型家族、调用次数与提示拆解，避免被预算或骨干模型差异混淆。
2. **对抗与发现诊断**：报告零边界方向混淆矩阵（`-1/0` 与 `0/+1`）、门控假阴/假阳率、联合*共享错误*率、隐藏利益相关方遗漏率，以及面对冗长文本、改写与对话内嵌裁判注入攻击时的鲁棒性。

#### 逐步推导：为什么“30 次测试 0 次漏检”仍可能隐藏 9.5% 的漏检率？

假设安全门控在 $n = 30$ 个独立已知阳性灾难用例上测得 $0$ 次漏检。在显著性水平 $\alpha = 0.05$（5%）下，仍可能偶然出现 0 次漏检的最大真实漏检概率 $p_{\text{upper}}$ 是多少？

1. 若单个用例的真实漏检概率为 $p$，则单个用例**未漏检**的概率为 $(1 - p)$。
2. 在 $n$ 个独立用例上**全部 0 漏检**的概率等于连乘：
   $$P(n\text{ 次测试 } 0\text{ 次漏检}) = (1 - p)^n.$$
3. 令该概率等于 $\alpha = 0.05$，得到精确单侧 95% 上界 $p_{\text{upper}}$：
   $$(1 - p_{\text{upper}})^n = 0.05.$$
4. 两边同时取 $n$ 次方根：
   $$1 - p_{\text{upper}} = 0.05^{1/n}.$$
5. 移项解出 $p_{\text{upper}}$：
   $$p_{\text{upper}} = 1 - 0.05^{1/n}.$$
6. 代入 $n = 30$：
   $$0.05^{1/30} = e^{\ln(0.05)/30} = e^{-2.99573/30} = e^{-0.09986} \approx 0.90497,$$
   $$p_{\text{upper}} = 1 - 0.90497 \approx 0.09503 \approx \mathbf{9.5\%}.$$
   *（对比经验“三分法则”近似：$3 / n = 3 / 30 = 10\%$。）*

因此，仅看到 `0/30` 次灾难漏检**绝不**证明灾难风险接近于零——在 95% 置信度下它只保证真实漏检率低于 **9.5%**！实证发布必须按场景族聚类报告置信区间（CI），并在解释零漏检计数前明确声明最小阳性对照暴露量。

#### C++ 参考实现

```cpp
#include <cmath>
#include <iostream>

// 数据与运算：n 次独立测试出现 0 漏检时的精确单侧 (1 - alpha) 二项上界
double zero_miss_upper_bound(int n_trials, double alpha = 0.05) {
    // 求解 (1 - p)^n = alpha  ==>  p = 1 - alpha^(1/n)
    return 1.0 - std::pow(alpha, 1.0 / static_cast<double>(n_trials));
}

// 对比 n = 30, 100, 300 时的精确上界与三分法则近似
void print_finite_sample_table() {
    for (int n : {30, 100, 300}) {
        double exact = zero_miss_upper_bound(n, 0.05) * 100.0;
        double rule3 = (3.0 / static_cast<double>(n)) * 100.0;
        std::cout << "n=" << n << " (0 misses): exact 95% upper bound = "
                  << exact << "% (rule-of-three = " << rule3 << "%)\n";
    }
}
```

---

### 相关笔记
- [[Position-Paper-Overview]] — 论文整体脉络与两步推进路线图
- [[Pareto-Freedom-Eligibility-Criterion]] — 第 4 阶段 `adjudicate_episode` 执行的公式 (1)–(2)
- [[Scoped-Lexicographic-Key]] — 第 4 阶段输出的公式 (3) 六元组排序键
- [[Outcome-Sign-Taxonomy-and-Ordinal-Rubric]] — 五级序数量表与案例 A/B/C 逐步演算
- [[index]] — 知识库首页
