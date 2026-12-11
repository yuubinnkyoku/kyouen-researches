"""Round 84 tests: the collapse rule, the controls, and the eight rows.

The board rows are the calibration: six of them are already published (round 78's
exact Smith normal forms) and two are the point of the round (round 66's exact
ranks, extended here to torsion).  A test that only re-read the artifact would
test nothing, so every row is recomputed from the complex.
"""

import importlib.util
import json
import os
import random
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


E = _load("effective84_test", os.path.join(HERE, "effective.py"))
M65 = _load("morse65_test84", os.path.join(EXP, "cap-complex-morse-20261210", "morse.py"))


def homology_of_facets(facets):
    counts, cols = E.from_facets(facets)
    cx = E.Chain(counts, cols)
    cx.collapse()
    survivor, residual = cx.residual()
    rows, _detail, _factors = E.homology(survivor, residual)
    return cx, cnt(counts), cnt(survivor), [(r["degree"], r["beta"], r["torsion"]) for r in rows]


def cnt(counts):
    return list(counts)


def board(name, side="delta"):
    levels, m_levels = M65.board_complexes(name)
    return m_levels if side == "M" else levels


RP2 = [(0, 1, 2), (0, 1, 3), (0, 2, 4), (0, 3, 5), (0, 4, 5),
       (1, 2, 5), (1, 3, 4), (1, 4, 5), (2, 3, 4), (2, 3, 5)]
SPHERE = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]


class TestBoundary(unittest.TestCase):
    def test_d_squared_zero_on_a_simplicial_complex(self):
        counts, cols = E.from_facets(RP2)
        self.assertEqual(E.Chain(counts, cols).check_d2(), 0)

    def test_orientation_is_the_standard_one(self):
        counts, cols = E.from_facets([(0, 1, 2)])
        self.assertEqual(counts, [3, 3, 1])
        self.assertEqual(cols[1][0], {0: -1, 1: 1})
        self.assertEqual(cols[2][0], {0: 1, 1: -1, 2: 1})

    def test_downward_closure_is_taken_not_trusted(self):
        counts, _cols = E.from_facets([(0, 1, 2)])
        self.assertEqual(counts, [3, 3, 1])

    def test_empty_input(self):
        counts, cols = E.from_facets([])
        self.assertEqual(counts, [])
        self.assertEqual([c for c in cols if c], [])


class TestCollapseRule(unittest.TestCase):
    def test_a_non_unit_pivot_is_refused(self):
        counts, cols = E.from_facets([(0, 1)])
        cols[1][0] = {0: 2, 1: -2}
        cx = E.Chain(counts, cols)
        with self.assertRaises(RuntimeError):
            cx._cancel(1, 0, 0)

    def test_a_pivot_whose_cell_sits_in_a_coface_is_allowed(self):
        # The general collapse does not need the deleted cell to be maximal:
        # d^2 = 0 forces its coefficient in the differential above to vanish
        # once the pivot row has been cleared.  Filled triangle: cancel the
        # vertex 0 against one of its edges, which does lie in the triangle.
        counts, cols = E.from_facets([(0, 1, 2)])
        cx = E.Chain(counts, cols)
        edge = min(cx.occ[1][0])
        self.assertTrue(cx.occ[2].get(edge))
        cx._cancel(1, 0, edge)
        survivor, residual = cx.residual()
        rows, _detail, _factors = E.homology(survivor, residual)
        self.assertEqual([row["beta"] for row in rows], [1, 0, 0])
        self.assertEqual(cx.check_d2(), 0)

    def test_a_single_column_row_needs_no_clearing_and_is_sound(self):
        # a path 0-1-2: the end vertex 0 has one edge, which is maximal.
        counts, cols = E.from_facets([(0, 1), (1, 2)])
        cx = E.Chain(counts, cols)
        cx.collapse()
        survivor, residual = cx.residual()
        rows, _detail, _factors = E.homology(survivor, residual)
        self.assertEqual(cnt(survivor), [1, 0])
        self.assertEqual(rows[0]["beta"], 1)

    def test_the_input_columns_are_not_mutated(self):
        # Two runs share one boundary table; a shallow copy let the first
        # collapse rewrite the second run's input, which is how an entire
        # afternoon of schedules disagreed with itself.
        counts, cols = E.from_facets(RP2)
        before = json.dumps([[sorted(c.items()) for c in level] for level in cols],
                            sort_keys=True)
        cx = E.Chain(counts, cols)
        cx.collapse()
        after = json.dumps([[sorted(c.items()) for c in level] for level in cols],
                           sort_keys=True)
        self.assertEqual(before, after)

    def test_check_d2_detects_a_corrupted_column(self):
        counts, cols = E.from_facets([(0, 1, 2)])
        cx = E.Chain(counts, cols)
        cx.cols[2][0] = {0: 1}
        self.assertNotEqual(cx.check_d2(), 0)

    def test_negative_betti_is_rejected(self):
        # d^2 != 0: the numbers are not a homology, and the readout says so.
        with self.assertRaises(RuntimeError):
            E.homology([1, 1, 1], [None, [{0: 1}], [{0: 3}]])
        self.assertEqual(E.invariant_factors([[3]]), [3])


class TestControls(unittest.TestCase):
    def test_rp2_keeps_its_two_torsion(self):
        cx, _before, survivor, hom = homology_of_facets(RP2)
        self.assertEqual(cx.check_d2(), 0)
        self.assertEqual(hom, [(0, 1, []), (1, 0, [2]), (2, 0, [])])
        self.assertNotEqual(survivor, [1, 0, 0])

    def test_sphere_collapses_to_one_cell(self):
        _cx, before, survivor, hom = homology_of_facets(SPHERE)
        self.assertEqual(E.euler(before), E.euler(survivor))
        self.assertEqual(hom, [(0, 1, []), (1, 0, []), (2, 1, [])])
        self.assertEqual(survivor, [1, 0, 1])

    def test_torus_collapses_to_its_minimal_complex(self):
        edges, tris = [], []
        for i in range(3):
            for j in range(3):
                a = 3 * i + j
                edges.append((a, 3 * i + (j + 1) % 3))
                edges.append((a, 3 * ((i + 1) % 3) + j))
        for i in range(3):
            for j in range(3):
                a, b = 3 * i + j, 3 * i + (j + 1) % 3
                c, d = 3 * ((i + 1) % 3) + j, 3 * ((i + 1) % 3) + (j + 1) % 3
                tris += [(a, b, d), (a, d, c)]
        _cx, _b, survivor, hom = homology_of_facets(edges + tris)
        self.assertEqual(survivor, [1, 2, 1])
        self.assertEqual(hom, [(0, 1, []), (1, 2, []), (2, 1, [])])

    def test_cone_over_rp2_is_contractible(self):
        cone = list(RP2) + [(v, 6) for v in range(6)]
        for a, b, c in RP2:
            cone += [(a, b, 6), (b, c, 6), (a, c, 6), (a, b, c, 6)]
        _cx, _b, survivor, hom = homology_of_facets(cone)
        self.assertEqual([row[1] for row in hom], [1, 0, 0, 0])
        self.assertFalse(any(row[2] for row in hom))
        self.assertEqual(survivor, [1, 0, 0, 0])

    def test_abstract_z3(self):
        cx = E.Chain([0, 1, 1], [None, [{}], [{0: 3}]])
        cx.collapse()
        survivor, residual = cx.residual()
        rows, _detail, _factors = E.homology(survivor, residual)
        self.assertEqual([(r["degree"], r["beta"], r["torsion"]) for r in rows],
                         [(0, 0, []), (1, 0, [3]), (2, 0, [])])

    def test_abstract_klein_model(self):
        cx = E.Chain([1, 2, 1], [None, [{}, {}], [{0: 2}]])
        cx.collapse()
        survivor, residual = cx.residual()
        rows, _detail, _factors = E.homology(survivor, residual)
        self.assertEqual([(r["degree"], r["beta"], r["torsion"]) for r in rows],
                         [(0, 1, []), (1, 1, [2]), (2, 0, [])])

    def test_relabelling_does_not_change_the_answer(self):
        rng = random.Random(20261211)
        want = homology_of_facets(RP2)[3]
        for _trial in range(3):
            perm = list(range(6))
            rng.shuffle(perm)
            moved = [tuple(perm[v] for v in f) for f in RP2]
            self.assertEqual(homology_of_facets(moved)[3], want)

    def test_invariant_factors_of_known_matrices(self):
        self.assertEqual(E.invariant_factors([[2, 0], [0, 6]]), [2, 6])
        self.assertEqual(E.invariant_factors([[2, 4], [0, 6]]), [2, 6])
        self.assertEqual(E.invariant_factors([[1, 0], [0, 1]]), [1, 1])
        self.assertEqual(E.invariant_factors([[0, 0], [0, 0]]), [])
        self.assertEqual(E.invariant_factors([[3]]), [3])


class TestBoards(unittest.TestCase):
    """Six rows are round 78's published Smith normal forms; two are new."""

    EXPECT = {
        ("doily", "M"): [1, 10, 0, 0, 0],
        ("doily", "delta"): [1, 0, 10, 0, 0],
        ("GQ(2,4)", "M"): [1, 0, 0, 190, 0, 0],
        ("GQ(2,4)", "delta"): [1, 0, 0, 0, 26, 0],
        ("W(3,3)", "M"): [1, 0, 1, 0, 1, 0, 1],
        ("W(3,3)", "delta"): [1, 0, 0, 89, 1, 0, 1],
        ("H(3,4)", "M"): [1, 0, 0, 1796, 0, 0, 0, 0, 0],
    }

    def _check(self, name, side):
        levels = board(name, side)
        counts = [len(level) for level in levels]
        cx = E.Chain(counts, E.boundary_columns(levels))
        cx.collapse()
        survivor, residual = cx.residual()
        rows, _detail, _factors = E.homology(survivor, residual)
        self.assertEqual(cx.check_d2(), 0)
        self.assertEqual(E.euler(counts), E.euler(survivor))
        hom = [(r["degree"], r["beta"], r["torsion"]) for r in rows]
        self.assertEqual([row[1] for row in hom], self.EXPECT[name, side])
        self.assertFalse(any(row[2] for row in hom), "no torsion expected")
        self.assertEqual(survivor, self.EXPECT[name, side],
                         "the collapse is expected to reach the minimal complex")
        return survivor

    def test_doily_M(self):
        self._check("doily", "M")

    def test_doily_delta(self):
        self._check("doily", "delta")

    def test_gq24_M(self):
        self._check("GQ(2,4)", "M")

    def test_gq24_delta(self):
        self._check("GQ(2,4)", "delta")

    def test_w33_M(self):
        self._check("W(3,3)", "M")

    def test_w33_delta(self):
        self._check("W(3,3)", "delta")

    def test_h34_M(self):
        self.assertEqual(self._check("H(3,4)", "M"),
                         [1, 0, 0, 1796, 0, 0, 0, 0, 0])

    def test_h34_delta(self):
        # The one survivor that is not minimal: three 3-cells survive next to
        # the 390 in degree 4, and the Smith normal form of that small block is
        # what settles the torsion question here.
        levels = board("H(3,4)", "delta")
        counts = [len(level) for level in levels]
        cx = E.Chain(counts, E.boundary_columns(levels))
        cx.collapse()
        survivor, residual = cx.residual()
        rows, detail, _factors = E.homology(survivor, residual)
        self.assertEqual(cx.check_d2(), 0)
        self.assertEqual(E.euler(counts), E.euler(survivor))
        self.assertEqual([r["beta"] for r in rows], [1, 0, 0, 0, 387, 24, 1, 0, 0])
        self.assertFalse(any(r["torsion"] for r in rows))
        # One schedule leaves three 3-cells and the Smith normal form settles
        # them; another absorbs them, which is the sharper statement.
        self.assertLessEqual(max(detail[p]["columns"] for p in detail), 530)
        cx2 = E.Chain(counts, E.boundary_columns(levels))
        cx2.collapse(upward=True)
        self.assertEqual(cx2.residual()[0], [r["beta"] for r in rows])


class TestArtifact(unittest.TestCase):
    """The published artifact must agree with a live recomputation."""

    def test_artifact_rows_match_a_live_run(self):
        path = os.path.join(HERE, "output", "effective.json")
        data = json.load(open(path, encoding="utf-8"))
        for key in ("doily/M", "doily/delta", "GQ(2,4)/M"):
            name, side = key.split("/")
            levels = board(name, side)
            counts = [len(level) for level in levels]
            cx = E.Chain(counts, E.boundary_columns(levels))
            cx.collapse()
            survivor, residual = cx.residual()
            rows, _detail, _factors = E.homology(survivor, residual)
            self.assertEqual(data["boards"][key]["survivor"], list(survivor))
            self.assertEqual(data["boards"][key]["betti"],
                             [r["beta"] for r in rows])

    def test_artifact_gates_are_all_true(self):
        path = os.path.join(HERE, "output", "effective.json")
        data = json.load(open(path, encoding="utf-8"))
        gates = data["gates"]
        for name in ("schedules_agree", "d_squared_zero", "euler_conserved",
                     "no_negative_betti", "no_torsion"):
            self.assertTrue(gates[name], name)
        self.assertEqual(gates["minimal_against_published"], 8)
        self.assertTrue(gates["no_smith_form_needed"])
        for key, value in data["boards"].items():
            self.assertEqual(value["betti"], value["published_betti"], key)
            self.assertTrue(value["zero_differential_schedules"], key)
        for name, value in data["controls"].items():
            self.assertTrue(value["ok"], name)


if __name__ == "__main__":
    unittest.main()
