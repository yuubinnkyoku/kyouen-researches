"""Tests for the maximum-cap enumeration and the group orbit machinery.

The point of these tests is that an UNDERCOUNT looks exactly like a proof: if the
colour bound prunes a solution, the program still reports "complete".  So the
enumerator is checked against brute force on the same graph, and the group order
is checked against the closed form |Sp(4,q)| = q^4(q^2-1)(q^4-1).

Run:  python -m unittest test_capenum -v
"""

import itertools
import unittest

import capenum as ce


class TestEnumerator(unittest.TestCase):
    def setUp(self):
        self.q = 3
        self.pts = ce.points(self.q)
        self.nbr = ce.collinear_mask(self.q, self.pts)

    def test_point_count(self):
        for q, n in ((2, 15), (3, 40), (5, 156)):
            self.assertEqual(len(ce.points(q)), (q + 1) * (q * q + 1))

    def test_degree(self):
        n = len(self.pts)
        for i in range(n):
            self.assertEqual(bin(self.nbr[i]).count("1"), self.q * (self.q + 1))

    def test_small_sizes_against_brute_force(self):
        n = len(self.pts)
        for k, expected in ((4, 9450), (5, 13824)):
            brute = 0
            for S in itertools.combinations(range(n), k):
                if all(not (self.nbr[a] >> b) & 1 for a, b in itertools.combinations(S, 2)):
                    brute += 1
            self.assertEqual(brute, expected, "brute force baseline")
            caps, _, complete = ce.enumerate_caps(self.nbr, k)
            self.assertTrue(complete)
            self.assertEqual(len(caps), expected, "bounded enumeration at k=%d" % k)

    def test_maximum_size_against_naive_recursion(self):
        caps, _, complete = ce.enumerate_caps(self.nbr, 7)
        self.assertTrue(complete)
        naive = ce.enumerate_caps_naive(self.nbr, 7)
        self.assertEqual(len(caps), 2880)
        self.assertEqual(sorted(caps), sorted(naive))

    def test_colour_bound_is_sound(self):
        """The colour count on the complement must never fall below alpha."""
        n = len(self.pts)
        full = (1 << n) - 1
        cadj = ce.complement(self.nbr)
        order, bounds = ce.colour_sort(full, cadj)
        self.assertEqual(len(order), n)
        # the largest bound is an upper bound for alpha = 7 at q = 3
        self.assertGreaterEqual(bounds[-1], 7)
        for i in range(len(order)):
            self.assertLessEqual(bounds[i], bounds[-1])

    def test_no_duplicates(self):
        caps, _, _ = ce.enumerate_caps(self.nbr, 6)
        self.assertEqual(len(caps), len(set(caps)))


class TestGroups(unittest.TestCase):
    def test_schreier_sims_on_known_groups(self):
        n = 5
        c3 = tuple([1, 2, 0, 3, 4])          # (0 1 2), order 3
        c5 = tuple([1, 2, 3, 4, 0])          # (0 1 2 3 4), order 5
        sw = tuple([1, 0, 2, 3, 4])          # (0 1), order 2
        self.assertEqual(ce.schreier_sims_order([c3], n), 3)
        self.assertEqual(ce.schreier_sims_order([c5], n), 5)
        self.assertEqual(ce.schreier_sims_order([c5, sw], n), 120)

    def test_generators_span_the_full_group(self):
        for q in (3, 5):
            pts = ce.points(q)
            gens = ce.generators(q, pts)
            order = ce.schreier_sims_order(gens, len(pts))
            self.assertEqual(order, q ** 4 * (q * q - 1) * (q ** 4 - 1),
                             "generator set must span GSp/F* of order |Sp(4,q)|")

    def test_transvections_preserve_collinearity(self):
        """tau_v preserves B exactly on vectors; on normalised representatives B
        is scaled by the product of two scalars, so the invariant to check is the
        zero pattern, which is what the collinearity graph encodes."""
        q = 5
        pts = ce.points(q)
        for v in [(1, 0, 0, 0), (0, 1, 1, 0), (1, 2, 3, 4)]:
            tau = ce.transvection(q, v, pts)
            self.assertEqual(sorted(tau), list(range(len(pts))))
            for a, b in itertools.combinations(range(len(pts)), 2):
                before = ce.B(pts[a], pts[b], q) == 0
                after = ce.B(pts[tau[a]], pts[tau[b]], q) == 0
                self.assertEqual(before, after)


class TestOrbits(unittest.TestCase):
    def test_direct_and_point_method_agree_at_q3(self):
        q = 3
        pts = ce.points(q)
        nbr = ce.collinear_mask(q, pts)
        gens = ce.generators(q, pts)
        caps, _, _ = ce.enumerate_caps(nbr, 7)
        direct = ce.cap_orbits_direct(caps, gens)
        self.assertEqual(len(direct), 1)
        self.assertEqual(sum(len(o) for o in direct), len(caps))

        through, _, _ = ce.enumerate_caps(nbr, 7, must_include=0)
        self.assertEqual(len(through), len(caps) * 7 // len(pts))
        trans = ce.point_transversal(gens, len(pts), 0)
        comps = ce.cap_orbits_via_point(through, 0, trans, gens)
        self.assertEqual(len(comps), len(direct))


if __name__ == "__main__":
    unittest.main()
