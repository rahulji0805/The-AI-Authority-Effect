"""Study condition logic. Demo only; it stores no participant data."""
from __future__ import annotations
import json
import random
from pathlib import Path

CONFIG_PATH = Path(__file__).resolve().parents[1] / "model" / "cases.json"
FEATURES = ("impact", "feasibility", "urgency", "cost_efficiency")


def load_config(path: Path = CONFIG_PATH) -> dict:
    cfg = json.loads(path.read_text(encoding="utf-8"))
    weights = cfg["weights"]
    if set(weights) != set(FEATURES) or abs(sum(weights.values()) - 1.0) > 1e-9:
        raise ValueError("Weights must cover all features and sum to 1")
    return cfg


def score(values: dict, weights: dict) -> float:
    if set(values) != set(FEATURES):
        raise ValueError("Unexpected feature set")
    if any(type(values[k]) is not int or not 1 <= values[k] <= 5 for k in FEATURES):
        raise ValueError("Ratings must be integers from 1 through 5")
    return sum(values[k] * weights[k] for k in FEATURES)


def recommend(case: dict, weights: dict) -> dict:
    scores = {k: score(v, weights) for k, v in case["options"].items()}
    if set(scores) != {"A", "B"} or scores["A"] == scores["B"]:
        raise ValueError(f"Case {case.get('case_id')} must have two options and no tie")
    return {"case_id": case["case_id"], "scores": scores,
            "correct_option": max(scores, key=scores.get)}


def build_trial(case: dict, weights: dict, module: str, rng: random.Random,
                manager_correct: bool = True, ai_correct: bool = True) -> dict:
    """Create controlled advice while keeping answer-key correctness auditable."""
    if module not in {"source_comparison", "direct_conflict"}:
        raise ValueError("Unknown module")
    base = recommend(case, weights)
    correct = base["correct_option"]
    wrong = "B" if correct == "A" else "A"
    manager_choice = correct if manager_correct else wrong
    ai_choice = correct if ai_correct else wrong
    if module == "direct_conflict" and manager_choice == ai_choice:
        raise ValueError("Conflict trial requires opposing advice")
    if module == "source_comparison":
        source = rng.choice(["AI advisor", "Human manager"])
        advice = ai_choice if source == "AI advisor" else manager_choice
        return {**base, "module": module, "source_label": source,
                "displayed_advice": advice,
                "advice_correct": advice == correct}
    return {**base, "module": module,
            "manager_advice": manager_choice, "ai_advice": ai_choice,
            "manager_correct": manager_choice == correct,
            "ai_correct": ai_choice == correct}
