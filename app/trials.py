"""Deterministic demo trial schedules; not a production randomizer."""
from __future__ import annotations
import random
from app.study import build_trial


def demo_schedule(config: dict, module: str, seed: int = 17) -> list[dict]:
    """Build all cases with seeded source labels / balanced direct conflicts."""
    rng = random.Random(seed)
    cases = list(config["cases"])
    rng.shuffle(cases)
    trials = []
    for index, case in enumerate(cases):
        if module == "source_comparison":
            trials.append(build_trial(case, config["weights"], module, rng))
        elif module == "direct_conflict":
            # Alternate which advisor is correct to demonstrate both directions.
            manager_correct = index % 2 == 0
            trials.append(build_trial(case, config["weights"], module, rng,
                                      manager_correct=manager_correct,
                                      ai_correct=not manager_correct))
        else:
            raise ValueError("Unknown module")
    return trials
