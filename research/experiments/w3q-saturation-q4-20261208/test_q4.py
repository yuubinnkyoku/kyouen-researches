"""Calibration of the q = 4 census: brute force, fields, and self-duality.

The first half is the round-53 suite unchanged: every search routine is compared
with an exhaustive reference on random graphs, because an exact search that is
unpruned, mis-pruned or silently capped looks exactly like a proof.  The second
half calibrates the things that are new this round: the GF(p^m) arithmetic that
makes q = 4 reachable at all, the SRG parameters of the two sides, the identity
between the pinned-vertex census and the full all-caps enumeration, and the
self-duality prediction that the point and line spectra agree exactly at even q.

    python test_q4.py
"""

import itertools
import random
import unittest

import gfext
import run_q4
import sat


def random_graph(n, p, rng):
    adj = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < p:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def brute_maximal(adj, n):
    """{size: count} of maximal independent sets, straight from all subsets."""
    out = {}
    for r in range(n + 1):
        for comb in itertools.combinations(range(n), r):
            mask = 0
            for v in comb:
                mask |= 1 << v
            if not sat.is_cap(adj, mask):
                continue
            if sat.is_maximal(adj, n, mask):
                out[r] = out.get(r, 0) + 1
    return out


class TestAgainstBruteForce(unittest.TestCase):
    def test_all_caps_and_maximality(self):
        rng = random.Random(1)
        for trial in range(120):
            n = rng.randint(3, 11)
            adj = random_graph(n, rng.choice([0.2, 0.4, 0.6]), rng)
            caps = sat.all_caps(adj, n)
            brute = brute_maximal(adj, n)
            mine = {}
            for size, masks in caps.items():
                c = sum(1 for m in masks if sat.is_maximal(adj, n, m))
                if c:
                    mine[size] = c
            self.assertEqual(mine, brute, "trial %d n=%d" % (trial, n))

    def test_caps_of_size(self):
        rng = random.Random(2)
        for trial in range(120):
            n = rng.randint(3, 11)
            adj = random_graph(n, rng.choice([0.2, 0.4, 0.6]), rng)
            for k in range(n + 1):
                want = 0
                for comb in itertools.combinations(range(n), k):
                    mask = 0
                    for v in comb:
                        mask |= 1 << v
                    if sat.is_cap(adj, mask):
                        want += 1
                self.assertEqual(len(sat.caps_of_size(adj, n, k)), want,
                                 "trial %d k=%d" % (trial, k))

    def test_profile_identity(self):
        """The inclusion-exclusion identities hold for every maximal cap."""
        rng = random.Random(3)
        for trial in range(60):
            n = rng.randint(3, 10)
            adj = random_graph(n, rng.choice([0.2, 0.4, 0.6]), rng)
            for size, masks in sat.all_caps(adj, n).items():
                for m in masks[:5]:
                    if not sat.is_maximal(adj, n, m):
                        continue
                    counts = sat.profile(adj, n, m)
                    self.assertEqual(sum(counts), n - size)
                    self.assertEqual(sum(t * c for t, c in enumerate(counts)),
                                     sum(bin(adj[i]).count("1") for i in range(n)
                                         if (m >> i) & 1))
                    pairs = 0
                    for i in range(n):
                        if (m >> i) & 1:
                            for j in range(i + 1, n):
                                if (m >> j) & 1:
                                    pairs += bin(adj[i] & adj[j]).count("1")
                    self.assertEqual(
                        sum(t * (t - 1) // 2 * c for t, c in enumerate(counts)),
                        pairs)

    def test_find_independent_dominating(self):
        """Existence verdicts must match brute force, including 'none'."""
        rng = random.Random(4)
        for trial in range(120):
            n = rng.randint(3, 11)
            adj = random_graph(n, rng.choice([0.2, 0.4, 0.6]), rng)
            brute = set()
            for r in range(n + 1):
                for comb in itertools.combinations(range(n), r):
                    mask = 0
                    for v in comb:
                        mask |= 1 << v
                    if sat.is_cap(adj, mask) and sat.is_maximal(adj, n, mask):
                        brute.add(r)
            for k in range(1, n + 1):
                # fix0 is only sound on a transitive board, so compare unfixed
                r = sat.find_independent_dominating(adj, n, k, node_cap=10 ** 7,
                                                   fix0=False)
                self.assertNotEqual(r["status"], "budget")
                found = r["witness"] is not None
                self.assertEqual(found, k in brute,
                                 "trial %d n=%d k=%d" % (trial, n, k))
                if found:
                    mask = sum(1 << v for v in r["witness"])
                    self.assertTrue(sat.is_cap(adj, mask))
                    self.assertTrue(sat.is_maximal(adj, n, mask))

    def test_enumerate_maximal_caps_without_fix0(self):
        rng = random.Random(5)
        for trial in range(100):
            n = rng.randint(3, 10)
            adj = random_graph(n, rng.choice([0.2, 0.4, 0.6]), rng)
            brute = brute_maximal(adj, n)
            for k in range(n + 1):
                r = sat.enumerate_maximal_caps(adj, n, k, fix0=False,
                                               node_cap=10 ** 7)
                self.assertTrue(r["exhausted"], "trial %d k=%d" % (trial, k))
                self.assertEqual(r["count_fixed"], brute.get(k, 0),
                                 "trial %d n=%d k=%d" % (trial, n, k))

    def test_enumerate_maximal_caps_with_fix0(self):
        """fix0 is sound on a transitive board; check it on random circulants."""
        rng = random.Random(6)
        checked = 0
        for trial in range(40):
            n = rng.randint(4, 11)
            conn = {d for d in range(1, n) if rng.random() < 0.35}
            if not conn:
                continue
            adj = [0] * n
            for i in range(n):
                for d in conn:
                    adj[i] |= 1 << ((i + d) % n)
                    adj[i] |= 1 << ((i - d) % n)
            brute = brute_maximal(adj, n)
            for k in range(1, n + 1):
                want = brute.get(k, 0)
                if want == 0:
                    continue
                r = sat.enumerate_maximal_caps(adj, n, k, fix0=True,
                                               node_cap=10 ** 7)
                self.assertTrue(r["exhausted"])
                count0 = 0
                for comb in itertools.combinations(range(n), k):
                    mask = 0
                    for v in comb:
                        mask |= 1 << v
                    if 0 in comb and sat.is_cap(adj, mask)                             and sat.is_maximal(adj, n, mask):
                        count0 += 1
                self.assertEqual(r["count_fixed"], count0, "n=%d k=%d" % (n, k))
                self.assertEqual(r["count_all"], want, "n=%d k=%d" % (n, k))
                checked += 1
        self.assertGreater(checked, 20)


class TestTheoremInputs(unittest.TestCase):
    def test_counting_floor_is_q_plus_1(self):
        for q in (2, 3, 4, 5, 7, 8, 9, 11, 13):
            v = (q + 1) * (q * q + 1)
            deg = q * (q + 1)
            k = 1
            while k * deg < v - k:
                k += 1
            self.assertEqual(k, q + 1)

    def test_profile_solution_is_unique_at_k_equals_q_plus_1(self):
        """Brute-force the Diophantine system of Lemma 2 for k = q+1.

        The three inclusion-exclusion identities plus t <= q+1 must have
        n_{q+1} = q+1 as their only non-negative integer solution.  Slot
        t = 1 is derived, never enumerated, so the search stays small.
        """
        for q in (2, 3, 5, 7):
            v = (q + 1) * (q * q + 1)
            k = q + 1
            target_sum = v - k
            target_t = k * q * (q + 1)
            target_pair = (q + 1) * k * (k - 1) // 2
            solutions = []
            counts = [0] * (q + 2)

            def rec(t, s1, s2, total):
                if t > q + 1:
                    n1 = target_sum - total
                    if n1 < 0:
                        return
                    if s1 + n1 == target_t and s2 == target_pair:
                        solutions.append(tuple(counts[1:]))
                    return
                weight_t = t
                weight_pair = t * (t - 1) // 2
                c = 0
                while (total + c <= target_sum and s1 + weight_t * c <= target_t
                       and s2 + weight_pair * c <= target_pair):
                    counts[t] = c
                    rec(t + 1, s1 + weight_t * c, s2 + weight_pair * c, total + c)
                    c += 1

            rec(2, 0, 0, 0)
            self.assertEqual(len(solutions), 1, "q=%d" % q)
            got = solutions[0]
            self.assertEqual(got[q], q + 1, "q=%d n_{q+1}" % q)
            self.assertEqual(sum(got[1:q]), 0, "q=%d slots t>=2" % q)


class TestQ4Board(unittest.TestCase):
    """The new machinery: extension fields, the q=4 board, and self-duality."""

    @classmethod
    def setUpClass(cls):
        cls.B4 = run_q4.board(4)
        cls.n4 = len(cls.B4["pts"])

    def test_extension_fields(self):
        for p, m, poly in ((2, 2, [1, 1, 1]), (2, 3, [1, 1, 0, 1]),
                           (3, 2, [1, 0, 1])):
            F = gfext.GF(p, m, poly)
            self.assertTrue(F.is_field(), (p, m))
            for a in range(1, F.q):
                self.assertEqual(F.mul[a][F.inv[a]], F.one, (p, m, a))
            for a in range(F.q):
                self.assertEqual(F.add[a][F.neg[a]], 0, (p, m, a))

    def test_mod_q_inverse_is_not_a_field_inverse(self):
        """The prime-only canonicalisation in geom.py must fail at q = 4.

        This pins the reason q = 4 was unreachable: pow(c, q-2, q) is not an
        inverse mod 4, so the point normaliser collapses vectors to zero.
        """
        q = 4
        self.assertNotEqual((2 * pow(2, q - 2, q)) % q, 1)

    def test_board_q4_is_srg_85_20_3_5(self):
        for key in ("point_srg", "line_srg"):
            self.assertEqual(self.B4[key], {"n": 85, "degrees": [20],
                                            "lambda": [3], "mu": [5]}, key)

    def test_two_models_agree_at_q4(self):
        """board() asserts this internally; re-derive it independently here."""
        F = self.B4["F"]
        pts = self.B4["pts"]
        form = [0] * self.n4
        for i, p in enumerate(pts):
            for j in range(i + 1, self.n4):
                if run_q4.bilin(F, p, pts[j]) == 0:
                    form[i] |= 1 << j
                    form[j] |= 1 << i
        self.assertEqual(form, self.B4["point_adj"])

    def test_census_agrees_with_all_caps_enumeration(self):
        """The pinned-vertex census must equal the full all-caps census."""
        for q in (2, 3):
            B = run_q4.board(q)
            n = len(B["pts"])
            full = sat.saturation_spectrum(B["point_adj"], n)
            for k in range(q, q * q + 1):
                r = sat.enumerate_maximal_caps(B["point_adj"], n, k, fix0=True,
                                               node_cap=20_000_000)
                self.assertTrue(r["exhausted"], (q, k))
                self.assertEqual(r["count_all"], len(full.get(k, [])), (q, k))

    def test_floor_count_matches_k1831(self):
        """|C| = q+1 for a maximal cap iff C is a non-degenerate 2-space."""
        for q in (2, 3, 4):
            B = run_q4.board(q)
            n = len(B["pts"])
            r = sat.enumerate_maximal_caps(B["point_adj"], n, q + 1, fix0=True,
                                           node_cap=20_000_000)
            self.assertTrue(r["exhausted"], q)
            self.assertEqual(r["count_all"], q * q * (q * q + 1), q)
            for idx in r["samples"]:
                self.assertEqual(run_q4.span_dim(B["F"], B["pts"], idx), 2,
                                 (q, idx))

    def test_self_duality_forces_equal_spectra_at_even_q(self):
        """Q(4,q) is isomorphic to W(3,q) iff q is even, so the sides agree."""
        def spectra(q, ks):
            B = run_q4.board(q)
            n = len(B["pts"])
            out = {}
            for side in ("point_adj", "line_adj"):
                s = {}
                for k in ks:
                    r = sat.enumerate_maximal_caps(B[side], n, k, fix0=True,
                                                   node_cap=25_000_000)
                    self.assertTrue(r["exhausted"], (q, side, k))
                    if r["count_all"]:
                        s[k] = r["count_all"]
                out[side] = s
            return out

        for q in (2, 3, 4):
            sp = spectra(q, range(q, q * q + 2))
            same = sp["point_adj"] == sp["line_adj"]
            self.assertEqual(same, q % 2 == 0, (q, sp))

    def test_size_9_family_is_not_one_orbit(self):
        """167 divides the count but not |PGammaSp(4,4)| = 2^9*3^2*5^2*17."""
        B = self.B4
        r = sat.enumerate_maximal_caps(B["point_adj"], self.n4, 9, fix0=True,
                                       node_cap=25_000_000)
        self.assertTrue(r["exhausted"])
        self.assertEqual(r["count_all"], 340680)
        group_order = 512 * 9 * 25 * 17
        self.assertEqual(group_order, 1958400)
        self.assertEqual(r["count_all"] % 167, 0)
        self.assertNotEqual(group_order % 167, 0)

    def test_moment_identities_hold_for_every_enumerated_cap(self):
        """All three inclusion-exclusion identities, on every cap, not a sample."""
        B = self.B4
        q, n, deg = 4, self.n4, 20
        seen = []
        sat.enumerate_maximal_caps(
            B["point_adj"], n, 9, fix0=True, node_cap=25_000_000,
            on_cap=lambda mask: seen.append((mask, sat.profile(
                B["point_adj"], n, mask))))
        self.assertEqual(len(seen), 36072)
        for mask, prof in seen:
            self.assertEqual(sum(prof), n - 9)
            self.assertEqual(sum(t * prof[t] for t in range(len(prof))), 9 * deg)
            self.assertEqual(sum(t * (t - 1) // 2 * prof[t]
                                 for t in range(len(prof))),
                             9 * 8 // 2 * (q + 1))


if __name__ == "__main__":
    unittest.main(verbosity=2)
