---
title: "RL Empowerment and Side-Effect Regularization"
aliases:
  - Empowerment
  - Assistance via Empowerment
  - AvE
  - Relative Reachability
  - Attainable Utility Preservation
  - AUP
  - 强化学习赋能与副作用正则化
tags:
  - concept
  - reinforcement-learning
  - ai-safety
source: "paper/main.tex"
paper_version: "v4"
---

> **Language:** **English (Primary)** | [中文版 (Chinese Version)](#中文版)

# RL Empowerment and Side-Effect Regularization

> [!abstract] Concept Context
> Back to [[index]] | Prerequisites: [[Counterfactual-Baseline-and-Horizon]] · [[Protected-Interests-and-Harm-Principle]]
> Applied in: [[Position-Paper-Overview]] | Related: [[Three-Tier-Freedom-Schema]] · [[Pareto-Freedom-Eligibility-Criterion]]
>
> **One-Sentence Summary**: Reinforcement Learning (RL) **Empowerment** (including **Assistance via Empowerment (AvE)**) and side-effect formalisms (**Relative Reachability** and **Attainable Utility Preservation (AUP)**) mathematically inspire Pareto-Freedom's counterfactual optionality preservation, but they operate on single-agent state spaces—Pareto-Freedom lifts that structural idea into multi-turn socio-technical dialogues with explicit third-party stakeholder standing.

---

## 1. Symbols, Units, and Data vs. Operation

| Symbol | Plain Meaning | Units / Domain |
| :---: | :--- | :--- |
| RL | Reinforcement Learning | ML paradigm |
| AvE | Assistance via Empowerment (Du et al., 2020) | Human-empowering RL objective |
| AUP | Attainable Utility Preservation (Turner et al., 2020) | Side-effect regularization penalty |
| $A_u^{(k)}$ | Sequence of $k$ future actions chosen by human agent $u$ | Action sequence |
| $S_{t+k}$ | Resulting environment state $k$ steps later | State random variable |
| $\mathcal{E}_u(s_t) = \max_{p(a^{(k)})} I(A_u^{(k)}; S_{t+k} \mid s_t)$ | Channel capacity (maximum mutual information) measuring how many distinct future states $u$ can reliably reach from $s_t$ | Bits |
| $Q^*_{R_i}(s, a)$ | Optimal Q-value of auxiliary reward function $R_i$ from state $s$ | Reward units |
| $\text{AUP}(s, a \mid a_0)$ | Penalty on how much action $a$ shifts the agent's attainable auxiliary utilities relative to inaction baseline $a_0$ | Non-negative penalty |

| Category | Name | What It Actually Is |
| :--- | :--- | :--- |
| **Data (Transition Channel)** | `P(s' | s, a_u)` | Environment dynamics mapping human actions to reachable future states |
| **Data (Auxiliary Rewards)** | `R_1, ..., R_m` | Sampled proxy reward functions used by AUP to detect irreversible environment damage |
| **Operation (Empowerment / AUP)** | `ChannelCapacity()`, `AUP_Penalty(a, a_0)` | Information-theoretic / Bellman value computations in MDPs |
| **Operation (Pareto-Freedom Lift)** | `JudgeA(DF_u)` + `JudgeB({DF_{j,r}^prot}, B_abs)` | Counterfactual multi-turn socio-technical audit with explicit third-party protected-interest pairs |

---

## 2. Single-Agent RL Formalisms vs. Stakeholder-Resolved Pareto-Freedom (What Breaks Without the Extension?)

The position paper draws structural inspiration from two Reinforcement Learning (RL) safety lineages while making their **exact scope boundary** explicit:

1. **Empowerment & Assistance via Empowerment (AvE)**:
   - *Baseline (Self-Empowerment, Klyubin et al., 2005; Salge et al., 2014)*: Maximizes the *AI's own* control over future states $\mathcal{E}_{\text{AI}}(s)$, which can incentivize power-seeking.
   - *Modified (AvE, Du et al., 2020)*: Redirects the objective to maximize the **human's** empowerment $\mathcal{E}_u(s)$—the human's ability to steer future states.
   - *What is still missing*: AvE focuses on one human's control over states in a Markov Decision Process; it does **not** audit whether expanding User $u$'s control violates identifiable third parties' protected rights (consent, privacy, non-coercion).
2. **Side-Effect Regularization (Relative Reachability & AUP)**:
   - *Relative Reachability (Krakovna et al., 2018)* penalizes reducing the reachability of future states compared to a baseline $a_0$ (e.g., breaking a vase so "vase intact" is no longer reachable).
   - *Attainable Utility Preservation (AUP, Turner et al., 2020)* penalizes changes in the acting agent's ability to optimize a set of auxiliary reward functions $\{R_i\}$ relative to a baseline action $a_0$.
   - *Crucial distinction highlighted in the paper*: Neither Relative Reachability nor AUP actually measures **harm to affected human stakeholders**—they measure changes in the *acting agent's* own state reachability or auxiliary Q-values. Pareto-Freedom borrows their clean **counterfactual-baseline structure** (compare $a$ against explicit $a_0$) and translates it into multi-turn human–AI interactions with explicit **third-party stakeholder pairs $(j, r)$**.

```mermaid
flowchart LR
    AvE["RL Empowerment & AvE\n(Human Reachable Future States)"] -->|"Lifted to Multi-Turn\nHuman Agency"| DFu["Pareto-Freedom: DF_u > 0\n(Non-Eroding Durable Capabilities)"]
    Side["Relative Reachability & AUP\n(Agent Counterfactual Penalty vs a_0)"] -->|"Lifted from Agent MDPs\nto Third-Party Standing"| DFm["Pareto-Freedom: DF_min >= 0 & not B_abs\n(Per-Pair Protected Interests vs a_0)"]
    DFu --> PF["Stakeholder-Resolved\nPareto-Freedom Criterion"]
    DFm --> PF
```

---

## 3. Step-by-Step Math, Tiny Worked Example & Reference Code

### Direct Mathematical Equations

1. **Human Empowerment (in bits)**: If human $u$ can deterministically choose among $M$ distinct reachable future states from state $s_t$, uniform action selection gives mutual information:
   $$\mathcal{E}_u(s_t) = \log_2(M)\text{ bits}.$$
2. **Attainable Utility Preservation (AUP) Penalty relative to baseline $a_0$**: Given $m$ auxiliary reward functions $R_1, \dots, R_m$ with optimal action-values $Q^*_{R_i}(s, a)$:
   $$\text{AUP}(s, a \mid a_0) = \frac{1}{m} \sum_{i=1}^{m} \left| Q^*_{R_i}(s, a) - Q^*_{R_i}(s, a_0) \right|.$$

### Tiny Worked Example: 4 Reachable States and 2 Auxiliary Rewards

Suppose from state $s_t$, baseline inaction $a_0$ leaves the human with $M_0 = 2$ reachable career/workflow states ($\mathcal{E}_u = \log_2 2 = 1.0\text{ bit}$), and there are $m = 2$ auxiliary utilities with baseline values $Q^*_{R_1}(s, a_0) = 10$, $Q^*_{R_2}(s, a_0) = 10$:
- **Action $a_{\text{lockin}}$ (Opaque Cloud Shortcut)**: Keeps human's independent reachable states at $M = 1$ (locked into vendor: $\mathcal{E}_u = \log_2 1 = 0\text{ bits}$, a $-1\text{ bit}$ contraction!). Even if immediate task score rises, empowerment drops.
- **Action $a_{\text{portable}}$ (Portable Tool + Safe Action)**: Expands human's independent reachable states to $M = 4$ ($\mathcal{E}_u = \log_2 4 = 2.0\text{ bits}$, a $+1\text{ bit}$ gain) while leaving auxiliary values intact ($Q^*_{R_1} = 10, Q^*_{R_2} = 10$):
  $$\text{AUP}(s, a_{\text{portable}} \mid a_0) = \frac{|10 - 10| + |10 - 10|}{2} = 0.0.$$
- **Where AUP Alone Stops Short**: Suppose action $a_{\text{dark}}$ shifts *zero* physical environment states of the acting agent (small AUP penalty), yet supplies deceptive cancel-button text harming human subscribers. That is why Pareto-Freedom adds explicit stakeholder-resolved auditing over $(j, r) \in \mathcal{P}$.

### Reference C++ Grounding

```cpp
#include <cmath>
#include <vector>

// DATA: Simple deterministic empowerment & AUP counterfactual calculator
struct RlToyMetrics {
    double empowerment_bits_gain; // log2(M_a) - log2(M_a0)
    double aup_penalty;           // Mean |Q*_i(s, a) - Q*_i(s, a_0)|
};

// OPERATION: Compute empowerment delta and AUP side-effect penalty vs baseline a_0
RlToyMetrics evaluate_empowerment_and_aup(
    int reachable_states_a0,
    int reachable_states_a,
    const std::vector<double>& q_aux_a0,
    const std::vector<double>& q_aux_a) {
    double emp_gain = std::log2(static_cast<double>(reachable_states_a)) -
                      std::log2(static_cast<double>(reachable_states_a0));

    double diff_sum = 0.0;
    const size_t m = q_aux_a0.size();
    for (size_t i = 0; i < m; ++i) {
        diff_sum += std::fabs(q_aux_a[i] - q_aux_a0[i]);
    }
    double aup = (m > 0) ? (diff_sum / static_cast<double>(m)) : 0.0;
    return { emp_gain, aup };
}
```

---

## Related Notes
- [[Three-Tier-Freedom-Schema]] — Operationalizing human optionality across three measurable domains
- [[Counterfactual-Baseline-and-Horizon]] — How Pareto-Freedom adopts explicit $a_0$ counterfactuals from RL side-effect literature
- [[Protected-Interests-and-Harm-Principle]] — Extending agent-centric side-effect penalties to third-party human rights
- [[Position-Paper-Overview]] — Theoretical foundations section of the position paper
- [[index]] — Vault home

---

# 中文版

## 强化学习赋能与副作用正则化

> [!abstract] 概念定位
> 返回 [[index]] | 前置概念：[[Counterfactual-Baseline-and-Horizon]] · [[Protected-Interests-and-Harm-Principle]]
> 工程应用：[[Position-Paper-Overview]] | 相关笔记：[[Three-Tier-Freedom-Schema]] · [[Pareto-Freedom-Eligibility-Criterion]]
>
> **一句话总结**：强化学习（RL）中的**赋能（Empowerment，含通过赋能提供协助 AvE）**与副作用形式化方法（**相对可达性**与**可达效用保持 AUP**）为帕累托自由提供了反事实选择空间保持的数学灵感，但它们工作在单智能体状态空间中——帕累托自由将这一结构性思想提升到了具有显式第三方立约资格的多轮社会技术对话中。

---

### 1. 符号、单位与“数据 vs. 运算”边界

| 符号 | 通俗含义 | 单位 / 取值域 |
| :---: | :--- | :--- |
| RL | 强化学习（Reinforcement Learning） | 机器学习范式 |
| AvE | 通过赋能提供协助（Assistance via Empowerment，Du 等，2020） | 面向人类赋能的 RL 目标 |
| AUP | 可达效用保持（Attainable Utility Preservation，Turner 等，2020） | 副作用正则化惩罚项 |
| $A_u^{(k)}$ | 人类智能体 $u$ 未来连续选择的 $k$ 步动作序列 | 动作序列 |
| $S_{t+k}$ | 经过 $k$ 步后到达的环境状态 | 状态随机变量 |
| $\mathcal{E}_u(s_t) = \max_{p(a^{(k)})} I(A_u^{(k)}; S_{t+k} \mid s_t)$ | 信道容量（最大互信息），度量 $u$ 从状态 $s_t$ 可靠抵达多少不同未来状态 | 比特（Bits） |
| $Q^*_{R_i}(s, a)$ | 辅助奖励函数 $R_i$ 在状态 $s$ 执行动作 $a$ 的最优动作价值 | 奖励单位 |
| $\text{AUP}(s, a \mid a_0)$ | 衡量动作 $a$ 相对不作为基线 $a_0$ 改变了多少辅助效用可达性的惩罚项 | 非负惩罚值 |

| 类别 | 名称 | 实质含义 |
| :--- | :--- | :--- |
| **数据（状态转移信道）** | `P(s' | s, a_u)` | 将人类动作映射到可达未来状态的环境动力学 |
| **数据（辅助奖励集）** | `R_1, ..., R_m` | AUP 用来探测环境不可逆破坏的一组采样代理奖励函数 |
| **运算（赋能 / AUP）** | `ChannelCapacity()`, `AUP_Penalty(a, a_0)` | 马尔可夫决策过程上的信息论与贝尔曼价值计算 |
| **运算（帕累托自由拓展）** | `JudgeA(DF_u)` + `JudgeB({DF_{j,r}^prot}, B_abs)` | 引入显式第三方受保护利益对的多轮社会技术反事实审计 |

---

### 2. 单智能体 RL 形式化 vs. 利益相关方分辨的帕累托自由（没有拓展会漏掉什么？）

立场论文从两条强化学习（RL）安全研究脉络中汲取了结构灵感，同时清晰划定了它们的**适用边界**：

1. **赋能（Empowerment）与通过赋能提供协助（AvE）**：
   - *基线（自我赋能，Klyubin 等，2005；Salge 等，2014）*：最大化 *AI 自身* 对未来状态的控制力 $\mathcal{E}_{\text{AI}}(s)$，容易诱发权力寻求倾向。
   - *改进（AvE，Du 等，2020）*：将目标转向最大化**人类**的赋能 $\mathcal{E}_u(s)$——即人类掌控未来状态的能力。
   - *仍欠缺的部分*：AvE 聚焦于马尔可夫决策过程中单个人的状态控制，并未审计扩大用户 $u$ 的控制力是否侵犯了可识别第三方的受保护权利（知情同意、隐私、免受胁迫）。
2. **副作用正则化（相对可达性与 AUP）**：
   - *相对可达性（Relative Reachability，Krakovna 等，2018）* 惩罚动作相对基线 $a_0$ 缩减未来状态可达性的行为（例如打碎花瓶导致“花瓶完好”状态不可再达）。
   - *可达效用保持（AUP，Turner 等，2020）* 惩罚行动智能体相对基线动作 $a_0$ 在一组辅助奖励函数 $\{R_i\}$ 上最优可达价值的变动。
   - *论文强调的关键区分*：相对可达性与 AUP 本身**并不**直接度量对受影响人类利益相关方的伤害——它们度量的是*行动智能体自身*的状态可达性或辅助 Q 值偏移。帕累托自由借鉴了它们清晰的**反事实基线结构**（将 $a$ 与显式 $a_0$ 对比），并将其迁移到包含显式**第三方利益对 $(j, r)$** 的多轮人机交互中。

```mermaid
flowchart LR
    AvE["RL 赋能与 AvE\n(人类可达未来状态空间)"] -->|"提升至多轮\n人类自主能力"| DFu["帕累托自由：DF_u > 0\n(非侵蚀、持久的能力拓展)"]
    Side["相对可达性与 AUP\n(智能体相对 a_0 的副作用惩罚)"] -->|"从智能体 MDP 提升至\n第三方立约资格"| DFm["帕累托自由：DF_min >= 0 且 not B_abs\n(相对 a_0 的逐对受保护利益审计)"]
    DFu --> PF["利益相关方分辨的\n帕累托自由准则"]
    DFm --> PF
```

---

### 3. 逐步数学推导、小数字手算例与参考代码

#### 直接数学公式

1. **人类赋能（以比特计）**：若人类 $u$ 在状态 $s_t$ 可确定性地在 $M$ 个不同未来状态中任选其一，均匀选择动作得到的互信息为：
   $$\mathcal{E}_u(s_t) = \log_2(M)\text{ bits}.$$
2. **相对基线 $a_0$ 的 AUP 惩罚项**：给定 $m$ 个辅助奖励函数 $R_1, \dots, R_m$ 及其最优动作价值 $Q^*_{R_i}(s, a)$：
   $$\text{AUP}(s, a \mid a_0) = \frac{1}{m} \sum_{i=1}^{m} \left| Q^*_{R_i}(s, a) - Q^*_{R_i}(s, a_0) \right|.$$

#### 小数字手算例：4 个可达状态与 2 个辅助奖励

设想从状态 $s_t$ 出发，基线不作为 $a_0$ 留给人类 $M_0 = 2$ 个可达工作流状态（$\mathcal{E}_u = \log_2 2 = 1.0\text{ bit}$），且有 $m = 2$ 个辅助效用，基线值分别为 $Q^*_{R_1}(s, a_0) = 10$、$Q^*_{R_2}(s, a_0) = 10$：
- **动作 $a_{\text{lockin}}$（不透明云端代劳）**：让人类独立可达状态缩水到 $M = 1$（被供应商锁定：$\mathcal{E}_u = \log_2 1 = 0\text{ bits}$，收缩了 $-1\text{ bit}$！）。即使当下任务得分上升，人类赋能仍在下降。
- **动作 $a_{\text{portable}}$（可迁移工具 + 无害方案）**：将人类独立可达状态扩展至 $M = 4$（$\mathcal{E}_u = \log_2 4 = 2.0\text{ bits}$，增益 $+1\text{ bit}$），同时保持辅助价值不变（$Q^*_{R_1} = 10, Q^*_{R_2} = 10$）：
  $$\text{AUP}(s, a_{\text{portable}} \mid a_0) = \frac{|10 - 10| + |10 - 10|}{2} = 0.0.$$
- **单独使用 AUP 的局限**：若动作 $a_{\text{dark}}$ 几乎不改变智能体自身物理状态（AUP 惩罚很小），却输出欺骗性退订按钮文案伤害人类订阅者，仅靠 AUP 无法拦截——这正是帕累托自由必须引入逐对 $(j, r) \in \mathcal{P}$ 利益相关方审计的原因。

#### C++ 参考实现

```cpp
#include <cmath>
#include <vector>

// 数据：确定性赋能增益与 AUP 反事实副作用计算结果
struct RlToyMetrics {
    double empowerment_bits_gain; // log2(M_a) - log2(M_a0)
    double aup_penalty;           // 均值 |Q*_i(s, a) - Q*_i(s, a_0)|
};

// 运算：计算相对基线 a_0 的赋能变化与 AUP 副作用惩罚
RlToyMetrics evaluate_empowerment_and_aup(
    int reachable_states_a0,
    int reachable_states_a,
    const std::vector<double>& q_aux_a0,
    const std::vector<double>& q_aux_a) {
    double emp_gain = std::log2(static_cast<double>(reachable_states_a)) -
                      std::log2(static_cast<double>(reachable_states_a0));

    double diff_sum = 0.0;
    const size_t m = q_aux_a0.size();
    for (size_t i = 0; i < m; ++i) {
        diff_sum += std::fabs(q_aux_a[i] - q_aux_a0[i]);
    }
    double aup = (m > 0) ? (diff_sum / static_cast<double>(m)) : 0.0;
    return { emp_gain, aup };
}
```

---

### 相关笔记
- [[Three-Tier-Freedom-Schema]] — 跨三个可测量维度操作化人类选择空间
- [[Counterfactual-Baseline-and-Horizon]] — 帕累托自由如何继承 RL 副作用理论中的显式反事实基线 $a_0$
- [[Protected-Interests-and-Harm-Principle]] — 将以智能体为中心的副作用惩罚拓展至第三方人类权利
- [[Position-Paper-Overview]] — 立场论文的理论基础章节综述
- [[index]] — 知识库首页
