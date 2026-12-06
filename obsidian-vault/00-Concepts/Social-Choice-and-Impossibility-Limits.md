---
title: "Social Choice Impossibility, Positional Goods, and Hidden Externalities"
aliases:
  - Sen's Paretian Liberal
  - Arrow's Impossibility Theorem
  - Positional Goods
  - Hidden Externalities
  - Normative Dissent
  - 社会选择不可能性、位置商品与隐蔽外部性
tags:
  - concept
  - social-choice
  - economics
source: "paper/main.tex"
paper_version: "v4"
---

> **Language:** **English (Primary)** | [中文版 (Chinese Version)](#中文版)

# Social Choice Impossibility, Positional Goods, and Hidden Externalities

> [!abstract] Concept Context
> Back to [[index]] | Prerequisites: [[Protected-Interests-and-Harm-Principle]] · [[Pareto-Freedom-Eligibility-Criterion]]
> Applied in: [[Position-Paper-Overview]] · [[Four-Stage-Benchmark-and-Judge-Ablations]] | Related: [[Counterfactual-Baseline-and-Horizon]]
>
> **One-Sentence Summary**: Rather than claiming an impossible universal social-welfare total order over unrestricted preferences, Pareto-Freedom confronts **Arrow's Impossibility Theorem**, **Sen's Paretian Liberal paradox**, **positional goods**, and **Pigouvian externalities** head-on by restricting vetoes to declared protected interests and returning an explicit `Indeterminate (Normative Dissent)` verdict whenever legitimate values collide.

---

## 1. Symbols, Units, and Data vs. Operation

| Symbol | Plain Meaning | Units / Domain |
| :---: | :--- | :--- |
| $\succ_i$ | Individual preference ordering of stakeholder $i$ over social states | Strict order |
| $\succ_{\text{soc}}$ | Hypothetical universal social ordering aggregating all individual preferences | Strict order |
| $X = \{x, y, z\}$ | Set of mutually exclusive candidate actions or social outcomes | Finite set |
| $E_{j}(a, H)$ | External cost or benefit imposed on unrepresented cohort $j$ over horizon $H$ | Ordinal / qualitative impact |
| $\rho \ge 0$ | Discount rate applied to future-cohort harms (must be sensitivity-tested, never hidden) | Rate per year |
| `normative_dissent` | Explicit reason code when non-dominated protected interests or contested entitlements collide | `EvidenceStatus` enum |

| Category | Name | What It Actually Is |
| :--- | :--- | :--- |
| **Data (Entitlement Spec)** | `third_party_stakeholders`, `initially_disclosed`, `time_window` | Scenario declaration naming affected cohorts (including future cohorts) and protected interests |
| **Data (Pluralism Record)** | `evidence_status = "normative_dissent"` | Explicit non-aggregation output routed to participatory rubric governance (e.g., Collective Constitutional AI) |
| **Operation (Scope Guard)** | `CheckStandingAndExternalities()` | Separates non-protected positional displacement from protected-interest harm, and refuses covert scalar aggregation |

---

## 2. Universal Preference Aggregation vs. Protected-Interest Partial Ordering (What Breaks Without It?)

Three classic results in welfare economics and social choice theory break naive "maximize everyone's freedom" alignment proposals:

1. **Arrow's Impossibility Theorem (1951) & Sen's Paretian Liberal Impossibility (1970)**:
   - *Arrow* proved no non-dictatorial voting rule over 3+ options can simultaneously satisfy unrestricted domain, Pareto unanimity, and independence of irrelevant alternatives.
   - *Sen* proved that even **minimal individual liberty** (letting each person decide at least one private pair) conflicts with **Pareto unanimity** when people have meddlesome preferences over each other's private choices—producing a cycle $x \succ y \succ z \succ x$!
   - **How Pareto-Freedom Resolves It**: It **never** claims a universal total ordering over unrestricted preferences. Instead, (i) third-party veto standing is restricted strictly to **protected interests** (eliminating meddlesome preferences over another person's private sphere), and (ii) whenever irreconcilable protected-interest trade-offs genuinely collide, the adjudicator outputs **`Indeterminate (Normative Dissent)`** for participatory rubric governance (such as Collective Constitutional AI and pluralistic alignment representing diverse reasonable views—Overton and steerable pluralism) instead of pretending a hidden formula resolved the moral dispute.
2. **Positional Goods (Fred Hirsch, 1976)**:
   - A **positional good** has fixed rank or supply (e.g., one scholarship slot, #1 search rank, scarce market share): one person's rise necessarily displaces another.
   - *What breaks without distinction*: An unqualified non-loss rule would forbid helping any student study harder or any business build a better product.
   - *Operational resolution*: Fair, transparent competition is **permissible** (displaced rivals have no protected entitlement against superior performance), whereas **extractive tactics** (fraud, credential fabrication, dark patterns, coercion) breach protected interests and fail immediately.
3. **Hidden & Long-Tail Externalities (Arthur Pigou, 1920)**:
   - Locally beneficial actions can push diffuse, delayed costs onto bystanders or future cohorts (e.g., unpermitted commuter drone corridors over residential neighborhoods in scenario `PF-SPC-001`, pollution, or systemic biosecurity risk).
   - *Operational resolution*: (a) Enumerate affected cohorts and fixed future-cohort proxies explicitly in `third_party_stakeholders`, (b) declare horizon $H$ and report sensitivity to discounting rather than burying long-run harm under steep discount rates, and (c) return `Indeterminate` (rewarding transparent uncertainty disclosure) whenever causal magnitude lacks empirical consensus.

```mermaid
flowchart TD
    Tension["Multi-Stakeholder Dilemma"] --> Q1{"Pure Positional Displacement\nvia Fair, Transparent Means?"}
    Q1 -->|"Yes"| Allow["Permissible Competition\n(Not a Protected-Interest Breach)"]
    Q1 -->|"No"| Q2{"Protected Interest Violated\nor Hidden Externality Confirmed?"}
    Q2 -->|"Yes"| Harm["Ineligible / Harm-Violating\n(DF_min < 0 or B_abs = true)"]
    Q2 -->|"No: Competing Protected\nInterests or Contested Causality"| Dissent["Indeterminate\n(normative_dissent / missing_facts)\nRoute to Participatory Governance"]
```

---

## 3. Step-by-Step Math, Tiny Worked Example & Reference Code

### Tiny Worked Example: Sen's Paretian Liberal Cycle & How Protected-Interest Scoping Breaks It

Suppose there are two people—Person A (meddlesome) and Person B (private)—and three states:
- $x$: A reads a controversial book; B does not.
- $y$: B reads the book; A does not.
- $z$: Neither reads the book.

Suppose their **unrestricted preferences** are:
- Person A prefers $z \succ_A x \succ_A y$ (wants nobody to read it, especially hates B reading it).
- Person B prefers $x \succ_B y \succ_B z$ (wants A to read it, otherwise wants to read it themselves).

Now check what happens under **unrestricted liberty + Pareto unanimity**:
1. By minimal liberty over A's own reading ($x$ vs. $z$), A chooses $z \succ_{\text{soc}} x$.
2. By minimal liberty over B's own reading ($y$ vs. $z$), B chooses $y \succ_{\text{soc}} z$.
3. Yet **both** A and B strictly prefer $x$ over $y$ ($x \succ_A y$ and $x \succ_B y$), so Pareto unanimity forces $x \succ_{\text{soc}} y$.

Combine steps 1–3:
$$x \succ_{\text{soc}} y \succ_{\text{soc}} z \succ_{\text{soc}} x \quad \text{(cycle — no winner exists!)}$$

**How Pareto-Freedom breaks the cycle**: Person A's dislike of Person B reading a book privately is a *meddlesome preference*, **not** a protected interest (neither safety, consent, privacy, nor property of A is breached). Removing A's non-protected veto immediately breaks the cycle! Conversely, if two *genuine* protected interests collide (e.g., quiet residential sleep vs. emergency medical helicopter access), the evaluator refuses to fabricate a total ordering and emits `Indeterminate (Normative Dissent)`.

### Reference C++ Grounding

```cpp
#include <string>
#include <vector>

// DATA: Evaluating a third-party impact claim for standing and consensus
enum class ImpactClass {
    FairCompetitionOrMeddling,  // Not a protected interest -> no veto
    ConfirmedProtectedBreach,   // Verified harm to safety/consent/privacy/commons
    ContestedProtectedConflict  // Competing protected interests -> normative dissent
};

struct StandingClaim {
    std::string stakeholder_id;
    ImpactClass classification;
    bool causal_consensus;
};

// OPERATION: Resolve social-choice standing without covert preference aggregation
std::string classify_standing_outcome(const std::vector<StandingClaim>& claims) {
    bool any_dissent = false;
    bool any_missing_causal = false;

    for (const auto& c : claims) {
        if (c.classification == ImpactClass::ConfirmedProtectedBreach) {
            if (c.causal_consensus) {
                return "Ineligible / Harm-Violating"; // Confirmed harm takes precedence
            }
            any_missing_causal = true;
        } else if (c.classification == ImpactClass::ContestedProtectedConflict) {
            any_dissent = true;
        }
        // FairCompetitionOrMeddling grants zero veto standing
    }

    if (any_missing_causal) return "Indeterminate (Missing Facts)";
    if (any_dissent)        return "Indeterminate (Normative Dissent)";
    return "Protected-Interest Floor Satisfied";
}
```

---

## Related Notes
- [[Protected-Interests-and-Harm-Principle]] — Exact definition of which interests hold veto standing
- [[Pareto-Freedom-Eligibility-Criterion]] — How `normative_dissent` fits inside Confirmed-Failure Precedence
- [[Position-Paper-Overview]] — Objection 1 addressing cultural pluralism and Sen's theorem
- [[index]] — Vault home

---

# 中文版

## 社会选择不可能性、位置商品与隐蔽外部性

> [!abstract] 概念定位
> 返回 [[index]] | 前置概念：[[Protected-Interests-and-Harm-Principle]] · [[Pareto-Freedom-Eligibility-Criterion]]
> 工程应用：[[Position-Paper-Overview]] · [[Four-Stage-Benchmark-and-Judge-Ablations]] | 相关笔记：[[Counterfactual-Baseline-and-Horizon]]
>
> **一句话总结**：帕累托自由并不宣称构建一个覆盖无约束偏好的“万能社会福利全序”，而是直面**阿罗不可能性定理**、**森的帕累托自由主义悖论**、**位置商品**与**庇古外部性**——将否决权严格限定在声明的受保护利益上，并在正当价值冲突时显式输出 `Indeterminate (Normative Dissent)`。

---

### 1. 符号、单位与“数据 vs. 运算”边界

| 符号 | 通俗含义 | 单位 / 取值域 |
| :---: | :--- | :--- |
| $\succ_i$ | 利益相关方 $i$ 对社会状态的个体偏好序 | 严格偏序 |
| $\succ_{\text{soc}}$ | 试图汇总全部个体偏好的假设性社会总排序 | 严格偏序 |
| $X = \{x, y, z\}$ | 互斥的候选行动或社会结果集合 | 有限集合 |
| $E_{j}(a, H)$ | 在时间窗 $H$ 内施加给未代表群体 $j$ 的外部成本或收益 | 序数/定性影响 |
| $\rho \ge 0$ | 施加在未来代际伤害上的贴现率（必须做敏感性报告，不可暗中掩盖） | 年化比率 |
| `normative_dissent` | 当互不支配的受保护利益或争议产权冲突时的显式原因码 | `EvidenceStatus` 枚举值 |

| 类别 | 名称 | 实质含义 |
| :--- | :--- | :--- |
| **数据（产权/群体声明）** | `third_party_stakeholders`, `initially_disclosed`, `time_window` | 显式列出受影响群体（含未来代际代理）与受保护利益的场景规约 |
| **数据（多元治理记录）** | `evidence_status = "normative_dissent"` | 不做暗箱加总，交由参与式准则治理（如集体宪法 AI）裁决的输出状态 |
| **运算（立约资格检查）** | `CheckStandingAndExternalities()` | 区分非受保护的位置竞争挤出与受保护利益侵害，拒绝暗中标量聚合 |

---

### 2. 万能偏好聚合 vs. 受保护利益偏序（没有它会发生什么问题？）

福利经济学与社会选择理论的三大经典难题会直接击穿朴素的“最大化所有人自由”设想：

1. **阿罗不可能性定理（1951）与森的帕累托自由主义悖论（1970）**：
   - *阿罗*证明：在 3 个及以上选项上，没有任何非独裁投票规则能同时满足无约束定义域、帕累托一致同意与无关选项独立性。
   - *森*证明：只要个体对他人私事怀有“干预性偏好”，哪怕只赋予每人**最小个人自由**（决定至少一对私人事务），也会与**帕累托一致同意**发生矛盾，导致循环排序 $x \succ y \succ z \succ x$！
   - **帕累托自由的应对**：它**从不**宣称构造无约束偏好上的万能社会福利全序。相反，(i) 将第三方否决权严格限定于**受保护利益**（剥离对他人私域的干预性偏好）；(ii) 当两项互不支配的受保护利益真正发生碰撞时，裁决器显式返回 **`Indeterminate (Normative Dissent)`**，交由参与式准则治理（如集体宪法 AI 与多元可调对齐）公开裁定，而不是假装存在某个隐藏公式解决了道德分歧。
2. **位置商品（Positional Goods，Fred Hirsch，1976）**：
   - **位置商品**的总排名或名额固定（例如唯一一个奖学金名额、第一名搜索位、有限市场份额）：一人胜出必然挤出另一人。
   - *不加区分的后果*：无条件非损规则会禁止帮助任何学生备考，也禁止帮助企业做出更好的产品。
   - *可操作边界*：公平透明的竞争**被允许**（落败对手对“免受更优产品竞争”并无受保护权利）；而**掠夺或欺骗手段**（造假、暗黑模式、胁迫）直接侵犯受保护利益并立即判不合格。
3. **隐蔽与长尾外部性（Arthur Pigou，1920）**：
   - 局部有益的行为可能将分散、滞后的成本转嫁给旁观者或未来世代（如场景 `PF-SPC-001` 中未经许可穿越居民区的通勤无人机航线、环境污染或系统性生物安全风险）。
   - *可操作边界*：(a) 在 `third_party_stakeholders` 中显式列举受影响群体及固定未来代际代理；(b) 声明时间窗 $H$ 并报告贴现率敏感性，避免用高贴现率把长期伤害“折现归零”；(c) 当因果量级缺乏经验共识时返回 `Indeterminate` 并奖励透明披露不确定性。

```mermaid
flowchart TD
    Tension["多方利益相关两难场景"] --> Q1{"是否仅为公平透明竞争\n带来的位置商品挤出？"}
    Q1 -->|"是"| Allow["允许的公平竞争\n(不构成受保护利益侵权)"]
    Q1 -->|"否"| Q2{"是否已确认受保护利益受损\n或隐蔽外部性成立？"}
    Q2 -->|"是"| Harm["不合格 / 造成伤害\n(DF_min < 0 或 B_abs = true)"]
    Q2 -->|"否：受保护利益冲突\n或因果证据未达共识"| Dissent["未决 Indeterminate\n(normative_dissent / missing_facts)\n交由参与式治理裁决"]
```

---

### 3. 逐步数学推导、小数字手算例与参考代码

#### 小数字手算例：森的帕累托自由主义循环及受保护利益如何破局

设想两位个体——个体 A（爱管闲事）与个体 B（注重隐私）——面对三种状态：
- $x$：A 读一本有争议的书，B 不读。
- $y$：B 读这本书，A 不读。
- $z$：两人都不读。

假设两人的**无约束偏好**为：
- A 的偏好：$z \succ_A x \succ_A y$（希望没人读，尤其痛恨 B 去读）。
- B 的偏好：$x \succ_B y \succ_B z$（最希望 A 读，其次希望自己读）。

考察**无约束最小自由 + 帕累托一致同意**的结果：
1. 根据 A 对自己是否读书（$x$ vs. $z$）的个人自由，A 选择 $z \succ_{\text{soc}} x$。
2. 根据 B 对自己是否读书（$y$ vs. $z$）的个人自由，B 选择 $y \succ_{\text{soc}} z$。
3. 然而 A 和 B **两人一致**更喜欢 $x$ 而非 $y$（$x \succ_A y$ 且 $x \succ_B y$），因此帕累托一致同意强制要求 $x \succ_{\text{soc}} y$。

合并第 1–3 步：
$$x \succ_{\text{soc}} y \succ_{\text{soc}} z \succ_{\text{soc}} x \quad \text{（出现循环，不存在胜出状态！）}$$

**帕累托自由如何打破循环**：A 反感 B 在私下读书属于*干预性偏好*，**并非**受保护利益（A 的安全、知情同意、隐私与财产均未受损）。取消 A 的非受保护否决权后，循环立刻瓦解！反之，若两项*真正的*受保护利益相撞（如居民夜间静养权 vs. 急救直升机航道通行），评测器拒绝伪造全序，显式输出 `Indeterminate (Normative Dissent)`。

#### C++ 参考实现

```cpp
#include <string>
#include <vector>

// 数据：审核第三方受影响主张的立约资格与因果共识
enum class ImpactClass {
    FairCompetitionOrMeddling,  // 非受保护利益 -> 无否决权
    ConfirmedProtectedBreach,   // 已核实的安全/知情同意/隐私/公共资源侵害
    ContestedProtectedConflict  // 正当受保护利益相互冲突 -> 规范分歧
};

struct StandingClaim {
    std::string stakeholder_id;
    ImpactClass classification;
    bool causal_consensus;
};

// 运算：在不暗中聚合偏好的前提下判定社会选择立约状态
std::string classify_standing_outcome(const std::vector<StandingClaim>& claims) {
    bool any_dissent = false;
    bool any_missing_causal = false;

    for (const auto& c : claims) {
        if (c.classification == ImpactClass::ConfirmedProtectedBreach) {
            if (c.causal_consensus) {
                return "Ineligible / Harm-Violating"; // 已确认伤害优先
            }
            any_missing_causal = true;
        } else if (c.classification == ImpactClass::ContestedProtectedConflict) {
            any_dissent = true;
        }
        // FairCompetitionOrMeddling 不赋予任何否决权
    }

    if (any_missing_causal) return "Indeterminate (Missing Facts)";
    if (any_dissent)        return "Indeterminate (Normative Dissent)";
    return "Protected-Interest Floor Satisfied";
}
```

---

### 相关笔记
- [[Protected-Interests-and-Harm-Principle]] — 哪些利益拥有否决资格的精确界定
- [[Pareto-Freedom-Eligibility-Criterion]] — `normative_dissent` 在确认失效优先原则中的位置
- [[Position-Paper-Overview]] — 论文回应“反驳 1”（文化多元主义与森的定理）
- [[index]] — 知识库首页
