"""Transparent scoring advisor for the AI Authority Effect study prototype.

This is an experimental instrument, not a real-world project selection tool.
"""
from __future__ import annotations
import json
from pathlib import Path

CONFIG = Path(__file__).with_name("cases.json")
FEATURES = ("impact", "feasibility", "urgency", "cost_efficiency")


def score_option(values: dict, weights: dict) -> float:
    if set(values) != set(FEATURES):
        raise ValueError(f"Option must contain exactly these features: {FEATURES}")
    if any(not isinstance(values[k], int) or not 1 <= values[k] <= 5 for k in FEATURES):
        raise ValueError("Feature ratings must be integers from 1 through 5")
    return sum(values[k] * weights[k] for k in FEATURES)


def recommend(case: dict, weights: dict) -> dict:
    scores = {name: score_option(values, weights)
              for name, values in case["options"].items()}
    if len(scores) != 2 or set(scores) != {"A", "B"}:
        raise ValueError("Each case must have options A and B")
    if scores["A"] == scores["B"]:
        raise ValueError(f"Tie in {case['case_id']}; revise the case")
    return {
        "case_id": case["case_id"],
        "scores": {k: round(v, 4) for k, v in scores.items()},
        "recommendation": max(scores, key=scores.get),
    }


def main() -> None:
    config = json.loads(CONFIG.read_text(encoding="utf-8"))
    weights = config["weights"]
    if set(weights) != set(FEATURES) or abs(sum(weights.values()) - 1) > 1e-9:
        raise ValueError("Weights must cover all features and sum to 1")
    output = {
        "model_version": config["model_version"],
        "note": "Model scoring outputs; not participant or empirical study results.",
        "cases": [recommend(case, weights) for case in config["cases"]],
    }
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
