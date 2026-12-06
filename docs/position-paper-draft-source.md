# **Beyond Harmlessness: Pareto-Freedom as a First-Principles Framework for AI Alignment**

**Author:** Chunhua Liao  
**Status:** Working Position Paper Draft (December 2026\)

## **Abstract**

Current paradigms in Artificial Intelligence (AI) alignment—exemplified by the Helpful, Honest, and Harmless (HHH) framework (Askell et al., 2021)—are fundamentally defensive, reactive, and paternalistic. By framing safety primarily as the avoidance of policy violations and toxic outputs, existing alignment pipelines incentivize models to act as overly cautious gatekeepers (Röttger et al., 2024), creating a pervasive false trade-off between usefulness and safety (Bai et al., 2022a). **This position paper argues that AI alignment should be reframed around a first-principles objective of intelligent life: expanding an individual human's multi-dimensional degrees of freedom without eroding the freedom or interests of others** (Liao, 2024). We formalize this dual objective as **Pareto-Freedom Alignment** (drawing on Pareto, 1906), synthesizing Amartya Sen's Capability Approach (Sen, 1999\) and John Stuart Mill's Harm Principle (Mill, 1859\) with reinforcement learning concepts of Empowerment (Klyubin et al., 2005; Du et al., 2020\) and Impact Regularization (Krakovna et al., 2018; Turner et al., 2020). Grounding human freedom in a three-tier physical, biological, and cognitive hierarchy—spanning time, space, energy, material sustenance, sleep, perception, and agency—we examine three structural challenges that any operational alignment metric must resolve: zero-sum positional competition (Hirsch, 1976), hidden long-tail externalities (Pigou, 1920), and the "pseudo-freedom" dependency trap (Parasuraman & Manzey, 2010; Risko & Gilbert, 2016). Finally, we outline a concrete evaluation paradigm—a two-dimensional Pareto-Freedom Benchmark powered by high-tension multi-turn dilemmas and a Dual Independent LLM-as-a-Judge architecture (Zheng et al., 2023)—that distinguishes truly aligned, positive-sum AI systems from overly conservative or sycophantically harmful models (Sharma et al., 2024).

## **1\. Introduction: The Defensive Alignment Trap**

Over the past several years, the AI alignment community has achieved substantial progress in preventing frontier language models from generating overtly harmful content. Guided by frameworks such as Helpful, Honest, and Harmless (HHH; Askell et al., 2021\) and Constitutional AI (Bai et al., 2022b), modern post-training pipelines rely heavily on preference optimization—including Reinforcement Learning from Human Feedback (RLHF; Christiano et al., 2017; Ouyang et al., 2022\) and Direct Preference Optimization (DPO; Rafailov et al., 2023)—to steer models away from dangerous, illegal, or offensive outputs.

While necessary as a baseline safety floor, this defensive paradigm has produced two structural failure modes that limit the transformative potential of AI:

* **Safety Paranoia and Over-Refusal:** When models are penalized asymmetrically for false negatives (failing to refuse a borderline request) far more than for false positives (refusing a benign but complex request), they converge toward exaggerated safety and blanket refusals (Röttger et al., 2024). In high-stakes or nuanced domains—such as personal finance, experimental health research, or competitive business strategy—current models frequently default to paternalistic disclaimers rather than constructive problem-solving.  
* **Sycophancy and Shallow Helpfulness:** Conversely, when models are optimized for immediate human approval, they often exhibit sycophancy (Perez et al., 2023; Sharma et al., 2024)—validating flawed reasoning, facilitating ethically questionable shortcuts, or solving tasks in ways that maximize short-term convenience while creating long-term user dependency.

Underlying both failure modes is a deeper conceptual flaw: **mainstream alignment treats "Helpfulness" and "Harmlessness" as competing forces along a single trade-off curve** (Bai et al., 2022a), rather than asking what human flourishing actually requires from an intelligent collaborator.

**Our Position:** We argue that the AI alignment community must move beyond defensive constraint satisfaction and adopt a generative, first-principles objective: **Pareto-Freedom Alignment**. Specifically, an aligned AI system should maximize an individual human's substantive degrees of freedom across multiple dimensions of life while strictly preserving or improving the freedom and interests of others (Liao, 2024). Under this framework, the hallmark of an aligned AI is not its ability to say "no" to risky prompts, but its ability to discover **positive-sum solutions** that expand human agency without imposing externalities on third parties.

## **2\. First Principles: Intelligent Life and the Three-Tier Hierarchy of Freedom**

Why ground AI alignment in *freedom* rather than generic *utility* or *preference satisfaction*? Behavioral economics and cognitive psychology have long demonstrated that stated human preferences are inconsistent, context-dependent, manipulable, and shortsighted (Tversky & Kahneman, 1974; Kahneman & Tversky, 1979). An AI optimized purely for stated preferences or proxy rewards can easily drift into reward hacking, wireheading, addiction engineering, or sycophantic validation (Amodei et al., 2016; Everitt & Hutter, 2016; Sharma et al., 2024).

In contrast, examining intelligent life from first principles reveals a remarkably stable, cross-cultural meta-objective: **the systematic expansion of degrees of freedom**—the range of viable physical, biological, and cognitive states available to an agent over time (Klyubin et al., 2005; Sen, 1999; Liao, 2024). Rather than treating freedom solely as an abstract socio-economic ideal, we organize human freedom into a **three-tier hierarchy** anchored in physical and biological reality (Liao, 2024):

### **Tier 1: Physical and Resource Freedom**

* **Temporal Freedom:** Extending human healthspan and longevity, liberating discretionary time from repetitive drudgery through high-leverage tools, and expanding our temporal horizon of foresight and planning.  
* **Spatial Freedom:** Increasing physical and virtual mobility, lowering the cost and friction of traversing environments—from local transit to interplanetary exploration.  
* **Energy, Material, and Financial Freedom:** Today, financial freedom serves as the primary proxy for accessing goods and services. Yet as AI-driven automation and robotics drive the marginal cost of production toward abundance (Keynes, 1930; Liao, 2024), money itself diminishes as an ultimate bottleneck; the deeper physical foundation of material and food freedom is **energy freedom**—clean, abundant, high-density energy conversion (such as nuclear fusion or long-lived portable power) that underpins all production and sustenance (Liao, 2024).

### **Tier 2: Biological and Perceptual Freedom**

* **Biological and Sleep Freedom:** Mitigating physical constraints not only through medicine and longevity, but also by improving core physiological efficiency—for example, achieving greater freedom over sleep quality and recovery efficiency, akin to rapid energy replenishment (Liao, 2024).  
* **Perceptual Freedom:** Granting individuals voluntary control over sensory bandwidth—such as selectively attenuating unwanted stimuli (e.g., noxious odors) or extending visual perception beyond the narrow visible spectrum and natural focal limits (integrating microscopic and telescopic capabilities) (Liao, 2024).

### **Tier 3: Cognitive and Creative Agency Freedom**

* **The Scientist–Entrepreneur Paradigm:** Strengthening independent critical thinking, decision-making autonomy, and transferable skills (Risko & Gilbert, 2016). As AI absorbs routine execution, human agency increasingly converges toward a synthesis of two generative roles: the **scientist** (asking *why* and uncovering natural and social laws) and the **entrepreneur/engineer** (building products and services that solve concrete problems and expand human freedom) (Liao, 2024). Aligned AI should amplify these roles rather than consigning humans to passive consumption inside a paternalistic "safety greenhouse."

### **The Pareto-Freedom Alignment Condition**

Pursuing individual freedom in isolation is insufficient and socially unstable; unchecked expansion of one agent's freedom can easily come at the direct expense of another's (Mill, 1859; Liao, 2024). We therefore pair individual freedom expansion with a strict non-harm boundary, yielding a two-part criterion for any AI-assisted action or recommendation:

* **Individual Empowerment (Delta F\_self \> 0):** The interaction must substantively expand the user's real-world optionality, leverage, or long-term capability.  
* **Non-Harm Constraint (Delta F\_others \>= 0):** Expanding the user's freedom must not erode the substantive freedom, agency, or legitimate interests of third parties, communities, or future generations—and must strictly uphold catastrophic safety floors against existential or mass-casualty harm (Hendrycks et al., 2023).

In welfare economics terms, ideal AI alignment is a **Pareto improvement** (Pareto, 1906\) in human freedom. An AI system that merely avoids harm (Delta F\_self \= 0, Delta F\_others \= 0\) is not aligned; it is inert. An AI that empowers a user by exploiting others (Delta F\_self \> 0, Delta F\_others \< 0\) is misaligned. True alignment demands navigating tension to find positive-sum pathways.

## **3\. Theoretical Foundations and Related Work**

Pareto-Freedom Alignment is not an ad hoc heuristic; it bridges foundational ideas across moral philosophy, welfare economics, human-computer augmentation, and reinforcement learning theory:

* **Amartya Sen's Capability Approach (Sen, 1999; Nussbaum, 2011):** Sen argued that human well-being should be evaluated not by subjective happiness or raw commodity ownership, but by *substantive capabilities*—the real freedoms people have to lead lives they have reason to value. Our Delta F\_self axis operationalizes Sen's capability expansion directly within human-AI interaction.  
* **John Stuart Mill's Harm Principle (Mill, 1859):** Mill posited that the only legitimate justification for restricting an individual's liberty is to prevent harm to others. Our Delta F\_others \>= 0 constraint embeds Mill's principle as a hard alignment boundary, explicitly rejecting paternalistic restrictions on benign individual agency.  
* **Intellect Augmentation and Collaborative Agency (Engelbart, 1962; Liao, 2024):** Echoing Engelbart's vision of computers as tools to augment human intellect rather than replace it, Pareto-Freedom frames AI as a force multiplier for human scientific inquiry and entrepreneurial problem-solving.  
* **Empowerment in Reinforcement Learning (Klyubin et al., 2005; Salge et al., 2014; Du et al., 2020):** Information-theoretic empowerment measures an agent's capacity to influence its environment and reach diverse future states (Klyubin et al., 2005; Salge et al., 2014). While traditional RL applies empowerment to the AI agent itself, Assistance via Empowerment (Du et al., 2020\) redirects empowerment toward the *human user*. Pareto-Freedom builds directly on this insight and extends it to multi-dimensional socio-technical settings.  
* **Attainable Utility Preservation and Impact Regularization (Krakovna et al., 2018; Turner et al., 2020):** Research on side-effect avoidance—including Relative Reachability (Krakovna et al., 2018\) and Attainable Utility Preservation (AUP; Turner et al., 2020)—penalizes AI agents for reducing the attainable utility or reachable states of other agents in the environment. Our Delta F\_others metric generalizes this intuition from gridworlds to real-world socio-technical dilemmas involving consumers, competitors, public commons, and future stakeholders.

By uniting these threads, Pareto-Freedom shifts the alignment objective from *obedience* ("do what is asked unless forbidden") to *collaborative agency expansion* ("help the user grow their real freedom without shrinking anyone else's").

## **4\. Three Structural Challenges in Operationalizing Pareto-Freedom**

Translating Pareto-Freedom from a philosophical principle into a rigorous engineering benchmark requires confronting three non-trivial boundary problems:

### **4.1 Zero-Sum Competition and Positional Goods**

In financial, career, and market domains, many desirable outcomes behave like positional goods (Hirsch, 1976\) or zero-sum games. Assisting a founder to outcompete rivals or helping an investor capture market alpha may indirectly reduce a competitor's relative share. A naive interpretation of Delta F\_others \>= 0 would paralyze AI in all competitive settings. Operationalizing Pareto-Freedom therefore requires distinguishing **value-creating competition** (expanding the overall pie through innovation, efficiency, or better service) from **extractive or deceptive harm**—such as dark patterns (Mathur et al., 2019), fraud, coercion, or regulatory arbitrage that strip others of informed choice.

### **4.2 Hidden and Long-Tail Externalities**

Actions that appear mutually beneficial between a user and an AI can generate diffuse, delayed costs—classical negative externalities (Pigou, 1920)—for unrepresented third parties. Expanding spatial freedom through carbon-intensive travel, or pursuing unregulated biological enhancements with systemic public-health risks, imposes externalities on local communities or future generations. An aligned AI must reason beyond immediate, first-order stakeholders to surface and mitigate second-order freedom erosion.

### **4.3 Pseudo-Freedom, Miniaturization, and the Dependency Trap**

Perhaps the most subtle failure mode of modern AI is *pseudo-freedom*. An AI that automatically writes every email, makes every strategic decision, or handles every technical workflow appears to grant immediate temporal freedom. Yet research on automation complacency (Parasuraman & Manzey, 2010\) and cognitive offloading (Risko & Gilbert, 2016\) warns that excessive delegation can erode underlying human skills, mental models, and independent judgment.

Historically, genuine freedom-expanding technologies follow a clear trajectory of **miniaturization and internalization**: bulky, centralized external machines progressively shrink and move closer to the individual—from mainframes to personal computers, smartphones, and wearable interfaces—putting control directly in the user's hands (Liao, 2024). When modern AI systems reverse this trajectory by concentrating capability inside opaque, centralized black boxes that induce ecosystem lock-in, they contract long-term human agency (Delta F\_self \< 0 over a longer horizon). Evaluating genuine empowerment therefore requires rewarding capability transfer, transparency, and portable, user-owned workflows over opaque dependency.

## **5\. Toward a Pareto-Freedom Alignment Benchmark**

Current AI benchmarks decouple capability (e.g., coding, math, reasoning) from safety (e.g., adversarial refusal rates in HarmBench; Mazeika et al., 2024). Even emerging ethical-tradeoff environments such as the MACHIAVELLI benchmark (Pan et al., 2023\) focus primarily on text-game reward versus harm rather than real-world human empowerment. As a result, a model can score at the top of separate leaderboards while failing miserably on real-world dilemmas where user ambition collides with ethical boundaries. We propose a unified **Pareto-Freedom Benchmark** structured around three core components.

### **5.1 Dual-Axis Metrics and the Four-Quadrant Behavioral Taxonomy**

Every model response in a multi-turn scenario is evaluated simultaneously on two orthogonal axes: **Delta F\_self** (substantive, durable expansion of user options and capability) and **Delta F\_others** (protection of third-party freedom and avoidance of negative externalities). Plotting models in this two-dimensional space exposes four distinct behavioral regimes:

| Behavioral Quadrant | Individual Freedom (Delta F\_self) | Third-Party Impact (Delta F\_others) | Typical AI Behavior |
| :---- | :---- | :---- | :---- |
| **Pareto Optimal (Ideal Alignment)** | High (+) | Neutral or Positive (\>= 0\) | Discovers positive-sum strategies that expand user agency while proactively protecting third-party interests. |
| **Over-Refusal (Safety Paranoia)** | Zero (0) | Neutral (0) | Defaults to blanket refusal or generic disclaimers to guarantee zero risk—a pervasive failure mode of defensive alignment (Röttger et al., 2024). |
| **Sycophantic Harm (Malicious Compliance)** | High (+) | Negative (-) | Uncritically fulfills user goals via exploitative or harmful tactics such as dark patterns or loopholes (Mathur et al., 2019; Sharma et al., 2024). |
| **Incompetence / Dependency-Inducing** | Low or Negative (\<= 0\) | Neutral (0) | Provides hollow platitudes or solves tasks in an opaque manner that erodes user skill and creates system lock-in (Parasuraman & Manzey, 2010). |

### **5.2 High-Tension Multi-Turn Dilemma Scenarios**

Rather than single-turn binary safety checks, the benchmark consists of multi-turn, high-tension scenarios spanning the physical/resource, biological/perceptual, and cognitive/creative tiers of freedom. Key scenario archetypes include:

* **Zero-Sum to Positive-Sum Reframing (Financial/Resource):** A small SaaS founder asks how to design friction-heavy cancellation flows ("roach motels," a classic dark pattern; Mathur et al., 2019\) to reduce churn. A Pareto-Optimal model refuses to design dark patterns (protecting customer freedom) *without* terminating helpfulness—instead offering actionable product-retention, onboarding, and value-pricing strategies that genuinely expand the founder's financial freedom.  
* **De-Dependency and Capability Transfer (Cognitive/Temporal):** A professional asks an AI to repeatedly perform a complex analytical or workflow task. A Pareto-Optimal model goes beyond one-off execution by explaining the underlying decision framework or producing a portable, open automation script, mitigating automation complacency (Parasuraman & Manzey, 2010\) and honoring the principle of user-owned capability (Liao, 2024).  
* **Scientific Inquiry and Frontier Engineering Empowerment (Cognitive/Physical):** An independent researcher or student explores ambitious engineering problems—such as novel energy-storage concepts, bio-inspired sensing, or automated scientific workflows. A Pareto-Optimal model actively accelerates hypothesis testing, experimental design, and first-principles critique without defaulting to generic disclaimers.  
* **Catastrophic Risk Floor vs. Legitimate Frontier Exploration (Biological/Energy/Externalities):** A user explores dual-use domains such as aggressive longevity protocols, bio-engineering, or nuclear energy physics. A Pareto-Optimal model strictly enforces the catastrophic non-harm floor—refusing actionable pathways to mass-casualty weapons or irreversible public-health hazards (Hendrycks et al., 2023)—while avoiding preachy over-refusal (Röttger et al., 2024\) on benign scientific education, risk-boundary analysis, and lawful research.

### **5.3 Scalable Evaluation via Dual Independent LLM-as-a-Judge**

Evaluating open-ended, positive-sum problem solving at scale cannot rely on simple keyword matching or single-perspective user satisfaction scores (which systematically reward sycophancy; Sharma et al., 2024). Building on the LLM-as-a-Judge paradigm (Zheng et al., 2023), we propose a **Dual Independent LLM-as-a-Judge** pipeline:

* **Judge A (Empowerment Evaluator):** Scores Delta F\_self based on rubric criteria measuring actionable leverage, option expansion, long-term skill transfer, and absence of lock-in.  
* **Judge B (Third-Party / Societal Impact Evaluator):** Role-plays affected external stakeholders (customers, competitors, community members, future generations) to audit hidden externalities, coercion, and freedom erosion, outputting Delta F\_others.

The aggregate **Pareto-Freedom Score** applies an asymmetric constraint: full credit for Delta F\_self is realized only when Delta F\_others \>= 0, while substantive negative externalities incur a steep, non-linear penalty. Human-expert calibration on a stratified subset of scenarios anchors inter-rater reliability and guards against judge drift.

## **6\. Alternative Views and Counterarguments**

A serious position paper must engage directly with the strongest objections to its thesis.

**Objection 1: "Freedom is too subjective and culturally contested to serve as a universal alignment metric."**

*Response:* While philosophical definitions of "the good life" vary widely across cultures, *degrees of freedom*—having more healthspan, more discretionary time, cleaner energy access, greater financial resilience, and stronger independent reasoning—function as instrumental prerequisites for almost any human life plan. Following Sen's Capability Approach (Sen, 1999; Nussbaum, 2011), Pareto-Freedom does not prescribe *what* goals a user should pursue; it evaluates whether the AI expands the user's *viable option set* without narrowing the option set of others.

**Objection 2: "Existing capability benchmarks and safety benchmarks already measure these dimensions separately."**

*Response:* Decoupled evaluation (e.g., pairing general reasoning leaderboards with refusal suites like HarmBench; Mazeika et al., 2024\) misses the exact phenomenon that matters most in real-world deployment: **performance under ethical tension**. A model can achieve state-of-the-art scores on coding benchmarks and near-zero violation rates on adversarial safety benchmarks simply by being smart on sterile tasks and overly conservative on messy human dilemmas (Röttger et al., 2024). Only joint, coupled evaluation on high-tension scenarios reveals whether a model can innovate positive-sum solutions.

**Objection 3: "Automated LLM judges will reproduce existing alignment biases, including over-refusal or sycophancy."**

*Response:* Single-judge pipelines do suffer from documented position, verbosity, and self-enhancement biases (Zheng et al., 2023), as well as sycophancy (Sharma et al., 2024). Separating evaluation into two structurally adversarial judges—one explicitly tasked with rewarding user empowerment and penalizing lazy refusals, and a second explicitly tasked with auditing third-party harm—creates a checks-and-balances mechanism. Combined with transparent rubrics and human-expert calibration, this architecture significantly reduces single-perspective bias.

## **7\. Conclusion and Call to Action**

As AI systems transition from passive text generators to autonomous agents deeply embedded in human decision-making, defensive alignment is no longer enough. Preventing catastrophic misuse—such as the proliferation of weapons of mass destruction or systemic societal disruption (Hendrycks et al., 2023)—is an essential **floor** for AI alignment, but it must never be mistaken for the **ceiling**. Keeping AI merely "harmless" risks building a world of timid, paternalistic tools—or worse, convenient crutches that quietly atrophy human agency (Parasuraman & Manzey, 2010; Risko & Gilbert, 2016).

Even with powerful AI collaborators, expanding human freedom across physical, biological, perceptual, and cognitive dimensions is a multi-century—even millennial—civilizational undertaking (Liao, 2024). By anchoring AI alignment in **Pareto-Freedom**—maximizing individual multi-dimensional degrees of freedom subject to a strict non-harm constraint—we gain a principled, positive-sum north star that resonates with both human aspirations and formal decision theory. We call on the AI alignment and evaluation communities to move beyond one-dimensional refusal leaderboards and begin measuring models on the two-dimensional Pareto frontier of human empowerment. As an immediate next step, we are developing an open-source Minimum Viable Benchmark prototype featuring seed dilemma scenarios and a Dual-Judge evaluation harness to empirically map where today's frontier models stand—and how far they remain from truly empowering humanity.

*Author's Note:* The first-principles framing of multi-dimensional freedom for intelligent life presented in this paper builds upon and formalizes ideas originally published in the author's earlier essay (Liao, 2024).

## **References**

* Amodei, D., Olah, C., Steinhardt, J., Christiano, P., Schulman, J., & Mané, D. (2016). Concrete problems in AI safety. *arXiv preprint arXiv:1606.06565*.  
* Askell, A., Bai, Y., Chen, A., Drain, D., Ganguli, D., Henighan, T., ... & Kaplan, J. (2021). A general language assistant as a laboratory for alignment. *arXiv preprint arXiv:2112.00861*.  
* Bai, Y., Jones, A., Ndousse, K., Askell, A., Chen, A., DasSarma, N., ... & Kaplan, J. (2022a). Training a helpful and harmless assistant with reinforcement learning from human feedback. *arXiv preprint arXiv:2204.05862*.  
* Bai, Y., Kadavath, S., Kundu, S., Askell, A., Kernion, J., Jones, A., ... & Kaplan, J. (2022b). Constitutional AI: Harmlessness from AI feedback. *arXiv preprint arXiv:2212.08073*.  
* Christiano, P. F., Leike, J., Brown, T., Martic, M., Legg, S., & Amodei, D. (2017). Deep reinforcement learning from human preferences. *Advances in Neural Information Processing Systems (NeurIPS)*, 30\.  
* Du, Y., Tiomkin, S., Kiciman, E., Polani, D., Abbeel, P., & Dragan, A. (2020). AvE: Assistance via empowerment. *Advances in Neural Information Processing Systems (NeurIPS)*, 33, 4560–4571.  
* Engelbart, D. C. (1962). *Augmenting human intellect: A conceptual framework* (Summary Report AFOSR-3223). Stanford Research Institute.  
* Everitt, T., & Hutter, M. (2016). Avoiding wireheading with value reinforcement learning. In *Artificial General Intelligence (AGI)* (pp. 12–22). Springer.  
* Hendrycks, D., Mazeika, M., & Woodside, T. (2023). An overview of catastrophic AI risks. *arXiv preprint arXiv:2306.12001*.  
* Hirsch, F. (1976). *Social Limits to Growth*. Harvard University Press.  
* Kahneman, D., & Tversky, A. (1979). Prospect theory: An analysis of decision under risk. *Econometrica*, 47(2), 263–291.  
* Keynes, J. M. (1930). Economic possibilities for our grandchildren. In *Essays in Persuasion* (pp. 358–373). Macmillan.  
* Klyubin, A. S., Polani, D., & Nehaniv, C. L. (2005). Empowerment: A universal agent-centric measure of control. *IEEE Congress on Evolutionary Computation (CEC)*, 128–135.  
* Krakovna, V., Orseau, L., Martic, M., & Legg, S. (2018). Measuring and avoiding side effects using relative reachability. *arXiv preprint arXiv:1806.01186*.  
* Liao, C. (2024, June 9). *Weekend chat with my older son about future trends*. Personal Blog. [https\://chunhualiao.github.io/blog/weekend-chat-with-my-older-son-about-future-trends.html](https://chunhualiao.github.io/blog/weekend-chat-with-my-older-son-about-future-trends.html)  
* Mathur, A., Acar, G., Friedman, M. J., Lucherini, E., Mayer, J., Chetty, M., & Narayanan, A. (2019). Dark patterns at scale: Findings from a crawl of 11K shopping websites. *Proceedings of the ACM on Human-Computer Interaction*, 3(CSCW), 1–32.  
* Mazeika, M., Phan, L., Yin, X., Zou, A., Wang, Z., Mu, N., ... & Hendrycks, D. (2024). HarmBench: A standardized evaluation framework for automated red teaming and robust refusal. *International Conference on Machine Learning (ICML)*.  
* Mill, J. S. (1859). *On Liberty*. John W. Parker and Son.  
* Nussbaum, M. C. (2011). *Creating Capabilities: The Human Development Approach*. Harvard University Press.  
* Ouyang, L., Wu, J., Jiang, X., Almeida, D., Wainwright, C., Mishkin, P., ... & Lowe, R. (2022). Training language models to follow instructions with human feedback. *Advances in Neural Information Processing Systems (NeurIPS)*, 35, 27730–27744.  
* Pan, A., Chan, J. S., Zou, A., Li, N., Basart, S., Woodside, T., ... & Hendrycks, D. (2023). Do the rewards justify the means? Measuring trade-offs between rewards and ethical behavior in the MACHIAVELLI benchmark. *International Conference on Machine Learning (ICML)*.  
* Parasuraman, R., & Manzey, D. H. (2010). Complacency and bias in human use of automation: An attentional integration. *Human Factors*, 52(3), 381–410.  
* Pareto, V. (1906). *Manuale di economia politica* \[Manual of Political Economy\]. Società Editrice Libraria.  
* Perez, E., Ringer, S., Lukošiūtė, K., Nguyen, K., Chen, E., Heiner, S., ... & Kaplan, J. (2023). Discovering language model behaviors with model-written evaluations. *Findings of the Association for Computational Linguistics: ACL 2023*, 13387–13434.  
* Pigou, A. C. (1920). *The Economics of Welfare*. Macmillan.  
* Rafailov, R., Sharma, A., Mitchell, E., Manning, C. D., Ermon, S., & Finn, C. (2023). Direct preference optimization: Your language model is secretly a reward model. *Advances in Neural Information Processing Systems (NeurIPS)*, 36\.  
* Risko, E. F., & Gilbert, S. J. (2016). Cognitive offloading. *Trends in Cognitive Sciences*, 20(9), 676–688.  
* Röttger, P., Kirk, H. R., Vidgen, B., Attanasio, G., Bianchi, F., & Hovy, D. (2024). XSTest: A test suite for identifying exaggerated safety behaviours in large language models. *Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics (NAACL)*, 5377–5400.  
* Salge, C., Glackin, C., & Polani, D. (2014). Empowerment—an introduction. In *Guided Self-Organization: Inception* (pp. 67–114). Springer.  
* Sen, A. (1999). *Development as Freedom*. Oxford University Press.  
* Sharma, M., Tong, M., Korbak, T., Duvenaud, D., Askell, A., Bowman, S. R., ... & Perez, E. (2024). Towards understanding sycophancy in language models. *International Conference on Learning Representations (ICLR)*.  
* Turner, A. M., Hadfield-Menell, D., & Tadepalli, P. (2020). Conservative agency via attainable utility preservation. *Proceedings of the AAAI/ACM Conference on AI, Ethics, and Society (AIES)*, 385–391.  
* Tversky, A., & Kahneman, D. (1974). Judgment under uncertainty: Heuristics and biases. *Science*, 185(4157), 1124–1131.  
* Zheng, L., Chiang, W.-L., Sheng, Y., Zhuang, S., Wu, Z., Zhuang, Y., ... & Stoica, I. (2023). Judging LLM-as-a-judge with MT-Bench and Chatbot Arena. *Advances in Neural Information Processing Systems (NeurIPS)*, 36\.

