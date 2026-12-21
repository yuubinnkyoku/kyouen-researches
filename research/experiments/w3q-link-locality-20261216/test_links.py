"""Round 110 tests: the clique reading, the link identity, and the link census gates.

Every test either drives a shipped predicate or pins a number that is checked against
something outside this round (K2011's integral homology, K1990/K2021's published Betti
numbers, a hand complex with a known answer).
"""

import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import links as K  # noqa: E402

_BOARDS = {}


def board(name):
    if name not in _BOARDS:
        _BOARDS[name] = K.board_faces(name)
    return _BOARDS[name]


def faces_of(levels):
    return K.level_faces(levels)


def reduced_rows(rows, has_vertex=True):
    return {row[0]: row[1] for row in K.reduced(rows, has_vertex)}


class SmallComplexes(unittest.TestCase):
    """Hand complexes whose homology is known without a computer."""

    def test_point_is_contractible_not_a_sphere(self):
        levels = K.group_by_size({0, 1})
        rows = K.homology(levels, check=False)
        self.assertEqual(rows, [[0, 1, []]])
        self.assertIsNotNone(K.sphere_defect(levels, rows, 0))

    def test_two_points_is_the_zero_sphere(self):
        levels = K.group_by_size({0, 1, 2})
        rows = K.homology(levels, check=False)
        self.assertIsNone(K.sphere_defect(levels, rows, 0))

    def test_triangle_boundary_is_the_one_sphere(self):
        vertices = [1, 2, 4]
        levels = K.group_by_size(set(vertices) | {3, 5, 6})
        rows = K.homology(levels, check=False)
        self.assertIsNone(K.sphere_defect(levels, rows, 1))

    def test_filled_triangle_is_not_a_one_sphere(self):
        levels = K.group_by_size({1, 2, 4, 3, 5, 6, 7})
        rows = K.homology(levels, check=False)
        self.assertIsNotNone(K.sphere_defect(levels, rows, 1))

    def test_empty_complex_is_the_minus_one_sphere(self):
        self.assertIsNone(K.sphere_defect([], [], -1))
        self.assertIsNotNone(K.sphere_defect([], [], 0))

    def test_torsion_is_seen(self):
        """`RP^2`'s 6-vertex triangulation has `H_1 = Z/2`: the routine must find it."""
        # Faces of RP^2 on 6 vertices, a standard minimal triangulation.
        triples = [(1, 2, 3), (1, 2, 6), (1, 3, 4), (1, 4, 5), (1, 5, 6),
                   (2, 3, 5), (2, 4, 5), (2, 4, 6), (3, 4, 6), (3, 5, 6)]
        seen = set()
        for triple in triples:
            mask = 0
            for v in triple:
                mask |= 1 << v
            for size in (1, 2, 3):
                for sub in K.submasks(mask, size):
                    seen.add(sub)
        levels = K.group_by_size(seen)
        rows = K.homology(levels)
        torsion = [row[2] for row in rows if row[2]]
        self.assertEqual(torsion, [[2]])

    def test_boundary_square_is_checked(self):
        levels = K.group_by_size({1, 2, 4, 3, 5, 6})
        chain = K.boundary_chain(levels)
        K.check_square_zero(chain, "triangle")
        broken = [None, chain[1], [[1], [1], [1]]]
        with self.assertRaises(RuntimeError):
            K.check_square_zero(broken, "broken")


class ModTwo(unittest.TestCase):
    def test_rank_on_hand_matrices(self):
        self.assertEqual(K.rank_f2([1, 2, 3]), 2)         # e1, e2, e1+e2
        self.assertEqual(K.rank_f2([0, 0]), 0)
        self.assertEqual(K.rank_f2([1, 1, 1]), 1)

    def test_betti_f2_matches_integral_free_ranks(self):
        for name, side in (("doily", "delta"), ("doily", "M")):
            b = board(name)
            exact = K.homology(b[side], what="test")
            free = [row[1] for row in exact]
            self.assertEqual(K.betti_f2(b[side]), free)

    def test_betti_f2_sees_the_two_torsion(self):
        triples = [(1, 2, 3), (1, 2, 6), (1, 3, 4), (1, 4, 5), (1, 5, 6),
                   (2, 3, 5), (2, 4, 5), (2, 4, 6), (3, 4, 6), (3, 5, 6)]
        seen = set()
        for triple in triples:
            mask = 0
            for v in triple:
                mask |= 1 << v
            for size in (1, 2, 3):
                for sub in K.submasks(mask, size):
                    seen.add(sub)
        levels = K.group_by_size(seen)
        exact = reduced_rows(K.homology(levels))
        self.assertEqual(exact[1], 0)                     # free part of H_1 is zero
        self.assertGreaterEqual(K.betti_f2(levels)[1], 1)  # but Z/2 survives mod 2


class CliqueReading(unittest.TestCase):
    def test_delta_is_the_clique_complex_of_the_non_collinearity_graph(self):
        for name in K.BOARDS:
            b = board(name)
            clique = K.clique_complex((1 << b["n"]) - 1, b["nbr"])
            self.assertEqual(faces_of(clique), faces_of(b["delta"]), name)

    def test_face_counts_match_the_published_spectra(self):
        for name in K.BOARDS:
            b = board(name)
            self.assertEqual([len(level) for level in b["delta"]],
                             K.C.EXPECTED_SPECTRUM[name], name)
            self.assertEqual([len(level) for level in b["M"]],
                             K.C.EXPECTED_M_FVECTOR[name], name)

    def test_maximum_caps_are_the_published_size(self):
        for name in K.BOARDS:
            b = board(name)
            self.assertTrue(all(m.bit_count() == b["alpha"] for m in b["maxcaps"]), name)
            self.assertEqual(len(b["M"][-1]), len(b["maxcaps"]), name)


class Links(unittest.TestCase):
    def test_link_of_the_empty_face_is_the_whole_complex(self):
        b = board("doily")
        self.assertEqual(faces_of(K.link_delta(0, b["nbr"], b["n"])),
                         faces_of(b["delta"]))

    def test_link_of_a_vertex_uses_only_its_non_neighbours(self):
        """Regression: passing a vertex *index* where a mask belongs silently gives `Delta`."""
        b = board("W(3,3)")
        for v in (0, 7, 39):
            lk = K.link_delta(1 << v, b["nbr"], b["n"])
            seen = set()
            for face in faces_of(lk):
                seen |= set(K.bits(face))
            self.assertNotIn(v, seen)
            # The link is built on exactly the non-neighbours of `v`, no more and no less.
            self.assertEqual(seen, set(K.bits(b["nbr"][v])), v)

    def test_links_of_links_are_links(self):
        """`lk_{lk(sigma)}(v) = lk(sigma u {v})`, checked on real boards."""
        for name in ("doily", "GQ(2,4)", "W(3,3)"):
            b = board(name)
            checked = 0
            for degree in range(min(2, len(b["delta"]))):
                for rep in b["delta"][degree][:2]:
                    outer = K.link_delta(rep, b["nbr"], b["n"])
                    if not outer or not outer[0]:
                        continue
                    for v in K.bits(outer[0][0])[:2]:
                        inner = K.link_delta(rep | (1 << v), b["nbr"], b["n"])
                        two = K.link_inside(outer, v)
                        self.assertEqual(faces_of(inner), faces_of(two), (name, rep, v))
                        checked += 1
            self.assertGreater(checked, 0, name)

    def test_collapse_preserves_homology_and_actually_shrinks(self):
        """Drives `collapse`: gutting it must break something (mutation check found it did not)."""
        def sparse(rows):
            return {row[0]: (row[1], row[2]) for row in rows if row[1] or row[2]}

        b = board("doily")
        for face in (1, 3):
            lk = K.link_delta(face, b["nbr"], b["n"])
            core = K.collapse(lk)
            # The core has fewer degrees, so compare the nonzero groups, not the rows.
            self.assertEqual(sparse(K.homology(core, check=False)),
                             sparse(K.homology(lk, check=False)), face)
            self.assertLess(sum(len(level) for level in core),
                            sum(len(level) for level in lk), face)

    def test_doily_vertex_link_is_three_circles(self):
        """The control given to the opencode models: 8 vertices, 34 faces, `H~_1 = Z^3`."""
        b = board("doily")
        lk = K.link_delta(1, b["nbr"], b["n"])
        self.assertEqual(sum(len(level) for level in lk), 34)
        self.assertEqual(len(lk[0]), 8)
        rows = {row[0]: row[1] for row in K.reduced(K.homology(lk, check=False), True)}
        self.assertEqual(rows[1], 3)
        self.assertEqual(sum(value for key, value in rows.items() if key != 1), 0)


class Census(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = os.path.join(HERE, "output", "links.json")
        with open(path, encoding="utf-8") as handle:
            cls.data = json.load(handle)

    def test_gates_pass(self):
        gates = self.data["gates"]
        for name in K.BOARDS:
            self.assertTrue(gates["clique_is_delta"][name], name)
            self.assertTrue(gates["spectrum"][name], name)
            self.assertTrue(gates["M_fvector"][name], name)
            for side in K.SIDES:
                self.assertTrue(gates["euler"][name][side]["agree"], (name, side))
        for side in K.SIDES:
            self.assertTrue(gates["doily_dense"][side]["agree"], side)

    def test_w33_maximum_cap_complex_has_no_link_defect(self):
        record = self.data["boards"]["W(3,3)"]
        self.assertEqual(record["summary"]["M/defect"], 0)
        self.assertEqual(record["summary"]["M/sphere"], len(record["sides"]["M"]))
        # ... and the defect is not vacuous on the same board's full cap complex.
        self.assertGreater(record["summary"]["delta/defect"], 0)

    def test_the_sphere_link_locus_lies_inside_the_maximum_cap_span(self):
        for name in K.BOARDS:
            record = self.data["boards"][name]
            outside = sum(row["sphere_outside_M"] for row in record["sphere_locus"])
            self.assertEqual(outside, 0, name)

    def test_the_sphere_link_locus_is_strictly_smaller(self):
        for name in K.BOARDS:
            record = self.data["boards"][name]
            inside = sum(row["sphere_in_M"] for row in record["sphere_locus"])
            total = sum(row["faces_in_M"] for row in record["sphere_locus"])
            self.assertLess(inside, total, name)

    def test_delta_is_a_manifold_on_no_board(self):
        for name in K.BOARDS:
            record = self.data["boards"][name]
            self.assertGreater(record["summary"]["delta/defect"], 0, name)

    def test_only_one_board_has_a_manifold_maximum_cap_complex(self):
        clean = [name for name in K.BOARDS
                 if self.data["boards"][name]["summary"]["M/defect"] == 0]
        self.assertEqual(clean, ["W(3,3)"])

    def test_exact_and_mod_two_verdicts_are_counted_separately(self):
        for name in K.BOARDS:
            summary = self.data["boards"][name]["summary"]
            for side in K.SIDES:
                orbits = len(self.data["boards"][name]["sides"][side])
                total = sum(summary["%s/%s" % (side, method)]
                            for method in ("exact", "mod2", "trivial", "dimension"))
                self.assertEqual(total, orbits, (name, side))


if __name__ == "__main__":
    unittest.main(verbosity=2)
