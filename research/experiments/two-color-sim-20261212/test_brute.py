"""Tests: determinant cross-checks, 2x2 draw, mirror-strategy simulation on 4x4."""

import random
import unittest

import brute


class TestDeterminant(unittest.TestCase):
    def test_square_cocircular(self):
        # unit square is cocircular
        rows = [[x * x + y * y, x, y, 1] for (x, y) in [(0, 0), (1, 0), (0, 1), (1, 1)]]
        self.assertEqual(brute.int_det(rows), 0)

    def test_collinear(self):
        rows = [[x * x + y * y, x, y, 1] for (x, y) in [(0, 0), (1, 1), (2, 2), (3, 3)]]
        self.assertEqual(brute.int_det(rows), 0)


class TestSmallBoards(unittest.TestCase):
    def test_2x2_draw(self):
        r = brute.solve(2)
        self.assertEqual(r["outcome"], "draw")
        self.assertEqual(r["states"], 35)
        self.assertEqual(r["draw_states"], 35)

    def test_3x3_draw(self):
        r = brute.solve(3)
        self.assertEqual(r["outcome"], "draw")


class TestMirrorStrategy4x4(unittest.TestCase):
    """Simulate the 180-degree mirror strategy for P2 on 4x4 against random
    P1 play (deterministic seed): P2 must never complete a quad first."""

    def test_mirror_never_loses(self):
        n = 4
        N = n * n
        quads, triples_at = brute.quad_data(n)

        def completes(mask, p):
            return any(mask & t == t for t in triples_at[p])

        def rot(p):
            x, y = p % n, p // n
            return (n - 1 - x) + n * (n - 1 - y)

        rng = random.Random(20261212)
        for trial in range(300):
            a = b = 0
            # P1 moves arbitrarily; P2 mirrors.  Assert outcome P1 loses.
            legal_first = True
            for round_ in range(8):
                occ = a | b
                empties = [p for p in range(N) if not (occ >> p) & 1]
                if not empties:
                    self.fail("board filled before P1 loss in mirror line")
                p1 = rng.choice(empties)
                if completes(a, p1):
                    legal_first = False
                    break
                a |= 1 << p1
                # P2 mirrors
                q = rot(p1)
                self.assertFalse((a | b) >> q & 1, "mirror point occupied")
                self.assertFalse(completes(b, q), "mirror move completed a quad for P2")
                b |= 1 << q
            self.assertFalse(legal_first, "P1 survived 8 moves under mirror (K_4=7 violated?) ")


if __name__ == "__main__":
    unittest.main(verbosity=2)
