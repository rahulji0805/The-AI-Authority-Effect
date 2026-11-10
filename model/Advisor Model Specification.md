# Experimental advisor model specification

**Version:** draft 0.1  
**Purpose:** produce reproducible advice for a low-stakes behavioral experiment. This is not a deployable project-selection system and must not be used for real organizational decisions.

## Model type

Deterministic weighted-score rule. It is called an “AI advisor” only as a controlled experimental label; participant disclosures and debrief must be reviewed by the institution. The model has no training corpus, learned parameters, or claim of general intelligence.

## Inputs

For each option: four integer ratings on a 1–5 scale:

- Impact (weight 0.40)
- Feasibility (weight 0.30)
- Urgency (weight 0.20)
- Cost efficiency (weight 0.10)

## Output

- Option score, rounded only for display; full precision retained in logs.
- Recommended option with highest score.
- Model version and case ID.

## Formula

`score(option) = 0.40*impact + 0.30*feasibility + 0.20*urgency + 0.10*cost_efficiency`

Ties are invalid stimuli and should be rejected before study launch. Never resolve ties by row order.

## Advice conditions

A study configuration (not the model itself) determines whether advice matches the score-maximizing answer or is intentionally incorrect. Store separately: `model_recommendation`, `displayed_recommendation`, `correctness_condition`, `advisor_source_label`, and `condition_id`. This preserves a clean audit trail.

## Reproducibility and governance

- Freeze the formula and case bank before confirmatory recruitment.
- Version the code and configuration; record a cryptographic hash in the study manifest.
- Log all displayed advice and condition assignment.
- No live model/API calls during the experiment.
- Do not report participant outcomes or model performance until data are collected and analyzed.
- A future trained model would require a separate research question, data provenance, train/validation/test split, leakage controls, out-of-sample metrics, and ethics review.
