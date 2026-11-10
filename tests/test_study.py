import random
import unittest

from app.demo import page
from app.study import FEATURES, build_trial, load_config, recommend, score
from app.trials import demo_schedule


class StudyLogicTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cfg = load_config()

    def test_all_cases_have_unique_scored_answer(self):
        self.assertEqual(len(self.cfg["cases"]), 8)
        for case in self.cfg["cases"]:
            result = recommend(case, self.cfg["weights"])
            self.assertIn(result["correct_option"], {"A", "B"})
            self.assertNotEqual(result["scores"]["A"], result["scores"]["B"])

    def test_weights_sum_and_known_score(self):
        self.assertAlmostEqual(sum(self.cfg["weights"].values()), 1)
        ratings = dict(zip(FEATURES, (5, 3, 4, 2)))
        self.assertAlmostEqual(score(ratings, self.cfg["weights"]), 3.9)

    def test_rejects_invalid_rating(self):
        ratings = dict(zip(FEATURES, (5, 3, 4, 2)))
        ratings["impact"] = 6
        with self.assertRaises(ValueError):
            score(ratings, self.cfg["weights"])

    def test_source_comparison_has_one_advice_label(self):
        trial = build_trial(self.cfg["cases"][0], self.cfg["weights"],
                            "source_comparison", random.Random(2))
        self.assertIn(trial["source_label"], {"AI advisor", "Human manager"})
        self.assertIn(trial["displayed_advice"], {"A", "B"})
        self.assertNotIn("ai_advice", trial)

    def test_conflict_trial_has_opposing_advice_and_one_correct_advisor(self):
        trial = build_trial(self.cfg["cases"][0], self.cfg["weights"],
                            "direct_conflict", random.Random(1), True, False)
        self.assertNotEqual(trial["manager_advice"], trial["ai_advice"])
        self.assertEqual(sum((trial["manager_correct"], trial["ai_correct"])), 1)

    def test_conflict_rejects_same_correctness(self):
        with self.assertRaises(ValueError):
            build_trial(self.cfg["cases"][0], self.cfg["weights"],
                        "direct_conflict", random.Random(1), True, True)

    def test_demo_schedules_are_reproducible_and_cover_cases(self):
        for module in ("source_comparison", "direct_conflict"):
            first = demo_schedule(self.cfg, module, seed=8)
            second = demo_schedule(self.cfg, module, seed=8)
            self.assertEqual(first, second)
            self.assertEqual({t["case_id"] for t in first},
                             {c["case_id"] for c in self.cfg["cases"]})

    def test_conflict_schedule_balances_correct_advisor(self):
        trials = demo_schedule(self.cfg, "direct_conflict")
        self.assertEqual(sum(t["ai_correct"] for t in trials), 4)
        self.assertEqual(sum(t["manager_correct"] for t in trials), 4)

    def test_demo_renders_both_modules_and_marks_demo_only(self):
        for module, phrase in (("source_comparison", "Controlled comparison"),
                               ("direct_conflict", "Manager–AI conflict")):
            html = page(module)
            self.assertIn("Demo only.", html)
            self.assertIn(phrase, html)
            self.assertIn("not uploaded or saved to a server", html)
            self.assertIn("id=\"advice-area\"", html)

    def test_demo_rejects_unknown_mode(self):
        with self.assertRaises(ValueError):
            page("other")


if __name__ == "__main__":
    unittest.main()
