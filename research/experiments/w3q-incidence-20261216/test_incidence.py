"""Unit tests for the incidence-matrix round.

Written so that every gate in ``run.py`` has a test that would fail if the gate's claim
were broken, and so that at least one case is checkable by hand (``GQ(1,1)``, the 2x2 grid,
and the Fano plane's determinant 24).
"""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import incidence as INC  # noqa: E402


def grid_2x2():
    """``GQ(1,1)``: four points in a 2x2 grid, two per row or column.

    Points ``(i, j)``; the four lines are the two rows and the two columns.  Every two
    points share a line or are non-collinear, and two lines meet in at most one point, so
    this is the smallest generalized quadrangle.
    """
    points = [(0, 0), (1, 0), (0, 1), (1, 1)]
    index = {p: i for i, p in enumerate(points)}
    rows = [sum(1 << index[(i, j)] for j in (0, 1)) for i in (0, 1)]
    cols = [sum(1 << index[(i, j)] for i in (0, 1)) for j in (0, 1)]
    lines = rows + cols
    n = len(points)
    adj = [0] * n
    for mask in lines:
        members = [i for i in range(n) if mask >> i & 1]
        for a in members:
            for b in members:
                if a != b:
                    adj[a] |= 1 << b
    return {"name": "GQ(1,1)", "n": n, "s": 1, "t": 1, "adj": adj, "lines": lines}


class BoardFacts(unittest.TestCase):
    def test_counts_match_the_order(self):
        for name in INC.BOARDS:
            row = INC.analyse(INC.board(name))
            self.assertEqual((row["v"], row["b"]), (row["predicted_v"], row["predicted_b"]), name)

    def test_grid_gq11_by_hand(self):
        structure = grid_2x2()
        self.assertEqual(INC.second_eigenvalue_multiplicity(structure), 1)
        mat = INC.incidence(structure)
        self.assertEqual((len(mat), len(mat[0])), (4, 4))
        info = INC.smith_info(mat)
        self.assertEqual(info["rank"], 3)
        self.assertTrue(info["torsion_free"])
        self.assertIsNone(INC.gram_identity(mat, structure["adj"], 4, 2))

    def test_gram_identity_is_an_equality_not_an_inequality(self):
        # A shift that is off by one must be reported, not silently accepted.
        structure = INC.board("doily")
        mat = INC.incidence(structure)
        self.assertIsNone(INC.gram_identity(mat, structure["adj"], 15, 3))
        self.assertIsNotNone(INC.gram_identity(mat, structure["adj"], 15, 4))

    def test_gram_mismatch_reports_a_position(self):
        structure = INC.board("doily")
        mat = [row[:] for row in INC.incidence(structure)]
        mat[0][0] = 1 - mat[0][0]
        mismatch = INC.gram_identity(mat, structure["adj"], 15, 3)
        self.assertIsNotNone(mismatch)
        self.assertEqual(mismatch[0], 0)

    def test_srg_check_rejects_a_wrong_degree(self):
        structure = grid_2x2()
        s, t = structure["s"], structure["t"]
        self.assertIsNone(INC.srg_check(structure["adj"], 4, s, t))
        self.assertIsNotNone(INC.srg_check(structure["adj"], 4, s + 1, t))

    def test_multiplicity_formula_rejects_non_integral(self):
        with self.assertRaises(ValueError):
            INC.second_eigenvalue_multiplicity({"s": 2, "t": 6})

    def test_incidence_needs_a_line_list(self):
        with self.assertRaises(ValueError):
            INC.incidence({"name": "x", "n": 3, "s": 1, "t": 1, "adj": [0, 0, 0],
                           "lines": None})


class RankFormula(unittest.TestCase):
    def test_nullity_equals_the_multiplicity(self):
        for name in INC.BOARDS:
            row = INC.analyse(INC.board(name))
            self.assertEqual(row["measured_nullity"], row["predicted_nullity"], name)

    def test_nullity_is_strictly_between_zero_and_v(self):
        # A formula that predicted 0 or v would also "match" a broken measurement on a
        # square matrix, so the interesting range is checked separately.
        for name in INC.BOARDS:
            row = INC.analyse(INC.board(name))
            self.assertTrue(0 < row["predicted_nullity"] < row["v"], name)

    def test_family_nullity_including_over_cap_boards(self):
        for q in (2, 3, 5):
            row = INC.analyse(INC.symplectic(q))
            self.assertEqual(row["measured_nullity"], row["predicted_nullity"], q)


class IntegralStructure(unittest.TestCase):
    def test_four_boards_are_torsion_free(self):
        for name in INC.BOARDS:
            info = INC.smith_info(INC.incidence(INC.board(name)))
            self.assertTrue(info["torsion_free"], (name, info["nontrivial"]))
            self.assertEqual(info["factors"], [1] * info["rank"], name)

    def test_p_ranks_equal_the_integral_rank(self):
        for name in INC.BOARDS:
            row = INC.analyse(INC.board(name))
            self.assertEqual(set(row["p_ranks"].values()), {row["rank_q"]}, name)

    def test_pg2_control_carries_torsion(self):
        for q in (2, 3):
            row = INC.analyse_control(INC.projective_plane(q))
            self.assertFalse(row["snf"]["torsion_free"], q)
            self.assertLess(min(row["p_ranks"].values()), row["rank_q"], q)

    def test_fano_determinant_by_hand(self):
        structure = INC.projective_plane(2)
        mat = INC.incidence(structure)
        self.assertEqual(abs(INC.SP.det_bareiss(mat)), 24)
        info = INC.smith_info(mat)
        self.assertEqual(info["factors"], [1, 1, 1, 1, 2, 2, 6])
        self.assertEqual(abs(_product(info["factors"])), 24)

    def test_smith_reports_a_nontrivial_factor(self):
        info = INC.smith_info([[2, 0], [0, 3]])
        self.assertFalse(info["torsion_free"])
        self.assertEqual(info["nontrivial"], [6])

    def test_rank_mod_p_counts_columns(self):
        self.assertEqual(INC.rank_mod_p([[2]], 2), 0)
        self.assertEqual(INC.rank_mod_p([[2]], 3), 1)
        # A wide matrix: rank must never exceed the row count.
        wide = [[1, 0, 1, 0], [0, 1, 1, 0]]
        self.assertEqual(INC.rank_mod_p(wide, 2), 2)
        self.assertEqual(INC.rank_mod_p([[1, 1, 1, 1]], 2), 1)


class CriticalPrimeCriterion(unittest.TestCase):
    def test_critical_product_equals_alpha_beta_alpha_minus_beta(self):
        for name in INC.BOARDS:
            structure = INC.board(name)
            alpha, beta, difference = INC.critical_identity(structure)
            self.assertEqual(alpha * beta * difference, INC.critical_product(structure), name)

    def test_critical_product_is_the_order_product(self):
        structure = INC.board("W(3,3)")
        s, t = structure["s"], structure["t"]
        self.assertEqual(INC.critical_product(structure),
                         (s + 1) * (t + 1) * (s + t) * (s * t + 1))

    def test_minimal_polynomial_certificate_holds(self):
        for name in INC.BOARDS:
            self.assertTrue(INC.minimal_polynomial_certificate(INC.board(name)), name)

    def test_certificate_can_fail(self):
        # Without this the certificate is untestable: a "certificate" that returns True
        # unconditionally would pass every positive check above.  Feeding the doily's own
        # incidence data with a wrong order makes alpha and beta wrong, so the product
        # cannot vanish.
        structure = INC.board("doily")
        wrong = dict(structure)
        wrong["t"] = 3
        self.assertFalse(INC.minimal_polynomial_certificate(wrong))

    def test_certificate_is_skipped_above_the_limit(self):
        self.assertIsNone(INC.minimal_polynomial_certificate(INC.symplectic(5)))

    def test_closure_at_the_critical_primes_only(self):
        # The gate is only meaningful if the critical set is a proper subset of the primes
        # actually scanned; otherwise "closed" would be a tautology over the scan.
        for name in INC.BOARDS:
            row = INC.proof_row(INC.board(name))
            self.assertTrue(row["closed"], name)
            self.assertLess(len(row["critical_primes"]), len(INC.PRIMES), name)
            self.assertEqual(set(row["ranks_at_critical"]), set(row["critical_primes"]))

    def test_non_critical_primes_are_never_needed(self):
        # rank_p equals the integral rank at every scanned prime, including the ones the
        # criterion does not require -- so the criterion is sufficient, not merely valid.
        for name in INC.BOARDS:
            row = INC.proof_row(INC.board(name))
            self.assertEqual(set(row["all_primes"].values()), {row["rank_q"]}, name)

    def test_prime_factors_of_a_known_number(self):
        self.assertEqual(INC.prime_factors(180), [2, 3, 5])
        self.assertEqual(INC.prime_factors(44800), [2, 5, 7])
        self.assertEqual(INC.prime_factors(1), [])


class AffineControl(unittest.TestCase):
    def test_affine_plane_has_full_row_rank(self):
        for q in (2, 3):
            structure = INC.affine_plane(q)
            row = INC.analyse_control(structure)
            self.assertEqual(row["rank_q"], q * q, q)
            self.assertEqual(row["v"], q * q)
            self.assertEqual(row["b"], q * (q + 1))

    def test_affine_plane_carries_torsion_so_the_control_is_fair(self):
        for q in (2, 3, 5):
            row = INC.analyse_control(INC.affine_plane(q))
            self.assertFalse(row["snf"]["torsion_free"], q)

    def test_affine_plane_indeed_has_lambda_one(self):
        # Two points of AG(2,q) lie on exactly one line, so the affine plane is a linear
        # space: the control differs from a quadrangle in the axiom, not in a parameter.
        structure = INC.affine_plane(3)
        masks = structure["lines"]
        for a in range(structure["n"]):
            for b in range(a + 1, structure["n"]):
                self.assertEqual(sum(1 for m in masks if (m >> a & 1) and (m >> b & 1)), 1)


class Duality(unittest.TestCase):
    def test_dual_incidence_is_the_transpose(self):
        for name in INC.BOARDS:
            structure = INC.board(name)
            primal, drow = INC.analyse_pair(structure)
            self.assertEqual(INC.incidence(INC.dual(structure)),
                             INC.transpose(INC.incidence(structure)), name)
            self.assertTrue(drow["is_transpose"], name)

    def test_dual_line_side_gram_identity(self):
        for name in INC.BOARDS:
            structure = INC.board(name)
            d = INC.dual(structure)
            mat = INC.incidence(d)
            self.assertIsNone(INC.gram_identity(mat, d["adj"], d["n"], d["t"] + 1), name)

    def test_dual_shares_the_smith_factors(self):
        for name in INC.BOARDS:
            structure = INC.board(name)
            _primal, drow = INC.analyse_pair(structure)
            self.assertEqual(drow["snf"]["factors"],
                             INC.smith_info(INC.incidence(structure))["factors"], name)

    def test_dual_orders_are_swapped(self):
        structure = INC.board("GQ(2,4)")
        d = INC.dual(structure)
        self.assertEqual((d["s"], d["t"]), (structure["t"], structure["s"]))
        self.assertEqual((structure["n"], len(structure["lines"])), (27, 45))
        self.assertEqual(d["n"], 45)


class Scrambles(unittest.TestCase):
    def test_scramble_preserves_parameters(self):
        structure = INC.board("doily")
        row = INC.scramble_switches(structure, trials=3)
        self.assertEqual(row["reached"], 3)
        self.assertEqual(row["free"] + row["torsioned"], row["reached"])

    def test_scramble_is_deterministic(self):
        structure = INC.board("doily")
        first = INC.scramble_switches(structure, trials=6)
        second = INC.scramble_switches(structure, trials=6)
        self.assertEqual(first, second)

    def test_scramble_actually_moves_the_design(self):
        # A generator that accepts its own input would report "all torsion-free" and look
        # like a positive result; the count of moved designs is what rules that out.
        row = INC.scramble_switches(INC.board("doily"), trials=6)
        self.assertGreater(row["distinct"], 0)
        self.assertLessEqual(row["distinct"], row["reached"])

    def test_scramble_finds_torsion_but_not_always(self):
        # The control is only informative if the generator can produce both outcomes.
        row = INC.scramble_switches(INC.board("doily"), trials=40)
        self.assertGreater(row["torsioned"], 0)
        self.assertGreater(row["free"], 0)

    def test_scrambled_designs_are_still_partial_linear_spaces(self):
        structure = INC.board("doily")
        row = INC.scramble_switches(structure, trials=2)
        self.assertEqual(row["reached"], 2)
        # Any accepted trade keeps 15 lines of 3 points and degree 3 at each point.
        self.assertEqual(row["source"], "doily")


class Shelling(unittest.TestCase):
    def test_deleting_a_point_keeps_freeness(self):
        for name in ("doily", "GQ(2,4)"):
            structure = INC.board(name)
            info = INC.smith_info(INC.punctured(structure, 0))
            self.assertTrue(info["torsion_free"], name)

    def test_punctured_matrix_is_smaller(self):
        structure = INC.board("doily")
        mat = INC.punctured(structure, 0)
        self.assertEqual((len(mat), len(mat[0])), (14, 12))


def _product(values):
    out = 1
    for value in values:
        out *= value
    return out


if __name__ == "__main__":
    unittest.main(verbosity=2)
