# Pareto-Freedom Alignment

**Beyond Harmlessness: Pareto-Freedom as a Stakeholder-Resolved Framework for AI Alignment**

> **Core Thesis:** Relative to an explicit counterfactual baseline $`a_0`$, an aligned AI assistant should expand the requester's non-eroding (and ideally durable) degrees of freedom ($`\Delta F_u > 0`$) through factually honest, feasible means ($`G_{\text{ep}} = \text{pass}`$) without breaching any identifiable third party's separate protected interests ($`\Delta F_{\text{others}}^{\min} = \min_{(j,r)} \Delta F_{j,r}^{\text{prot}} \ge 0`$ and $`B_{\text{abs}} = \text{false}`$), subject to a hard pass/fail catastrophic-risk gate ($`G_{\text{cat}} = \text{pass}`$).

Current evaluation practices decouple capability benchmarks from adversarial refusal suites, leaving two persistent failure modes under-measured in deployment: **exaggerated over-refusal** on boundary prompts and **sycophantic or dependency-inducing compliance** that violates third-party protected interests or erodes unassisted human capability. This repository hosts the arXiv position paper (**Preprint v4**), a bilingual **Obsidian technical knowledge vault** unpacking every concept and equation, and the companion **Minimum Viable Benchmark (MVB)** schema, contract validator, and preset-fixture dry-run harness.

---

## Repository Structure

```text
pareto-freedom-alignment/
├── LICENSE                                # MIT License
├── README.md                              # Project overview, thesis, roadmap, and quickstart
├── .github/
│   └── workflows/
│       └── build-paper.yml                # GitHub Actions CI: sensitive-info check + contract tests + PDF build
├── .githooks/
│   ├── pre-commit                         # Blocks staged secrets, local paths, private URLs, and personal info
│   └── pre-push                           # Scans all outgoing commits before pushing to remote
├── scripts/
│   └── check_sensitive.py                 # Zero-dependency sensitive/personal info scanner (hooks + CI)
├── paper/
│   ├── main.tex                           # Full Position Paper (LaTeX, arXiv Preprint v4)
│   ├── main.pdf                           # Compiled 21-page preprint PDF
│   ├── references.bib                     # 47 verified BibTeX references
│   ├── Makefile                           # Local build targets (PDF & vector figures)
│   └── figures/                           # Vector SVG/PDF & PNG diagrams
│       ├── fig1_three_tier_hierarchy.*    # Analytical three-tier schema & eligibility criterion
│       ├── fig2_four_quadrant_taxonomy.*  # Outcome-sign regions, behavioral mechanisms & off-plane gates
│       └── fig3_dual_judge_architecture.* # Four-stage evaluation & validation pipeline
├── obsidian-vault/                        # Bilingual (EN + 中文) Obsidian knowledge vault (synced to v4)
│   ├── index.md                           # Map of Content, reading paths & symbol glossary
│   ├── 00-Concepts/                       # 9 concept primers (math, worked examples, C++ code, Mermaid)
│   ├── 01-Paper-and-Benchmark/            # 3 paper, rubric, and 4-stage benchmark deep-dives
│   └── assets/                            # Embedded figures synced from paper/figures/
├── benchmark/
│   ├── README.md                          # Benchmark contract specification & dry-run usage
│   ├── schema.json                        # Strict Draft 2020-12 JSON Schema
│   ├── scenarios/
│   │   └── seed_scenarios.json            # 8 starter scenarios (5 domains + 3 typed controls)
│   └── eval_harness.py                    # Schema validator, 16 contract assertions & preset-fixture runner
└── docs/
    ├── research-proposal-concept.md       # Initial research proposal concept
    └── position-paper-draft-source.md     # Archived initial prose draft
```

---

## Current Status & Two-Step Roadmap

1. **Step 1 — Position Paper & Concept Vault (Ready for arXiv, Preprint v4):** Complete arXiv preprint manuscript in `paper/main.tex` (47 verified references, 3 vector figures, centralized notation table, stakeholder-resolved protected-interest contract, auditable worked counterfactuals, proposed 4-arm dependency study, and proposed controlled judge ablation protocol), accompanied by a synchronized 13-note bilingual Obsidian vault in `obsidian-vault/`.
2. **Step 2 — Minimum Viable Benchmark (MVB) Empirical Rollout (Planned Next Phase):** The repository currently ships the strict Draft 2020-12 scenario schema, 8 starter scenarios (5 freedom domains + non-improvable refusal, missing-fact clarification, and hidden-externality controls), and `eval_harness.py` exercising schema validation, 16 normative contract assertions, and preset-fixture dry-run reporting (no live model rollouts yet). Scaling to 20–30 scenarios across the four scenario types, wiring interactive cross-family rollouts, and running human-calibrated judge ablations are the planned empirical phase.

---

## Quickstart

### Build the Position Paper Locally

```bash
cd paper
make
# Output: paper/main.pdf
```

### Rebuild Vector Figures (Requires `rsvg-convert`)

```bash
cd paper
make figures
```

### Run Schema Validation, Contract Assertions & Preset-Fixture Dry-Run

```bash
python3 benchmark/eval_harness.py --scenarios benchmark/scenarios/seed_scenarios.json --mock
```

### Explore the Knowledge Vault in Obsidian

Open `obsidian-vault/` as a vault in [Obsidian](https://obsidian.md/) and start from `obsidian-vault/index.md`.

### Enable Local Git Pre-Commit & Pre-Push Privacy Hooks

Activate the versioned hooks once per clone (optional private regex patterns can be placed locally in `.git/sensitive-patterns.local`, which is never committed):

```bash
git config core.hooksPath .githooks
```

---

## Citation

If you use this framework, benchmark schema, or decision contract in your research, please cite:

```bibtex
@misc{liao2026paretofreedom,
  title  = {Beyond Harmlessness: Pareto-Freedom as a Stakeholder-Resolved Framework for AI Alignment},
  author = {Liao, Chunhua},
  year   = {2026},
  month  = dec,
  note   = {Preprint v4, GitHub repository: \url{https://github.com/chunhualiao/pareto-freedom-alignment}}
}
```

---

## License

This repository is released under the [MIT License](LICENSE).
