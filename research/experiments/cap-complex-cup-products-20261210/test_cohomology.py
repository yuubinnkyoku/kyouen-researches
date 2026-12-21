"""Tests for the cohomology ring.

Oracles that are independent of the code under test:

  * a dense from-scratch F_2 elimination on the transpose, used for the kernel
    dimension (`dim ker delta_p = f_p - rank delta_p`) and for the rank itself;
  * the Leibniz rule, checked directly on random cochains -- this is the
    property that makes the Alexander-Whitney product descend to cohomology;
  * the formula expanded by hand on a single simplex, including its asymmetry,
    so that the split position is pinned rather than assumed;
  * *subdivision invariance*: the ring is a homotopy invariant, but the cells of
    a barycentric subdivision are chains, so their vertex counts have nothing to
    do with the original ones.  This checks the plumbing -- face lookup, index
    consistency, the coface machinery -- against a different cell structure.  It
    does *not* pin the split rule and cannot: an n-face has exactly two splits of
    the required sizes, and they differ only by swapping the arguments, which
    over F_2 is the same product.  Only a cochain-level test can pin it, and
    `TestAlexanderWhitneyFormula` is that test;
  * the Bockstein, which must be non-zero on RP^2 (H^1(;Z) = Z/2) and zero on
    four torsion-free fixtures -- a two-sided calibration;
  * five spaces whose rings are known: the torus (map rank 1, two non-zero
    pairs out of four), RP^2 (rank 1), a sphere (no live pair), S^1 v S^2 and
    T^2 v S^3, which are the important ones: both have a *live* pair whose
    product must vanish, so they test that the machinery can return zero as well
    as non-zero;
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


def torus_squared():
    """T^2 disjoint T^2: beta = (2, 4, 2), so a product target has dimension 2.

    This is the only fixture here where the map rank and the non-vanishing
    pattern rank differ in a way that is visible to a *rank*: the pattern of
    H^1 x H^1 -> H^2 has rank 4, while the product map has rank 2.  Without such
    a fixture the corrected `product_matrix` is untested at target dimension
    above one, which is the only regime where the correction matters.
    """
    a, b = torus_3x3(), torus_3x3()
    off = 9
    verts = list(a.levels[0]) + [v << off for v in b.levels[0]]
    edges = list(a.levels[1]) + [v << off for v in b.levels[1]]
    tris = list(a.levels[2]) + [v << off for v in b.levels[2]]
    return C.Complex([verts, sorted(edges), sorted(tris)], "torus squared")


def torus_wedge_sphere3():
    """T^2 v S^3, glued at one shared vertex, so beta = (1, 2, 1, 1).

    The only live asymmetric pair is (1, 2) -> 3, and its product is zero by
    hand: H^1 = <u, v> and H^2 = <uv> both come from the torus, so
    u u uv = 0 and v u uv = 0, while H^3 sits on the other summand.  A zero
    does not pin a non-zero answer, but it does pin the enumeration: an
    asymmetric pair must be listed, must be sized by the Betti numbers, and
    must come out zero rather than empty.
    """
    tor = torus_3x3()
    off = 9
    verts = list(tor.levels[0]) + [1 << (off + k) for k in range(4)]
    edges = set(tor.levels[1])
    tris = set(tor.levels[2])

    def bit(v):
        return 1 << (0 if v == 0 else off + v - 1)

    for a, b in itertools.combinations(range(5), 2):
        edges.add(bit(a) | bit(b))
    for t in itertools.combinations(range(5), 3):
        tris.add(bit(t[0]) | bit(t[1]) | bit(t[2]))
    tets = sorted(bit(t[0]) | bit(t[1]) | bit(t[2]) | bit(t[3])
                  for t in itertools.combinations(range(5), 4))
    return C.Complex([verts, sorted(edges), sorted(tris), tets], "torus v S3")


# ---------------------------------------------------------------- oracle

def dense_rank_mod_two(columns, nrows):
    """The column rank over F_2, eliminated on the transpose.

    `Complex.echelon` eliminates the columns themselves, keyed by their
    highest set bit.  This builds the transpose -- one row per row of the
    original, one bit per column -- and eliminates there, so agreement is a
    check on the elimination rather than a restatement of it.  The nullity
    computed from it is what `Complex.kernel` must match.
    """
    if not columns:
        return 0
    rows = [0] * nrows
    for j, col in enumerate(columns):
        x = col
        while x:
            bit = x & -x
            x ^= bit
            rows[bit.bit_length() - 1] |= 1 << j
    pivots = {}
    for r in rows:
        while r:
            b = r.bit_length() - 1
            if b in pivots:
                r ^= pivots[b]
            else:
                pivots[b] = r
                break
    return len(pivots)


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

    def test_kernel_dimension_against_the_transposed_rank(self):
        """dim ker delta_p = f_p - rank delta_p, by an independent elimination."""
        for name, K in (("torus", torus_3x3()), ("rp2", rp2()),
                        ("sphere", sphere()),
                        ("wedge", wedge_circle_sphere()),
                        ("torus v S3", torus_wedge_sphere3())):
            for p in range(len(K.levels)):
                cols = K.coboundary_columns(p)
                nrows = len(K.levels[p + 1]) if p + 1 < len(K.levels) else 0
                self.assertEqual(
                    len(K.kernel(p)),
                    len(K.levels[p]) - dense_rank_mod_two(cols, nrows),
                    (name, p))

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
        self.assertEqual(len(rows), 4)                # beta_1 * beta_1 pairs
        # H^1 x H^1 -> H^2 is the determinant pairing, an isomorphism onto a
        # one-dimensional space: rank 1, not 2.  Two of the four products are
        # non-zero (u v and v u), which is a third number again.
        self.assertEqual(C.rank_of_rows(rows), 1)
        pattern = C.nonzero_pairs(rows, 2)
        self.assertEqual(sum(bin(r).count("1") for r in pattern), 2)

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


class TestAlexanderWhitneyFormula(unittest.TestCase):
    """The formula itself, expanded by hand on a single 2-simplex.

    Written out because every rank in the artifact is downstream of it, and
    because an off-by-one in the split position is invisible on a complex all
    of whose classes live in one degree.
    """

    def one_simplex(self):
        # vertices 0, 1, 2; edges 01, 02, 12; one triangle
        return C.Complex([[1, 2, 4], [3, 5, 6], [7]], "triangle")

    def test_the_split_is_at_p(self):
        K = self.one_simplex()
        self.assertEqual(K.levels[1], [3, 5, 6])      # 01, 02, 12
        e01, e02, e12 = 1 << 0, 1 << 1, 1 << 2
        # (a u b)(0 1 2) = a(0 1) * b(1 2): the split is after the p-th vertex
        self.assertEqual(K.cup(1, 1, e01, e12), 1)
        self.assertEqual(K.cup(1, 1, e01, e02), 0)
        self.assertEqual(K.cup(1, 1, e01, e01), 0)
        self.assertEqual(K.cup(1, 1, e12, e01), 0)    # the back edge is 12

    def test_the_formula_is_asymmetric(self):
        K = self.one_simplex()
        v0, v2, tri = 1 << 0, 1 << 2, 1 << 0
        # (a u b)(012) = a(0) * b(012), but (a u b)(012) = a(012) * b(2)
        self.assertEqual(K.cup(0, 2, v0, tri), 1)
        self.assertEqual(K.cup(0, 2, v2, tri), 0)
        self.assertEqual(K.cup(2, 0, tri, v2), 1)
        self.assertEqual(K.cup(2, 0, tri, v0), 0)


class TestTargetDimension(unittest.TestCase):
    """Where the map rank and the pattern rank actually differ."""

    def test_two_tori(self):
        K = torus_squared()
        self.assertEqual(K.betti(), [2, 4, 2])
        rows = K.product_matrix(1, 1)
        self.assertEqual(len(rows), 16)               # 4 x 4 pairs
        self.assertEqual(C.rank_of_rows(rows), 2)     # the map
        pattern = C.nonzero_pairs(rows, 4)
        self.assertEqual(C.rank_of_rows(pattern), 4)  # not the map
        # 4 of the 16 products are non-zero: u_i u v_i and v_i u u_i for the two
        # summands; u_i u u_i = 0 in the exterior algebra
        self.assertEqual(sum(bin(r).count("1") for r in pattern), 4)

    def test_two_tori_are_torsion_free(self):
        K = torus_squared()
        for p in range(1, len(K.levels) - 1):
            for _cochain, zero in K.bocksteins(p):
                self.assertTrue(zero, p)


class TestAsymmetricPairs(unittest.TestCase):
    def test_torus_wedge_sphere3(self):
        K = torus_wedge_sphere3()
        self.assertEqual(K.betti(), [1, 2, 1, 1])
        live = [(p, q, p + q) for p, q, ok, _why in C.live_pairs(K.betti()) if ok]
        self.assertIn((1, 2, 3), live)
        # zero by hand: u u uv = v u uv = 0 in the exterior algebra
        self.assertEqual(C.rank_of_rows(K.product_matrix(1, 2)), 0)
        self.assertEqual(C.rank_of_rows(K.product_matrix(1, 1)), 1)


class TestSubdivision(unittest.TestCase):
    """The ring is a homeomorphism invariant, so subdivision must not move it.

    What this pins is the *plumbing*: the cells of the subdivision are chains in
    the face poset, so their vertex counts have nothing to do with the vertex
    counts of the cells they refine, and any index or coface bug that survives a
    relabelling has to survive this too.

    What it does **not** pin is the split rule, and an earlier version of this
    docstring claimed it did.  Two injections refute that claim: restoring the
    old pattern-matrix `product_matrix` leaves this test green (the three torus
    fixtures are what fail), and swapping the split to compute `b u a` also
    leaves it green.  The reason is structural: an n-face has exactly two splits
    of the required sizes, `(p, q)` and `(q, p)`, and swapping them swaps the
    two arguments, which over F_2 is the same product -- so no rank-level or
    verdict-level test can separate them.  `TestAlexanderWhitneyFormula` works
    at the cochain level and does.
    """

    def test_every_product_rank_is_invariant(self):
        for name, make in (("torus", torus_3x3), ("rp2", rp2),
                           ("sphere", sphere),
                           ("wedge", wedge_circle_sphere),
                           ("torus v S3", torus_wedge_sphere3)):
            K = make()
            S = C.subdivide(K)
            self.assertEqual(S.betti(), K.betti(), name)
            self.assertEqual(C.coincident_products(S)[1],
                             C.coincident_products(K)[1], name)

    def test_the_subdivision_is_strictly_finer(self):
        K = torus_3x3()
        S = C.subdivide(K)
        self.assertGreater(sum(len(l) for l in S.levels),
                           sum(len(l) for l in K.levels))
        self.assertEqual(len(S.levels), len(K.levels))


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
            # the two products need not be the same cochain, but they are
            # the same class: their difference is a coboundary of degree 4
            self.assertEqual(
                K.reduce(K.cup(2, 2, a2, a2) ^ K.cup(2, 2, a, a), 3), 0)
            self.assertNotEqual(K.reduce(K.cup(2, 2, a2, a2), 3), 0)

    def test_the_ring_is_truncated_polynomial(self):
        # one class a in degree 2 with a^2 and a^3 non-zero, a^4 = 0 by degree
        b = self.K.betti()
        self.assertEqual((b[2], b[4], b[6]), (1, 1, 1))
        self.assertEqual(C.rank_of_rows(self.K.product_matrix(2, 2)), 1)
        self.assertEqual(C.rank_of_rows(self.K.product_matrix(2, 4)), 1)


class TestBockstein(unittest.TestCase):
    """Sq^1, which is non-zero exactly when the class is 2-torsion.

    The calibration has to work in both directions or a zero result is
    worthless: RP^2 must give a non-zero Bockstein and the torus must give zero.
    """

    def test_rp2_has_two_torsion_and_the_bockstein_sees_it(self):
        K = rp2()
        self.assertEqual(K.betti(), [1, 1, 1])
        flags = [zero for _cochain, zero in K.bocksteins(1)]
        self.assertEqual(flags, [False])            # H^1(RP^2;Z) = Z/2
        self.assertEqual([z for _c, z in K.bocksteins(2)], [True])

    def test_the_bockstein_of_rp2_is_the_square(self):
        K = rp2()
        a = K.cohomology_basis(1)[0]
        cochain, zero = K.bockstein(1, a)
        self.assertFalse(zero)
        # Sq^1 of the degree-one generator is its square, the generator of H^2
        self.assertEqual(
            K.reduce(cochain ^ K.cup(1, 1, a, a), 1), 0)

    def test_torsion_free_fixtures_have_zero_bockstein(self):
        for name, K in (("torus", torus_3x3()), ("sphere", sphere()),
                        ("wedge", wedge_circle_sphere()),
                        ("torus v S3", torus_wedge_sphere3())):
            for p in range(1, len(K.levels) - 1):
                for _cochain, zero in K.bocksteins(p):
                    self.assertTrue(zero, (name, p))

    def test_the_bockstein_is_representative_independent(self):
        K = rp2()
        a = K.cohomology_basis(1)[0]
        base, _ = K.bockstein(1, a)
        rng = random.Random(4)
        cols = K.coboundary_columns(0)
        for _ in range(5):
            x = rng.getrandbits(len(K.levels[0]))
            y, shift = x, 0
            while y:
                bit = y & -y
                y ^= bit
                shift ^= cols[bit.bit_length() - 1]
            other, _ = K.bockstein(1, a ^ shift)
            self.assertEqual(K.reduce(other ^ base, 1), 0)

    def test_a_non_cocycle_is_refused(self):
        K = rp2()
        with self.assertRaises(RuntimeError):
            K.bockstein(1, 1 << 0)                  # a single edge is not a cycle


class TestBocksteinArtifact(unittest.TestCase):
    PATH = os.path.join(HERE, "output", "bockstein.json")

    def load(self):
        if not os.path.exists(self.PATH):
            self.skipTest("artifact not built yet")
        with open(self.PATH, encoding="utf-8") as fh:
            return json.load(fh)

    def test_class_counts_follow_the_betti_numbers(self):
        a = self.load()
        total = 0
        for name in C.BOARD_ORDER:
            for tag in ("delta", "M"):
                row = a["boards"][name][tag]
                betti = C.EXPECTED_BETTI[(name, tag)]
                expect = sum(betti[p] for p in range(1, len(betti)))
                self.assertEqual(row["classes"], expect, (name, tag))
                self.assertEqual(sum(d["classes"] for d in row["degrees"]), expect)
                total += expect
        self.assertEqual(total, 2538)

    def test_no_class_is_detected_as_two_torsion(self):
        a = self.load()
        for name in C.BOARD_ORDER:
            for tag in ("delta", "M"):
                self.assertEqual(a["boards"][name][tag]["bockstein_nonzero"], 0,
                                 (name, tag))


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
                        self.assertEqual(
                            prod["shape"],
                            [row["betti"][prod["p"]] * row["betti"][prod["q"]],
                             row["betti"][prod["target"]]])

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
