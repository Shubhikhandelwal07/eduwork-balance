import unittest
from planner import solve, earnings


class TestPlanner(unittest.TestCase):
    def test_hours(self):
        for budget in (0, 1, 8, 25):
            for target in (0, 2500, 80000):
                for p in solve([250, 400, 350], [5, 4, 0], budget, target).values():
                    self.assertTrue(
                        sum(p) <= budget
                        and 0 <= p[0] <= 5
                        and 0 <= p[1] <= 4
                        and p[2] == 0
                    )

    def test_minimum(self):
        plans = solve([200, 400], [10, 3], 10, 5600)
        self.assertEqual(plans["Exact check"], (1, 3))
        self.assertEqual(earnings((1, 3), [200, 400]), 5600)

    def test_unreachable(self):
        self.assertEqual(solve([300], [2], 10, 4000)["Exact check"], (2,))

    def test_repeatable(self):
        args = ([150, 250], [8, 6], 8, 4000)
        self.assertEqual(solve(*args), solve(*args))
