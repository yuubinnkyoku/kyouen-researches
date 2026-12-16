"""Tests for the Fermat-cubic skeleton round.

Every test here is a calibration: it compares a fast path against a slow one, or
against a number published elsewhere in the corpus, so that a broken module makes
some test fail rather than making the artifact agree with itself.
"""

import itertools
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import census
import pg3
import skeleton
import theory


HERE = os.path.dirname(os.path.abspath(__file__))


def field(p, m=1, mod=None):
    return pg3.GF(p, m, mod)


class FieldTests(unittest.TestCase):
    def test_axioms_on_every_field(self):
        for p, m, mod in ((2, 2, [1, 1, 1]), (2, 3, [1, 1, 0, 1]), (5, 2, [2, 0, 1]),
                          (7, 1, None), (13, 1, None)):
            F = field(p, m, mod)
            elems = list(range(F.q))
            for a in elems[:6]:
                for b in elems[:6]:
                    self.assertEqual(F.add(a, b), F.add(b, a))
                    self.assertEqual(F.mul(a, b), F.mul(b, a))
                    if b:
                        self.assertEqual(F.div(F.mul(a, b), b), a)
            for a in elems:
                self.assertEqual(F.sub(a, a), 0)
                self.assertEqual(F.add(a, 0), a)
                self.assertEqual(F.mul(a, 1), a)
                if a:
                    self.assertEqual(F.mul(a, F.inv(a)), 1)
            for a in elems[:5]:
                for b in elems[:5]:
                    for c in elems[:5]:
                        self.assertEqual(F.mul(a, F.add(b, c)),
                                         F.add(F.mul(a, b), F.mul(a, c)))

    def test_cube_roots_of_minus_one(self):
        counts = {}
        for p, m, mod in ((2, 2, [1, 1, 1]), (2, 3, [1, 1, 0, 1]), (2, 4, [1, 1, 0, 0, 1]),
                          (5, 1, None), (7, 1, None), (11, 1, None), (13, 1, None),
                          (19, 1, None), (5, 2, [2, 0, 1])):
            F = field(p, m, mod)
            counts[F.q] = sum(1 for a in range(1, F.q) if F.cube(a) == F.neg(F.one))
        for q, c in counts.items():
            self.assertEqual(c, 3 if (q - 1) % 3 == 0 else 1, q)


class GeometryTests(unittest.TestCase):
    def test_line_enumeration_is_a_partial_linear_space(self):
        F = field(5)
        lines = pg3.lines(F)
        self.assertEqual(len(lines), (F.q ** 2 + 1) * (F.q ** 2 + F.q + 1))
        self.assertEqual(len({frozenset(L) for L in lines}), len(lines))
        for L in lines:
            self.assertEqual(len(L), F.q + 1)
        seen = set()
        for L in lines:
            for p in L:
                seen.add(p)
        self.assertEqual(len(seen), F.q ** 3 + F.q ** 2 + F.q + 1)
        sample = lines[:40]
        for a, b in itertools.combinations(sample, 2):
            self.assertLessEqual(len(a & b), 1)

    def test_closed_form_matches_exhaustive(self):
        for p, m, mod in ((2, 2, [1, 1, 1]), (7, 1, None)):
            F = field(p, m, mod)
            exhaustive = {frozenset(L) for L in pg3.fermat_lines(F, pg3.lines(F))}
            closed = {frozenset(L) for L in pg3.fermat_lines_closed_form(F)}
            self.assertEqual(exhaustive, closed, F.q)
            self.assertEqual(len(closed), 27)
        # the closed form needs a nontrivial cube root of unity, so it returns
        # nothing at q = 11 even though the surface carries three lines.
        F = field(11)
        self.assertEqual(pg3.fermat_lines_closed_form(F), [])
        self.assertEqual(len(pg3.fermat_lines(F, pg3.lines(F))), 3)

    def test_three_lines_when_three_does_not_divide(self):
        for p, m, mod in ((5, 1, None), (2, 3, [1, 1, 0, 1]), (11, 1, None)):
            F = field(p, m, mod)
            exhaustive = {frozenset(L) for L in pg3.fermat_lines(F, pg3.lines(F))}
            self.assertEqual(len(exhaustive), 3, F.q)

    def test_characteristic_three_is_a_cube(self):
        F = field(3)
        for v in itertools.product(range(3), repeat=4):
            total = F.add(F.add(v[0], v[1]), F.add(v[2], v[3]))
            self.assertEqual(pg3.fermat_value(F, v), F.cube(total), v)

    def test_two_is_degenerate(self):
        F = field(2)
        lines = pg3.fermat_lines(F, pg3.lines(F))
        self.assertEqual(len(lines), 7)
        points = {p for L in lines for p in L}
        self.assertEqual(len(points), 7)
        for p in points:
            self.assertEqual(sum(p) % 2, 0)


class SkeletonTests(unittest.TestCase):
    def plan(self, p, m, mod):
        F = field(p, m, mod)
        lines = pg3.fermat_lines_closed_form(F)
        return F, lines, skeleton.skeleton(F, lines)

    def test_tritangent_split(self):
        for spec in ((2, 2, [1, 1, 1]), (7, 1, None), (13, 1, None), (5, 2, [2, 0, 1])):
            F, lines, skel = self.plan(*spec)
            self.assertEqual(skel["tritangent_planes"], 45)
            self.assertEqual(skel["planes_by_zero_coefficients"], {"0": 27, "2": 18})

    def test_edge_and_diagonal_sets(self):
        F, lines, skel = self.plan(7, 1, None)
        covectors = {row[0] for row in skel["planes"]}
        self.assertEqual({u for u in covectors if skeleton.zero_count(u) == 2},
                         set(theory.edge_planes(F)))
        self.assertEqual({u for u in covectors if skeleton.zero_count(u) == 0},
                         set(theory.diagonal_orbit(F)))

    def test_double_points_are_the_triangle_vertices(self):
        F, lines, skel = self.plan(7, 1, None)
        vertices = set()
        for _u, _mem, z, kind, where in skel["planes"]:
            if kind == "triangle":
                vertices |= set(where)
        doubles = {p for p, v in skel["m_values"].items() if v == 1}
        self.assertEqual(vertices, doubles)
        self.assertEqual(len(doubles), 81)

    def test_criterion_matches_every_diagonal_plane(self):
        for spec in ((2, 2, [1, 1, 1]), (7, 1, None), (13, 1, None), (2, 4, [1, 1, 0, 0, 1])):
            F, lines, skel = self.plan(*spec)
            labels = theory.check_ordering(F, lines)
            for _u, mem, z, kind, _where in skel["planes"]:
                if z != 0:
                    continue
                first, second, third = sorted(labels[i] for i in mem)
                self.assertEqual({first[0], second[0], third[0]}, {0, 1, 2})
                self.assertEqual(theory.criterion_holds(F, first, second, third),
                                 kind == "concurrent", (F.q, mem))

    def test_representative_vertices(self):
        for p, m, mod in ((2, 2, [1, 1, 1]), (7, 1, None), (2, 4, [1, 1, 0, 0, 1])):
            F = field(p, m, mod)
            s, verts = theory.representative_vertices(F)
            self.assertEqual(s, F.neg(F.one))
            self.assertEqual(len(set(verts)), 1 if p == 2 else 3, (p, F.q))
            for v in verts:
                self.assertEqual(pg3.fermat_value(F, v), 0)

    def test_vertex_formula_against_computed_intersections(self):
        F = field(13)
        w = pg3.cube_root_unity(F)
        for i, j in itertools.product(range(3), repeat=2):
            z, zz = theory.twist(F, i), theory.twist(F, j)
            e, ee = theory.twist(F, (i + 1) % 3), theory.twist(F, (j + 2) % 3)
            line_a = [F.zero] * 4
            line_a[0], line_a[1] = F.one, F.neg(z)
            second = [F.zero] * 4
            second[2], second[3] = F.one, F.neg(zz)
            line_b = [F.zero] * 4
            line_b[0], line_b[2] = F.one, F.neg(e)
            other = [F.zero] * 4
            other[1], other[3] = F.one, F.neg(ee)
            try:
                computed = census.nullspace_one(F, [line_a, second, line_b, other])
            except AssertionError:
                self.assertNotEqual(F.mul(z, ee), F.mul(zz, e))
                continue
            self.assertEqual(computed, theory.vertex_ab(F, z, zz, e, ee))

    def test_profile_counts(self):
        F, lines, skel = self.plan(2, 4, [1, 1, 0, 0, 1])
        self.assertEqual(skel["per_line_first"], [0] * 12 + [2] * 5)
        self.assertEqual(sum(skel["per_line_first"]), 10)
        F, lines, skel = self.plan(13, 1, None)
        self.assertEqual(skel["per_line_first"], [0] * 6 + [1] * 6 + [2] * 2)
        self.assertEqual(sum(skel["per_line_first"]), 10)

    def test_cap_polynomial_reproduces_the_corpus(self):
        F = field(2, 2, [1, 1, 1])
        lines = pg3.fermat_lines_closed_form(F)
        counts = skeleton.cap_polynomial(skeleton.meeting_graph(lines))
        self.assertEqual(counts, [1, 27, 216, 720, 1080, 648, 72])

    def test_cap_polynomial_is_blind(self):
        polys = set()
        for p, m, mod in ((2, 2, [1, 1, 1]), (7, 1, None), (2, 3, [1, 1, 0, 1])):
            F = pg3.GF(p, m, mod)
            if len(pg3.fermat_lines_closed_form(F)) != 27:
                continue
            lines = pg3.fermat_lines_closed_form(F)
            polys.add(tuple(skeleton.cap_polynomial(skeleton.meeting_graph(lines))))
        self.assertEqual(len(polys), 1)


class ArtifactTests(unittest.TestCase):
    def test_artifact_is_gated_and_complete(self):
        with open(os.path.join(HERE, "output", "model.json"), encoding="utf-8") as fh:
            data = json.load(fh)
        self.assertEqual(data["gates_failed"], 0)
        self.assertGreaterEqual(data["gates_total"], 140)
        self.assertEqual(data["gates_total"], len(data["gates"]))
        self.assertEqual(data["theory"]["char2_eckardt_values"], [45])
        self.assertEqual(data["theory"]["odd_eckardt_values"], [18])
        self.assertEqual(data["theory"]["odd_double_values"], [81])
        for name, values in (("GF(4)", 45), ("GF(16)", 369), ("GF(64)", 1665),
                             ("GF(7)", 99), ("GF(13)", 261), ("GF(25)", 585)):
            self.assertEqual(data["fields"][name]["points_on_lines"], values, name)

    def test_artifact_has_no_timing(self):
        with open(os.path.join(HERE, "output", "model.json"), encoding="utf-8") as fh:
            text = fh.read()
        self.assertNotIn("elapsed", text)


if __name__ == "__main__":
    unittest.main()
