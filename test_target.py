from unittest import TestCase
from recommend import recommend
from verify import workspace

class Target(TestCase):
    def test_boundaries(self):
        with workspace() as app:
            demo = app["session"]
            before = app["scan"](demo)
            for target, effort in [(0,0),(1,1),(80,1),(81,2),(120,2),(121,3),
                                   (180,3),(181,4),(260,4),(450,10)]:
                plan = recommend(before, target)
                self.assertEqual(plan[0], effort)
                self.assertGreaterEqual(plan[1], target)
                self.assertFalse(set(plan[2]).intersection(app["important"]))
            self.assertIsNone(recommend(before, 451))
            self.assertEqual(app["scan"](demo), before)
