"""Tests for round 61.  Every oracle here is written independently of the code
under test: sets of frozensets instead of bitmask elimination, brute-force
subset enumeration instead of meet in the middle, and permutations instead of
Bareiss.
"""

import itertools
import os
import random
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import codelattice as CL  # noqa: E402


def brute_span_count(vectors, npoints):
    """Weight histogram of the F_2-span, built as a set of frozensets.

    A set (not a list) is essential: the generators of a cap layer are always
    dependent -- the sum of all maximum caps of the doily is zero -- so a list
    would count each codeword once per dependency.
    """
    words = {frozenset()}
    for v in vectors:
        words = words | {w.symmetric_difference(v) for w in words}
    words = sorted(words, key=sorted)
    hist = {}
    for w in words:
        hist[len(w)] = hist.get(len(w), 0) + 1
    return hist, words


class TestDeterminant(unittest.TestCase):
    def brute(self, m):
        n = len(m)
        total = 0
        for perm in itertools.permutations(range(n)):
            sign = 1
            p = list(perm)
            for i in range(n):
                for j in range(i + 1, n):
                    if p[i] > p[j]:
                        sign = -sign
            prod = 1
            for i in range(n):
                prod *= m[i][perm[i]]
            total += sign * prod
        return total

    def test_random_small(self):
        rng = random.Random(20261209)
        for n in (1, 2, 3, 4, 5):
            for _ in range(6):
                m = [[rng.randint(-3, 3) for _ in range(n)] for _ in range(n)]
                self.assertEqual(CL.determinant(m), self.brute(m), m)

    def test_known(self):
        self.assertEqual(CL.determinant([[1, 2], [3, 4]]), -2)
        self.assertEqual(CL.determinant([[1, 2], [2, 4]]), 0)


class TestRanks(unittest.TestCase):
    def test_mod_p_against_bruteforce(self):
        rng = random.Random(7)
        for p in (2, 3, 5):
            for _ in range(12):
                nrows, ncols = rng.randint(2, 6), rng.randint(2, 6)
                mat = [[rng.randint(0, 1) for _ in range(ncols)]
                       for _ in range(nrows)]
                cols = [tuple(i for i in range(nrows) if mat[i][j])
                        for j in range(ncols)]
                got = CL.rank_mod(cols, p, nrows)[0] if p > 2 else CL.rank2(
                    [sum(1 << i for i in cols[j]) for j in range(ncols)])[0]
                # brute force: count rows of the RREF over F_p by hand
                want = brute_rank_mod(mat, p)
                self.assertEqual(got, want, (p, mat))

    def test_rank_q_matches_mod_p_when_p_is_big(self):
        rng = random.Random(11)
        for _ in range(8):
            nrows, ncols = rng.randint(2, 5), rng.randint(2, 5)
            mat = [[rng.randint(0, 2) for _ in range(ncols)]
                   for _ in range(nrows)]
            rq, _ = CL.rank_q(mat, ncols)
            self.assertEqual(rq, brute_rank_mod(mat, 1013), mat)


def brute_rank_mod(mat, p):
    """Rank over F_p by explicit Gauss-Jordan on rows."""
    A = [[x % p for x in row] for row in mat]
    nrows, ncols = len(A), len(A[0])
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, nrows):
            if A[i][c] % p:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][c], p - 2, p)
        A[r] = [(x * inv) % p for x in A[r]]
        for i in range(nrows):
            if i != r and A[i][c] % p:
                f = A[i][c]
                A[i] = [(x - f * y) % p for x, y in zip(A[i], A[r])]
        r += 1
        if r == nrows:
            break
    return r


class TestKernelAndDual(unittest.TestCase):
    def test_kernel_basis_is_the_kernel(self):
        rng = random.Random(3)
        for _ in range(10):
            nrows, ncols = rng.randint(1, 5), rng.randint(2, 7)
            rows = [rng.getrandbits(ncols) for _ in range(nrows)]
            piv = CL.rref_bitrows(rows)
            kb = CL.kernel_basis(piv, ncols)
            self.assertEqual(len(kb) + len(piv), ncols)
            for v in kb:
                for r in rows:
                    self.assertEqual(bin(v & r).count("1") % 2, 0)
            # independence and spanning: the kernel has 2^len(kb) elements
            words = {0}
            for b in kb:
                words |= {w ^ b for w in words}
            self.assertEqual(len(words), 2 ** len(kb))
            for w in words:
                for r in rows:
                    self.assertEqual(bin(w & r).count("1") % 2, 0)
            self.assertEqual(len(words), 2 ** (ncols - len(piv)))


def brute_det(m):
    """Determinant by the Leibniz formula, independent of Bareiss."""
    n = len(m)
    total = 0
    for perm in itertools.permutations(range(n)):
        p = list(perm)
        inv = sum(1 for i in range(n) for j in range(i + 1, n) if p[i] > p[j])
        prod = 1
        for i in range(n):
            prod *= m[i][perm[i]]
        total += (-1) ** inv * prod
    return total


class TestLattice(unittest.TestCase):
    def brute(self, m):
        return brute_det(m)

    def test_index_against_gcd_of_minors(self):
        """Full-rank case: the index is the gcd of all n x n minors."""
        rng = random.Random(99)
        for _ in range(6):
            n = rng.randint(1, 3)
            m = rng.randint(n, n + 2)
            mat = [[rng.randint(0, 2) for _ in range(m)] for _ in range(n)]
            cols = [[mat[j][i] for j in range(n)] for i in range(m)]
            idx, r = CL.lattice_index(cols, n)
            if r < n:
                self.assertIsNone(idx)
                continue
            g = 0
            for cols in itertools.combinations(range(m), n):
                # permutation determinant, not CL.determinant: the oracle must
                # not call the routine it is checking
                d = self.brute([[mat[i][j] for j in cols] for i in range(n)])
                g = abs(d) if g == 0 else _gcd(g, abs(d))
            self.assertEqual(idx, g, mat)

    def test_full_rank_only(self):
        # rank 2 in 3 dimensions: the index is infinite
        idx, r = CL.lattice_index([[0, 1, 0], [1, 0, 0], [1, 1, 0]], 3)
        self.assertIsNone(idx)
        self.assertEqual(r, 2)


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a


class TestZeroSum(unittest.TestCase):
    def test_against_bruteforce(self):
        rng = random.Random(1234)
        for _ in range(14):
            n = rng.randint(2, 9)
            cols = [rng.getrandbits(5) for _ in range(n)]
            want = None
            for w in range(1, n + 1):
                for S in itertools.combinations(range(n), w):
                    s = 0
                    for i in S:
                        s ^= cols[i]
                    if s == 0:
                        want = w
                        break
                if want:
                    break
            got, verified = CL.min_zero_sum(cols, budget=10 ** 6)
            self.assertEqual(got, want, cols)
            if got is None:
                self.assertGreaterEqual(verified, 2)

    def test_counts(self):
        cols = [1, 2, 3]          # 1 ^ 2 ^ 3 == 0
        self.assertEqual(CL.min_zero_sum(cols), (3, None))
        self.assertEqual(CL.count_zero_sums(cols, 3), 1)
        self.assertEqual(CL.count_zero_sums(cols, 2), 0)


class TestDoily(unittest.TestCase):
    """The doily is the only board small enough to re-derive by brute force."""

    @classmethod
    def setUpClass(cls):
        cls.board = CL.board("doily")
        cls.maxcaps, _ = CL.maxcap_matrix(cls.board)
        cls.rep, _ = CL.analyse(cls.board)

    def test_six_ovoids_pairwise_meeting_in_one_point(self):
        mc = self.maxcaps
        self.assertEqual(len(mc), 6)
        for a, b in itertools.combinations(range(6), 2):
            self.assertEqual(bin(mc[a] & mc[b]).count("1"), 1)
        # hence each of the 15 points lies in exactly 2 ovoids
        self.assertEqual(self.rep["point_degree"], 2)

    def test_code_matches_independent_frozenset_span(self):
        sets = [frozenset(CL.E.bits(m)) for m in self.maxcaps]
        hist, _ = brute_span_count(sets, self.board["n"])
        got = {int(k): v for k, v in self.rep["weight_enumerator_C"].items()}
        self.assertEqual(got, hist)
        self.assertEqual(sum(got.values()), 2 ** self.rep["dim_C"])

    def test_code_is_the_cut_space_of_k6(self):
        """6 ovoids pairwise meeting in 1 point => points are the pairs of a
        6-set, so the code is the cut space of K6 and its dual the cycle
        space.  Both are built here from scratch and compared."""
        pts = list(itertools.combinations(range(6), 2))
        pos = {p: i for i, p in enumerate(pts)}
        stars = [frozenset(pos[p] for p in pts if i in p) for i in range(6)]
        cut_hist, cut_words = brute_span_count(stars, len(pts))
        got = {int(k): v for k, v in self.rep["weight_enumerator_C"].items()}
        self.assertEqual(got, cut_hist)
        # the cycle space is the orthogonal complement of the cut space
        allsub = [frozenset(S) for k in range(len(pts) + 1)
                  for S in itertools.combinations(range(len(pts)), k)]
        cyc = [w for w in allsub
               if all(len(w & s) % 2 == 0 for s in stars)]
        hist = {}
        for w in cyc:
            hist[len(w)] = hist.get(len(w), 0) + 1
        self.assertEqual(hist, {int(k): v for k, v in
                                self.rep["weight_enumerator_Cperp"].items()})
        self.assertEqual(len(cut_words), 32)   # 2^5, the cut space of K6
        self.assertEqual(hist[3], 20)   # the 20 triangles of K6

    def test_minimum_even_cover_is_the_all_six_sum(self):
        self.assertEqual(self.rep["min_even_cover"], 6)
        self.assertEqual(self.rep["min_even_cover_count"], 1)
        self.assertEqual(self.rep["min_even_cover_coverage"], {"2": 15})

    def test_dual_distance_and_witness(self):
        self.assertEqual(self.rep["dual_distance"], 3)
        self.assertEqual(self.rep["dual_distance_count"], 20)
        w = self.rep["dual_distance_witness"]
        self.assertEqual(len(w), 3)
        for m in self.maxcaps:
            self.assertEqual(sum(1 for x in w if m >> x & 1) % 2, 0)

    def test_macwilliams_holds(self):
        self.assertTrue(self.rep["macwilliams_agrees"])

    def test_rank_pattern_is_the_smith_structure(self):
        # rank_Q - rank_F2 = 1 and the saturation index is 2, so exactly one
        # invariant factor is even and its 2-part is exactly 2.
        self.assertEqual(self.rep["mult_p"]["2"], 1)
        self.assertEqual(self.rep["saturation_index"], 2)


class TestCrossBoard(unittest.TestCase):
    def test_gq24_dual_is_the_all_ones_vector(self):
        rep, mc = CL.analyse(CL.board("GQ(2,4)"))
        self.assertEqual(rep["dim_Cperp"], 1)
        self.assertEqual(rep["dual_word_count"], 1)
        n = rep["points"]
        self.assertEqual(rep["dual_distance"], n)

    def test_h34_two_independent_methods_agree_on_the_dual_distance(self):
        rep, _ = CL.analyse(CL.board("H(3,4)"))
        # the exhaustive dual enumerator and the meet-in-the-middle must agree
        self.assertEqual(rep["dual_distance"], rep["min_weight_Cperp"])
        self.assertEqual(rep["dual_distance"], 8)

    def test_h34_lattice_is_primitive(self):
        rep, _ = CL.analyse(CL.board("H(3,4)"))
        self.assertTrue(rep["primitive"])
        self.assertEqual(rep["saturation_index"], 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
