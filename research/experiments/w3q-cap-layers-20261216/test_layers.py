"""Tests for round 123.

Each layer of the claim has a test that can fail:

  * fields and boards: the forms really are forms and the graphs really are `GQ(s,t)`;
  * counters: hand examples first (a 5-cycle, a 4-clique), then cross-method checks;
  * closed form: `predict_low` against enumeration, and the block split re-summed;
  * strata: exact census on `W(3,2)`, and the `3x3` block only on the Hermitian board;
  * polynomials: Sturm counts against polynomials whose roots are known by hand.
"""

import json
import unittest

import geom
import layers


class TestFields(unittest.TestCase):
    def test_all_needed_fields_are_fields(self):
        for q in (2, 3, 4, 5, 7, 8, 9, 11, 16, 25):
            self.assertTrue(geom.field(q).is_field(), q)

    def test_prime_power(self):
        self.assertEqual(geom.prime_power(8), (2, 3))
        self.assertEqual(geom.prime_power(9), (3, 2))
        self.assertEqual(geom.prime_power(11), (11, 1))
        with self.assertRaises(ValueError):
            geom.prime_power(6)

    def test_find_irreducible_is_monic_and_irreducible(self):
        for p, m in ((2, 3), (3, 2), (2, 4), (5, 2)):
            poly = geom.find_irreducible(p, m)
            self.assertEqual(poly[-1], 1)
            self.assertEqual(len(poly), m + 1)
            self.assertTrue(geom.GF(p, m, poly).is_field())

    def test_frobenius_table(self):
        F = geom.field(9)
        conj = F.pow_table(3)
        self.assertEqual(conj[0], 0)
        for a in range(F.q):
            self.assertEqual(conj[conj[a]], a, a)          # involution
            if a:
                # a * conj(a) is the norm, so it must be fixed by Frobenius
                self.assertEqual(conj[F.mul[a][conj[a]]], F.mul[a][conj[a]], a)


class TestBoards(unittest.TestCase):
    def test_point_counts(self):
        for q in (2, 3, 4, 5):
            self.assertEqual(len(geom.w3q(q)["points"]), (q + 1) * (q * q + 1))
        self.assertEqual(len(geom.hermitian(2)["points"]), 45)
        self.assertEqual(len(geom.hermitian(3)["points"]), 280)
        self.assertEqual(len(geom.quadric4(3)["points"]), 40)

    def test_srg_parameters_are_what_the_gq_axioms_give(self):
        b = geom.w3q(3)
        v, s, t = len(b["points"]), b["s"], b["t"]
        self.assertEqual((v, s, t), (40, 3, 3))
        self.assertEqual(bin(b["collinear"][0]).count("1"), s * (t + 1))
        h = geom.hermitian(2)
        self.assertEqual((len(h["points"]), h["s"], h["t"]), (45, 4, 2))

    def test_dual_board_swaps_s_and_t(self):
        d = geom.dual_board(geom.hermitian(2))
        self.assertEqual((len(d["points"]), d["s"], d["t"]), (27, 2, 4))

    def test_checker_rejects_a_wrong_board(self):
        # a board with one spurious adjacency must fail the GQ parameter check
        b = geom.w3q(2)
        v = len(b["points"])
        adj = [[False] * v for _ in range(v)]
        for i in range(v):
            for j in range(v):
                adj[i][j] = bool((b["collinear"][i] >> j) & 1)
        adj[0][1] = adj[1][0] = not adj[0][1]
        with self.assertRaises(AssertionError):
            geom.check_srg(b["points"], adj, 2, 2, "broken")

    def test_checker_rejects_an_edgeless_board(self):
        # with no edges the lambda and mu loops are vacuous, so only the degree
        # assertion can refuse this board -- this test exists to keep it there
        b = geom.w3q(2)
        v = len(b["points"])
        with self.assertRaises(AssertionError):
            geom.check_srg(b["points"], [[False] * v for _ in range(v)], 2, 2, "edgeless")

    def test_collinearity_is_orthogonality(self):
        b = geom.w3q(3)
        form, pts = b["form"], b["points"]
        for i, j in ((0, 1), (3, 7), (10, 22)):
            orth = form(pts[i], pts[j]) == 0
            self.assertEqual(orth, bool((b["collinear"][i] >> j) & 1), (i, j))


class TestCounters(unittest.TestCase):
    def test_five_cycle_by_hand(self):
        # independent sets of C5: 5 of size 1, 5 of size 2, none of size 3
        n = 5
        masks = []
        for i in range(n):
            m = 0
            for j in ((i - 1) % n, (i + 1) % n):
                m |= 1 << j
            masks.append(m)
        self.assertEqual(layers.count_by_recursion(masks, 3)[1:], [5, 5, 0])
        self.assertEqual(layers.count_by_pairs(masks), (5, 0))

    def test_everything_collinear_and_everything_not(self):
        # all four points mutually collinear: no 2-cap at all
        self.assertEqual(layers.count_by_recursion([0, 0, 0, 0], 2)[1:], [4, 0])
        # all four points mutually non-collinear: all 6 pairs are caps
        clique = [((1 << 4) - 1) & ~(1 << i) for i in range(4)]
        self.assertEqual(layers.count_by_recursion(clique, 2)[1:], [4, 6])

    def test_three_methods_agree_on_the_doily(self):
        b = geom.w3q(2)
        nonadj = geom.noncollinear(b)
        rec = layers.count_by_recursion(nonadj, 5)[1:]
        self.assertEqual(rec, [15, 60, 80, 30, 6])
        self.assertEqual(layers.count_by_pairs(nonadj), (60, 80))
        self.assertEqual(layers.count_by_triples(nonadj), 30)

    def test_cap_spectra_of_the_published_boards(self):
        self.assertEqual(layers.count_by_recursion(geom.noncollinear(geom.w3q(3)), 7)[1:],
                         [40, 540, 3240, 9450, 13824, 10080, 2880])
        self.assertEqual(layers.count_by_recursion(geom.noncollinear(geom.hermitian(2)), 9)[1:],
                         [45, 720, 5280, 19080, 34200, 29280, 11520, 1800, 200])

    def test_quadric_and_dual_agree_with_the_published_lists(self):
        self.assertEqual(layers.count_by_recursion(geom.noncollinear(geom.quadric4(3)), 10)[1:],
                         [40, 540, 3240, 9450, 13824, 10800, 5400, 1755, 360, 36])
        dual = geom.dual_board(geom.hermitian(2))
        self.assertEqual(layers.count_by_recursion(geom.noncollinear(dual), 6)[1:],
                         [27, 216, 720, 1080, 648, 72])


class TestClosedForm(unittest.TestCase):
    def test_hyperbolic_plane_count(self):
        self.assertEqual(layers.hyperbolic_planes(2), 20)
        self.assertEqual(layers.hyperbolic_planes(3), 90)
        self.assertEqual(layers.hyperbolic_planes(4), 272)

    def test_formula_matches_enumeration(self):
        for q in (2, 3, 4):
            counts = layers.count_by_recursion(geom.noncollinear(geom.w3q(q)), 3)[1:]
            for k in (2, 3):
                self.assertEqual(layers.predict_low(q, k), counts[k - 1], (q, k))

    def test_blocks_sum_to_the_formula(self):
        for q in (2, 3, 4, 5):
            for k in (2, 3):
                self.assertEqual(sum(layers.predict_low_blocks(q, k).values()),
                                 layers.predict_low(q, k), (q, k))

    def test_two_block_forbidden_second_term_at_k_2(self):
        for q in (2, 3, 5, 7):
            self.assertEqual(layers.predict_low_blocks(q, 2)["3x2"], 0)

    def test_formula_prediction_on_an_unreached_board(self):
        # W(3,7): 400 points, the 3-layer is 6722800 by the pair counter
        b = geom.w3q(7)
        self.assertEqual(len(b["points"]), 400)
        self.assertEqual(layers.count_by_pairs(geom.noncollinear(b)),
                         (layers.predict_low(7, 2), layers.predict_low(7, 3)))


class TestStrata(unittest.TestCase):
    def test_doily_census_is_exact(self):
        self.assertEqual(layers.strata_census(geom.w3q(2)),
                         {("1x0", 1): 15, ("2x2", 2): 60, ("2x2", 3): 20,
                          ("3x2", 3): 60, ("4x4", 4): 30, ("4x4", 5): 6})

    def test_symplectic_boards_have_no_three_by_three(self):
        for q in (2, 3):
            census = layers.strata_census(geom.w3q(q))
            self.assertFalse([k for k in census if k[0] == "3x3"], q)

    def test_hermitian_board_has_three_by_three_at_k_3(self):
        census = layers.strata_census(geom.hermitian(2), nmax=3)
        self.assertEqual(census[("3x3", 3)], 2880)
        self.assertEqual(census[("3x2", 3)], 2160)
        self.assertEqual(census[("2x2", 3)], 240)

    def test_three_by_three_total_matches_k2513(self):
        census = layers.strata_census(geom.hermitian(2))
        self.assertEqual(sum(c for (b, _), c in census.items() if b == "3x3"), 18160)

    def test_span_four_block_starts_at_k_equal_four(self):
        census = layers.strata_census(geom.w3q(3), nmax=4)
        self.assertNotIn(("4x4", 3), census)
        self.assertEqual(census[("4x4", 4)], 6480)

    def test_span_and_gram_rank_of_hand_picked_examples(self):
        b = geom.w3q(3)
        self.assertEqual((layers.span_rank(b, (0,)), layers.gram_rank(b, (0,))), (1, 0))
        nonadj = geom.noncollinear(b)
        j = (nonadj[0] & -nonadj[0]).bit_length() - 1
        self.assertEqual((layers.span_rank(b, (0, j)), layers.gram_rank(b, (0, j))), (2, 2))


class TestPolynomials(unittest.TestCase):
    def test_sturm_counts_known_roots(self):
        self.assertEqual(layers.num_real_roots([-2, 0, 1]), 2)      # x^2 - 2
        self.assertEqual(layers.num_real_roots([1, 0, 1]), 0)       # x^2 + 1
        self.assertEqual(layers.num_real_roots([6, 11, 6, 1]), 3)   # (x+1)(x+2)(x+3)
        self.assertEqual(layers.num_real_roots([0, 0, 0, 1]), 1)    # x^3, one distinct root

    def test_log_concavity_ratios(self):
        self.assertEqual(layers.log_concavity_ratios([1, 3, 3, 1]), [3, 3])
        self.assertTrue(all(r > 1 for r in layers.log_concavity_ratios([1, 3, 3, 1])))
        self.assertLess(min(layers.log_concavity_ratios([1, 1, 3])), 1)

    def test_doily_polynomial_is_not_real_rooted(self):
        poly = [1, 15, 60, 80, 30, 6]
        self.assertLess(layers.num_real_roots(poly), 5)
        self.assertTrue(all(r > 1 for r in layers.log_concavity_ratios(poly)))


class TestGates(unittest.TestCase):
    """The artifact's own gate record.  A mutated gate must be visible here."""

    def setUp(self):
        with open("output/layers.json", encoding="utf-8") as f:
            self.artifact = json.load(f)

    def test_no_gate_failed(self):
        self.assertEqual(self.artifact["gates_failed"], 0)
        self.assertGreaterEqual(self.artifact["gate_count"], 95)

    def test_required_gates_are_present(self):
        names = {g["gate"] for g in self.artifact["gates"]}
        required = [
            "W(3,3) cap spectrum reproduces the published list",
            "H(3,4) cap spectrum reproduces the published list",
            "Q(4,3) cap spectrum reproduces the published list",
            "dual(H(3,4)) cap spectrum reproduces the published list",
            "W(3,4) layers 3,4,5 reproduce K1890",
            "closed form for N_3(W(3,7))",
            "H(3,4) 3x3 census reproduces K2513's 18160",
            "symplectic boards have no 3x3 block",
            "W(3,3) cap polynomial is log-concave",
            "W(3,3): the layer after the published spectrum is empty",
            "q=3: the srg identity forces N_3 from N_2",
            "H(3,4): per-hyperplane count matches the unital formula at k=3",
        ]
        for name in required:
            self.assertIn(name, names)

    def test_digest_is_recorded(self):
        self.assertEqual(len(self.artifact["digest"]), 64)


if __name__ == "__main__":
    unittest.main()
