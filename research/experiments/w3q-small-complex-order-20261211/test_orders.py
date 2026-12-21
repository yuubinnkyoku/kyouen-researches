"""Controls for round 96's order formula.

Each control is a hand-built complex in the same record shape the boards produce, with
``C_H,k = Z^live_k (+) (Z/2)^dead_k`` and blocks ``[[A,0],[B,E]]``, and an answer computed
by hand from the definition ``H_k = ker d_k / im d_(k+1)``.  The controls are chosen so
that each term of

    v_2 |tor H_k(C_H)| = Omega_k - r_k + c_k

does work in at least one of them, and so that the last one *fails* for round 95's
factor-count version ``t_k - rank delta_k + c_k``.
"""

import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import orders as R  # noqa: E402


def sparse(matrix):
    """Column list of ``{row: value}`` from a dense matrix, dropping zeros."""
    if not matrix:
        return []
    rows = len(matrix)
    cols = len(matrix[0]) if rows else 0
    out = []
    for column in range(cols):
        entry = {}
        for row in range(rows):
            if matrix[row][column]:
                entry[row] = matrix[row][column]
        out.append(entry)
    return out


def record(live, dead, a=None, b=None, e=None):
    a, b, e = a or {}, b or {}, e or {}
    return {"live_counts": list(live), "dead_counts": list(dead),
            "A": {k: sparse(v) for k, v in a.items()},
            "B": {k: sparse(v) for k, v in b.items()},
            "E": {k: sparse(v) for k, v in e.items()}}


def degree(report, k):
    return report["degrees"][k]


class SingleDegree(unittest.TestCase):
    """Degree 2 of four complexes that differ only in ``A_3`` and ``B_2``."""

    def build(self, a3, b2):
        return record([1, 0, 2, 2], [0, 1, 0, 0],
                      a={3: a3}, b={2: b2})

    def test_z12_with_delta_killing_the_two_part(self):
        # H_2(L) = Z^2 / A_3 = Z/12; delta_2 is nonzero on the generator, so r = 1 and
        # the surviving torsion is the odd part together with coker delta_3 = 0.
        # Directly: ker d_2 = {x_1 + x_2 even} and H_2(C_H) = ker d_2 / A_3 Z^2 = Z/6.
        report = R.analyse(self.build([[-4, -1], [0, -3]], [[1, 1]]))
        row = degree(report, 2)
        self.assertEqual((row["omega"], row["even_factors"], row["exponent_excess"]),
                         (2, 1, 1))
        self.assertEqual((row["rank_delta"], row["r"], row["coker_dim"]), (1, 1, 0))
        self.assertEqual(row["predicted"], 1)

    def test_z12_with_zero_connecting_map(self):
        # Same L, but B_2 = 0 leaves H_2(C_H) = Z/12, whose 2-valuation is 2.
        report = R.analyse(self.build([[-4, -1], [0, -3]], [[0, 0]]))
        row = degree(report, 2)
        self.assertEqual(row["r"], 0)
        self.assertEqual(row["predicted"], 2)

    def test_elementary_torsion_is_the_case_round_95_covered(self):
        # H_2(L) = (Z/2)^2, delta_2 kills one summand: (2 - 1) + 0 = 1 = v_2(Z/2).
        report = R.analyse(self.build([[2, 0], [0, 2]], [[1, 0]]))
        row = degree(report, 2)
        self.assertEqual((row["omega"], row["even_factors"], row["exponent_excess"]),
                         (2, 2, 0))
        self.assertEqual(row["predicted"], 1)
        # and here the factor count happens to be right
        self.assertEqual(row["even_factors"] - row["rank_delta"] + row["coker_dim"], 1)

    def test_z4_separates_the_two_formulas(self):
        # H_2(L) = Z/4, delta_2 = 0: the order is 2^2, but the factor count says 2^1.
        report = R.analyse(self.build([[4, 0], [0, 1]], [[0, 0]]))
        row = degree(report, 2)
        self.assertEqual((row["omega"], row["even_factors"]), (2, 1))
        self.assertEqual(row["predicted"], 2)
        round95 = row["even_factors"] - row["rank_delta"] + row["coker_dim"]
        self.assertEqual(round95, 1)
        self.assertNotEqual(round95, row["predicted"])


class CokerTerm(unittest.TestCase):
    """A complex whose ``D`` carries one class, so the cokernel term is 1."""

    def test_dead_class_lands_in_degree_two(self):
        # C_2 = Z (+) Z/2 with d_2 = 0 and d_3 = 0, so H_2(C_H) = Z (+) Z/2.
        # L: live = [1, 0, 1, 1] with A_3 = [[0]], so H_2(L) = Z and Omega = 0.
        # D: dead = [0, 1, 1, 0] with E_2 = E_3 = 0, so dim H_2(D) = 1.
        built = record([1, 0, 1, 1], [0, 1, 1, 0],
                       a={3: [[0]]}, b={2: [[0]], 3: [[0]]})
        report = R.analyse(built)
        row = degree(report, 2)
        self.assertEqual((row["omega"], row["r"], row["coker_dim"]), (0, 0, 1))
        self.assertEqual(row["predicted"], 1)


class Invariants(unittest.TestCase):
    """Structural identities that must hold on any record."""

    def test_omega_bounds_the_factor_count(self):
        built = record([1, 0, 2, 2], [0, 1, 0, 0], a={3: [[-4, -1], [0, -3]]},
                       b={2: [[1, 1]]})
        for row in R.analyse(built)["degrees"]:
            self.assertGreaterEqual(row["omega"], row["even_factors"])
            self.assertGreaterEqual(row["omega"], row["r"])
            self.assertGreaterEqual(row["rank_delta"], row["r"])
            self.assertGreaterEqual(row["coker_dim"], 0)

    def test_betti_number_agrees_with_the_live_counts(self):
        built = record([1, 0, 2, 2], [0, 1, 0, 0], a={3: [[-4, -1], [0, -3]]})
        report = R.analyse(built)
        # beta_2 = live_2 - rank A_2 - rank A_3 = 2 - 0 - 2 = 0
        self.assertEqual(degree(report, 2)["beta"], 0)
        # beta_3 = live_3 - rank A_3 - rank A_4 = 2 - 2 - 0 = 0
        self.assertEqual(degree(report, 3)["beta"], 0)

    def test_zero_row_block_keeps_its_columns(self):
        # A_2 has no rows but two columns, so ker A_2 = Z^2.  With A_3 = 0 the answer is
        # beta_2 = 2; a block that lost its width would report 0, which is the defect
        # round 93 recorded for exactly this shape.
        built = record([1, 0, 2, 2], [0, 1, 0, 0], a={3: [[0, 0], [0, 0]]})
        self.assertEqual(degree(R.analyse(built), 2)["beta"], 2)
        kept = record([1, 0, 2, 2], [0, 1, 0, 0], a={3: [[1, 0], [0, 1]]})
        self.assertEqual(degree(R.analyse(kept), 2)["beta"], 0)


if __name__ == "__main__":
    unittest.main()
