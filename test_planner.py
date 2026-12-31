"""Cross-check the subset planner against an independent dynamic program."""
import unittest
from verify import workspace

def optimum(rows, capacity):
    best = [0] * (capacity + 1)
    for row in rows:
        if not row["eligible"]:
            continue
        cost = row["effort"]
        for level in range(capacity, cost - 1, -1):
            best[level] = max(best[level], best[level-cost] + row["KiB"] - 25 * cost)
    return best

class Planner(unittest.TestCase):
    def test_all_budgets(self):
        with workspace() as app:
            demo = app["sampleSet"]()
            for extra in (False, True):
                if extra:
                    app["addSample"](demo, "cache/tiny.tmp", 4)
                    app["addSample"](demo, "build/extra.o", 240)
                expected = optimum(app["scan"](demo), 20)
                for budget, score in enumerate(expected):
                    with self.subTest(extra=extra, budget=budget):
                        picks = app["plan"](demo, budget)
                        names = {row["file"] for row in picks}
                        self.assertEqual(len(names), len(picks))
                        self.assertFalse(names.intersection(app["important"]))
                        self.assertLessEqual(sum(r["effort"] for r in picks), budget)
                        self.assertEqual(sum(r["score"] for r in picks), score)
            for invalid in (-1, 21):
                with self.assertRaises(ValueError):
                    app["plan"](demo, invalid)

if __name__ == "__main__":
    unittest.main()
