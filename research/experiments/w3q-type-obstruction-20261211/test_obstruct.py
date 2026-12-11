"""Controls for round 94.  Every claim in the artifact has a hand-checkable witness here.

The important ones are the two-complex witnesses for Theorem A and the synthetic pair for
the splitting system: one record that splits and one that cannot, both small enough to
verify by computing the homology directly.
"""

import unittest

import obstruct as O


def record(live, dead, a=None, b=None, e=None, c=None):
    """A record in the shape round 91's builder produces: sparse columns, live-then-dead."""
    return {
        "live_counts": live,
        "dead_counts": dead,
        "A": a or {},
        "B": b or {},
        "E": e or {},
        "C": c or {},
    }


class TwoPrimaryTest(unittest.TestCase):
    def test_powers(self):
        self.assertFalse(O.is_power_of_two(1))
        self.assertFalse(O.is_power_of_two(12))
        self.assertTrue(O.is_power_of_two(2))
        self.assertTrue(O.is_power_of_two(1024))

    def test_exponent_is_exact(self):
        self.assertEqual(O.two_exponent(2), 1)
        self.assertEqual(O.two_exponent(4), 2)
        self.assertEqual(O.two_exponent(2 ** 17), 17)

    def test_counts_ignore_odd(self):
        self.assertEqual(O.two_part([2, 4, 4]), [1, 2, 2])
        self.assertEqual(O.two_part([18]), [])
        self.assertEqual(O.summand_count([18]), 0)
        self.assertEqual(O.summand_count([2, 9, 4]), 2)

    def test_elementary(self):
        self.assertTrue(O.elementary([2, 2, 2]))
        self.assertTrue(O.elementary([18]))
        self.assertTrue(O.elementary([]))
        self.assertFalse(O.elementary([2, 4]))

    def test_four_count(self):
        self.assertEqual(O.four_count([2, 4, 4]), 2)
        self.assertEqual(O.four_count([2, 2, 2]), 0)


class UniversalCoefficientTest(unittest.TestCase):
    def test_free_complex_where_the_formula_holds(self):
        # C = [Z --2--> Z]: H_1 = 0, H_0 = Z/2, and dim H_k(C; F_2) = 1 in degrees 1 and 0
        self.assertEqual(O.uct_prediction(0, [], [2]), 1)
        self.assertEqual(O.uct_prediction(0, [2], []), 1)

    def test_non_free_complex_where_it_fails(self):
        # C = [Z/2 --0--> Z/2]: H_1 = H_0 = Z/2, so the formula would predict 2 in degree 1,
        # while the honest mod-2 complex has H_1(C; F_2) = F_2 of dimension 1
        self.assertEqual(O.uct_prediction(0, [2], [2]), 2)
        self.assertEqual(O.uct_prediction(0, [], [2]), 1)

    def test_rank_contributes(self):
        self.assertEqual(O.uct_prediction(3, [], []), 3)


class SolveTest(unittest.TestCase):
    def test_inconsistent(self):
        # bit 0 is the right-hand side, so a lone 0b1 says 0 = 1
        self.assertFalse(O.solve_f2([0b1], 1)["consistent"])

    def test_consistent(self):
        answer = O.solve_f2([0b11], 1)
        self.assertTrue(answer["consistent"])
        self.assertEqual(answer["rank"], 1)

    def test_empty_system(self):
        answer = O.solve_f2([], 4)
        self.assertTrue(answer["consistent"])
        self.assertEqual(answer["rank"], 0)

    def test_rank_of_two_independent_rows(self):
        # unknowns = 2, so x0 is bit 1 and x1 is bit 2;  x0 + x1 = 0 and x1 = 1
        self.assertEqual(O.solve_f2([0b110, 0b101], 2)["rank"], 2)

    def test_bit_beyond_the_right_hand_side_is_refused(self):
        with self.assertRaises(ValueError):
            O.solve_f2([1 << 5], 2)


class SplittingTest(unittest.TestCase):
    def test_a_direct_sum_splits(self):
        # L = [Z --2--> Z], D_1 = Z/2 with no bridge and no dead differential
        split = record([1, 1], [0, 1], a={1: [{0: 2}]}, b={1: [{}]}, e={1: [{}]})
        verdict, data = O.splits_as_complex(split, 100)
        self.assertEqual(verdict, "split")
        self.assertTrue(data["consistent"])

    def test_a_forced_bridge_cannot_split(self):
        # L = [Z --2--> Z] and D_0 = Z/2, with the honest reduction as the bridge:
        # the section needs E_1 tau_1 = tau_0 A_1 - B_1, which reads 0 = 1 over F_2
        stuck = record([1, 1], [1, 1], a={1: [{0: 2}]}, b={1: [{0: 1}]},
                       e={1: [{0: 0}]}, c={1: [{}]})
        verdict, data = O.splits_as_complex(stuck, 100)
        self.assertEqual(verdict, "not_split")
        self.assertFalse(data["consistent"])

    def test_budget_is_reported_not_silently_exceeded(self):
        wide = record([3, 3], [3, 3], a={1: [{0: 0}, {1: 0}, {2: 0}]})
        verdict, data = O.splits_as_complex(wide, 2)
        self.assertEqual(verdict, "over")
        self.assertEqual(data["unknowns"], 18)


class TheoremBTest(unittest.TestCase):
    def test_extension_created_requires_an_elementary_kernel(self):
        entry = {"four_count": 2, "live_factors": [2, 2, 2]}
        self.assertTrue(O.extension_created(entry))
        self.assertFalse(O.inherited_four(entry))

    def test_inherited_requires_order_four_below(self):
        entry = {"four_count": 1, "live_factors": [2, 4]}
        self.assertFalse(O.extension_created(entry))
        self.assertTrue(O.inherited_four(entry))

    def test_no_order_four_is_neither(self):
        entry = {"four_count": 0, "live_factors": [2, 4]}
        self.assertFalse(O.extension_created(entry))
        self.assertFalse(O.inherited_four(entry))


class CensusTest(unittest.TestCase):
    def test_deviation_is_signed(self):
        entry = O.degree_census(3, [3, 0, [2, 4, 4]], [2, 2, 2], 4, 2, 10)
        self.assertEqual(entry["predicted_f2"], 6)
        self.assertEqual(entry["deviation"], 4)

    def test_degree_is_recorded(self):
        entry = O.degree_census(7, [7, 1, []], [], 0, 0, 2)
        self.assertEqual(entry["degree"], 7)
        self.assertEqual(entry["deviation"], 1)

    def test_scope_splits_the_two_kinds_of_row(self):
        rows = [{"name": "a", "dead_degrees": [1]}, {"name": "b", "dead_degrees": []}]
        scope = O.obstruction_scope(rows)
        self.assertEqual(scope["with_chain_torsion"], ["a"])
        self.assertEqual(scope["free_rows"], ["b"])


if __name__ == "__main__":
    unittest.main()
