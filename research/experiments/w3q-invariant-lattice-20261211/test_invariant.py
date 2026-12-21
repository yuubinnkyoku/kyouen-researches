"""Tests for round 85: the fixed chain complex and its integral homology."""

import importlib.util
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
R84 = os.path.join(EXP, "w3q-effective-homology-20261211")
R82 = os.path.join(EXP, "cap-complex-equivariant-20261209")
R65 = os.path.join(EXP, "cap-complex-morse-20261210")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


E = _load("effective84_test85", os.path.join(R84, "effective.py"))
I = _load("invariant85_test", os.path.join(HERE, "invariant.py"))


def mask(verts):
    out = 0
    for v in verts:
        out |= 1 << v
    return out


def levels_of(facets):
    faces = set()
    for f in facets:
        ids = tuple(sorted(f))
        for r in range(1, len(ids) + 1):
            for combo in _combinations(ids, r):
                faces.add(combo)
    by_dim = {}
    for face in faces:
        by_dim.setdefault(len(face) - 1, []).append(mask(face))
    return [sorted(by_dim.get(d, [])) for d in range(max(by_dim) + 1)]


def _combinations(items, r):
    if r == 0:
        yield ()
        return
    for i in range(len(items) - r + 1):
        for rest in _combinations(items[i + 1:], r - 1):
            yield (items[i],) + rest


def solves_integer(columns, target):
    """Whether ``target`` is an integer combination of ``columns`` (2x2, exact).

    Written out rather than delegated to Smith normal form so the torsion claim
    has a second route that does not share code with the first.
    """
    (a, c), (b, d) = columns[0], columns[1]
    det = a * d - b * c
    if det == 0:
        return None
    # Cramer: x = (target x col2) / det, y = (col1 x target) / det
    tx, ty = target
    x_num = tx * d - ty * b
    y_num = a * ty - c * tx
    if x_num % det or y_num % det:
        return False
    return (x_num // det, y_num // det)


class TestOrientationSign(unittest.TestCase):
    def test_identity_is_plus_one(self):
        self.assertEqual(I.orientation_sign((0, 1, 2), mask([0, 1, 2])), 1)
        self.assertEqual(I.orientation_sign((0, 1, 2), mask([0, 1])), 1)

    def test_transposition_on_a_triangle_flips(self):
        self.assertEqual(I.orientation_sign((1, 0, 2), mask([0, 1, 2])), -1)

    def test_three_cycle_on_a_triangle_is_even(self):
        self.assertEqual(I.orientation_sign((1, 2, 0), mask([0, 1, 2])), 1)

    def test_transposition_on_an_edge_flips(self):
        self.assertEqual(I.orientation_sign((1, 0), mask([0, 1])), -1)

    def test_a_vertex_has_no_sign(self):
        for p in ((1, 0, 2), (2, 0, 1)):
            self.assertEqual(I.orientation_sign(p, mask([0])), 1)


class TestOrbits(unittest.TestCase):
    def test_sizes_partition_the_level(self):
        levels = levels_of([(0, 1, 2)])
        record = I.orbit_structure(levels[1], [(1, 2, 0)])
        self.assertEqual(sum(record["sizes"]), len(levels[1]))

    def test_index_covers_every_cell(self):
        levels = levels_of([(0, 1, 2)])
        record = I.orbit_structure(levels[2], [(1, 2, 0)])
        self.assertEqual(set(record["index"]), set(levels[2]))

    def test_unstable_level_is_rejected(self):
        levels = [[mask([0]), mask([1])], [mask([0, 1])]]
        # The edge is a 2-cell orbit under the swap, but the level has no cells
        # outside it, so a level missing a vertex must raise.
        broken = [[mask([0])], [], [mask([0, 1])]]
        with self.assertRaises(RuntimeError):
            I.check_levels_stable(broken, [(1, 0)])
        I.check_levels_stable(levels, [(1, 0)])

    def test_dead_orbit_has_no_invariant_chain(self):
        record = I.orbit_structure([mask([0, 1])], [(1, 0)])
        self.assertEqual(record["live"], [])
        self.assertIsNone(record["coeffs"][0])


class TestControls(unittest.TestCase):
    def test_edge_swap_kills_the_edge(self):
        out = I.fixed_homology([[mask([0]), mask([1])], [mask([0, 1])]], [(1, 0)], E)
        self.assertEqual(out["betti"], [1, 0])
        self.assertEqual(out["live_orbits"], [1, 0])
        self.assertEqual(out["dead_orbits"], [0, 1])

    def test_unsigned_count_would_keep_the_edge(self):
        # The whole point of the signed action: as a G-set the edge orbit is
        # alive, and only the sign kills it.
        record = I.orbit_structure([mask([0, 1])], [(1, 0)])
        self.assertEqual(len(record["reps"]), 1)
        self.assertEqual(record["live"], [])

    def test_two_fixed_points(self):
        out = I.fixed_homology([[mask([0]), mask([1])]], [], E)
        self.assertEqual(out["betti"], [2])

    def test_triangle_z3(self):
        out = I.fixed_homology(levels_of([(0, 1, 2)]), [(1, 2, 0)], E)
        self.assertEqual(out["betti"], [1, 0, 0])
        self.assertEqual(out["torsion"], [[], [], []])

    def test_graph_triangle_sees_the_cycle(self):
        out = I.fixed_homology(levels_of([(0, 1), (1, 2), (0, 2)]), [(1, 2, 0)], E)
        self.assertEqual(out["betti"], [1, 1])

    def test_sphere_tet_z3(self):
        out = I.fixed_homology(
            levels_of([(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]),
            [(1, 2, 0, 3)], E)
        self.assertEqual(out["betti"], [1, 0, 1])
        self.assertEqual(out["torsion"], [[], [], []])

    def test_cone_z3(self):
        out = I.fixed_homology(
            levels_of([(0, 1), (1, 2), (0, 2), (0, 1, 3), (1, 2, 3), (0, 2, 3)]),
            [(1, 2, 0, 3)], E)
        self.assertEqual(out["betti"], [1, 0, 0])


class TestInvariant(unittest.TestCase):
    def test_plain_sum_is_not_invariant_when_signs_are_negative(self):
        chain = {mask([0, 1]): 1, mask([1, 2]): 1, mask([0, 2]): 1}
        self.assertFalse(I.check_invariant(chain, [(1, 2, 0)]))

    def test_twisted_sum_is_invariant(self):
        chain = {mask([0, 1]): 1, mask([1, 2]): 1, mask([0, 2]): -1}
        self.assertTrue(I.check_invariant(chain, [(1, 2, 0)]))


class TestTorsionWitness(unittest.TestCase):
    """The Z/3 of Delta(W(3,3)) verified without any Smith normal form.

    The invariant differential is d^G_3 = [[-1, -8], [0, -3]] on two live
    2-cell orbits and two live 3-cell orbits, so the cokernel is Z^2 / im.  The
    columns span (-1, 0) and (-8, -3).  Then (1, 0) is in the image, 3*(0, 1) is
    in the image, and (0, 1) is not: the quotient is Z/3 exactly.
    """

    COLUMNS = [(-1, 0), (-8, -3)]

    def test_column_gives_the_first_generator(self):
        self.assertEqual(solves_integer(self.COLUMNS, (1, 0)), (-1, 0))

    def test_three_times_the_second_generator_is_a_boundary(self):
        self.assertEqual(solves_integer(self.COLUMNS, (0, 3)), (8, -1))

    def test_the_second_generator_is_not_a_boundary(self):
        self.assertIs(solves_integer(self.COLUMNS, (0, 1)), False)

    def test_the_engine_agrees_on_the_same_matrix(self):
        self.assertEqual(
            [v for v in E.invariant_factors([[-1, -8], [0, -3]]) if v > 1], [3])

    def test_engine_and_determinant_agree_on_a_unit_matrix(self):
        self.assertEqual([v for v in E.invariant_factors([[1, 0], [0, 1]]) if v > 1], [])

    def test_non_divisible_diagonal_merges(self):
        # 2 does not divide 3, so the Smith form is (1, 6) and not (2, 3): the
        # reduced list holds one factor, and the determinant still matches.
        self.assertEqual([v for v in E.invariant_factors([[2, 0], [0, 3]]) if v > 1],
                         [6])

    def test_divisible_diagonal_stays(self):
        self.assertEqual([v for v in E.invariant_factors([[2, 0], [0, 6]]) if v > 1],
                         [2, 6])


class TestReferenceConvention(unittest.TestCase):
    """Pin the invariant differential itself, not just its homology.

    An invariant vector is not an orbit sum, so the coefficient of ``d(x_O)`` on
    a target orbit is read at that orbit's reference cell.  Reading the orbit sum
    instead gives different matrices, and for the tetrahedron it also gives
    different *homology* (``Z + Z/3`` instead of ``Z``), so the two controls
    already catch it.  These tests pin the matrices themselves, which is stronger
    and localises a mistake to one degree.  The values are computed by hand from
    the twisted chains: for the tetrahedron the invariant edge chains are
    ``e01+e12-e02`` (a cycle) and ``e03+e13+e23``, whose boundary is
    ``3*v3 - (v0+v1+v2)``.
    """

    def test_sphere_tet_d1(self):
        counts, cols, _info = I.fixed_complex(
            levels_of([(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]), [(1, 2, 0, 3)])
        self.assertEqual(counts, [2, 2, 2])
        self.assertEqual(cols[1], [{}, {0: -1, 1: 3}])

    def test_sphere_tet_d2(self):
        _counts, cols, _info = I.fixed_complex(
            levels_of([(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]), [(1, 2, 0, 3)])
        self.assertEqual(cols[2], [{0: 1}, {0: 1}])

    def test_cone_z3_d1(self):
        _counts, cols, _info = I.fixed_complex(
            levels_of([(0, 1), (1, 2), (0, 2), (0, 1, 3), (1, 2, 3), (0, 2, 3)]),
            [(1, 2, 0, 3)])
        self.assertEqual(cols[1], [{}, {0: -1, 1: 3}])

    def test_edge_swap_has_no_one_chains(self):
        counts, cols, _info = I.fixed_complex(
            [[mask([0]), mask([1])], [mask([0, 1])]], [(1, 0)])
        self.assertEqual(counts, [1, 0])
        self.assertEqual(cols[1], [])


class TestPublishedWitness(unittest.TestCase):
    """Check the torsion witness in the published artifact, not a literal copy.

    The tests above prove that *if* the invariant differential is
    ``[[-1,-8],[0,-3]]`` then the cokernel is ``Z/3``.  This test reads the
    differential out of ``output/invariant.json`` so the two halves are joined.
    """

    @classmethod
    def setUpClass(cls):
        path = os.path.join(HERE, "output", "invariant.json")
        if not os.path.exists(path):
            raise unittest.SkipTest("output/invariant.json is not built")
        import json
        with open(path, encoding="utf-8") as handle:
            cls.data = json.load(handle)

    def _witness(self, board, side):
        row = self.data["boards"][board]["sides"][side]
        self.assertTrue(row["torsion_witness"], "no witness recorded")
        degree, matrices = row["torsion_witness"][0]
        return degree, matrices

    def _columns(self, matrices):
        """The artifact stores columns as {row: value}; turn them into vectors."""
        width = 1 + max((int(r) for col in matrices for r in col), default=-1)
        return [[int(col.get(str(r), 0)) for r in range(width)] for col in matrices]

    def test_w33_delta_witness_is_the_z3_matrix(self):
        degree, matrices = self._witness("W(3,3)", "delta")
        self.assertEqual(degree, 2)
        self.assertEqual(self._columns(matrices), [[-1, 0], [-8, -3]])

    def test_w33_delta_cokernel_is_z3(self):
        _degree, matrices = self._witness("W(3,3)", "delta")
        cols = self._columns(matrices)
        flat = [(col[0], col[1]) for col in cols]
        self.assertEqual(solves_integer(flat, (1, 0)), (-1, 0))
        self.assertEqual(solves_integer(flat, (0, 3)), (8, -1))
        self.assertIs(solves_integer(flat, (0, 1)), False)

    def test_h34_delta_witness_is_triangular_with_determinant_30(self):
        degree, matrices = self._witness("H(3,4)", "delta")
        self.assertEqual(degree, 4)
        cols = self._columns(matrices)
        self.assertEqual(cols, [[-3, 0, 0], [-3, 2, 0], [0, -2, 5]])

    def test_h34_m_witness_has_determinant_6(self):
        degree, matrices = self._witness("H(3,4)", "M")
        self.assertEqual(degree, 4)
        self.assertEqual(self._columns(matrices), [[-3, 0], [-3, 2]])

    def test_torsion_primes_divide_the_group_order(self):
        for board, sides in self.data["boards"].items():
            order = sides["group"]["order"]
            for side in ("delta", "M"):
                for _degree, value, prime in sides["sides"][side]["torsion_primes"]:
                    self.assertEqual(order % prime, 0,
                                     "%s/%s: %d does not divide %d" % (board, side, prime, order))
                    self.assertEqual(value % prime, 0)


class TestLiveness(unittest.TestCase):
    """The live/dead split decided two ways must agree."""

    def test_stabiliser_parity_agrees_with_propagation(self):
        levels = levels_of([(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)])
        gens = [(1, 2, 0, 3)]
        elements = [tuple(range(4)), gens[0], (2, 0, 1, 3)]
        _counts, _cols, info = I.fixed_complex(levels, gens, elements=elements)
        self.assertEqual(info["orbits_liveness_checked"], sum(info["orbit_counts"]))

    def test_edge_swap_split_is_decided_by_the_stabiliser(self):
        record = I.orbit_structure([mask([0, 1])], [(1, 0)])
        self.assertEqual(I.liveness_by_stabiliser(record, [(0, 1), (1, 0)]), [True])

    def test_disagreement_raises(self):
        record = I.orbit_structure([mask([0, 1])], [(1, 0)])
        with self.assertRaises(RuntimeError):
            I.check_liveness(record, [(0, 1)])


class TestPartitionGate(unittest.TestCase):
    def test_wrong_partition_raises(self):
        record = [{"sizes": [2], "index": {1: 0}}]
        with self.assertRaises(RuntimeError):
            I.check_orbit_partition(record, [[mask([0]), mask([1]), mask([2])]])


if __name__ == "__main__":
    unittest.main()
