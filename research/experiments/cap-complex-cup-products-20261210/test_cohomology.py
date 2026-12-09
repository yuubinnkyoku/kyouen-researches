"""Tests for the cohomology ring.

Oracles that are independent of the code under test:

  * a dense from-scratch F_2 elimination for the rank and kernel routines;
  * the Leibniz rule, checked directly on random cochains -- this is the
    property that makes the Alexander-Whitney product descend to cohomology, so
    if the split convention were wrong (left/right swapped, wrong middle
    vertex) this fails;
  * four spaces whose rings are known: the torus (H^1 x H^1 -> H^2 of rank 2),
    RP^2 (rank 1), a sphere (no live pair), and S^1 v S^2, which is the
    important one: its H^1 x H^1 -> H^2 is a *live* pair whose product must
    vanish, so it tests that the machinery can return zero as well as non-zero;
  * the artifact's recorded ranks, re-derived from the verdict fields.
"""

import itertools
import json
import os
import random
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import cohomology as C  # noqa: E402


# ---------------------------------------------------------------- fixtures

def from_triangles(vertices, triangles):
    """Masks, sorted by dimension.  Vertices are ids here, masks below."""
    verts = [1 << v for v in sorted(vertices)]
    edges = sorted({(1 << a) | (1 << b) for t in triangles
                    for a, b in itertools.combinations(t, 2)})
    tris = sorted(sum(1 << v for v in t) for t in triangles)
    return C.Complex([verts, edges, tris])


def torus_3x3():
    """The 3x3 grid torus: 9 vertices, 27 edges, 18 triangles, chi = 0."""
    def vid(i, j):
        return 3 * (i % 3) + (j % 3)
    tris = []
    for i in range(3):
        for j in range(3):
            a, b = vid(i, j), vid(i + 1, j)
            c, d = vid(i, j + 1), vid(i + 1, j + 1)
            tris.append((a, b, d))
            tris.append((a, d, c))
    return from_triangles(list(range(9)), tris)


def rp2():
    tris = [(0, 1, 2), (0, 1, 3), (0, 2, 4), (0, 3, 5), (0, 4, 5),
            (1, 2, 5), (1, 3, 4), (1, 4, 5), (2, 3, 4), (2, 3, 5)]
    return from_triangles(list(range(6)), tris)


def sphere():
    return from_triangles(list(range(4)), list(itertools.combinations(range(4), 3)))


def circle():
    """A triangle boundary: S^1, beta = (1,1)."""
    verts = [1, 2, 4]
    edges = sorted({(1 << a) | (1 << b) for a, b in itertools.combinations(range(3), 2)})
    return C.Complex([verts, edges])


def wedge_circle_sphere():
    """S^1 v S^2: beta = (1,1,1), and H^1 x H^1 -> H^2 must vanish."""
    circle_edges = [(0, 1), (0, 2), (1, 2)]
    sphere_tris = [(0, 3, 4), (0, 3, 5), (0, 4, 5), (3, 4, 5)]
    verts = [1 << v for v in range(6)]
    edges = sorted({(1 << a) | (1 << b) for a, b in
                    circle_edges + [(a, b) for t in sphere_tris
                                    for a, b in itertools.combinations(t, 2)]})
    tris = sorted(sum(1 << v for v in t) for t in sphere_tris)
    return C.Complex([verts, edges, tris])


# ---------------------------------------------------------------- oracle

def dense_rank_mod_two(columns, nrows):
    rows = [0] * nrows
    for col in columns:
        for r, v in col.items():
            if v & 1:
                rows[r] ^= 0  # placeholder, replaced below
    # build row vectors over the columns instead
    ncols = len(columns)
    mat = []
    for r in range(nrows):
        bits = 0
        for j, col in enumerate(columns):
            if col.get(r, 0) & 1:
                bits |= 1 << j
        mat.append(bits)
    rank = 0
    for r in range(nrows):
        pivot = -1
        for r2 in range(r, nrows):
            if mat[r2]:
                pivot = r2
                break
        if pivot < 0:
            break
        mat[r], mat[pivot] = mat[pivot], mat[r]
        low = mat[r] & -mat[r]
        for r2 in range(r + 1, nrows):
            if mat[r2] & low:
                mat[r2] ^= mat[r]
        rank += 1
    return rank


class TestLinearAlgebra(unittest.TestCase):
    def test_rank_of_rows_against_dense(self):
        rng = random.Random(11)
        for _ in range(60):
            ncols = rng.randint(1, 9)
            dense = [rng.getrandbits(ncols) for _ in range(rng.randint(1, 9))]
            # dense Gauss elimination, written from scratch
            m = [v for v in dense if v]
            rank = 0
            for col in range(ncols - 1, -1, -1):
                piv = None
                for i in range(rank, len(m)):
                    if (m[i] >> col) & 1:
                        piv = i
                        break
                if piv is None:
                    continue
                m[rank], m[piv] = m[piv], m[rank]
                for i in range(len(m)):
                    if i != rank and (m[i] >> col) & 1:
                        m[i] ^= m[rank]
                rank += 1
            self.assertEqual(C.rank_of_rows(dense), rank, dense)

    def test_echelon_and_kernel_on_a_hand_example(self):
        # the triangle boundary: a graph, so delta_1 = 0 and delta_0 has the
        # rank of a connected graph on three vertices
        K = circle()
        self.assertEqual(K.betti(), [1, 1])
        self.assertEqual(K.rank(0), 2)
        self.assertEqual(K.rank(1), 0)
        self.assertEqual(len(K.kernel(0)), 1)   # constants
        self.assertEqual(len(K.kernel(1)), 3)   # every 1-cochain is a cocycle
        self.assertEqual(len(K.cohomology_basis(1)), 1)

    def test_kernel_vectors_really_vanish(self):
        rng = random.Random(7)
        for name, K in (("torus", torus_3x3()), ("rp2", rp2()),
                        ("wedge", wedge_circle_sphere())):
            for p in range(len(K.levels) - 1):
                cols = K.coboundary_columns(p)
                for v in K.kernel(p):
                    acc = 0
                    x = v
                    while x:
                        bit = x & -x
                        x ^= bit
                        acc ^= cols[bit.bit_length() - 1]
                    self.assertEqual(acc, 0, (name, p))

    def test_betti_of_the_torus_and_rp2(self):
        self.assertEqual(torus_3x3().betti(), [1, 2, 1])
        self.assertEqual(rp2().betti(), [1, 1, 1])
        self.assertEqual(sphere().betti(), [1, 0, 1])
        self.assertEqual(wedge_circle_sphere().betti(), [1, 1, 1])


class TestLeibniz(unittest.TestCase):
    """The property that makes the product descend to cohomology."""

    def delta(self, K, p, v):
        """delta_p, with 0 in the top degree (there is no delta_top)."""
        if p + 1 >= len(K.levels):
            return 0
        cols = K.coboundary_columns(p)
        acc = 0
        x = v
        while x:
            bit = x & -x
            x ^= bit
            acc ^= cols[bit.bit_length() - 1]
        return acc

    def test_leibniz_on_random_cochains(self):
        rng = random.Random(3)
        for K in (torus_3x3(), rp2(), wedge_circle_sphere(), circle()):
            top = len(K.levels) - 1
            for p in range(top + 1):
                for q in range(top + 1 - p):
                    for _ in range(4):
                        a = rng.getrandbits(len(K.levels[p]))
                        b = rng.getrandbits(len(K.levels[q]))
                        lhs = self.delta(K, p + q, K.cup(p, q, a, b))
                        rhs = 0
                        if p + 1 <= top:
                            rhs ^= K.cup(p + 1, q, self.delta(K, p, a), b) \
                                if p + 1 + q <= top else 0
                        if q + 1 <= top and p + q + 1 <= top:
                            rhs ^= K.cup(p, q + 1, a, self.delta(K, q, b))
                        self.assertEqual(lhs, rhs, (p, q))

    def test_cup_of_cocycles_is_a_cocycle(self):
        K = rp2()
        rng = random.Random(5)
        cols = K.coboundary_columns(1)
        a = K.kernel(1)[0]
        self.assertEqual(self.delta(K, 1, a), 0)
        self.assertEqual(self.delta(K, 2, K.cup(1, 1, a, a)), 0)


class TestKnownRings(unittest.TestCase):
    def test_torus(self):
        K = torus_3x3()
        self.assertEqual(K.betti(), [1, 2, 1])
        rows = K.product_matrix(1, 1)
        self.assertEqual(len(rows), 2)
        # H^1 x H^1 -> H^2 is the determinant pairing: rank 2 over F_2
        self.assertEqual(C.rank_of_rows(rows), 2)

    def test_rp2(self):
        K = rp2()
        rows = K.product_matrix(1, 1)
        self.assertEqual(C.rank_of_rows(rows), 1)

    def test_wedge_vanishes(self):
        # S^1 v S^2: the pair is live, the product is forced to be zero
        K = wedge_circle_sphere()
        self.assertEqual(K.betti(), [1, 1, 1])
        rows = K.product_matrix(1, 1)
        self.assertEqual(C.rank_of_rows(rows), 0)
        self.assertEqual(sum(bin(r).count("1") for r in rows), 0)

    def test_sphere_has_no_live_pair(self):
        K = sphere()
        live = [r for r in C.live_pairs(K.betti()) if r[2]]
        self.assertEqual(live, [])


class TestLivePairs(unittest.TestCase):
    def test_vacuity_is_by_degree(self):
        # (3,3) lands in H^6, which is zero here
        pairs = C.live_pairs([1, 0, 0, 190, 0, 0, 0, 0])
        self.assertIn((3, 3, False, "beta_{p+q} = 0"), pairs)
        self.assertFalse([p for p in pairs if p[2]])

    def test_pairs_above_the_top_degree_are_listed_and_dismissed(self):
        # beta has 6 entries, so H^6 does not exist and (3,3) cannot be live
        pairs = C.live_pairs([1, 0, 0, 190, 0, 0])
        self.assertIn((3, 3, False, "H^{p+q} = 0, above the top degree"), pairs)
        self.assertFalse([p for p in pairs if p[2]])

    def test_live_pair_is_flagged(self):
        pairs = C.live_pairs([1, 0, 1, 0, 1])
        self.assertIn((2, 2, True, ""), pairs)


class TestBoardW33MaximumCap(unittest.TestCase):
    """The decisive row: M(W(3,3)) is not a wedge of spheres."""

    @classmethod
    def setUpClass(cls):
        _, cls.m_levels = C.board_complexes("W(3,3)")
        cls.K = C.Complex(cls.m_levels, "W(3,3)/M")

    def test_betti(self):
        self.assertEqual(self.K.betti(), [1, 0, 1, 0, 1, 0, 1])

    def test_the_degree_two_class_squares_to_the_generator(self):
        rows = self.K.product_matrix(2, 2)
        self.assertEqual(C.rank_of_rows(rows), 1)

    def test_the_cube_is_non_zero(self):
        rows = self.K.product_matrix(2, 4)
        self.assertEqual(C.rank_of_rows(rows), 1)

    def test_the_product_is_representative_independent(self):
        """Adding a coboundary to the class must not change the product class.

        This is the property that makes the answer a statement about
        cohomology rather than about one lucky choice of cocycle, and it is the
        cheapest way to catch a product that is defined on cochains only.
        """
        K = self.K
        a = K.cohomology_basis(2)[0]
        rng = random.Random(1)
        for _ in range(6):
            x = rng.getrandbits(len(K.levels[1]))
            a2 = a
            cols = K.coboundary_columns(1)
            y = x
            while y:
                bit = y & -y
                y ^= bit
                a2 ^= cols[bit.bit_length() - 1]
            self.assertNotEqual(a2, a)
            # a2 is still a cocycle: it differs from a by a coboundary
            z = a2
            acc = 0
            cols2 = K.coboundary_columns(2)
            while z:
                bit = z & -z
                z ^= bit
                acc ^= cols2[bit.bit_length() - 1]
            self.assertEqual(acc, 0)
            self.assertNotEqual(K.reduce(K.cup(2, 2, a2, a2), 3), 0)

    def test_the_ring_is_truncated_polynomial(self):
        # one class a in degree 2 with a^2 and a^3 non-zero, a^4 = 0 by degree
        b = self.K.betti()
        self.assertEqual((b[2], b[4], b[6]), (1, 1, 1))
        self.assertEqual(C.rank_of_rows(self.K.product_matrix(2, 2)), 1)
        self.assertEqual(C.rank_of_rows(self.K.product_matrix(2, 4)), 1)


class TestArtifact(unittest.TestCase):
    PATH = os.path.join(HERE, "output", "cohomology-ring.json")

    def load(self):
        if not os.path.exists(self.PATH):
            self.skipTest("artifact not built yet")
        with open(self.PATH, encoding="utf-8") as fh:
            return json.load(fh)

    def test_shapes(self):
        a = self.load()
        self.assertEqual(a["round"], 67)
        for name in C.BOARD_ORDER:
            for tag in ("delta", "M"):
                row = a["boards"][name][tag]
                self.assertEqual(row["betti"], C.EXPECTED_BETTI[(name, tag)])
                self.assertEqual(row["faces"], sum(row["f_vector"]))
                for prod in row["products"]:
                    if not prod["live"]:
                        self.assertEqual(prod["rank"], 0)
                    else:
                        self.assertEqual(prod["shape"], [row["betti"][prod["p"]],
                                                         row["betti"][prod["q"]]])

    def test_verdicts_follow_the_ranks(self):
        a = self.load()
        for name in C.BOARD_ORDER:
            for tag in ("delta", "M"):
                row = a["boards"][name][tag]
                nonzero = [p for p in row["products"] if p["rank"] > 0]
                self.assertEqual(row["nonzero_products"], len(nonzero))
                if nonzero:
                    self.assertEqual(row["verdict"], "not a wedge of spheres")
                else:
                    self.assertEqual(row["verdict"],
                                     "consistent with a wedge of spheres")

    def test_the_only_refutation_is_w33_maximum_cap(self):
        a = self.load()
        refuted = [(name, tag) for name in C.BOARD_ORDER for tag in ("delta", "M")
                   if a["boards"][name][tag]["nonzero_products"]]
        self.assertEqual(refuted, [("W(3,3)", "M")])


if __name__ == "__main__":
    unittest.main()
