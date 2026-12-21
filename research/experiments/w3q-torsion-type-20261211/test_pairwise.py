"""Controls for round 97's degree-wise type computation.

Every case has a type that can be read off by hand.  Three groups matter.

* ``DeadSummands``: the modulus cases.  The first version of this round *lifted* the ``Z/2``
  summands to free ones; ``C_0 = Z/2`` alone refutes that, since ``Z`` has a free class and
  ``Z/2`` does not.
* ``Locality``: the window carries exactly the differentials ``H_k`` reads.
* ``Shadow``: what reduction mod 2 cannot see, which is why the type needs its own
  computation.
"""

import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
EXPERIMENTS = os.path.dirname(HERE)
for extra in ("w3q-type-obstruction-20261211", "w3q-small-complex-order-20261211",
              "w3q-coinvariant-integral-20261211"):
    sys.path.insert(0, os.path.join(EXPERIMENTS, extra))

import pairwise as P  # noqa: E402


def record(live, dead, differentials):
    """A record in the round-88 block format from dense ``d_k`` matrices.

    ``differentials[k]`` is ``d_k`` with rows ``(live_(k-1), dead_(k-1))`` and columns
    ``(live_k, dead_k)``, i.e. ``[[A, C], [B, E]]``.
    """
    out = {"live_counts": list(live), "dead_counts": list(dead),
           "A": {}, "B": {}, "C": {}, "E": {}}
    for k, matrix in differentials.items():
        rows_live = live[k - 1]
        cols_live = live[k]
        a, c, b, e = [], [], [], []
        for j in range(cols_live):
            a.append({i: matrix[i][j] for i in range(rows_live) if matrix[i][j]})
            b.append({i: matrix[rows_live + i][j]
                      for i in range(dead[k - 1]) if matrix[rows_live + i][j]})
        for j in range(dead[k]):
            c.append({i: matrix[i][cols_live + j]
                      for i in range(rows_live) if matrix[i][cols_live + j]})
            e.append({i: matrix[rows_live + i][cols_live + j]
                      for i in range(dead[k - 1]) if matrix[rows_live + i][cols_live + j]})
        out["A"][k], out["B"][k], out["C"][k], out["E"][k] = a, b, c, e
    return out


def free_record(differentials):
    """A record with no dead summands, from ``{1: d_1, 2: d_2, ...}``."""
    degrees = max(differentials) + 1 if differentials else 1
    live = [0] * degrees
    if 1 in differentials:
        live[0] = len(differentials[1])
    for k, matrix in differentials.items():
        live[k] = len(matrix[0]) if matrix and matrix[0] else 0
    return record(live, [0] * degrees, differentials)


class BasicTypes(unittest.TestCase):
    def test_z_mod_2(self):
        self.assertEqual(P.degree_type(free_record({1: [[2]]}), 0), ([2], 0))

    def test_z_mod_4(self):
        # The smallest type reduction mod 2 cannot see.
        self.assertEqual(P.degree_type(free_record({1: [[4]]}), 0), ([4], 0))

    def test_square_of_two(self):
        self.assertEqual(P.degree_type(free_record({1: [[2, 0], [0, 2]]}), 0), ([2, 2], 0))

    def test_mixed(self):
        self.assertEqual(P.degree_type(free_record({1: [[2, 0], [0, 4]]}), 0), ([2, 4], 0))

    def test_odd_type(self):
        # Round 96's formula is 2-primary only; the same Smith form gives Z/9.
        self.assertEqual(P.degree_type(free_record({1: [[3, 0], [0, 9]]}), 0), ([3, 9], 0))

    def test_free_part(self):
        finished = free_record({1: [[2, 0], [0, 0]]})
        self.assertEqual(P.degree_type(finished, 0), ([2], 1))
        self.assertEqual(P.degree_type(finished, 1), ([], 1))

    def test_free_alone(self):
        plain = {"live_counts": [1], "dead_counts": [0], "A": {}, "B": {}, "C": {}, "E": {}}
        self.assertEqual(P.degree_type(plain, 0), ([], 1))

    def test_two_degree_complex(self):
        # d_1 = [[2, 0], [0, 0]], d_2 = [[0], [1]] is a complex: the image of d_2 is the
        # second coordinate, which d_1 kills.  H_0 = Z/2 (+) Z, H_1 = 0, H_2 = 0.
        complex_two = free_record({1: [[2, 0], [0, 0]], 2: [[0], [1]]})
        self.assertEqual(P.degree_type(complex_two, 0), ([2], 1))
        self.assertEqual(P.degree_type(complex_two, 1), ([], 0))
        self.assertEqual(P.degree_type(complex_two, 2), ([], 0))

    def test_cone_is_not_the_quotient(self):
        # A = Z --2--> Z inside B = Z --0--> Z, both free, with the inclusion the identity
        # on the common Z.  The quotient has H_0 = coker(2) = Z/2.  The cone of the
        # inclusion has d_1 = [d_B | i] = [[0, 1]], so H_0 = Z / Z = 0: a free thickening by
        # the cone answers a different question, which is why the modulus engine is kept.
        # Round 98 audit, defect 4: the previous version of this test compared [[0],[0]]
        # with itself and built no cone at all.
        self.assertEqual(P.degree_type(free_record({1: [[2]]}), 0), ([2], 0))
        cone = free_record({1: [[0, 1]]})
        self.assertEqual(P.degree_type(cone, 0), ([], 0))


class DeadSummands(unittest.TestCase):
    def test_dead_alone(self):
        # C_0 = Z/2 with no differentials.  The lifted model gives Z here.
        self.assertEqual(P.degree_type(record([0], [1], {}), 0), ([2], 0))

    def test_dead_identity(self):
        self.assertEqual(P.degree_type(record([0, 0], [1, 1], {1: [[1]]}), 0), ([], 0))
        self.assertEqual(P.degree_type(record([0, 0], [1, 1], {1: [[1]]}), 1), ([], 0))

    def test_dead_zero_map(self):
        zeros = record([0, 0], [1, 1], {1: [[0]]})
        self.assertEqual(P.degree_type(zeros, 0), ([2], 0))
        self.assertEqual(P.degree_type(zeros, 1), ([2], 0))

    def test_two_in_a_dead_target_is_zero(self):
        # C_1 = Z -> C_0 = Z/2 by 1 is onto, so H_0 = 0 and H_1 = 2Z, free.  By 2 the map
        # is zero: H_0 = Z/2 and H_1 = Z.
        onto = record([0, 1], [1, 0], {1: [[1]]})
        self.assertEqual(P.degree_type(onto, 0), ([], 0))
        self.assertEqual(P.degree_type(onto, 1), ([], 1))
        doubled = record([0, 1], [1, 0], {1: [[2]]})
        self.assertEqual(P.degree_type(doubled, 0), ([2], 0))
        self.assertEqual(P.degree_type(doubled, 1), ([], 1))

    def test_dead_under_a_live_target(self):
        # C_1 = Z/2 sits over C_0 = Z with d_1 = 0: H_0 = Z and H_1 = Z/2.
        sits = record([1, 0], [0, 1], {1: [[0]]})
        self.assertEqual(P.degree_type(sits, 0), ([], 1))
        self.assertEqual(P.degree_type(sits, 1), ([2], 0))

    def test_dead_modulus_is_two_not_one(self):
        # 2 . e = 0 in a dead coordinate: the map C_1 = Z -> C_0 = Z/2 that kills the
        # generator is 2, not 1.  With 1 the class dies, with 0 it survives as Z/2.
        killed = record([0, 1], [1, 0], {1: [[2]]})
        self.assertEqual(P.degree_type(killed, 0), ([2], 0))
        self.assertEqual(P.degree_type(killed, 1), ([], 1))


class Locality(unittest.TestCase):
    def test_h_k_ignores_degrees_above_k_plus_one(self):
        base = free_record({1: [[2]], 2: [[0]], 3: [[0]]})
        extended = free_record({1: [[2]], 2: [[0]], 3: [[2]]})
        self.assertEqual(P.degree_type(base, 0), ([2], 0))
        self.assertEqual(P.degree_type(base, 1), P.degree_type(extended, 1))
        self.assertNotEqual(P.degree_type(base, 2), P.degree_type(extended, 2))

    def test_window_is_smaller_than_the_complex(self):
        wide = free_record({1: [[2, 0], [0, 2]], 2: [[2, 0], [0, 2]],
                            3: [[2, 0], [0, 2]], 4: [[2, 0], [0, 2]]})
        for k in range(5):
            self.assertLessEqual(len(P.window(wide, k)["live_counts"]), 3)
        self.assertEqual(P.window(wide, 2)["live_counts"], [2, 2, 2])
        self.assertEqual(P.window(wide, 0)["live_counts"], [2, 2])

    def test_window_keeps_the_differentials_h_k_reads(self):
        wide = free_record({1: [[2, 0], [0, 2]], 2: [[2, 0], [0, 2]],
                            3: [[2, 0], [0, 2]], 4: [[2, 0], [0, 2]]})
        self.assertEqual(sorted(P.window(wide, 2)["A"]), [1, 2])
        top = free_record({1: [[2]], 2: [[0]], 3: [[2]]})
        # k = 3 is the last degree: the window holds d_3 and no d_4, so one entry.
        self.assertEqual(sorted(P.window(top, 3)["A"]), [1])


class Shadow(unittest.TestCase):
    def test_shadow_does_not_separate(self):
        eight = P.degree_type(free_record({1: [[8, 0], [0, 2]]}), 0)[0]
        fours = P.degree_type(free_record({1: [[4, 0], [0, 4]]}), 0)[0]
        self.assertEqual(eight, [2, 8])
        self.assertEqual(fours, [4, 4])
        self.assertEqual(P.shadow(eight), (2, 4))
        self.assertEqual(P.shadow(fours), (2, 4))

    def test_split_formula_witness(self):
        # ker(delta) = (Z/2)^3 and c = 2 gives (Z/2)^5 from the split formula; the exact
        # group is Z/2 (+) (Z/4)^2.  Same order, three factors instead of five.
        predicted = [2, 2, 2, 2, 2]
        actual = [2, 4, 4]
        self.assertTrue(P.elementary(predicted))
        self.assertFalse(P.elementary(actual))
        self.assertEqual(P.shadow(actual), (3, 5))
        self.assertEqual(P.shadow(predicted)[1], P.shadow(actual)[1])

    def test_helpers(self):
        self.assertEqual(P.two_part([6, 10]), [2, 2])
        self.assertEqual(P.two_part([4, 3, 12]), [4, 4])
        self.assertEqual(P.two_part([]), [])
        self.assertTrue(P.elementary([]))
        self.assertTrue(P.elementary([2, 2]))
        self.assertFalse(P.elementary([2, 4]))
        self.assertEqual(P.shadow([4]), (1, 2))
        self.assertEqual(P.odd_multiplicities([3, 9]), {3: 2})
        self.assertEqual(P.odd_multiplicities([2, 6]), {3: 1})
        self.assertTrue(P.type_summary([3, 9])["repeated_odd"])
        self.assertFalse(P.type_summary([3, 5])["repeated_odd"])


if __name__ == "__main__":
    unittest.main()
