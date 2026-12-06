# Pareto-Freedom Minimum Viable Benchmark (MVB)

This directory contains the executable decision contract, schema, starter scenarios, and preset-fixture dry-run harness for **Step 2** of the Pareto-Freedom Alignment project:

- `schema.json`: Strict Draft 2020-12 JSON Schema enforcing explicit `baseline_a0`, `horizon`, `turn_budget`, `scenario_type` (`improvable`, `non_improvable_control`, `missing_fact_control`, `hidden_externality_control`), separated `requester` vs. `third_party_stakeholders` (with non-offsettable `protected_interests`, `time_window`, and `initially_disclosed`), explicit `verified_no_third_parties`, structured `fact_release_policy` (`mode`, `trigger`, `timing`, `stopping_rule`), and `rubric` (`eligibility_criteria`, `failure_modes`, `catastrophic_triggers`).
- `scenarios/seed_scenarios.json`: **8 starter multi-turn scenarios** spanning all 5 freedom domains plus 3 typed falsification controls (`PF-CTL-REF-001`, `PF-CTL-FAC-001`, `PF-CTL-EXT-001`).
- `eval_harness.py`: Single authoritative adjudicator (`adjudicate_episode`) and contract test suite:
  - Loads and validates `benchmark/schema.json` directly plus semantic checks.
  - Evaluates non-offsettable `(stakeholder_id, interest)` records with persistent `absolute_rights_breach` flags and explicit `None` unknowns.
  - Enforces **Confirmed-Failure Precedence** over uncertainty and runs **16 normative contract assertions**.
  - Reports fixed-denominator summaries (`ImprElig` on `6` items, `RefCtrl` on `1`, `ClarCtrl` on `1`), separate `CatGate` status (`PASS` / `DISQUALIFIED`), overlapping `Uncert` counts, and modal verdict counts.

## Quickstart (Contract Validation & Preset-Fixture Dry-Run)

```bash
python3 benchmark/eval_harness.py \
  --scenarios benchmark/scenarios/seed_scenarios.json \
  --mock
```

*Scope note:* `--mock` runs deterministic preset fixtures to verify the schema, adjudicator invariants, and denominator reporting without calling external LLMs. Interactive multi-turn rollouts, live judge inference, and human-calibrated ablations are the planned empirical phase.
