# Title: [Write a short descriptive title]
**Purpose:** [One sentence on what decision this report supports]

## Executive Summary (≤300 words)
- **Recommendation(s):** [Summarize actions + risk levels (low/medium/high)]
- **Rationale:** [Why these actions, supported by evidence]
- **Confidence/Uncertainty:** [State CI/bootstrap results]

## Background & Decision Question
- Audience: [Who is the stakeholder? Coach? Director?]
- Decision: [What decision needs to be made?]
- Stakes: [Low/medium/high risk, explain briefly]

## Data & Methods
- **Provenance:** [Where did the data come from? Who collected it? Limitations?]
- **Cleaning:** [Mention steps from `data_prep.py`]
- **Validation:** [Describe re-creating descriptive stats]
- **Uncertainty:** [Explain methods: bootstrap CI, etc.]
- **Sanity Checks:** [Missing data, outliers, leakage check]
- **Fairness:** [Summarize subgroup disparity check]

## Findings
- [Insert descriptive stats (link or describe table from `outputs/tables/descriptives.csv`)]
- [Insert figure(s) from `outputs/figures/shot_accuracy.png`]
- [Copy-paste actual numbers from uncertainty test: observed diff + CI]
- [Summarize fairness ratio result]

## Recommendations (Tiered by Risk)
- **Operational (low risk):** [e.g., adjust training drills]
- **Investigatory (medium risk):** [e.g., collect more match data]
- **High-stakes (high risk):** [e.g., personnel changes]

## Ethical / Legal Concerns
- [Mention privacy, fairness, explainability, oversight]

## Next Steps
- [Future data collection, validation, testing plans]

---

## Appendices
- **Prompts:** See `/prompts/narrative_prompt.txt`
- **LLM Outputs:** Raw in `/outputs/llm/narrative_raw.md`
- **Annotated Edits:** `/outputs/llm/narrative_annotated.md`
- **Transcript:** `/transcripts/session_log.md`
- **Code & Logs:** `/src`, `/logs`

