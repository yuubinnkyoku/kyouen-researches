"""Round 88 controls: the block structure, on complexes small enough to check by hand.

The boards are not used here.  Every fixture is a cell complex on a handful of points
with an explicit permutation group, so each expectation can be read off by hand and
the module is tested independently of rounds 64-87.

The one structural claim that cannot be checked against a fixture -- that the
dead -> live block vanishes -- is tested for *teeth* instead: the predicates are shown
to fire on deliberately corrupted input, so a vacuous ``0`` cannot pass for a proof.
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import blocks as B  # noqa: E402


def mask(vertices):
    out = 0
    for v in vertices:
        out |= 1 << v
    return out


def levels_of(faces):
    """``facets``: ``{dimension: [vertex tuples]}`` -> a list of levels of bitmasks."""
    top = max(faces) if faces else 0
    return [sorted(mask(face) for face in faces.get(dim, []))
            for dim in range(top + 1)]


def subsets(n, size):
    out = []
    for combo in range(1 << n):
        if bin(combo).count("1") == size:
            out.append(tuple(v for v in range(n) if combo >> v & 1))
    return out


def swap(n, i, j):
    perm = list(range(n))
    perm[i], perm[j] = perm[j], perm[i]
    return tuple(perm)


def identity(n):
    return tuple(range(n))


def live_parity(record, levels):
    """The live complex ``A`` of a record, as a degree-indexed parity complex."""
    return B.parity([record["A"].get(deg, []) for deg in range(len(levels))])


FOUR = ["level-0", "level-1", "level-2", "level-3"]


def record4(a=None, b=None, c=None, e=None):
    """A hand-written record over ``FOUR`` levels, for the relation predicates.

    Four levels, so that ``E^2 = 0`` has a degree where it can actually fail: the
    degree-2 instance of ``E_{k-1} E_k`` always has an empty ``E_1`` on a three-level
    complex, because there is no dead orbit in degree 0 (a vertex has no sign).
    """
    given = {"A": a or {}, "B": b or {}, "C": c or {}, "E": e or {}}
    return {name: {deg: cols.get(deg, []) for deg in (1, 2, 3)}
            for name, cols in given.items()}


TRIANGLE = levels_of({0: subsets(3, 1), 1: subsets(3, 2), 2: subsets(3, 3)})
TRIANGLE_BOUNDARY = levels_of({0: subsets(3, 1), 1: subsets(3, 2)})
EDGE = levels_of({0: subsets(2, 1), 1: subsets(2, 2)})
TETRAHEDRON_BOUNDARY = levels_of({0: subsets(4, 1), 1: subsets(4, 2),
                                  2: subsets(4, 3)})
SQUARE = levels_of({0: [(0,), (1,), (2,), (3,)], 1: [(0, 1), (1, 2), (2, 3),
                                                     (0, 3)]})
C2 = [identity(3), swap(3, 0, 1)]
C2_EDGE = [identity(2), swap(2, 0, 1)]
C2_TETRA = [identity(4), swap(4, 0, 1)]


class Cells(unittest.TestCase):
    def test_boundary_of_a_triangle(self):
        self.assertEqual(B.boundary(mask((0, 1, 2))),
                         {mask((1, 2)): 1, mask((0, 2)): -1, mask((0, 1)): 1})

    def test_sign_only_counts_cells_containing_both_points(self):
        self.assertEqual(B.sign_of(swap(3, 0, 1), mask((0, 1, 2))), -1)
        self.assertEqual(B.sign_of(swap(3, 0, 1), mask((0, 2))), 1)
        self.assertEqual(B.sign_of(swap(3, 0, 1), mask((0, 1))), -1)
        self.assertEqual(B.sign_of(identity(3), mask((0, 1, 2))), 1)


class Orbits(unittest.TestCase):
    def test_trivial_group_is_the_identity_partition(self):
        record = B.orbits(TRIANGLE[1], [identity(3)])
        self.assertEqual(record["sizes"], [1] * 3)

    def test_swap_pairs_the_edges_through_the_fixed_vertex(self):
        record = B.orbits(TRIANGLE[1], C2)
        self.assertEqual(sorted(record["sizes"]), [1, 2])

    def test_representatives_are_the_smallest_cell(self):
        record = B.orbits(TRIANGLE[1], C2)
        self.assertEqual(record["reps"], sorted(record["reps"]))
        for cell in TRIANGLE[1]:
            self.assertIn(cell, record["index"])
        self.assertEqual(len(set(record["index"].values())), len(record["reps"]))

    def test_a_generator_that_leaves_the_level_is_an_error(self):
        with self.assertRaises(RuntimeError):
            B.orbits(TRIANGLE[2], [swap(4, 0, 3)])


class Liveness(unittest.TestCase):
    def test_an_edge_swapped_end_to_end_is_dead(self):
        record = B.bundle(EDGE[1], C2_EDGE)
        self.assertEqual(record["dead"], [True])
        self.assertEqual(record["live"], [])

    def test_the_swapped_triangle_is_dead_and_so_is_its_short_edge(self):
        record = B.bundle(TRIANGLE[2], C2)
        self.assertEqual(record["dead"], [True])
        record = B.bundle(TRIANGLE[1], C2)
        dead = [record["reps"][o] for o in range(len(record["reps"]))
                if record["dead"][o]]
        self.assertEqual(dead, [mask((0, 1))])
        self.assertEqual(len(record["live"]), 1)
        self.assertEqual(record["sizes"][record["live"][0]], 2)

    def test_a_fixed_vertex_is_live(self):
        record = B.bundle(TRIANGLE[0], C2)
        self.assertEqual(record["dead"], [False, False])

    def test_the_tetrahedron_splits_its_faces_by_whether_they_hold_both_points(self):
        record = B.bundle(TETRAHEDRON_BOUNDARY[2], C2_TETRA)
        dead = {record["reps"][o] for o in range(len(record["reps"]))
                if record["dead"][o]}
        self.assertEqual(dead, {mask((0, 1, 2)), mask((0, 1, 3))})
        self.assertEqual(len(record["reps"]), 3)

    def test_a_dead_orbit_has_no_coefficient_function(self):
        record = B.bundle(EDGE[1], C2_EDGE)
        self.assertEqual(record["coeffs"], [None])

    def test_the_witness_agrees_with_the_propagation(self):
        for levels, group in ((EDGE, C2_EDGE), (TRIANGLE, C2),
                              (TETRAHEDRON_BOUNDARY, C2_TETRA)):
            for level in levels:
                record = B.bundle(level, group)
                disagree, scanned = B.witness_count(level, group, record,
                                                    record["dead"])
                self.assertEqual(disagree, 0)
                self.assertGreater(scanned, 0)

    def test_the_witness_notices_a_corrupted_flag(self):
        record = B.bundle(EDGE[1], C2_EDGE)
        disagree, _scanned = B.witness_count(EDGE[1], C2_EDGE, record, [False])
        self.assertEqual(disagree, 1)


class Blocks(unittest.TestCase):
    def test_the_dead_to_live_block_vanishes_on_a_triangle(self):
        record = B.blocks(TRIANGLE, C2)
        rel = B.relations(record, TRIANGLE)
        self.assertEqual(rel["C_entries"], 0)
        self.assertEqual(rel["A_squared"], 0)
        self.assertEqual(rel["E_squared"], 0)
        self.assertEqual(rel["E_B_plus_B_A"], 0)

    def test_the_dead_to_live_block_vanishes_on_the_tetrahedron(self):
        record = B.blocks(TETRAHEDRON_BOUNDARY, C2_TETRA)
        self.assertEqual(B.relations(record, TETRAHEDRON_BOUNDARY)["C_entries"], 0)

    def test_the_dead_triangle_contributes_one_to_the_dead_short_edge(self):
        record = B.blocks(TRIANGLE, C2)
        self.assertEqual(record["E"][2], [{0: 1}])

    def test_the_live_part_of_the_swapped_triangle_is_two_vertices_one_edge(self):
        record = B.blocks(TRIANGLE, C2)
        self.assertEqual(record["live_counts"], [2, 1, 0])
        self.assertEqual(record["dead_counts"], [0, 1, 1])

    CLEAN_A = {1: [{0: 2}, {0: -3}], 2: [{0: 3, 1: 2}]}
    CLEAN_B = {1: [{}, {}], 2: [{}]}
    CLEAN_E = {1: [{}], 2: [{}]}

    def clean(self):
        return record4(a=self.CLEAN_A, b=self.CLEAN_B, e=self.CLEAN_E)

    def test_a_clean_synthetic_record_passes_every_relation(self):
        self.assertEqual(B.relations(self.clean(), FOUR),
                         {"A_squared": 0, "E_squared": 0, "E_B_plus_B_A": 0,
                          "C_entries": 0})

    def test_the_A_relation_fires(self):
        # 2*3 + (-3)*3 = -3, whereas 2*3 + (-3)*2 = 0 is the clean case
        record = record4(a={1: [{0: 2}, {0: -3}], 2: [{0: 3, 1: 3}]},
                         b=self.CLEAN_B, e=self.CLEAN_E)
        self.assertGreater(B.relations(record, FOUR)["A_squared"], 0)

    def test_the_E_relation_fires(self):
        record = record4(a=self.CLEAN_A, b=self.CLEAN_B,
                         e={1: [{0: 1}], 2: [{0: 1}]})
        self.assertGreater(B.relations(record, FOUR)["E_squared"], 0)

    def test_the_relation_fires_when_B_is_not_a_chain_map(self):
        record = record4(a=self.CLEAN_A, b={1: [{}, {}], 2: [{0: 1}]},
                         e={1: [{0: 1}], 2: [{}]})
        out = B.relations(record, FOUR)
        self.assertEqual(out["E_squared"], 0)
        self.assertEqual(out["A_squared"], 0)
        self.assertGreater(out["E_B_plus_B_A"], 0)

    def test_the_B_term_carries_content(self):
        """``B`` -> ``A`` must be able to fire by itself, with ``E`` blind to it.

        Every other fixture here has ``E_1 = [{}]`` and an empty ``B``, so the term
        ``B_{k-1} A_k`` would vanish identically and dropping it from ``relations``
        would go unnoticed.
        """
        record = record4(a={1: [{}, {}], 2: [{0: 1}]},
                         b={1: [{0: 1}, {}], 2: [{}]},
                         e={1: [{}], 2: [{}]})
        out = B.relations(record, FOUR)
        self.assertEqual(out["A_squared"], 0)
        self.assertEqual(out["E_squared"], 0)
        self.assertGreater(out["E_B_plus_B_A"], 0)
        # the same record without the B -> A contribution is clean, so the fire above
        # is that term and not the E -> B one
        record = record4(a={1: [{}, {}], 2: [{0: 1}]},
                         b={1: [{}, {}], 2: [{}]},
                         e={1: [{0: 1}], 2: [{}]})
        blind = B.relations(record, FOUR)
        self.assertEqual(blind["E_B_plus_B_A"], 0)
        self.assertEqual(blind["E_squared"], 0)

    def test_the_C_counter_fires_when_it_is_given_something(self):
        record = record4(a=self.CLEAN_A, b=self.CLEAN_B, e=self.CLEAN_E,
                         c={2: [{0: 1}]})
        self.assertGreater(B.relations(record, FOUR)["C_entries"], 0)


class InvariantHalf(unittest.TestCase):
    def test_the_trivial_group_reproduces_the_simplicial_boundary(self):
        record = B.blocks(TRIANGLE_BOUNDARY, [identity(3)])
        cols = B.invariant_columns(TRIANGLE_BOUNDARY, [identity(3)], record)
        # the edge {0,1} has boundary {1} - {0}, and every orbit is a single cell
        self.assertEqual(cols[1][0], {0: -1, 1: 1})

    def test_the_swapped_triangle_reads_the_target_at_its_reference_cell(self):
        record = B.blocks(TRIANGLE, C2)
        cols = B.invariant_columns(TRIANGLE, C2, record)
        live_vertices = [record["per"][0]["reps"][o]
                         for o in record["per"][0]["live"]]
        self.assertEqual(len(cols[1]), 1)
        column = cols[1][0]
        # x_O = {0,2} + {1,2}, whose boundary is 2{2} - {0} - {1}; the two vertex
        # orbits are {0,1} and {2}, and the reference cells are {0} and {2}.
        self.assertEqual(column, {live_vertices.index(mask((0,))): -1,
                                  live_vertices.index(mask((2,))): 2})

    def test_L_and_the_invariant_half_agree_on_rank_but_not_on_entries(self):
        record = B.blocks(TRIANGLE, C2)
        cols = B.invariant_columns(TRIANGLE, C2, record)
        self.assertEqual(B.betti_f2(record["live_counts"], live_parity(record, TRIANGLE)),
                         B.betti_f2(record["live_counts"], B.parity(cols)))
        self.assertNotEqual(record["A"][1], cols[1])


class Mod2(unittest.TestCase):
    def test_rank_of_a_parity_matrix(self):
        columns = [{0: 1, 1: 1}, {1: 1, 2: 1}, {0: 1, 2: 1}]
        self.assertEqual(B.rank_f2(columns, 3), 2)

    def test_a_triangle_without_its_face_has_one_mod_2_cycle(self):
        counts = [3, 3]
        cols = [None, [{0: 1, 1: 1}, {1: 1, 2: 1}, {0: 1, 2: 1}]]
        self.assertEqual(B.betti_f2(counts, cols), [1, 1])

    def test_the_columns_are_ordered_like_the_rows(self):
        """The bug that broke this round: orbit order is not the row order.

        On the swapped triangle the level-1 orbits sorted by their smallest cell are
        ``{0,1}`` (dead) then ``{0,2}`` (live), while the rows are live-first.  Emitting
        the columns in orbit order therefore misaligns them with the rows.
        """
        record = B.blocks(TRIANGLE, C2)
        counts, cols = B.combined_f2(TRIANGLE, record)
        self.assertEqual(counts, [2, 2, 1])
        shipped = 0
        for deg in range(2, len(counts)):
            for column in cols[deg]:
                acc = {}
                for row in column:
                    for row2 in cols[deg - 1][row]:
                        acc[row2] = (acc.get(row2, 0) + 1) % 2
                shipped += sum(1 for value in acc.values() if value)
        self.assertEqual(shipped, 0)
        # the same build with the columns in orbit order must fail
        orbit_order = [[] for _ in TRIANGLE]
        for deg in range(1, len(TRIANGLE)):
            above = record["per"][deg]
            below = record["per"][deg - 1]
            live_of = {o: i for i, o in enumerate(below["live"])}
            dead_of = {o: len(below["live"]) + i for i, o in enumerate(
                [o for o, f in enumerate(below["dead"]) if f])}
            for orbit in range(len(above["reps"])):
                column = {}
                for face, face_sign in B.boundary(above["reps"][orbit]).items():
                    row = below["index"][face]
                    if (face_sign * below["weight"][face]) % 2 == 0:
                        continue
                    target = dead_of[row] if below["dead"][row] else live_of[row]
                    column[target] = (column.get(target, 0) + 1) % 2
                orbit_order[deg].append({r: 1 for r, v in column.items() if v})
        wrong = 0
        for deg in range(2, len(TRIANGLE)):
            for column in orbit_order[deg]:
                acc = {}
                for row in column:
                    for row2 in orbit_order[deg - 1][row]:
                        acc[row2] = (acc.get(row2, 0) + 1) % 2
                wrong += sum(1 for value in acc.values() if value)
        self.assertGreater(wrong, 0)


class Homology(unittest.TestCase):
    def test_the_live_part_of_the_swapped_triangle_is_a_point(self):
        record = B.blocks(TRIANGLE, C2)
        self.assertEqual(record["live_counts"], [2, 1, 0])
        # nothing is live in degree 2, so L is two vertices joined by one live edge
        self.assertEqual(B.betti_f2(record["live_counts"],
                                    live_parity(record, TRIANGLE)), [1, 0, 0])

    def test_the_dead_part_of_the_swapped_triangle_is_acyclic(self):
        """The dead triangle bounds the dead short edge, so D is contractible."""
        record = B.blocks(TRIANGLE, C2)
        self.assertEqual(record["dead_counts"], [0, 1, 1])
        self.assertEqual(record["E"][1], [{}])
        self.assertEqual(B.betti_f2(record["dead_counts"], record["E"]), [0, 0, 0])

    def test_the_trivial_group_on_the_tetrahedron_boundary_is_a_sphere(self):
        group = [identity(4)]
        record = B.blocks(TETRAHEDRON_BOUNDARY, group)
        self.assertEqual(record["live_counts"], [4, 6, 4])
        self.assertEqual(record["dead_counts"], [0, 0, 0])
        self.assertEqual(B.betti_f2(record["live_counts"],
                                    live_parity(record, TETRAHEDRON_BOUNDARY)),
                         [1, 0, 1])

    def test_the_square_with_its_two_four_cycles(self):
        cols = B.parity([[], [{0: 1, 1: 1}, {1: 1, 2: 1}, {2: 1, 3: 1},
                                {0: 1, 3: 1}]])
        self.assertEqual(B.betti_f2([4, 4], cols), [1, 1])


if __name__ == "__main__":
    unittest.main()
