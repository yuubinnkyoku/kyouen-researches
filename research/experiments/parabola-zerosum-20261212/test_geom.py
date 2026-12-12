"""Tests: sum==0 predicate == determinant predicate; small hand cases."""

import itertools
import unittest

import geom


class TestPredicates(unittest.TestCase):
    def test_agree_n_le_6(self):
        for n in (3, 4, 5, 6):
            pts = geom.board_points(n)
            for quad in itertools.combinations(pts, 4):
                self.assertEqual(
                    geom.primary_forbidden(quad),
                    geom.independent_forbidden(quad),
                    quad,
                )

    def test_hand_cases(self):
        self.assertTrue(geom.primary_forbidden((-2, -1, 1, 2)))
        self.assertTrue(geom.primary_forbidden((-3, 0, 1, 2)))
        self.assertFalse(geom.primary_forbidden((1, 2, 3, 4)))
        self.assertFalse(geom.primary_forbidden((-3, -2, -1, 5)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
