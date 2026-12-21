"""Tests for the exchange algebra.  Calibration against rounds 56 and 57.

The point of these tests is that every number produced by the two structural
machineries here must agree with a number that was obtained somewhere else:
the cap censuses come from K1863/K1867, the doily spectrum from the round-57
control, and the two exchange constructions (local perp rule and pairwise
intersection) must agree edge for edge.
"""

import unittest

import exchange as E


class BoardTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doily = E.doily()
        cls.herm = E.herm_board()

    def test_doily_is_the_kneser_board(self):
        self.assertEqual(self.doily["n"], 15)
        self.assertEqual({bin(a).count("1") for a in self.doily["adj"]}, {6})

    def test_hermitian_board(self):
        self.assertEqual(self.herm["n"], 45)
        self.assertEqual(len(self.herm["lines"]), 27)
        self.assertEqual({bin(a).count("1") for a in self.herm["ladj"]}, {10})

    def test_symplectic_board_q4(self):
        w = E.symp_board(4)
        self.assertEqual(w["n"], 85)
        self.assertEqual({bin(a).count("1") for a in w["adj"]}, {20})
        self.assertEqual(len(w["lines"]), 85)

    def test_symplectic_board_q3(self):
        w = E.symp_board(3)
        self.assertEqual(w["n"], 40)
        self.assertEqual({bin(a).count("1") for a in w["adj"]}, {12})


class CensusTests(unittest.TestCase):
    """The cap counts must reproduce the independent censuses."""

    @classmethod
    def setUpClass(cls):
        cls.doily = E.doily()
        cls.herm = E.herm_board()

    def test_doily_maximal_spectrum(self):
        self.assertEqual(len(E.maximal_caps(self.doily["adj"], 15, 3)[0]), 20)
        self.assertEqual(len(E.maximal_caps(self.doily["adj"], 15, 5)[0]), 6)

    def test_hermitian_strata(self):
        self.assertEqual(len(E.maximal_caps(self.herm["adj"], 45, 5)[0]), 216)
        self.assertEqual(len(E.maximal_caps(self.herm["adj"], 45, 9)[0]), 200)

    def test_dual_gq24_strata(self):
        ladj, nl = self.herm["ladj"], len(self.herm["lines"])
        self.assertEqual(len(E.maximal_caps(ladj, nl, 5)[0]), 216)
        self.assertEqual(len(E.maximal_caps(ladj, nl, 6)[0]), 72)


class SwapTests(unittest.TestCase):
    """The local perp rule and the pairwise intersection must agree."""

    @classmethod
    def setUpClass(cls):
        cls.doily = E.doily()
        cls.caps3 = E.maximal_caps(cls.doily["adj"], 15, 3)[0]
        cls.caps5 = E.maximal_caps(cls.doily["adj"], 15, 5)[0]

    def test_local_rule_against_bruteforce(self):
        adj, n, caps = self.doily["adj"], 15, self.caps3
        index = {m: i for i, m in enumerate(caps)}
        for a in caps[:6]:
            local = {index[m2] for m2, _x, _y in E.swap_neighbours(adj, n, a)
                     if m2 in index}
            brute = {i for i, c in enumerate(caps)
                     if c != a and (a & c).bit_count() == 2}
            self.assertEqual(local, brute)

    def test_swap_identity(self):
        for caps, k in ((self.caps3, 3), (self.caps5, 5)):
            nbrs, info = E.exchange_graph(self.doily["adj"], 15, caps)
            edges = sum(len(s) for s in nbrs) // 2
            self.assertEqual(2 * edges + info["escaped"], info["swaps"])

    def test_doily_ovoids_are_frozen(self):
        nbrs, _ = E.exchange_graph(self.doily["adj"], 15, self.caps3)
        self.assertTrue(all(len(s) == 0 for s in nbrs))
        self.assertEqual(len(E.components(nbrs)), 20)

    def test_layer_d1_equals_exchange_graph(self):
        """The d=1 layer graph must be the same graph as the swap graph."""
        for caps, k in ((self.caps3, 3), (self.caps5, 5)):
            M = E.intersection_table(caps)
            lay = E.layer_graph(M, len(caps), k - 1)
            nbrs, _ = E.exchange_graph(self.doily["adj"], 15, caps)
            self.assertEqual([sorted(s) for s in lay], [sorted(s) for s in nbrs])


class ProfileTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doily = E.doily()
        cls.caps3 = E.maximal_caps(cls.doily["adj"], 15, 3)[0]
        cls.herm = E.herm_board()

    def test_profile_sums(self):
        profs = E.profiles(self.caps3)
        for p in profs:
            self.assertEqual(sum(p.values()), len(self.caps3) - 1)

    def test_doily_ovoids_split_by_disjointness(self):
        """The 20 ovoids give two kinds of disjoint pair, 180 vs 20 ordered.

        This is the failure of coherence that the round reports: the ten
        exceptional pairs form a perfect matching on the 20 ovoids.
        """
        caps = self.caps3
        N = len(caps)
        M = E.intersection_table(caps)
        tally = {}
        for a in range(N):
            for b in range(N):
                if a == b or M[a * N + b] != 0:
                    continue
                vec = []
                for i in range(2):
                    for j in range(2):
                        cnt = 0
                        for c in range(N):
                            if c in (a, b):
                                continue
                            if M[a * N + c] == i and M[b * N + c] == j:
                                cnt += 1
                        vec.append(cnt)
                tally[tuple(vec)] = tally.get(tuple(vec), 0) + 1
        self.assertEqual(tally, {(4, 5, 5, 4): 180, (0, 9, 9, 0): 20})

    def test_doily_size_five_is_one_intersecting(self):
        """The six 5-caps pairwise meet in exactly one point."""
        caps = E.maximal_caps(self.doily["adj"], 15, 5)[0]
        sizes = {(a & b).bit_count()
                 for i, a in enumerate(caps) for b in caps[i + 1:]}
        self.assertEqual(sizes, {1})

    def test_hermitian_ovoid_parts(self):
        """The 200 ovoids split by profile into 40 + 160, and the two parts
        are separated intrinsically: internal maxima 3 and 4, cross 6.

        The 40 are the plane sections (round 56 / Brouwer-Wilbrink), so this
        recovers that partition from intersection counts alone, without
        coordinates and without the group.
        """
        caps, _ = E.maximal_caps(self.herm["adj"], 45, 9)
        N = len(caps)
        M = E.intersection_table(caps)
        groups = {}
        for i in range(N):
            key = tuple(sorted(
                (j, sum(1 for t in range(N) if t != i and M[i * N + t] == j))
                for j in set(M[i * N + t] for t in range(N) if t != i)))
            groups.setdefault(key, []).append(i)
        self.assertEqual(sorted(len(v) for v in groups.values()), [40, 160])
        gs = sorted(groups.values(), key=len)
        small, large = gs[0], gs[1]

        def maxint(xs, ys):
            return max(M[i * N + j] for i in xs for j in ys if i != j)

        self.assertEqual(maxint(small, small), 3)
        self.assertEqual(maxint(large, large), 4)
        self.assertEqual(maxint(small, large), 6)


class CharPolyTests(unittest.TestCase):
    def test_two_by_two(self):
        self.assertEqual(E.char_poly([[1, 2], [3, 4]]), [1, -5, -2])

    def test_identity(self):
        self.assertEqual(E.char_poly([[1, 0], [0, 1]]), [1, -2, 1])

    def test_three_by_three_diagonal(self):
        self.assertEqual(E.char_poly([[2, 0, 0], [0, 3, 0], [0, 0, 5]]),
                         [1, -10, 31, -30])


if __name__ == "__main__":
    unittest.main()
