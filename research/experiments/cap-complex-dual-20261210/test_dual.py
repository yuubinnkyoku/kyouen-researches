"""Round 64 tests: the dual board, its spectrum, and the contrast with the point side.

Oracles are independent of the code under test wherever that is affordable:
subset enumeration over all 2^15 subsets of the doily, an explicit graph
isomorphism search for the self-dual case, and the corpus censuses quoted in
``dual.KNOWN_MAXIMAL``.
"""

import unittest

import dual
from dual import K, L, C62


def brute_force_caps(adj, n):
    """Every cap of every size, by enumerating all subsets.  Doily only."""
    caps = [[] for _ in range(n + 1)]
    for mask in range(1, 1 << n):
        ok = True
        rest = mask
        while rest:
            low = rest & -rest
            p = low.bit_length() - 1
            rest ^= low
            if adj[p] & rest:
                ok = False
                break
        if ok:
            caps[mask.bit_count()].append(mask)
    return caps


def isomorphic(adj1, adj2, n):
    """Backtracking isomorphism search; only used on 15 vertices."""
    deg1 = [adj1[v].bit_count() for v in range(n)]
    deg2 = [adj2[v].bit_count() for v in range(n)]
    if sorted(deg1) != sorted(deg2):
        return False
    order = sorted(range(n), key=lambda v: -deg1[v])
    image = [-1] * n
    used = [False] * n

    def rec(i):
        if i == n:
            return True
        v = order[i]
        for w in range(n):
            if used[w] or deg1[v] != deg2[w]:
                continue
            ok = True
            for j in range(i):
                u = order[j]
                a = (adj1[v] >> u) & 1
                b = (adj2[w] >> image[u]) & 1
                if a != b:
                    ok = False
                    break
            if ok:
                image[v] = w
                used[w] = True
                if rec(i + 1):
                    return True
                used[w] = False
                image[v] = -1
        return False

    return rec(0)


class TestLines(unittest.TestCase):
    def test_doily_lines(self):
        lines = dual.lines_of("doily")
        self.assertEqual(len(lines), 15)
        self.assertEqual({len(c) for c in lines}, {3})
        per_point = [sum(1 for c in lines if p in c) for p in range(15)]
        self.assertEqual(set(per_point), {3})

    def test_w33_lines(self):
        lines = dual.lines_of("W(3,3)")
        self.assertEqual(len(lines), 40)
        self.assertEqual({len(c) for c in lines}, {4})
        per_point = [sum(1 for c in lines if p in c) for p in range(40)]
        self.assertEqual(set(per_point), {4})

    def test_lines_are_cliques(self):
        b = K.board("doily")
        for c in dual.lines_of("doily"):
            for i in range(len(c)):
                for j in range(i + 1, len(c)):
                    self.assertTrue((b["adj"][c[i]] >> c[j]) & 1)

    def test_dual_parameters(self):
        d = dual.dual_board("H(3,4)")     # GQ(4,2) -> GQ(2,4)
        self.assertEqual((d["n"], d["s"], d["t"]), (27, 2, 4))
        self.assertEqual({bin(a).count("1") for a in d["adj"]}, {10})


class TestDoilyBruteForce(unittest.TestCase):
    def test_spectrum(self):
        b = K.board("doily")
        caps = brute_force_caps(b["adj"], b["n"])
        spectrum = [len(c) for c in caps[1:]]
        while spectrum and spectrum[-1] == 0:
            spectrum.pop()
        self.assertEqual(spectrum, [15, 60, 80, 30, 6])
        self.assertEqual(spectrum, dual.POINT_SPECTRUM["doily"])

    def test_maximal_spectrum(self):
        b = K.board("doily")
        caps = brute_force_caps(b["adj"], b["n"])
        maximal = {}
        for size, level in enumerate(caps[1:], start=1):
            count = 0
            for mask in level:
                if all((b["adj"][p] & mask) for p in range(b["n"])
                       if not (mask >> p) & 1):
                    count += 1
            if count:
                maximal[size] = count
        self.assertEqual(maximal, {3: 20, 5: 6})
        levels = [sorted(c) for c in caps[1:] if c]
        self.assertEqual(dual.maximal_spectrum(levels, b["adj"], b["n"]), maximal)


class TestDuals(unittest.TestCase):
    def test_doily_self_dual(self):
        b = K.board("doily")
        d = dual.dual_board("doily")
        self.assertTrue(isomorphic(b["adj"], d["adj"], 15))

    def test_known_duals_reproduce_spectra(self):
        for name, partner in dual.DUAL_OF.items():
            d = dual.dual_board(name)
            levels, alpha = dual.spectrum_of(d, node_cap=5_000_000)
            self.assertEqual([len(x) for x in levels], dual.POINT_SPECTRUM[partner],
                             name)
            self.assertEqual(alpha, max(i for i, x in enumerate(levels, 1) if x))

    def test_doily_dual_homology(self):
        levels, _ = dual.spectrum_of(dual.dual_board("doily"))
        betti, _ = C62.betti_numbers(levels)
        self.assertEqual(betti, dual.POINT_BETTI["doily"]["delta"])
        alt, _ = C62.betti_numbers(levels, p=3)
        self.assertEqual(alt, betti)


class TestQ43(unittest.TestCase):
    def test_parameters_and_spectrum(self):
        d = dual.dual_board("W(3,3)")
        self.assertEqual(d["n"], 40)
        params = dict(zip(("n", "degree", "lambda", "mu"),
                          (40, 12, 2, 4)))
        deg = {bin(a).count("1") for a in d["adj"]}
        self.assertEqual(deg, {12})
        lam = {((d["adj"][u] & d["adj"][v]).bit_count())
               for u in range(40) for v in range(u + 1, 40) if (d["adj"][u] >> v) & 1}
        mu = {((d["adj"][u] & d["adj"][v]).bit_count())
              for u in range(40) for v in range(u + 1, 40) if not (d["adj"][u] >> v) & 1}
        self.assertEqual(lam, {2})
        self.assertEqual(mu, {4})
        levels, alpha = dual.spectrum_of(d)
        self.assertEqual([len(x) for x in levels],
                         [40, 540, 3240, 9450, 13824, 10800, 5400, 1755, 360, 36])
        self.assertEqual(alpha, 10)
        self.assertEqual(dual.maximal_spectrum(levels, d["adj"], 40),
                         dual.KNOWN_MAXIMAL["W(3,3)"])

    def test_single_degree_homology(self):
        levels, _ = dual.spectrum_of(dual.dual_board("W(3,3)"))
        betti, _ = C62.betti_numbers(levels)
        self.assertEqual(betti, [1, 0, 0, 0, 282, 0, 0, 0, 0, 0])
        alt, _ = C62.betti_numbers(levels, p=3)
        self.assertEqual(alt, betti)

    def test_point_side_differs(self):
        """W(3,3) and Q(4,3): same parameters, different maximal caps."""
        b = K.board("W(3,3)")
        levels, alpha = dual.spectrum_of(b)
        self.assertEqual([len(x) for x in levels], dual.POINT_SPECTRUM["W(3,3)"])
        self.assertEqual(alpha, 7)
        point = dual.maximal_spectrum(levels, b["adj"], b["n"])
        self.assertEqual(point, {4: 90, 7: 2880})
        self.assertNotEqual(point, dual.KNOWN_MAXIMAL["W(3,3)"])


class TestSmallHelpers(unittest.TestCase):
    def test_srg_params_triangle(self):
        import dualrun
        adj = [0b110, 0b101, 0b011]
        self.assertEqual(dualrun.srg_params(adj, 3),
                         {"n": 3, "degree": 2, "lambda": 1, "mu": None})

    def test_strkey(self):
        import dualrun
        self.assertEqual(dualrun.strkey({5: 432, 8: 135}), {"5": 432, "8": 135})


if __name__ == "__main__":
    unittest.main()
