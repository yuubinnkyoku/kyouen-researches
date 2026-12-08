"""Tests for round 57: orbit classification of the maximal caps of H(3,4).

The group build is the expensive part, so `setUpModule` builds it once.  Two
kinds of check are made:

* internal consistency - orbit-stabiliser arithmetic, block sizes, incidence
  preservation, determinism of the derived quantities;
* external calibration - the spectra are compared with the values round 56
  pinned in `h34-saturation-20261208/output/h34.json`, and the doily control
  is compared with K1827's count of six maximum caps at q = 2.

Run: python -m unittest test_equality_class
"""

import itertools
import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(os.path.dirname(HERE), "h34-saturation-20261208")
sys.path.insert(0, BASE)
sys.path.insert(0, HERE)

import herm
import sat
import unitary
import run

STATE = {}


def setUpModule():
    G = run.check_group(2)
    B = G["board"]
    STATE["G"] = G
    STATE["B"] = B
    STATE["NG"] = len(G["full"])
    STATE["pspec"] = sat.saturation_spectrum(B["adj"], len(B["pts"]))
    STATE["lspec"] = sat.saturation_spectrum(B["ladj"], len(B["lines"]))


class GroupTests(unittest.TestCase):
    def test_group_orders_match_the_elementary_formula(self):
        # |GU(4,q)| = q^6 (q+1)(q^2-1)(q^3+1)(q^4-1) at q = 2
        want = 64 * 3 * 3 * 9 * 15
        self.assertEqual(want, 77760)
        self.assertEqual(STATE["G"]["ordered_unitary_matrices"], want)
        self.assertEqual(STATE["G"]["projective_unitary"], want // 3)
        self.assertEqual(STATE["G"]["projective_semilinear"], 2 * (want // 3))

    def test_pu_action_is_faithful(self):
        self.assertTrue(STATE["G"]["PU_action_faithful"])
        self.assertTrue(STATE["G"]["line_action_faithful"])

    def test_incidence_preserved_on_a_sample(self):
        adj = STATE["B"]["adj"]
        perms = STATE["G"]["full"]
        for p in perms[:: max(1, len(perms) // 60)]:
            self.assertTrue(unitary.incidence_preserved(adj, p))

    def test_frobenius_is_an_automorphism_outside_PU(self):
        B, G = STATE["B"], STATE["G"]
        frob = unitary.field_automorphism(B["F"], 2, B["pts"])
        self.assertTrue(unitary.incidence_preserved(B["adj"], frob))
        self.assertFalse(G["frobenius_in_PU"])


class SpectrumTests(unittest.TestCase):
    def test_point_side_matches_round_56(self):
        """Calibration against the independently built census of K1867."""
        with open(os.path.join(BASE, "output", "h34.json")) as f:
            ref = json.load(f)
        got = {k: len(v) for k, v in STATE["pspec"].items()}
        self.assertEqual(got, {5: 216, 7: 4320, 9: 200})
        self.assertEqual(ref["point_side"]["counts"], {str(k): v for k, v in got.items()})

    def test_line_side_matches_round_56(self):
        with open(os.path.join(BASE, "output", "h34.json")) as f:
            ref = json.load(f)
        got = {k: len(v) for k, v in STATE["lspec"].items()}
        self.assertEqual(got, {5: 216, 6: 72})
        self.assertEqual(ref["line_side"]["counts"], {str(k): v for k, v in got.items()})

    def test_supports_differ(self):
        """The transfer theorem of K1871: unequal supports kill duality/polarity."""
        self.assertNotEqual(sorted(STATE["pspec"]), sorted(STATE["lspec"]))

    def test_doily_control_agrees_on_both_sides(self):
        padj, ladj = run.doily_sides()
        p = sat.saturation_spectrum(padj, 15)
        l = sat.saturation_spectrum(ladj, 15)
        self.assertEqual(sorted(p), sorted(l))
        self.assertEqual({k: len(v) for k, v in p.items()}, {3: 20, 5: 6})
        # K1827: q = 2 attains six maximum caps; the doily ovoids are those six
        self.assertEqual(len(p[5]), 6)


class OrbitTests(unittest.TestCase):
    def test_orbit_sizes_divide_the_stratum(self):
        """Every orbit of a stratum has the same size, since stabilisers are conjugate."""
        NG = STATE["NG"]
        B = STATE["B"]
        for side, spec, permsof, nn in (
            ("point", STATE["pspec"], STATE["G"]["full"], len(B["pts"])),
            ("line", STATE["lspec"], STATE["G"]["lperms"], len(B["lines"])),
        ):
            for k, caps in spec.items():
                rep = [i for i in range(nn) if (min(caps) >> i) & 1]
                s = run.stabiliser_order(rep, permsof)
                self.assertEqual(NG % s, 0, f"{side} k={k}")
                self.assertEqual(len(caps) % (NG // s), 0, f"{side} k={k}")

    def test_point_side_orbit_structure(self):
        NG = STATE["NG"]
        B = STATE["B"]
        want = {5: {216}, 7: {4320}, 9: {160, 40}}
        for k, caps in STATE["pspec"].items():
            rep = [i for i in range(len(B["pts"])) if (min(caps) >> i) & 1]
            s = run.stabiliser_order(rep, STATE["G"]["full"])
            self.assertIn(NG // s, want[k], f"k={k}")

    def test_stabiliser_orders(self):
        B, G = STATE["B"], STATE["G"]
        pt = [i for i in range(len(B["pts"])) if (min(STATE["pspec"][5]) >> i) & 1]
        ln = [i for i in range(len(B["lines"])) if (min(STATE["lspec"][5]) >> i) & 1]
        self.assertEqual(run.stabiliser_order(pt, G["full"]), 240)
        self.assertEqual(run.stabiliser_order(ln, G["lperms"]), 240)
        mid = [i for i in range(len(B["pts"])) if (min(STATE["pspec"][7]) >> i) & 1]
        self.assertEqual(run.stabiliser_order(mid, G["full"]), 12)

    def test_two_240s_are_not_conjugate(self):
        B, G = STATE["B"], STATE["G"]
        NG = STATE["NG"]
        pt = [i for i in range(len(B["pts"])) if (min(STATE["pspec"][5]) >> i) & 1]
        ln = [i for i in range(len(B["lines"])) if (min(STATE["lspec"][5]) >> i) & 1]

        def stab_indices(C, permsof):
            Cs = frozenset(C)
            return {g for g in range(NG) if frozenset(permsof[g][i] for i in C) == Cs}

        Spt = stab_indices(pt, G["full"])
        Sln = stab_indices(ln, G["lperms"])
        a = run.orbits_of(Spt, G["full"], len(B["pts"]))
        b = run.orbits_of(Sln, G["full"], len(B["pts"]))
        self.assertEqual(a, [30, 10, 5])
        self.assertEqual(b, [20, 15, 10])
        self.assertNotEqual(a, b)


class FloorGeometryTests(unittest.TestCase):
    def test_every_floor_cap_is_a_frame(self):
        B = STATE["B"]
        F, pts, n = B["F"], B["pts"], len(B["pts"])

        def rank(vecs):
            M = [list(v) for v in vecs]
            r = 0
            for c in range(4):
                piv = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
                if piv is None:
                    continue
                M[r], M[piv] = M[piv], M[r]
                s = F.inv[M[r][c]]
                M[r] = [F.mul[s][x] for x in M[r]]
                for i in range(len(M)):
                    if i != r and M[i][c] != 0:
                        f = M[i][c]
                        M[i] = [F.add[M[i][k]][F.mul[f][M[r][k]]] for k in range(4)]
                r += 1
                if r == len(M):
                    break
            return r

        for m in STATE["pspec"][5]:
            C = [i for i in range(n) if (m >> i) & 1]
            self.assertEqual(rank([pts[i] for i in C]), 4)
            for S in itertools.combinations(C, 4):
                self.assertNotEqual(rank([pts[i] for i in S]), 3)

    def test_profile_is_thirty_and_ten(self):
        B = STATE["B"]
        adj, n = B["adj"], len(B["pts"])
        for m in STATE["pspec"][5]:
            Cs = {i for i in range(n) if (m >> i) & 1}
            prof = {}
            for j in range(n):
                if j in Cs:
                    continue
                c = bin(adj[j] & m).count("1")
                prof[c] = prof.get(c, 0) + 1
            self.assertEqual(prof, {1: 30, 3: 10})

    def test_plane_ovoids_are_the_orbit_of_forty(self):
        B = STATE["B"]
        F, pts, n = B["F"], B["pts"], len(B["pts"])
        planar = 0
        for m in STATE["pspec"][9]:
            C = [i for i in range(n) if (m >> i) & 1]
            vecs = [pts[i] for i in C]
            M = [list(v) for v in vecs]
            r = 0
            for c in range(4):
                piv = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
                if piv is None:
                    continue
                M[r], M[piv] = M[piv], M[r]
                s = F.inv[M[r][c]]
                M[r] = [F.mul[s][x] for x in M[r]]
                for i in range(len(M)):
                    if i != r and M[i][c] != 0:
                        f = M[i][c]
                        M[i] = [F.add[M[i][k]][F.mul[f][M[r][k]]] for k in range(4)]
                r += 1
                if r == len(M):
                    break
            if r == 3:
                planar += 1
        self.assertEqual(planar, 40)


if __name__ == "__main__":
    unittest.main()
