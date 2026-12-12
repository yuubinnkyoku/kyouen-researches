"""Unit tests for brute.py: the independent determinant, the rule encoding and
hand-checked tiny outcomes.

Nothing here re-derives a number with the same code path that produced it:
the quadruple tests are hand geometry, the outcomes are argued on paper in the
docstrings, and the Go cross-check lives in run_all.py.
"""

import unittest

import brute


class DetTest(unittest.TestCase):
    def test_identity(self):
        ident = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
        self.assertEqual(brute.det4_laplace(ident), 1)

    def test_scaled_identity(self):
        mat = [[2, 0, 0, 0], [0, 3, 0, 0], [0, 0, 5, 0], [0, 0, 0, 7]]
        self.assertEqual(brute.det4_laplace(mat), 2 * 3 * 5 * 7)

    def test_row_swap_sign(self):
        mat = [[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
        self.assertEqual(brute.det4_laplace(mat), -1)

    def test_unit_square_is_degenerate(self):
        # (0,0) (1,0) (0,1) (1,1): corners of a square -> cocircular
        pts = [(0, 0), (1, 0), (0, 1), (1, 1)]
        mat = [[x * x + y * y, x, y, 1] for (x, y) in pts]
        self.assertEqual(brute.det4_laplace(mat), 0)

    def test_rectangle_is_degenerate(self):
        # every rectangle is cyclic
        pts = [(0, 0), (2, 0), (0, 1), (2, 1)]
        mat = [[x * x + y * y, x, y, 1] for (x, y) in pts]
        self.assertEqual(brute.det4_laplace(mat), 0)

    def test_four_collinear_is_degenerate(self):
        pts = [(0, 0), (1, 0), (2, 0), (3, 0)]
        mat = [[x * x + y * y, x, y, 1] for (x, y) in pts]
        self.assertEqual(brute.det4_laplace(mat), 0)

    def test_generic_set_is_not_degenerate(self):
        # (0,0) (2,0) (0,2) (1,1): the centre is not on the circumcircle
        pts = [(0, 0), (2, 0), (0, 2), (1, 1)]
        mat = [[x * x + y * y, x, y, 1] for (x, y) in pts]
        self.assertNotEqual(brute.det4_laplace(mat), 0)

    def test_three_collinear_plus_one_is_not_forbidden(self):
        pts = [(0, 0), (1, 0), (2, 0), (0, 1)]
        mat = [[x * x + y * y, x, y, 1] for (x, y) in pts]
        self.assertNotEqual(brute.det4_laplace(mat), 0)


class QuadTest(unittest.TestCase):
    def test_index_convention(self):
        # (x, y) <-> x + n*y
        n = 4
        pts = [(i % n, i // n) for i in range(n * n)]
        self.assertEqual(pts[5], (1, 1))
        self.assertEqual(pts[12], (0, 3))

    def test_n3_contains_unit_square(self):
        quads = brute.forbidden_quads(3)
        self.assertIn((0, 1, 3, 4), quads)  # unit square at the origin

    def test_n3_count(self):
        self.assertEqual(len(brute.forbidden_quads(3)), 14)

    def test_n4_row_column_diagonal(self):
        quads = set(brute.forbidden_quads(4))
        self.assertIn((0, 1, 2, 3), quads)    # first row
        self.assertIn((0, 4, 8, 12), quads)   # first column
        self.assertIn((0, 5, 10, 15), quads)  # main diagonal

    def test_n4_three_collinear_plus_one_not_forbidden(self):
        quads = set(brute.forbidden_quads(4))
        self.assertNotIn((0, 1, 2, 4), quads)

    def test_n5_row_and_column(self):
        quads = set(brute.forbidden_quads(5))
        self.assertIn((0, 1, 2, 3), quads)    # row y = 0
        self.assertIn((0, 5, 10, 15), quads)  # column x = 0

    def test_n5_three_collinear_plus_one_not_forbidden(self):
        quads = set(brute.forbidden_quads(5))
        self.assertNotIn((0, 1, 2, 5), quads)


class TinyOutcomeTest(unittest.TestCase):
    """Outcomes that can be argued without running a search."""

    def test_k1_is_immediate_for_maker(self):
        # Maker's very first claim already reaches k = 1.
        for n in (2, 3, 4):
            for b in (1, 2, 3):
                self.assertEqual(brute.outcome(n, 1, b)["outcome"], "maker")

    def test_up_to_three_points_are_always_safe(self):
        # A forbidden set has four points, so Maker can never be blocked
        # before k = 3: he just claims any three unclaimed points.
        for b in (1, 2, 3):
            self.assertEqual(brute.outcome(3, 2, b)["outcome"], "maker")
            self.assertEqual(brute.outcome(3, 3, b)["outcome"], "maker")

    def test_n2_k3_b1_breaker(self):
        # Four-point board, b = 1: claims run M(1) B(1) M(2) B(1); the board
        # is then full, Maker owns 2 < 3 and has no unclaimed point left, so
        # he loses at the start of his turn.  This pins the reading of
        # "Breaker claims b points per round, then Maker moves again".
        self.assertEqual(brute.outcome(2, 3, 1)["outcome"], "breaker")

    def test_n2_k3_b2_breaker(self):
        # M(1), then Breaker takes min(b, unclaimed) = 3 points: the board is
        # full with Maker at 1 < 3 -> Breaker wins at once.
        self.assertEqual(brute.outcome(2, 3, 2)["outcome"], "breaker")

    def test_n2_k3_b1_state_and_edge_count(self):
        # Hand count of the whole reachable graph (all 4-point boards with
        # |B| = |m| for b = 1, and the game stops at |m| = 2 because the
        # board fills):
        #   1  empty board (Maker to move)                 -> 4 edges
        #   4  |m|=1, B=0           (Breaker to move, 3 unclaimed)
        #                                              -> 4*3 = 12 edges
        #  12  |m|=1, |B|=1         (Maker to move, 2 unclaimed)
        #                                             -> 12*2 = 24 edges
        #  12  |m|=2, |B|=1         (Breaker to move, 1 unclaimed)
        #                                             -> 12*1 = 12 edges
        #   6  |m|=2, |B|=2         (Maker to move, board full -> terminal)
        #   = 35 states; edges 4 + 12 + 24 + 12 = 52.
        r = brute.outcome(2, 3, 1)
        self.assertEqual(r["states"], 35)
        self.assertEqual(r["edges"], 52)

    def test_n2_k4_breaker(self):
        # The full 4-point board is itself a forbidden quadruple (a square),
        # so Maker can never own all four points.
        self.assertEqual(brute.outcome(2, 4, 1)["outcome"], "breaker")

    def test_n2_k2_b1_maker(self):
        # Two points are always safe and Maker needs only two moves; with
        # b = 1 the board never fills before his second claim.
        self.assertEqual(brute.outcome(2, 2, 1)["outcome"], "maker")


class CountingTest(unittest.TestCase):
    def test_k1_state_count_is_hand_checkable(self):
        # n = 3, k = 1: the empty board plus the nine terminal first claims.
        r = brute.outcome(3, 1, 1)
        self.assertEqual(r["states"], 10)
        self.assertEqual(r["edges"], 9)

    def test_states_at_least_edges_terminal_free(self):
        r = brute.outcome(3, 3, 1)
        self.assertGreater(r["states"], 1)
        self.assertGreater(r["edges"], 0)


if __name__ == "__main__":
    unittest.main()
