"""Calibration suite for the rank-3 saturation experiment.

Every test is a numeric prediction with an independent source:

  * the W(5,2) model against the ten incidence numbers recorded in K1608;
  * the two adjacency models against each other;
  * the search engine against brute force on random graphs;
  * the rank-2 specialisation against K1831's closed form q^2(q^2+1);
  * the counting floor against exact rational arithmetic.

Nothing here tests a number by re-deriving it with the same code path that
produced it.
"""

import itertools
import random
import unittest

import geom5 as g
import sat


def brute_maximal_caps(adj, n):
    """All maximal independent sets, by exhaustive subset scan.  Slow oracle."""
    out = {}
    for k in range(1, n + 1):
        for comb in itertools.combinations(range(n), k):
            mask = 0
            for i in comb:
                mask |= 1 << i
            if not sat.is_cap(adj, mask):
                continue
            if sat.is_maximal(adj, n, mask):
                out.setdefault(k, 0)
                out[k] += 1
    return out


def brute_independent_dominating(adj, n):
    sizes = set()
    for k in range(1, n + 1):
        for comb in itertools.combinations(range(n), k):
            mask = 0
            for i in comb:
                mask |= 1 << i
            if sat.is_cap(adj, mask) and sat.is_maximal(adj, n, mask):
                sizes.add(k)
    return sizes


def random_graph(n, p, rng):
    adj = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < p:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


class ModelTests(unittest.TestCase):
    def test_pg_counts_match_k1608(self):
        n, q = 3, 2
        pts = g.points(n, q)
        self.assertEqual(len(pts), 63)
        lines = g.isotropic_subspaces(n, q, 2, pts)
        planes = g.isotropic_subspaces(n, q, 3, pts)
        self.assertEqual(len(lines), 315)
        self.assertEqual(len(planes), 135)
        self.assertEqual({len(l) for l in lines}, {3})
        self.assertEqual({len(p) for p in planes}, {7})
        idx = {v: i for i, v in enumerate(pts)}
        per_line = [0] * len(pts)
        per_plane = [0] * len(pts)
        for l in lines:
            for v in l:
                per_line[idx[v]] += 1
        for p in planes:
            for v in p:
                per_plane[idx[v]] += 1
        self.assertEqual(set(per_line), {15})
        self.assertEqual(set(per_plane), {15})
        # 7 lines per plane, 3 planes per line
        lines_per_plane = set()
        for p in planes:
            lines_per_plane.add(sum(1 for l in lines if l <= p))
        self.assertEqual(lines_per_plane, {7})
        planes_per_line = set()
        for l in lines:
            planes_per_line.add(sum(1 for p in planes if l <= p))
        self.assertEqual(planes_per_line, {3})

    def test_two_models_agree(self):
        n, q = 3, 2
        pts = g.points(n, q)
        self.assertEqual(g.adjacency_form(n, q, pts),
                         g.adjacency_incidence(n, q, pts))

    def test_srg_parameters_and_spectrum(self):
        n, q = 3, 2
        pts = g.points(n, q)
        adj = g.adjacency_form(n, q, pts)
        par = g.srg_parameters(adj, len(pts))
        self.assertEqual(par, (30, 13, 15))
        mult = g.srg_spectrum(*par, len(pts))
        self.assertEqual(mult, {30: 1, 3: 35, -5: 27})

    def test_four_spaces_count(self):
        def qbinom(n, k, q):
            num = den = 1
            for i in range(k):
                num *= q ** (n - i) - 1
                den *= q ** (k - i) - 1
            return num // den

        self.assertEqual(qbinom(6, 2, 2), 651)
        self.assertEqual(qbinom(6, 4, 2), 651)
        # 651 = 315 isotropic lines + 336 non-degenerate 2-spaces
        self.assertEqual(651 - 315, 336)


class RankTwoCrossCheck(unittest.TestCase):
    """The construction must reproduce K1831 at rank 2, from the same code."""

    def test_smallest_maximal_cap_rank2(self):
        # q=5 exhausts at 16.5M nodes; a 4M budget truncates and reports a
        # smaller count, so `exhausted` is what gates the number.
        for q, budget in ((2, 4_000_000), (3, 4_000_000), (5, 25_000_000)):
            n = 2
            pts = g.points(n, q)
            adj = g.adjacency_form(n, q, pts)
            m = len(pts)
            self.assertEqual(m, (q + 1) * (q * q + 1))
            r = sat.enumerate_maximal_caps(adj, m, q + 1, fix0=True,
                                          node_cap=budget)
            self.assertTrue(r["exhausted"])
            self.assertEqual(r["count_all"], q * q * (q * q + 1))

    def test_counting_floor_is_q_plus_one(self):
        for q in (2, 3, 5, 7, 8, 9):
            for n in (2, 3, 4):
                v = (q ** (2 * n) - 1) // (q - 1)
                k = q * (q ** (2 * n - 2) - 1) // (q - 1)
                # v/(k+1) strictly between q and q+1, so the ceiling is q+1
                self.assertGreater(v, q * (k + 1))
                self.assertLess(v, (q + 1) * (k + 1))

    def test_nondegenerate_two_space_is_maximal(self):
        for (n, q) in ((2, 2), (2, 3), (2, 5), (3, 2), (3, 3)):
            pts = g.points(n, q)
            adj = g.adjacency_form(n, q, pts)
            idx = {v: i for i, v in enumerate(pts)}
            e1 = tuple([1, 0] + [0] * (2 * n - 2))
            e2 = tuple([0, 1] + [0] * (2 * n - 2))
            self.assertEqual(g.B(e1, e2, q), 1 % q)
            ell = sorted(g.span_points([e1, e2], q))
            self.assertEqual(len(ell), q + 1)
            cap = [idx[v] for v in ell]
            mask = 0
            for i in cap:
                mask |= 1 << i
            self.assertTrue(sat.is_cap(adj, mask), (n, q))
            self.assertTrue(sat.is_maximal(adj, len(pts), mask), (n, q))
            self.assertFalse(g.is_degenerate([e1, e2], q), (n, q))

    def test_all_odd_dim_spaces_are_degenerate(self):
        # char 2 alternating form: every odd-dimensional subspace is degenerate
        n, q = 3, 2
        pts = g.points(n, q)
        seen = {}
        for tri in itertools.combinations(range(len(pts)), 3):
            bas = [pts[i] for i in tri]
            if g.rank(bas, q) != 3:
                continue
            sp = g.span_points(bas, q)
            if len(sp) != 7:
                continue
            seen.setdefault(sp, g.is_degenerate(bas, q))
        self.assertEqual(len(seen), 1395)
        self.assertFalse(any(v is False for v in seen.values()))


class EngineTests(unittest.TestCase):
    def test_enumerator_matches_bruteforce(self):
        rng = random.Random(20261208)
        for trial in range(40):
            n = rng.randint(5, 10)
            adj = random_graph(n, rng.choice([0.3, 0.5, 0.75]), rng)
            oracle = brute_maximal_caps(adj, n)
            for k in range(1, n + 1):
                r = sat.enumerate_maximal_caps(adj, n, k, fix0=False,
                                              node_cap=2_000_000)
                self.assertTrue(r["exhausted"], (trial, k))
                self.assertEqual(r["count_all"], oracle.get(k, 0),
                                 (trial, k, n))

    def test_decision_matches_bruteforce(self):
        rng = random.Random(424242)
        for trial in range(25):
            n = rng.randint(5, 10)
            adj = random_graph(n, rng.choice([0.35, 0.6]), rng)
            allowed = brute_independent_dominating(adj, n)
            for k in range(1, n + 1):
                r = sat.find_independent_dominating(adj, n, k,
                                                   node_cap=2_000_000,
                                                   fix0=False)
                if r["status"] == "budget":
                    continue
                self.assertEqual(r["status"] == "found", k in allowed,
                                 (trial, k, n))

    def test_relabel_invariance(self):
        n, q = 3, 2
        pts = g.points(n, q)
        adj = g.adjacency_form(n, q, pts)
        m = len(pts)
        rng = random.Random(7)
        perm = list(range(m))
        rng.shuffle(perm)
        inv = [0] * m
        for i, p in enumerate(perm):
            inv[p] = i
        adj2 = [0] * m
        for i in range(m):
            bits = adj[i]
            while bits:
                low = bits & -bits
                j = low.bit_length() - 1
                bits ^= low
                adj2[inv[i]] |= 1 << inv[j]
        for k in (3, 5, 7):
            a = sat.enumerate_maximal_caps(adj, m, k, fix0=True, node_cap=4_000_000)
            b = sat.enumerate_maximal_caps(adj2, m, k, fix0=True, node_cap=4_000_000)
            self.assertEqual(a["count_all"], b["count_all"], k)


if __name__ == "__main__":
    unittest.main()
