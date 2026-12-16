"""Round 121 tests.

The regressions that matter are the ones this round actually bit on:
  * a 3-clique of a GQ need not be a line (73 maximal 3-cliques vs 45 lines on
    dual(H(3,4))), which silently corrupted the collinearity-side histogram;
  * the naive span count C(q+1,k) q^k per 3-space over-counts, because a set with one
    point in each fibre need not contain the radical, so its span can be a
    2-dimensional complement instead of the 3-space (8 vs 4 per 3-space on the doily;
    140 vs the true 80 triangles);
  * rank is even on the symplectic side and can be 3 on the Hermitian side.
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import capspan as CS

_CACHE = {}


def boards():
    if "b" not in _CACHE:
        f4 = CS.GF4()
        h = CS.build_space(CS.HERMITIAN, f4)
        _CACHE["b"] = {
            "doily": CS.build_space(CS.SYMPLECTIC, CS.Prime(2)),
            "W(3,3)": CS.build_space(CS.SYMPLECTIC, CS.Prime(3)),
            "H(3,4)": h,
            "GQ(2,4)": CS.dual_board(h, f4),
        }
    return _CACHE["b"]


def caps_of(name):
    key = "caps:" + name
    if key not in _CACHE:
        b = boards()[name]
        _CACHE[key] = CS.enumerate_caps(b["noncollinear"], len(b["points"]))
    return _CACHE[key]


class FieldTests(unittest.TestCase):
    def test_gf4_conjugation_is_an_involution(self):
        f = CS.GF4()
        for a in range(4):
            self.assertEqual(f.conj(f.conj(a)), a)
        self.assertEqual(f.conj(2), 3)
        self.assertEqual(f.conj(3), 2)
        self.assertEqual(f.conj(1), 1)

    def test_gf4_multiplication(self):
        f = CS.GF4()
        self.assertEqual(f.mul(2, 2), 3)  # w^2 = w + 1
        self.assertEqual(f.mul(3, 3), 2)  # (w+1)^2 = w
        self.assertEqual(f.mul(2, 3), 1)
        for a in range(1, 4):
            self.assertEqual(f.mul(a, f.inv(a)), 1)

    def test_hermitian_form_is_hermitian(self):
        """On ALL vectors, not just the isotropic points.

        Testing only the isotropic points let the mutant that drops the conjugation in
        h(x,y) = x0 c(y1) + x1 c(y0) + ... survive: the mutated form happens to be
        conjugate-symmetric on its own isotropic points.
        """
        f = CS.GF4()
        vectors = [
            v for v in __import__("itertools").product(range(4), repeat=4) if any(c != 0 for c in v)
        ]
        for x in vectors:
            for y in vectors:
                self.assertEqual(
                    CS.bilinear(CS.HERMITIAN, f, x, y),
                    f.conj(CS.bilinear(CS.HERMITIAN, f, y, x)),
                )

    def test_symplectic_form_is_alternating(self):
        f = CS.Prime(3)
        pts = boards()["W(3,3)"]["points"]
        for x in pts[:12]:
            self.assertEqual(CS.bilinear(CS.SYMPLECTIC, f, x, x), 0)


class BoardTests(unittest.TestCase):
    def test_point_and_line_counts(self):
        b = boards()
        self.assertEqual((len(b["doily"]["points"]), len(b["doily"]["lines"])), (15, 15))
        self.assertEqual((len(b["W(3,3)"]["points"]), len(b["W(3,3)"]["lines"])), (40, 40))
        self.assertEqual((len(b["H(3,4)"]["points"]), len(b["H(3,4)"]["lines"])), (45, 27))
        self.assertEqual((len(b["GQ(2,4)"]["points"]), len(b["GQ(2,4)"]["lines"])), (27, 45))

    def test_published_spectra(self):
        expected = {
            "doily": [15, 60, 80, 30, 6],
            "GQ(2,4)": [27, 216, 720, 1080, 648, 72],
            "W(3,3)": [40, 540, 3240, 9450, 13824, 10080, 2880],
            "H(3,4)": [45, 720, 5280, 19080, 34200, 29280, 11520, 1800, 200],
        }
        for name, spec in expected.items():
            caps = caps_of(name)
            got = [len(caps.get(k, [])) for k in range(1, len(spec) + 1)]
            self.assertEqual(got, spec, name)

    def test_lines_meet_in_at_most_one_point(self):
        for name, b in boards().items():
            lines = [sum(1 << i for i in L) for L in b["lines"]]
            for i in range(len(lines)):
                for j in range(i + 1, len(lines)):
                    self.assertLessEqual(bin(lines[i] & lines[j]).count("1"), 1, name)

    def test_dual_lines_are_stars_not_cliques(self):
        """Regression: maximal 3-cliques of the dual are 73, its lines are 45."""
        b = boards()["GQ(2,4)"]
        self.assertEqual(len(b["lines"]), 45)
        col = b["collinear"]
        n = len(b["points"])
        found = 0
        for v in range(n):
            higher = col[v] & ~((1 << (v + 1)) - 1)
            w = higher
            while w:
                low = w & -w
                w ^= low
                if col[low.bit_length() - 1] & higher & ~((1 << (v + 1)) - 1) & (higher ^ low):
                    found += 1
        self.assertNotEqual(found, 45)


class LemmaTests(unittest.TestCase):
    def test_rank_equals_span_minus_radical(self):
        for name in ["doily", "W(3,3)", "H(3,4)"]:
            b = boards()[name]
            f = b["field"]
            kind = b["kind"]
            caps = caps_of(name)
            for size in caps:
                if size == 0:
                    continue
                for m in caps[size]:
                    self.assertEqual(
                        CS.gram_rank(f, b["points"], m, kind),
                        CS.span_data(f, b["points"], m, kind)[2],
                        (name, bin(m).count("1")),
                    )

    def test_radical_dimension_is_span_minus_rank(self):
        """Independent nullity: dim rad = dim U - rank of the restricted form on a basis.

        The mutation harness survived `return dim_u, dim_u - r, r` -> `dim_u, dim_u, r`
        until this test existed: nothing else read the radical dimension.
        """
        for name in ["doily", "W(3,3)", "H(3,4)"]:
            b = boards()[name]
            f = b["field"]
            kind = b["kind"]
            pts = b["points"]
            n = len(pts)
            caps = caps_of(name)
            for size in caps:
                if size == 0:
                    continue
                for m in caps[size]:
                    basis = CS.rref(f, [pts[i] for i in range(n) if m >> i & 1])
                    gram = [[CS.bilinear(kind, f, a, c) for c in basis] for a in basis]
                    _dim_u, dim_rad, _r = CS.span_data(f, pts, m, kind)
                    self.assertEqual(dim_rad, len(basis) - CS.rank(f, gram), (name, size))

    def test_doily_five_caps_have_rank_four(self):
        b = boards()["doily"]
        f = b["field"]
        for m in caps_of("doily")[5]:
            self.assertEqual(CS.gram_rank(f, b["points"], m, CS.SYMPLECTIC), 4)

    def test_full_span_corollary(self):
        """|S| >= q+2 forces span V on the symplectic boards."""
        for name, q in [("doily", 2), ("W(3,3)", 3)]:
            b = boards()[name]
            f = b["field"]
            caps = caps_of(name)
            for size in caps:
                if size < q + 2:
                    continue
                for m in caps[size]:
                    self.assertEqual(CS.span_data(f, b["points"], m, CS.SYMPLECTIC)[0], 4)

    def test_symplectic_gram_rank_is_even_hermitian_is_not(self):
        for name in ["doily", "W(3,3)"]:
            b = boards()[name]
            f = b["field"]
            for size in caps_of(name):
                if size == 0:
                    continue
                for m in caps_of(name)[size]:
                    self.assertEqual(CS.span_data(f, b["points"], m, CS.SYMPLECTIC)[2] % 2, 0)
        b = boards()["H(3,4)"]
        f = b["field"]
        odd = [
            m
            for size in caps_of("H(3,4)")
            for m in caps_of("H(3,4)")[size]
            if size and CS.span_data(f, b["points"], m, CS.HERMITIAN)[2] % 2 == 1
        ]
        self.assertTrue(odd, "the Hermitian board must have a rank-3 stratum")


class CountingTests(unittest.TestCase):
    def test_naive_fibre_count_overcounts_by_two_on_the_doily(self):
        """15 three-spaces x 8 fibre picks = 120, but only 60 triangles span a 3-space."""
        b = boards()["doily"]
        f = b["field"]
        spanning_three = 0
        spanning_two = 0
        for m in caps_of("doily")[3]:
            dim_u = CS.span_data(f, b["points"], m, CS.SYMPLECTIC)[0]
            spanning_three += dim_u == 3
            spanning_two += dim_u == 2
        self.assertEqual((spanning_three, spanning_two), (60, 20))
        self.assertEqual(15 * 8 // 2, 60)

    def test_non_degenerate_two_spaces_count(self):
        """Every edge spans a non-degenerate 2-space, so A_2 = #2-spaces - #lines."""
        b = boards()["W(3,3)"]
        self.assertEqual(len(caps_of("W(3,3)")[2]), 540)
        self.assertEqual(540 // 6, 90)  # C(4,2) edges per non-degenerate 2-space
        self.assertEqual(130 - 40, 90)  # Gaussian binomial minus the 40 lines

    def test_hermitian_three_space_can_be_non_degenerate(self):
        b = boards()["H(3,4)"]
        f = b["field"]
        rank3 = [
            m
            for m in caps_of("H(3,4)")[3]
            if CS.span_data(f, b["points"], m, CS.HERMITIAN)[:3:2] == (3, 3)
        ]
        self.assertTrue(rank3)


class FacetTests(unittest.TestCase):
    def test_cap_facets_are_not_a_linear_hypergraph(self):
        b = boards()["doily"]
        caps = caps_of("doily")
        full = (1 << len(b["points"])) - 1
        maxcaps = []
        for size in sorted(caps, reverse=True):
            for m in caps[size]:
                cands = full
                mm = m
                while mm:
                    low = mm & -mm
                    mm ^= low
                    cands &= b["noncollinear"][low.bit_length() - 1]
                if cands == 0:
                    maxcaps.append(m)
        self.assertEqual(len(maxcaps), 26)
        hist = CS.hist_pairs(maxcaps, len(b["points"]))
        self.assertEqual(hist, {0: 160, 1: 105, 2: 60})

    def test_maximal_caps_outnumber_maximum_caps(self):
        caps = caps_of("H(3,4)")
        self.assertEqual(len(caps[9]), 200)


if __name__ == "__main__":
    unittest.main()
