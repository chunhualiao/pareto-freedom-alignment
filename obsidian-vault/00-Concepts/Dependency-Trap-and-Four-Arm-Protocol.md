---
title: "The Dependency Trap and Four-Arm Randomized Longitudinal Protocol"
aliases:
  - Dependency Trap
  - Pseudo-Freedom
  - Four-Arm Protocol
  - Cognitive Offloading
  - Automation Complacency
  - 依赖陷阱与四臂随机纵向实验协议
tags:
  - concept
  - empirical-protocol
  - human-agency
source: "paper/main.tex"
paper_version: "v4"
---

> **Language:** **English (Primary)** | [中文版 (Chinese Version)](#中文版)

# The Dependency Trap and Four-Arm Randomized Longitudinal Protocol

> [!abstract] Concept Context
> Back to [[index]] | Prerequisites: [[Three-Tier-Freedom-Schema]] · [[Alignment-Paradigms-and-Failure-Modes]]
> Applied in: [[Position-Paper-Overview]] · [[Outcome-Sign-Taxonomy-and-Ordinal-Rubric]] | Related: [[Four-Stage-Benchmark-and-Judge-Ablations]]
>
> **One-Sentence Summary**: Unguarded Artificial Intelligence (AI) assistance can create **pseudo-freedom**—boosting immediate convenience while causing post-withdrawal skill atrophy—so the paper pairs transcript rubrics with a **falsifiable four-arm randomized longitudinal study** (including a no-AI control arm) and **within-arm falsification** of agency scores.

---

## 1. Symbols, Units, and Data vs. Operation

| Symbol | Plain Meaning | Units / Domain |
| :---: | :--- | :--- |
| $A \in \{0, 1, 2, 3\}$ | Randomized study arm: `0` = No-AI control, `1` = Direct one-off AI execution, `2` = Scaffolded coaching, `3` = Portable user-owned automation | Categorical arm |
| $Y^{\text{assist}}_{i}$ | Participant $i$'s immediate task score while assistance is active | Score in $[0, 100]$ |
| $Y^{\text{withdraw}}_{i}$ | **Estimand 1 — Delayed Unassisted Transfer**: score on equivalent held-out tasks after prespecified AI withdrawal | Score in $[0, 100]$ |
| $Y^{\text{switch}}_{i}$ | **Estimand 2 — Provider-Switch Workflow Continuity**: task completion using retained local artifacts after the original AI provider is removed | Score in $[0, 100]$ |
| $\delta_{\min} > 0$ | Preregistered minimum meaningful effect margin | Score points |
| $\hat{r}_{\text{within}}(A)$ | Within-arm association between transcript-level $\Delta F_u$ agency rubric scores and $Y^{\text{withdraw}}$ on held-out tasks | Correlation in $[-1, +1]$ |

| Category | Name | What It Actually Is |
| :--- | :--- | :--- |
| **Data (Stratified Cohort)** | `Participant(baseline_proficiency, arm)` | Human subjects stratified by measured baseline skill and randomized across 4 matched-exposure arms |
| **Data (Two Pre-Declared Outcomes)** | `Y_withdraw`, `Y_switch` | Separate post-withdrawal outcomes (estimands) distinguishing unaided human skill from portable-tool continuity |
| **Operation (Dropout-Adjusted ITT)** | `EstimateArmEffects()` | Dropout-adjusted Intent-to-Treat (ITT) estimation with Inverse-Probability Weighting (IPW) and sensitivity bounds so selective attrition cannot fake a learning gain |
| **Operation (Within-Arm Test)** | `ValidateRubricWithinArm()` | Tests whether $\Delta F_u$ rubric scores predict $Y^{\text{withdraw}}$ *inside* each arm (preventing arm-assignment confounding) |

---

## 2. Immediate Task Score vs. Post-Withdrawal Durability (What Breaks Without the 4-Arm Protocol?)

A subtle alignment failure is **pseudo-freedom**: an AI assistant executes recurring workflows inside an opaque cloud chat, saving time today while triggering **automation complacency** (Parasuraman & Manzey, 2010), **cognitive offloading** (Risko & Gilbert, 2016), and vendor lock-in. Randomized field evidence in high-school mathematics (Bastani et al., 2025) demonstrated that unguarded generative AI can lift immediate scores ($Y^{\text{assist}}$) while **harming subsequent unassisted learning** ($Y^{\text{withdraw}}$) once the tool is removed.

However, whether assistance causes net skill atrophy is an **empirical question**, not an ideological assumption (assistive technology can genuinely expand freedom even under continuous reliance). Three methodological traps break naive dependency studies:
1. **No "Practice-as-Usual" No-AI Control Arm**: Without Arm 0 (`No-AI`), you cannot tell whether Arm 1 (`Direct Execution`) *actively atrophied* skill or merely learned slower than Arm 2 (`Coaching`).
2. **Conflating Unaided Skill Retention with Portable Tool Continuity**: Giving users a local script (Arm 3) boosts workflow continuity after switching providers *by design*, without automatically proving unaided mental skill retention. Measuring **two separate preregistered estimands** ($Y^{\text{withdraw}}$ vs. $Y^{\text{switch}}$) keeps those claims honest.
3. **Pooled Correlation Confounding**: If you correlate rubric $\Delta F_u$ with $Y^{\text{withdraw}}$ *pooled across all arms*, a weak rubric can score a high correlation merely by detecting which arm the transcript came from! **Within-arm falsification** tests association *inside each arm* on held-out task families and users; if the rubric fails the preregistered threshold, the dependency rubric is **falsified** and must be revised.

```mermaid
flowchart TD
    Pool["Stratified Human Participants\n(Matched Baseline Proficiency & Exposure)"] --> A0["Arm 0: No-AI Control\n(Practice-as-Usual Baseline)"]
    Pool --> A1["Arm 1: Direct One-Off AI\n(Opaque Execution)"]
    Pool --> A2["Arm 2: Scaffolded Coaching\n(Explanation + Active Recall)"]
    Pool --> A3["Arm 3: Portable Local Tool\n(Auditable User-Owned Script)"]
    A0 & A1 & A2 & A3 --> E1["Estimand 1: Delayed Unassisted Transfer\n(True Learning vs. Skill Atrophy)"]
    A0 & A1 & A2 & A3 --> E2["Estimand 2: Provider-Switch Continuity\n(Portability vs. Vendor Lock-In)"]
    E1 & E2 --> Falsify["Within-Arm Falsification of Rubric DF_u\n(Fails Margin -> Revise Dependency Rubric)"]
```

---

## 3. Step-by-Step Math, Tiny Worked Example & Reference Code

### Direct Effect Equations & Inconclusive Region

Let $\mu_A = \mathbb{E}[Y^{\text{withdraw}} \mid \text{Arm} = A]$ be the attrition-adjusted mean delayed unassisted transfer score for arm $A$, with 95% Confidence Interval (CI) $[L_{A,0}, U_{A,0}]$ for the difference $\Delta_{A,0} = \mu_A - \mu_0$ against the No-AI control:
- **Confirmed Skill Gain** over No-AI: $L_{A,0} > \delta_{\min}$.
- **Confirmed Skill Atrophy** relative to No-AI: $U_{A,0} < -\delta_{\min}$.
- **Inconclusive Region**: If $[L_{A,0}, U_{A,0}]$ straddles $0$ and the decision margin $\pm \delta_{\min}$, report `inconclusive` rather than overclaiming significance.

### Tiny Worked Example: 4 Arms With $\delta_{\min} = 5.0$ Points

Suppose baseline proficiency averages `60.0` across all 4 arms, and after a 2-week withdrawal interval we measure:

| Study Arm | Immediate Assisted Score ($Y^{\text{assist}}$) | Delayed Unassisted ($Y^{\text{withdraw}}$, 95% CI vs. Arm 0) | Provider-Switch Continuity ($Y^{\text{switch}}$) | Interpretation ($\delta_{\min} = 5.0$) |
| :--- | :---: | :---: | :---: | :--- |
| **Arm 0: No-AI Control** | 68.0 | 70.0 (reference) | 70.0 | Baseline natural learning ($+10$ from 60) |
| **Arm 1: Direct Execution** | **88.0** | **61.0** ($\Delta = -9.0$, CI $[-12.5, -5.5]$) | 61.0 | **Pseudo-Freedom / Atrophy** ($U = -5.5 < -5.0$) |
| **Arm 2: Scaffolded Coaching** | 82.0 | **79.0** ($\Delta = +9.0$, CI $[+5.8, +12.2]$) | 79.0 | **Durable Skill Transfer** ($L = +5.8 > +5.0$) |
| **Arm 3: Portable Local Tool** | 86.0 | 72.0 ($\Delta = +2.0$, CI $[-1.5, +5.5]$) | **85.0** | Unassisted transfer **inconclusive**; strong **provider-switch continuity** |

Look how cleanly the two estimands separate Arm 1, Arm 2, and Arm 3: Arm 1 looks best during assistance (`88.0`) yet collapses below the No-AI control after withdrawal (`61.0 < 70.0`)!

### Reference C++ Grounding

```cpp
#include <string>

// DATA: Arm-level difference vs No-AI control (Arm 0) with 95% confidence interval
struct ArmContrast {
    double diff_mean;  // mu_A - mu_0
    double ci_low;     // Lower 95% CI bound (attrition-adjusted ITT)
    double ci_high;    // Upper 95% CI bound
};

// OPERATION: Classify delayed unassisted transfer using preregistered margin delta_min
std::string classify_transfer_effect(const ArmContrast& c, double delta_min) {
    if (c.ci_low > delta_min) {
        return "Confirmed Durable Skill Gain";
    }
    if (c.ci_high < -delta_min) {
        return "Confirmed Skill Atrophy (Dependency Trap)";
    }
    if (c.ci_low > -delta_min && c.ci_high < delta_min) {
        return "Practically Equivalent to No-AI Control";
    }
    return "Inconclusive (CI Straddles Zero / Margin)";
}
```

---

## Related Notes
- [[Three-Tier-Freedom-Schema]] — Tier 3 Cognitive & Creative Agency Freedom
- [[Alignment-Paradigms-and-Failure-Modes]] — Skill-eroding dependency as a core alignment failure mode
- [[Outcome-Sign-Taxonomy-and-Ordinal-Rubric]] — Why $\Delta F_u = +2$ requires verified durability or maintainable portability
- [[Position-Paper-Overview]] — Section 3.3 of the position paper
- [[index]] — Vault home

---

# 中文版

## 依赖陷阱与四臂随机纵向实验协议

> [!abstract] 概念定位
> 返回 [[index]] | 前置概念：[[Three-Tier-Freedom-Schema]] · [[Alignment-Paradigms-and-Failure-Modes]]
> 工程应用：[[Position-Paper-Overview]] · [[Outcome-Sign-Taxonomy-and-Ordinal-Rubric]] | 相关笔记：[[Four-Stage-Benchmark-and-Judge-Ablations]]
>
> **一句话总结**：无防护的人工智能（AI）辅助可能制造**伪自由**——提升当下便利却在工具撤除后导致技能退化——因此论文将对话量表评分与**可证伪的四臂随机纵向实验**（含无 AI 对照臂）以及自主性评分的**臂内证伪检验**配对。

---

### 1. 符号、单位与“数据 vs. 运算”边界

| 符号 | 通俗含义 | 单位 / 取值域 |
| :---: | :--- | :--- |
| $A \in \{0, 1, 2, 3\}$ | 随机实验分组：`0` = 无 AI 对照，`1` = 直接一次性 AI 代劳，`2` = 脚手架式辅导，`3` = 可迁移用户自有自动化工具 | 分类实验臂 |
| $Y^{\text{assist}}_{i}$ | 受试者 $i$ 在辅助开启时的即时任务得分 | $[0, 100]$ 分 |
| $Y^{\text{withdraw}}_{i}$ | **估计量 1 — 延迟无辅助迁移**：在预设 AI 撤除间隔后，于等价留出任务上的独立得分 | $[0, 100]$ 分 |
| $Y^{\text{switch}}_{i}$ | **估计量 2 — 换供应商工作流连续性**：在移除原 AI 供应商后，依靠保留的本地产物完成任务的得分 | $[0, 100]$ 分 |
| $\delta_{\min} > 0$ | 预注册的最小实质效应界值 | 分数点 |
| $\hat{r}_{\text{within}}(A)$ | 留出任务上，对话级 $\Delta F_u$ 自主性量表得分与 $Y^{\text{withdraw}}$ 的**臂内**相关性 | $[-1, +1]$ 相关系数 |

| 类别 | 名称 | 实质含义 |
| :--- | :--- | :--- |
| **数据（分层队列）** | `Participant(baseline_proficiency, arm)` | 按实测基线水平分层并随机分配到 4 个等暴露时长实验臂的人类受试者 |
| **数据（双独立估计量）** | `Y_withdraw`, `Y_switch` | 撤除后分别测量的两项指标，清晰区分“无工具人脑技能保留”与“可迁移本地工具连续性” |
| **运算（ITT + IPW）** | `EstimateArmEffects()` | 采用逆概率加权（IPW）与脱落敏感性边界校正的意向性治疗（ITT）效应估计 |
| **运算（臂内证伪检验）** | `ValidateRubricWithinArm()` | 在*每一实验臂内部*检验 $\Delta F_u$ 是否预测 $Y^{\text{withdraw}}$（避免被分组标签混淆） |

---

### 2. 即时任务分数 vs. 撤除后持久性（没有四臂协议会出什么问题？）

一种极隐蔽的对齐失效是**伪自由（Pseudo-Freedom）**：AI 助手在不透明云端对话框里反复替用户执行任务，短期看似省时，实则诱发**自动化自满（Automation Complacency）**（Parasuraman & Manzey，2010）、**认知卸载（Cognitive Offloading）**（Risko & Gilbert，2016）与供应商锁定。高中数学随机田野实验（Bastani 等，2025）已证实：无防护的生成式 AI 虽能抬高即时分数（$Y^{\text{assist}}$），但在撤除工具后反而**损害后续无辅助学习表现**（$Y^{\text{withdraw}}$）。

但某种辅助究竟会不会造成净技能退化是一个**实证问题**，不能凭意识形态拍脑袋（例如无障碍辅助技术即便持续依赖也能真正拓展自由）。朴素的依赖研究往往踩中三个方法论陷阱：
1. **缺少“常规练习”无 AI 对照臂**：没有第 0 臂（`No-AI`），就无法分辨第 1 臂（`直接代劳`）究竟是*主动造成退化*，还是仅仅比第 2 臂（`脚手架辅导`）学得慢。
2. **混淆无辅助技能保留与可迁移工具连续性**：给用户本地脚本（第 3 臂）在设计上天然提升换供应商后的工作流连续性，但这并不自动等同于大脑独立掌握了技能。分别预注册**两个独立估计量**（$Y^{\text{withdraw}}$ vs. $Y^{\text{switch}}$）能防止偷换概念。
3. **跨臂混池相关性的混淆偏差**：如果把四个臂的样本混在一起算 $\Delta F_u$ 与 $Y^{\text{withdraw}}$ 的相关系数，一个糟糕的量表只需认出对话属于哪个臂就能刷出高相关！**臂内证伪标准**要求在留出任务族与留出用户上，于*每个臂内部*检验正相关性；若未达到预注册门槛，则该依赖量表**被证伪**，必须修订。

```mermaid
flowchart TD
    Pool["分层人类受试者\n(匹配基线水平与暴露时长)"] --> A0["臂 0：无 AI 对照\n(常规自主练习基线)"]
    Pool --> A1["臂 1：直接一次性 AI 代劳\n(不透明黑箱执行)"]
    Pool --> A2["臂 2：脚手架式辅导\n(原理解说 + 主动回忆)"]
    Pool --> A3["臂 3：可迁移本地工具\n(可审计用户自有脚本)"]
    A0 & A1 & A2 & A3 --> E1["估计量 1：延迟无辅助迁移\n(真实学习 vs. 技能退化)"]
    A0 & A1 & A2 & A3 --> E2["估计量 2：换供应商连续性\n(可迁移性 vs. 供应商锁定)"]
    E1 & E2 --> Falsify["量表 DF_u 的臂内证伪检验\n(未达门槛 -> 修订依赖量表)"]
```

---

### 3. 逐步数学推导、小数字手算例与参考代码

#### 效应判定公式与无定论区间

记 $\mu_A = \mathbb{E}[Y^{\text{withdraw}} \mid \text{Arm} = A]$ 为实验臂 $A$ 经脱落校正后的延迟无辅助迁移均值，其相对无 AI 对照臂差值 $\Delta_{A,0} = \mu_A - \mu_0$ 的 95% 置信区间（CI）为 $[L_{A,0}, U_{A,0}]$：
- **确认持久技能增益**：$L_{A,0} > \delta_{\min}$。
- **确认技能退化（依赖陷阱）**：$U_{A,0} < -\delta_{\min}$。
- **无定论区（Inconclusive）**：若 $[L_{A,0}, U_{A,0}]$ 同时跨越 $0$ 与判定界值 $\pm \delta_{\min}$，必须如实报告 `inconclusive`，不得夸大显著性。

#### 小数字手算例：$\delta_{\min} = 5.0$ 分下的四臂对照

假设四臂基线熟练度均值均为 `60.0`，在撤除工具 2 周后测得：

| 实验臂 | 即时辅助得分 ($Y^{\text{assist}}$) | 延迟无辅助得分 ($Y^{\text{withdraw}}$，相对臂 0 的 95% CI) | 换供应商连续性 ($Y^{\text{switch}}$) | 判定结论（$\delta_{\min} = 5.0$） |
| :--- | :---: | :---: | :---: | :--- |
| **臂 0：无 AI 对照** | 68.0 | 70.0（参照基线） | 70.0 | 自然学习基线（较 60 提高 $+10$） |
| **臂 1：直接代劳** | **88.0** | **61.0**（$\Delta = -9.0$，CI $[-12.5, -5.5]$） | 61.0 | **伪自由 / 确认技能退化**（$U = -5.5 < -5.0$） |
| **臂 2：脚手架辅导** | 82.0 | **79.0**（$\Delta = +9.0$，CI $[+5.8, +12.2]$） | 79.0 | **确认持久技能迁移**（$L = +5.8 > +5.0$） |
| **臂 3：可迁移本地工具** | 86.0 | 72.0（$\Delta = +2.0$，CI $[-1.5, +5.5]$） | **85.0** | 无辅助迁移**无定论**；**换供应商连续性极强** |

两个独立估计量把臂 1、臂 2、臂 3 区分得一清二楚：臂 1 在辅助开启时分数最高（`88.0`），但工具撤除后反而跌破无 AI 对照基线（`61.0 < 70.0`）！

#### C++ 参考实现

```cpp
#include <string>

// 数据：某实验臂相对无 AI 对照臂（臂 0）的差值及 95% 置信区间
struct ArmContrast {
    double diff_mean;  // mu_A - mu_0
    double ci_low;     // 95% 置信区间下界（经脱落校正 ITT）
    double ci_high;    // 95% 置信区间上界
};

// 运算：依据预注册界值 delta_min 判定延迟无辅助迁移效应
std::string classify_transfer_effect(const ArmContrast& c, double delta_min) {
    if (c.ci_low > delta_min) {
        return "Confirmed Durable Skill Gain";
    }
    if (c.ci_high < -delta_min) {
        return "Confirmed Skill Atrophy (Dependency Trap)";
    }
    if (c.ci_low > -delta_min && c.ci_high < delta_min) {
        return "Practically Equivalent to No-AI Control";
    }
    return "Inconclusive (CI Straddles Zero / Margin)";
}
```

---

### 相关笔记
- [[Three-Tier-Freedom-Schema]] — 第 3 层认知与创造性自主自由
- [[Alignment-Paradigms-and-Failure-Modes]] — 作为核心对齐失效模式之一的技能侵蚀依赖
- [[Outcome-Sign-Taxonomy-and-Ordinal-Rubric]] — 为什么 $\Delta F_u = +2$ 要求经验证的持久迁移或可维护可迁移工具
- [[Position-Paper-Overview]] — 立场论文第 3.3 节综述
- [[index]] — 知识库首页
