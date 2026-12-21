"""Controls for round 95.  Every one of them can fail."""

import os
import random
import unittest

import connecting as C


def record(live, dead, a=None, b=None, c=None, e=None):
    """A block record from explicit matrices, indexed by degree as ``{k: [[...]]}``."""
    def columns(matrix):
        if matrix is None:
            return {}
        out = {}
        for k, rows in matrix.items():
            width = len(rows[0]) if rows else 0
            out[k] = [{r: rows[r][j] for r in range(len(rows)) if rows[r][j]}
                      for j in range(width)]
        return out
    declared = 0
    for rows in (c or {}).values():
        declared += sum(1 for row in rows for value in row if value)
    return {"live_counts": live, "dead_counts": dead,
            "A": columns(a), "B": columns(b), "C": columns(c), "E": columns(e),
            "dead_to_live": declared}


class RankTests(unittest.TestCase):
    def test_empty_is_zero(self):
        self.assertEqual(C.f2_rank([], 0), 0)

    def test_against_dense(self):
        random.seed(95)
        for _ in range(200):
            rows = random.randint(1, 5)
            width = random.randint(1, 5)
            columns = [{r: 1 for r in range(rows) if random.getrandbits(1)}
                       for _ in range(width)]
            dense = [[0] * width for _ in range(rows)]
            for j, column in enumerate(columns):
                for r in column:
                    dense[r][j] = 1
            self.assertEqual(C.f2_rank(columns, rows), C.f2_matrix_rank(dense, width))

    def test_dependent_columns(self):
        self.assertEqual(C.f2_rank([{0: 1}, {0: 1}], 1), 1)
        self.assertEqual(C.f2_rank([{0: 1}, {1: 1}], 2), 2)


class TwoPartTests(unittest.TestCase):
    def test_composite_factors_are_not_dropped(self):
        # round 94's audit found the extraction kept only exact powers of two, so a Z/12
        # contributed nothing and "elementary" was then true of a group with order 4 in it
        self.assertEqual(C.two_part([12]), 2)
        self.assertEqual(C.two_part([18]), 1)
        self.assertEqual(C.two_part([2, 4, 4]), 5)  # 1 + 2 + 2
        self.assertEqual(C.two_part([3, 5, 7]), 0)
        self.assertEqual(C.two_part([]), 0)


class HandWorkedTests(unittest.TestCase):
    """A two-term complex whose homology is known by hand.

    ``C_H`` has ``Z`` in degree 0 and ``Z (+) Z/2`` in degree 1, with
    ``d_1 = [[2], [1]]``: the live generator of degree 1 maps to ``2`` in degree 0 and to
    ``1`` in the dead coordinate, and the dead generator of degree 1 has zero boundary.
    Then ``H_0 = Z/2`` and ``H_1 = Z/2``, so both degrees carry one 2.
    """

    def setUp(self):
        self.rec = record([1, 1], [0, 1],
                          a={1: [[2]]}, b={1: [[1]]}, c={}, e={1: [[0]]})

    def test_blocks(self):
        a, b, e = C.blocks(self.rec, 1)
        self.assertEqual(a, [{0: 2}])
        self.assertEqual(b, [{0: 1}])
        self.assertEqual(e, [{}])
        self.assertEqual(C.dead_to_live(self.rec), 0)

    def test_snake(self):
        report = C.analyse(self.rec)
        rows = {row["degree"]: row for row in report["degrees"]}
        # H_0(L) = Z/2 so t_0 = 1 and beta_0 = 0; H_1(L) = 0
        self.assertEqual(rows[0]["even_torsion"], 1)
        self.assertEqual(rows[0]["beta"], 0)
        self.assertEqual(rows[1]["even_torsion"], 0)
        # H_0(C_H) = Z/2 comes from the kernel side, H_1(C_H) = Z/2 from the cokernel side
        self.assertEqual(rows[0]["kernel_min"] + rows[0]["coker_dim"], 1)
        self.assertEqual(rows[1]["kernel_min"] + rows[1]["coker_dim"], 1)

    def test_containment_identity(self):
        self.assertEqual(C.analyse(self.rec)["containment_violations"], 0)


class StructureTests(unittest.TestCase):
    def test_no_dead_orbits_means_no_lift_defect(self):
        rec = record([1, 2], [0, 0], a={1: [[1, 1]]})
        self.assertEqual(C.analyse(rec)["cone_square"], 0)
        self.assertEqual(C.analyse(rec)["dead_to_live"], 0)

    def test_the_published_lift_defect_is_nonzero(self):
        # the 12-of-16 count comes from the boards, not from a synthetic record: a synthetic
        # dead-only chain is not a C_H from any of them and its coker dimension can go
        # negative, which is why the control is the artifact instead
        import json, os
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "output", "connecting.json")
        if not os.path.exists(path):
            self.skipTest("run.py has not produced output/connecting.json yet")
        with open(path) as handle:
            data = json.load(handle)
        rows = [row for board in data["boards"].values()
                for side in board["sides"].values() for row in side]
        self.assertEqual(len(rows), 16)
        self.assertEqual(sum(1 for row in rows if row["cone_square"]), 12)

    def test_nonzero_dead_to_live_block_is_reported(self):
        rec = record([1, 1], [0, 1], a={1: [[0]]}, c={1: [[1]]})
        self.assertEqual(C.dead_to_live(rec), 1)


if __name__ == "__main__":
    unittest.main()
