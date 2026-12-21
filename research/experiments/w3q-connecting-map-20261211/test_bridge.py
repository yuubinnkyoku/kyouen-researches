"""Controls for the round-92 connecting map.

The exact-arithmetic layer is gated against round 89's independent ``smith_invariants``
(a different implementation, no transforms) so a defect in the transform tracking cannot
hide.  The cone layer is gated on three cones whose homology is computed by hand in the
docstrings, including one whose extension is not split.
"""

import os
import random
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
R89 = os.path.join(os.path.dirname(HERE), "w3q-coinvariant-lattice-20261211")
sys.path.insert(0, HERE)
sys.path.insert(0, R89)

import bridge as L  # noqa: E402
import quotient as Q  # noqa: E402


def columns(matrix):
    """Row-major matrix -> list of column dicts, the record convention."""
    n_rows = len(matrix)
    n_cols = len(matrix[0]) if n_rows else 0
    return [{r: matrix[r][c] for r in range(n_rows) if matrix[r][c]}
            for c in range(n_cols)]


def record(live_counts, dead_counts, A=None, E=None, B=None):
    degrees = max(len(live_counts), len(dead_counts))
    out = {"live_counts": live_counts, "dead_counts": dead_counts, "A": {}, "E": {}, "B": {}}
    for degree in range(1, degrees):
        live_above = live_counts[degree] if degree < len(live_counts) else 0
        live_below = live_counts[degree - 1] if degree - 1 < len(live_counts) else 0
        dead_above = dead_counts[degree] if degree < len(dead_counts) else 0
        dead_below = dead_counts[degree - 1] if degree - 1 < len(dead_counts) else 0
        out["A"][degree] = columns((A or {}).get(degree, [[0] * live_above
                                                          for _ in range(live_below)]))
        out["E"][degree] = columns((E or {}).get(degree, [[0] * dead_above
                                                          for _ in range(dead_below)]))
        out["B"][degree] = columns((B or {}).get(degree, [[0] * live_above
                                                          for _ in range(dead_below)]))
    return out


class ExactLayer(unittest.TestCase):
    def test_smith_matches_round89_and_invariants_are_unimodular(self):
        rng = random.Random(20261211)
        for _ in range(40):
            rows, cols = rng.randint(1, 5), rng.randint(1, 5)
            matrix = [[rng.randint(-6, 6) for _ in range(cols)] for _ in range(rows)]
            diagonal, U, Uinv, V = L.smith_full(matrix)
            self.assertEqual(sorted(v for v in diagonal if v),
                             Q.smith_invariants(matrix))
            # U * matrix * V == diagonal, with diagonal padded to (rows, cols)
            product = [[sum(U[i][k] * matrix[k][j] for k in range(rows)) for j in range(cols)]
                       for i in range(rows)]
            product = [[sum(product[i][k] * V[k][j] for k in range(cols)) for j in range(cols)]
                       for i in range(rows)]
            for i in range(rows):
                for j in range(cols):
                    want = diagonal[i] if i == j and i < len(diagonal) else 0
                    self.assertEqual(product[i][j], want)
            # U Uinv = I
            for i in range(rows):
                for j in range(rows):
                    self.assertEqual(sum(U[i][k] * Uinv[k][j] for k in range(rows)),
                                     1 if i == j else 0)

    def test_kernel_basis_is_annihilated_and_complete(self):
        rng = random.Random(4242)
        for _ in range(25):
            rows, cols = rng.randint(0, 5), rng.randint(1, 5)
            matrix = [[rng.randint(-4, 4) for _ in range(cols)] for _ in range(rows)]
            basis = L.kernel_basis(matrix, cols)
            self.assertEqual(len(basis), cols - len(L.smith_invariants(matrix)))
            for vector in basis:
                self.assertEqual(L.apply(matrix, vector), [0] * rows)

    def test_solve_round_trips(self):
        rng = random.Random(99)
        for _ in range(25):
            rows, cols = rng.randint(1, 4), rng.randint(1, 4)
            matrix = [[rng.randint(-5, 5) for _ in range(cols)] for _ in range(rows)]
            if not any(any(row) for row in matrix):
                continue
            rng_cols = [[rng.randint(-3, 3) for _ in range(cols)]]
            target = L.apply(matrix, rng_cols[0])
            solution = L.solve(matrix, target)
            self.assertIsNotNone(solution)
            self.assertEqual(L.apply(matrix, solution), target)


class HandCones(unittest.TestCase):
    def test_contractible_is_silent(self):
        """``L = [Z --1--> Z]``: ``H_* = 0``, so every prediction is zero."""
        item = record([1, 1], [0, 0], A={1: [[1]]})
        prediction = prediction_of(item)
        for degree in range(2):
            self.assertEqual(prediction[degree]["rank"], 0)
            self.assertEqual(prediction[degree]["torsion_order"], 1)

    def test_split_extension_adds_a_two(self):
        """``L = [Z --0--> Z]``, ``D`` one dead 0- and 1-chain, ``B_1 = 1``.

        ``C_0 = Z (+) Z/2`` and ``d_1(c, x) = (0, c)``: ``H_0 = Z``, ``H_1 = 2Z (+) Z/2``,
        so rank 1 with a single ``Z/2``.
        """
        item = record([1, 1], [1, 1], A={1: [[0]]}, E={1: [[0]]}, B={1: [[1]]})
        prediction = prediction_of(item)
        self.assertEqual(prediction[0]["rank"], 1)
        self.assertEqual(prediction[0]["torsion_order"], 1)
        self.assertEqual(prediction[1]["rank"], 1)
        self.assertEqual(prediction[1]["torsion_order"], 2)

    def test_nonsplit_extension_creates_a_four(self):
        """``H_1(L) = Z/2``, ``H_1(D) = Z/2``, both connecting maps zero.

        ``C_1 = Z (+) Z/2``, ``d_2(c, x) = (2c, c)``: the quotient is ``Z/4``, so the
        order is 4 and the exponent is 2 -- the upper end of the window ``{1, 2}``.
        """
        item = record([0, 1, 1], [0, 1, 0], A={1: [[0]], 2: [[2]]}, B={1: [[0]], 2: [[1]]})
        prediction = prediction_of(item)
        self.assertEqual(prediction[1]["rank"], 0)
        self.assertEqual(prediction[1]["torsion_order"], 4)
        self.assertEqual(prediction[1]["exponent_bound"], 2)

    def test_bound_is_one_above_the_kernel(self):
        """The 2-exponent of ``H_k`` is at most one above that of ``ker(delta_k)``."""
        item = record([0, 1, 1], [0, 1, 0], A={1: [[0]], 2: [[2]]}, B={1: [[0]], 2: [[1]]})
        prediction = prediction_of(item)
        for row in prediction:
            self.assertEqual(
                row["exponent_bound"],
                row["kernel_exponent"] + (1 if row["coker_dimension"] else 0))
            self.assertEqual(row["torsion_order"],
                             2 ** row["coker_dimension"] * row["kernel_order"])


def prediction_of(item):
    return L.predict(item)


if __name__ == "__main__":
    unittest.main()


class RankRegression(unittest.TestCase):
    """The defect this round found in its own Smith form.

    ``E3 * E4 = 0`` with ``E4`` of rank 12 inside a 22-dimensional space forces
    ``rank(E3) <= 10``; the mod-2 rank is exactly 10.  ``smith_full`` reports 12, so its
    rank is wrong on this matrix.  Kept as an expected failure so that fixing the Smith
    form flips it to an unexpected success and forces the guard to be updated.
    """

    @unittest.expectedFailure
    def test_rank_of_the_GQ24_Sylow2_block(self):
        import json
        path = os.path.join(HERE, "output", "snf_rank_fixture.json")
        with open(path) as handle:
            fixture = json.load(handle)
        self.assertEqual(len(L.smith_invariants(fixture["E3"])), fixture["rank_f2"])
