"""Tests for round 62, all of them against independent oracles.

Three kinds of oracle are used and none of them is the code under test:

  * hand-computed complexes (a single vertex, two isolated vertices, the hollow
    triangle, the filled triangle, K_4, the hollow tetrahedron, a disjoint
    union) whose Betti numbers are known without any code;
  * a second, structurally different F_2 rank: sparse sets with the *lowest*
    pivot, instead of integer bitmasks with the *highest* pivot;
  * the round-60 saturation spectrum and the K1826 census, quoted as constants.

The doily's numbers are pinned because they were derived twice: here, and
independently by hand in the round-62 referee note (M ~= wedge of 10 circles
from the nerve K_6; Delta with Betti (1, 0, 10, 0, 0)).
"""

import random
import unittest

import capcomplex as C


# --------------------------------------------------------------- the oracles

def brute_rank_f2(columns):
    """F_2 rank of int-bitmask columns, by sparse sets and the lowest pivot."""
    pivots = {}
    rank = 0
    for col in columns:
        cur = {i for i in range(col.bit_length()) if col >> i & 1}
        while cur:
            p = min(cur)
            if p in pivots:
                cur ^= pivots[p]
            else:
                pivots[p] = cur
                rank += 1
                break
    return rank


def dense_rank_mod_p(matrix, p):
    """Rank over F_p of a dense list-of-lists matrix, textbook elimination."""
    a = [[x % p for x in row] for row in matrix]
    rows = len(a)
    cols = len(a[0]) if rows else 0
    rank = 0
    for c in range(cols):
        pivot = next((r for r in range(rank, rows) if a[r][c] % p), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][c], -1, p)
        a[rank] = [(x * inv) % p for x in a[rank]]
        for r in range(rows):
            if r != rank and a[r][c] % p:
                f = a[r][c]
                a[r] = [(x - f * y) % p for x, y in zip(a[r], a[rank])]
        rank += 1
    return rank


def vertex_bits(indices):
    mask = 0
    for i in indices:
        mask |= 1 << i
    return mask


def complex_from_faces(faces_by_size):
    """Turn a hand-written face list [[{...}, ...], ...] into levels of masks."""
    return [[vertex_bits(f) for f in size] for size in faces_by_size]


def _bits(mask):
    out = []
    while mask:
        low = mask & -mask
        out.append(low.bit_length() - 1)
        mask ^= low
    return out


def _parts(mask):
    """Every nonempty submask of ``mask``, by a different routine than the code."""
    out = []
    sub = mask
    while sub:
        out.append(sub)
        sub = (sub - 1) & mask
    return out


def maximal_caps_bron_kerbosch(adj, n):
    """The maximal caps, as maximal cliques of the complement graph.

    Independent of capcomplex: a different algorithm (Bron-Kerbosch with a
    pivot) on a different graph (non-collinearity instead of collinearity).
    """
    full = (1 << n) - 1
    nbr = [full & ~(adj[x] | (1 << x)) for x in range(n)]
    out = []

    def bk(chosen, candidates, excluded):
        if not candidates and not excluded:
            out.append(chosen)
            return
        pool = candidates | excluded
        pivot = max(_bits(pool), key=lambda u: len(_bits(candidates & nbr[u])))
        todo = candidates & ~nbr[pivot]
        while todo:
            v = todo & -todo
            todo ^= v
            i = v.bit_length() - 1
            bk(chosen | v, candidates & nbr[i], excluded & nbr[i])
            candidates &= ~v
            excluded |= v

    bk(0, full, 0)
    return out


def caps_via_maximal_caps(adj, n):
    """All caps from the maximal ones, counted by size."""
    counts = {}
    for cap in maximal_caps_bron_kerbosch(adj, n):
        for sub in _parts(cap):
            size = bin(sub).count("1")
            counts.setdefault(size, set()).add(sub)
    return [len(counts.get(size, ())) for size in sorted(counts)]


# --------------------------------------------------------------------- tests

class TestSubmasks(unittest.TestCase):

    def test_counts_and_distinctness(self):
        for n in range(0, 7):
            mask = (1 << n) - 1
            for k in range(0, n + 2):
                got = C.submasks(mask, k)
                expected = 1 if k == 0 else (0 if k > n else
                                             len(__import__("math").comb(range(n), k)) if False else
                                             __import__("math").comb(n, k))
                self.assertEqual(len(got), expected, (n, k))
                self.assertEqual(len(set(got)), len(got), (n, k))
                for sub in got:
                    self.assertEqual(sub & mask, sub)
                    self.assertEqual(C.popcount(sub), k)

    def test_irregular_mask(self):
        mask = 0b1011010
        self.assertEqual(sorted(C.submasks(mask, 2)),
                         sorted([0b10 | 0b1000, 0b10 | 0b10000, 0b10 | 0b1000000,
                                 0b1000 | 0b10000, 0b1000 | 0b1000000,
                                 0b10000 | 0b1000000]))


class TestRankOracles(unittest.TestCase):

    def test_rank2_agrees_with_sparse_sets(self):
        rng = random.Random(20261209)
        for trial in range(60):
            nrows = rng.randint(1, 24)
            ncols = rng.randint(1, 24)
            cols = []
            for _ in range(ncols):
                v = 0
                for _ in range(rng.randint(0, 5)):
                    v |= 1 << rng.randrange(nrows)
                cols.append(v)
            self.assertEqual(C.rank2(cols), brute_rank_f2(cols), trial)

    def test_rank2_of_known_families(self):
        self.assertEqual(C.rank2([]), 0)
        self.assertEqual(C.rank2([0, 0, 0]), 0)
        self.assertEqual(C.rank2([1, 1, 1]), 1)
        self.assertEqual(C.rank2([1, 2, 4, 8]), 4)
        self.assertEqual(C.rank2([1, 2, 3]), 2)

    def test_rank_mod_p_against_dense(self):
        rng = random.Random(424242)
        for p in (2, 3, 5):
            for trial in range(25):
                nrows = rng.randint(1, 6)
                ncols = rng.randint(1, 6)
                matrix = [[rng.randrange(p) for _ in range(ncols)]
                          for _ in range(nrows)]
                columns = []
                for c in range(ncols):
                    columns.append({r: matrix[r][c] for r in range(nrows)
                                    if matrix[r][c] % p})
                self.assertEqual(C.rank_mod_p(columns, p),
                                 dense_rank_mod_p(matrix, p), (p, trial))

    def test_rank_mod_p_two_matches_rank2(self):
        rng = random.Random(999)
        for trial in range(20):
            cols = [rng.randrange(1 << 12) for _ in range(15)]
            as_dicts = [{r: 1 for r in range(12) if col >> r & 1}
                        for col in cols]
            self.assertEqual(C.rank_mod_p(as_dicts, 2), C.rank2(cols), trial)


class TestHandComplexes(unittest.TestCase):
    """Betti numbers that are known without any code."""

    def test_single_vertex(self):
        levels = complex_from_faces([[{0}]])
        betti, _ = C.betti_numbers(levels)
        self.assertEqual(betti, [1])

    def test_two_isolated_vertices(self):
        levels = complex_from_faces([[{0}, {1}]])
        betti, _ = C.betti_numbers(levels)
        self.assertEqual(betti, [2])

    def test_hollow_triangle(self):
        # 3 vertices, 3 edges, no 2-face: H_0 = Z, H_1 = Z.
        levels = complex_from_faces([
            [{0}, {1}, {2}],
            [{0, 1}, {0, 2}, {1, 2}],
        ])
        betti, _ = C.betti_numbers(levels)
        self.assertEqual(betti, [1, 1])

    def test_filled_triangle(self):
        levels = complex_from_faces([
            [{0}, {1}, {2}],
            [{0, 1}, {0, 2}, {1, 2}],
            [{0, 1, 2}],
        ])
        betti, _ = C.betti_numbers(levels)
        self.assertEqual(betti, [1, 0, 0])

    def test_k4_as_one_complex(self):
        # 4 vertices, all 6 edges: a connected graph with cycle rank 3.
        edges = [{i, j} for i in range(4) for j in range(i + 1, 4)]
        levels = complex_from_faces([[{0}, {1}, {2}, {3}], edges])
        betti, _ = C.betti_numbers(levels)
        self.assertEqual(betti, [1, 3])

    def test_hollow_tetrahedron(self):
        # 2-sphere: H_0 = Z, H_1 = 0, H_2 = Z.
        verts = [{0}, {1}, {2}, {3}]
        edges = [{i, j} for i in range(4) for j in range(i + 1, 4)]
        faces = [{i, j, k} for i in range(4) for j in range(i + 1, 4)
                 for k in range(j + 1, 4)]
        levels = complex_from_faces([verts, edges, faces])
        betti, _ = C.betti_numbers(levels)
        self.assertEqual(betti, [1, 0, 1])

    def test_disjoint_union(self):
        # hollow triangle on {0,1,2} plus an isolated vertex 3.
        levels = complex_from_faces([
            [{0}, {1}, {2}, {3}],
            [{0, 1}, {0, 2}, {1, 2}],
        ])
        betti, _ = C.betti_numbers(levels)
        self.assertEqual(betti, [2, 1])

    def test_euler_gate_agrees_on_hand_complexes(self):
        levels = complex_from_faces([
            [{0}, {1}, {2}],
            [{0, 1}, {0, 2}, {1, 2}],
        ])
        betti, _ = C.betti_numbers(levels)
        self.assertEqual(C.euler_from_faces(levels), 0)
        self.assertEqual(C.euler_from_betti(betti), 0)

    def test_euler_gate_catches_a_wrong_betti_vector(self):
        levels = complex_from_faces([[{0}, {1}], [{0, 1}]])
        with self.assertRaises(AssertionError):
            C.check_euler("corrupt", levels=levels, betti=[1, 1])


class TestClosureGate(unittest.TestCase):

    def test_accepts_a_complex(self):
        levels = complex_from_faces([[{0}, {1}], [{0, 1}]])
        C.check_closure(levels)

    def test_rejects_a_triangle_missing_an_edge(self):
        levels = complex_from_faces([
            [{0}, {1}, {2}],
            [{0, 1}, {0, 2}],
            [{0, 1, 2}],
        ])
        with self.assertRaises(AssertionError):
            C.check_closure(levels)

    def test_rejects_a_face_of_the_wrong_size(self):
        levels = complex_from_faces([[{0}, {1}], [{0, 1}], [{0, 1}]])
        with self.assertRaises(AssertionError):
            C.check_closure(levels)


class TestDoily(unittest.TestCase):
    """The one board whose answer was also derived by hand."""

    @classmethod
    def setUpClass(cls):
        cls.payload = C.analyse("doily", nerve_budget=10 ** 6, prime_probe=True)

    def test_delta_spectrum_is_the_round_60_spectrum(self):
        self.assertEqual(self.payload["f_vector"], [15, 60, 80, 30, 6])

    def test_delta_betti(self):
        # 191 nonempty caps; beta = (1, 0, 10, 0, 0), chi = 11.
        self.assertEqual(self.payload["betti"], [1, 0, 10, 0, 0])
        self.assertEqual(self.payload["euler"], 11)

    def test_maxcap_complex(self):
        # f = (15, 60, 60, 30, 6): the six stars, pairwise meeting in one point.
        block = self.payload["maxcap_complex"]
        self.assertEqual(block["f_vector"], [15, 60, 60, 30, 6])
        self.assertEqual(block["betti"], [1, 10, 0, 0, 0])
        self.assertEqual(block["euler"], -9)
        self.assertEqual(block["tau"], 3)
        self.assertEqual(block["uncovered_by_size"], [0, 0, 20, 0, 0])

    def test_nerve_is_k6(self):
        nerve = self.payload["nerve"]
        self.assertEqual(nerve["f_vector"], [6, 15])
        self.assertEqual(nerve["betti"], [1, 10])
        # Every point lies in exactly two ovoids, and every pair of ovoids meets
        # in exactly one point (K1826), so the nerve is the 1-skeleton of K_6
        # and its cycle rank is E - V + 1 = 15 - 6 + 1 = 10.
        self.assertEqual(nerve["faces"], 21)  # 6 vertices + 15 edges, no empty face

    def test_theorem_B_on_the_doily(self):
        # tau = 3, so beta_0 must agree and beta_1 must be bounded by M's.
        self.assertEqual(self.payload["betti"][0],
                         self.payload["maxcap_complex"]["betti"][0])
        self.assertLessEqual(self.payload["betti"][1],
                             self.payload["maxcap_complex"]["betti"][1])
        self.assertEqual(self.payload["maxcap_complex"]
                         ["betti_agreement_below_tau_minus_2"], [0])

    def test_prime_probe_is_torsion_free(self):
        probe = self.payload["prime_probe"]["F3"]
        self.assertTrue(probe["equal_to_F2"])
        self.assertEqual(probe["delta"], self.payload["betti"])

    def test_homology_changes_degree_across_the_inclusion(self):
        # The 20 triangle caps that lie in no ovoid are what moves the homology
        # from degree 1 (M) to degree 2 (Delta); pin that contrast.
        self.assertEqual(self.payload["maxcap_complex"]["betti"],
                         [1, 10, 0, 0, 0])
        self.assertEqual(self.payload["betti"], [1, 0, 10, 0, 0])

    def test_relative_homology_is_the_trapped_caps(self):
        # All caps outside M have size 3 = tau, so the quotient complex is
        # concentrated in degree 2 with zero differential: Z^20.
        rel = self.payload["relative"]
        self.assertEqual(rel["f_vector"], [0, 0, 20, 0, 0])
        self.assertEqual(rel["betti"], [0, 0, 20, 0, 0])
        self.assertEqual(rel["betti"][2], rel["trapped_total"])
        self.assertTrue(rel["single_size_trapping"])
        # and the long exact sequence agrees: beta_2(Delta) + beta_1(M) = 20
        self.assertEqual(self.payload["betti"][2]
                         + self.payload["maxcap_complex"]["betti"][1],
                         rel["trapped_total"])


class TestGQ24(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.payload = C.analyse("GQ(2,4)", nerve_budget=0,
                                nerve_euler_budget=2_000_000)

    def test_spectrum_and_betti(self):
        self.assertEqual(self.payload["f_vector"], [27, 216, 720, 1080, 648, 72])
        self.assertEqual(self.payload["betti"], [1, 0, 0, 0, 26, 0])

    def test_trapping_onset(self):
        block = self.payload["maxcap_complex"]
        self.assertEqual(block["tau"], 5)
        self.assertEqual(block["uncovered_by_size"], [0, 0, 0, 0, 216, 0])
        self.assertEqual(block["betti"], [1, 0, 0, 190, 0, 0])

    def test_theorem_B_bounds(self):
        # tau = 5: equality for i <= 2, and beta_3(Delta) <= beta_3(M).
        self.assertEqual(self.payload["betti"][:3],
                         self.payload["maxcap_complex"]["betti"][:3])
        self.assertLessEqual(self.payload["betti"][3],
                             self.payload["maxcap_complex"]["betti"][3])

    def test_relative_rank_is_the_trapping_mass(self):
        # concentrated homology forces rank H_4(Delta, M) = 26 + 190 = 216,
        # exactly the number of 5-caps that lie in no maximum cap.
        trapped = sum(self.payload["maxcap_complex"]["uncovered_by_size"])
        beta = self.payload["betti"]
        beta_m = self.payload["maxcap_complex"]["betti"]
        degree = self.payload["maxcap_complex"]["tau"] - 1
        self.assertEqual(beta[degree] + beta_m[degree - 1], trapped)

    def test_relative_homology_computed_directly(self):
        rel = self.payload["relative"]
        self.assertEqual(rel["betti"], [0, 0, 0, 0, 216, 0])
        self.assertEqual(rel["betti"][4], rel["trapped_total"])
        self.assertTrue(rel["single_size_trapping"])

    def test_relative_homology_vanishes_below_tau_minus_1(self):
        rel = self.payload["relative"]["betti"]
        self.assertEqual(rel[:4], [0, 0, 0, 0])

    def test_nerve_euler_characteristic_matches_M(self):
        # Theorem A on the Euler characteristic: the nerve of the 72 maximum
        # caps has 1,764,189 faces and chi = -189 = chi(M).  Its Betti numbers
        # are out of budget (columns of 347,490 bits), the Euler characteristic
        # is not.
        nerve = self.payload["nerve_euler"]
        self.assertEqual(nerve["euler"], self.payload["maxcap_complex"]["euler"])
        self.assertEqual(nerve["euler"], -189)
        self.assertEqual(nerve["stars"], 27)
        self.assertEqual(nerve["faces"], 1764189)
        self.assertEqual(self.payload["nerve"], None)


class TestEnumerationOracle(unittest.TestCase):
    """The face list itself, rebuilt by Bron-Kerbosch on the complement graph.

    Round 60 shipped an enumeration bug that only the double-count gate caught,
    so the enumeration is tested against a different algorithm and a different
    graph, and not merely against its own spectrum.
    """

    def test_doily_faces_agree(self):
        b = C.board("doily")
        levels, _ = C.cap_levels(b)
        self.assertEqual([len(level) for level in levels],
                         caps_via_maximal_caps(b["adj"], b["n"]))

    def test_gq24_faces_agree(self):
        b = C.board("GQ(2,4)")
        levels, _ = C.cap_levels(b)
        self.assertEqual([len(level) for level in levels],
                         caps_via_maximal_caps(b["adj"], b["n"]))

    def test_w33_faces_agree(self):
        b = C.board("W(3,3)")
        levels, _ = C.cap_levels(b)
        got = [len(level) for level in levels]
        self.assertEqual(got, C.EXPECTED_SPECTRUM["W(3,3)"])
        self.assertEqual(got, caps_via_maximal_caps(b["adj"], b["n"]))


if __name__ == "__main__":
    unittest.main()
