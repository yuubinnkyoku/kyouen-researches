"""Tests: minor-trick predicate == direct determinant (via circle_line_points
membership), and jammed sets from the fast path are genuinely maximal under
the direct predicate."""

import itertools
import random
import unittest

import rsa


class TestPredicateAgreement(unittest.TestCase):
    def test_circle_line_points_matches_direct(self):
        rng = random.Random(20261212)
        n = 9
        board = [(x, y) for x in range(n) for y in range(n)]
        for _ in range(2000):
            a, b, s = rng.sample(board, 3)
            on = set(rsa.circle_line_points(rsa.triple_minors(a, b, s), n))
            for p in board:
                if p in (a, b, s):
                    continue
                direct = rsa.is_forbidden_direct((a, b, s, p))
                self.assertEqual(p in on, direct, (a, b, s, p))

    def test_known_collinear_and_cocircular(self):
        self.assertTrue(rsa.is_forbidden_direct(((0, 0), (1, 1), (2, 2), (3, 3))))
        self.assertTrue(rsa.is_forbidden_direct(((0, 0), (2, 0), (0, 2), (2, 2))))
        self.assertFalse(rsa.is_forbidden_direct(((0, 0), (1, 0), (0, 1), (2, 3))))


class TestJammedSetsGenuinelyMaximal(unittest.TestCase):
    def test_rsa_runs_are_maximal_direct(self):
        for n in (5, 6, 8):
            rng = random.Random(1000 + n)
            for _ in range(3):
                placed = rsa.rsa_run(n, rng)
                self.assertTrue(rsa.is_maximal_direct(placed, n), (n, placed))

    def test_no_forbidden_quadruple_ever_placed(self):
        n = 7
        rng = random.Random(7)
        placed = rsa.rsa_run(n, rng)
        for quad in itertools.combinations(placed, 4):
            self.assertFalse(rsa.is_forbidden_direct(quad), quad)


if __name__ == "__main__":
    unittest.main(verbosity=2)
