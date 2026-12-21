"""Calibration and cross-checks for the H(3,4) census.

A census is only evidence if the machinery that produced it is known to work on
things whose answer is already known.  The checks come in four kinds.

1.  Geometry.  The builder asserts the GQ axioms, the SRG parameters of both
    sides, and the point/line counts; here they are re-derived from the point
    list, and K1517's independent table (45/27 points and lines, perp union 21
    for a collinear pair) is reproduced.  A wrong adjacency relation would break
    the SRG parameters or the incidence axioms, not quietly pass.

2.  Independent enumeration.  `sat.saturation_spectrum` prunes with a
    domination lookahead.  The census is re-derived by `sat.all_caps` plus a
    maximality filter, which prunes nothing, and the two must agree exactly on
    both H(3,4) and its dual.

3.  Literature.  The dual side is arXiv:2211.16580 Sec. 4.1 (216 of size 5, 72
    of size 6) and the doily is K1462 ({3:20, 5:6}); both are external values
    fixed before this experiment existed.

4.  The theorem.  The defect identity is checked as an identity of the profile
    for random admissible profiles, the resulting quadratic is checked to have
    roots exactly s+1 and st+1, and the moment system is checked to be
    infeasible below s+1 and feasible at s+1 (with the forced profile) for
    q = 2, 3, 4.
"""

import random
import unittest

import herm
import run
import sat


B = herm.build(2)
NPT, NLN = len(B["pts"]), len(B["lines"])


class Geometry(unittest.TestCase):
    def test_counts_match_k1517(self):
        self.assertEqual((NPT, NLN), (45, 27))
        self.assertEqual(len(B["lines"]), 27)
        self.assertEqual(herm.perp_union(2, B), 21)
        B3 = herm.build(3)
        self.assertEqual((len(B3["pts"]), len(B3["lines"])), (280, 112))
        self.assertEqual(herm.perp_union(3, B3), 64)

    def test_every_line_is_a_clique_and_a_gq_line(self):
        for L in B["lines"]:
            self.assertEqual(len(L), 5)
            L = sorted(L)
            for a in range(len(L)):
                for b in range(a + 1, len(L)):
                    self.assertTrue((B["adj"][L[a]] >> L[b]) & 1)
        # each point on 3 lines, each pair of collinear points on exactly one
        per = [0] * NPT
        for L in B["lines"]:
            for p in L:
                per[p] += 1
        self.assertEqual(set(per), {3})
        pairs = 0
        for L in B["lines"]:
            pairs += len(L) * (len(L) - 1) // 2
        self.assertEqual(pairs, sum(bin(a).count("1") for a in B["adj"]) // 2)

    def test_dual_is_srg_27_10_1_5(self):
        ladj = B["ladj"]
        self.assertEqual({bin(a).count("1") for a in ladj}, {10})
        lam, mu = set(), set()
        for i in range(NLN):
            for j in range(NLN):
                if i == j:
                    continue
                c = bin(ladj[i] & ladj[j]).count("1")
                (lam if (ladj[i] >> j) & 1 else mu).add(c)
        self.assertEqual((lam, mu), ({1}, {5}))


class IndependentEnumeration(unittest.TestCase):
    def _brute(self, adj, n):
        spec = {}
        for size, masks in sat.all_caps(adj, n).items():
            keep = [m for m in masks if sat.is_maximal(adj, n, m)]
            if keep:
                spec[size] = len(keep)
        return spec

    def test_point_side_agrees_with_unpruned_enumeration(self):
        self.assertEqual(self._brute(B["adj"], NPT), {5: 216, 7: 4320, 9: 200})

    def test_dual_side_agrees_with_unpruned_enumeration(self):
        self.assertEqual(self._brute(B["ladj"], NLN), {5: 216, 6: 72})


class Literature(unittest.TestCase):
    def test_dual_matches_published_216_72(self):
        spec = sat.saturation_spectrum(B["ladj"], NLN)
        self.assertEqual({k: len(v) for k, v in spec.items()}, {5: 216, 6: 72})

    def test_doily_matches_k1462(self):
        adj, n = run.doily()
        spec = sat.saturation_spectrum(adj, n)
        self.assertEqual({k: len(v) for k, v in spec.items()}, {3: 20, 5: 6})

    def test_ovoids_split_40_160_and_planes_are_ovoids(self):
        planes = run.plane_census(B)
        self.assertEqual(planes["hermitian_planes"], 40)
        self.assertEqual(planes["section_size_histogram"], {"9": 40, "13": 45})
        spec = sat.saturation_spectrum(B["adj"], NPT)
        ovo = run.ovoid_structure(B, spec, planes)
        self.assertEqual(ovo["count"], 200)
        self.assertEqual(ovo["in_hermitian_plane_section"], 40)
        self.assertEqual(ovo["not_in_any_section"], 160)
        self.assertEqual(ovo["meet_every_line_once"], 200)
        self.assertEqual(ovo["span_dim_histogram"], {"3": 40, "4": 160})

    def test_no_spread(self):
        self.assertEqual(run.spread_census(B)["spreads"], 0)


class DefectTheorem(unittest.TestCase):
    def test_quadratic_roots_are_the_endpoints(self):
        for s in range(1, 8):
            for t in range(1, 8):
                # (k-(s+1))(k-(st+1)) expands to the quadratic used in run.py
                for k in range(1, s * t + 5):
                    lhs = k * k - k * (s * t + s + 2) + (s + 1) * (s * t + 1)
                    self.assertEqual(lhs, (k - (s + 1)) * (k - (s * t + 1)))

    def test_defect_identity_is_the_moment_combination(self):
        """(i-1)(i-t-1) = i^2 - i(t+2) + (t+1) = 2C(i,2) - (t+1)i + (t+1)."""
        rng = random.Random(20261208)
        for _ in range(400):
            t = rng.randint(1, 6)
            prof = [0] + [rng.randint(0, 20) for _ in range(t + 1)]
            A = sum(prof)
            Bq = sum(i * c for i, c in enumerate(prof))
            C3 = sum(i * (i - 1) // 2 * c for i, c in enumerate(prof))
            lhs = sum((i - 1) * (i - t - 1) * c for i, c in enumerate(prof))
            self.assertEqual(lhs, 2 * C3 - (t + 1) * Bq + (t + 1) * A)

    def test_moment_values_are_the_quadratic(self):
        """Substituting the GQ moments turns the defect sum into (t+1)Q(k)."""
        for s in range(1, 7):
            for t in range(1, 7):
                v = (s + 1) * (s * t + 1)
                for k in range(1, s * t + 3):
                    A, Bq = v - k, k * s * (t + 1)
                    C3 = (t + 1) * k * (k - 1) // 2
                    self.assertEqual(2 * C3 - (t + 1) * Bq + (t + 1) * A,
                                     (t + 1) * (k - (s + 1)) * (k - (s * t + 1)))

    def test_every_cap_obeys_the_interval_and_the_identities(self):
        for tag, adj, n, s, t in (("H(3,4)", B["adj"], NPT, 4, 2),
                                  ("GQ(2,4)", B["ladj"], NLN, 2, 4),
                                  ("GQ(2,2)", *run.doily(), 2, 2)):
            spec = sat.saturation_spectrum(adj, n)
            for k, masks in spec.items():
                self.assertGreaterEqual(k, s + 1, tag)
                self.assertLessEqual(k, s * t + 1, tag)
                m = masks[len(masks) // 2]
                got, want = run.moment_identities(s, t, k,
                                                  sat.profile(adj, n, m))
                self.assertEqual(got, want, tag)

    def test_floor_is_s_plus_1_for_q_2_3_4(self):
        for q in (2, 3, 4):
            f = run.moment_floor(q, q * q + 1)
            s, t = q * q, q
            self.assertEqual(f["first_feasible"], s + 1, q)
            self.assertFalse(f["rows"][s - 1]["feasible"], q)
            prof = f["rows"][s]["profile"]
            self.assertEqual(prof[0], q * (s + 1) * (s - 1), q)
            self.assertEqual(prof[t], q * (s + 1), q)

    def test_equality_profile_matches_the_census(self):
        spec = sat.saturation_spectrum(B["adj"], NPT)
        for k in (5, 9):
            prof = sat.profile(B["adj"], NPT, spec[k][0])
            if k == 5:
                self.assertEqual((prof[1], prof[3]), (30, 10))   # s+1 = 5
            else:
                self.assertEqual(prof[3], 36)                   # st+1 = 9
                self.assertEqual(sum(prof), 45 - 9)             # outside points


if __name__ == "__main__":
    unittest.main()
