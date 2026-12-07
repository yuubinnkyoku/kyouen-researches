"""Calibration of every search routine against brute force.

An exact search that is unpruned, mis-pruned or silently capped looks exactly
like a proof, so each routine used for a verdict in run_all.py is compared
here with an exhaustive reference on random graphs.  Run:

    python test_sat.py
"""

import itertools
import random
import unittest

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


if __name__ == "__main__":
    unittest.main(verbosity=2)
