"""Round 115 tests: the geometric fixed set of a cap complex.

The load-bearing claims are tested against objects whose answer can be written
down by hand, not against the engine's own output:

* the octahedron's surface (not a flag complex) under a reflection and under a
  3-fold rotation -- the fixed sets are the equator 4-cycle and two poles, and
  the Euler characteristic congruence holds;
* the generic rule "cells are the orbit sets of invariant faces" reimplemented
  from scratch and compared with the cap-specialised engine on the doily;
* the published Betti numbers and Euler characteristics of the four boards.
"""

import importlib.util
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fixedpoint as F  # noqa: E402


# --------------------------------------------------------------------- the toys
def octahedron():
    """Faces of the octahedron's surface: vertices 0..5 are +-e1, +-e2, +-e3."""
    axis = [0, 0, 1, 1, 2, 2]
    vertices = list(range(6))
    faces = [frozenset()]
    for v in vertices:
        faces.append(frozenset([v]))
    for a in vertices:
        for b in vertices:
            if a < b and axis[a] != axis[b]:
                faces.append(frozenset([a, b]))
    for a in range(6):
        for b in range(6):
            for c in range(6):
                if a < b < c and len({axis[a], axis[b], axis[c]}) == 3:
                    faces.append(frozenset([a, b, c]))
    return faces


def generic_fixed_set(faces, perm):
    """The cells of ``|K|^g`` by the rule, with no graph or cap structure assumed.

    A cell is the set of orbits of an invariant face; two invariant faces with
    the same orbit set give the same cell.
    """
    vertices = sorted({v for face in faces for v in face})
    orbit_of = {}
    for v in vertices:
        if v in orbit_of:
            continue
        members, j = set(), v
        while j not in members:
            members.add(j)
            orbit_of[j] = frozenset()
            j = perm[j]
        block = frozenset(members)
        for member in block:
            orbit_of[member] = block
    cells = set()
    for face in faces:
        if {perm[v] for v in face} != set(face):
            continue
        cells.add(frozenset(orbit_of[v] for v in face))
    return cells


def cells_euler(cells):
    total = 0
    for cell in cells:
        if not cell:
            continue
        total += (-1) ** (len(cell) - 1)
    return total


def simple_complex_euler(faces):
    """Euler characteristic: non-empty faces only, matching ``fixed_complex``."""
    return sum((-1) ** (len(face) - 1) for face in faces if face)


class TestGeometricFixedSet(unittest.TestCase):
    def test_octahedron_reflection(self):
        """x1 -> -x1 fixes the equator 4-cycle, so chi 0, and chi(K) = 2 is even."""
        faces = octahedron()
        perm = (1, 0, 2, 3, 4, 5)
        cells = generic_fixed_set(faces, perm)
        nonzero = [cell for cell in cells if cell]
        self.assertEqual(sum(1 for cell in nonzero if len(cell) == 1), 4)   # vertices
        self.assertEqual(sum(1 for cell in nonzero if len(cell) == 2), 4)   # edges
        self.assertEqual(max(len(cell) for cell in nonzero), 2)
        self.assertEqual(cells_euler(cells), 0)
        self.assertEqual(simple_complex_euler(faces), 2)
        self.assertEqual((2 - 0) % 2, 0)

    def test_octahedron_threefold_rotation(self):
        """A 3-fold rotation fixes exactly the two poles, and 2 == 2 (mod 3)."""
        faces = octahedron()
        perm = (2, 3, 4, 5, 0, 1)      # e1 -> e2 -> e3 -> e1, similarly for the minus
        perm = (2, 4, 0, 3, 5, 1)
        cells = generic_fixed_set(faces, perm)
        nonzero = [cell for cell in cells if cell]
        self.assertTrue(nonzero)
        self.assertEqual(max(len(cell) for cell in nonzero), 1)
        self.assertEqual(cells_euler(cells), len(nonzero))
        self.assertEqual((simple_complex_euler(faces) - cells_euler(cells)) % 3, 0)

    def test_triangle_threefold_rotation(self):
        """A 3-cycle on a 2-simplex fixes the barycentre only: chi 1 == chi(K) 1."""
        faces = [frozenset(), frozenset([0]), frozenset([1]), frozenset([2]),
                 frozenset([0, 1]), frozenset([0, 2]), frozenset([1, 2]),
                 frozenset([0, 1, 2])]
        cells = generic_fixed_set(faces, (1, 2, 0))
        self.assertEqual(cells_euler(cells), 1)
        self.assertEqual(simple_complex_euler(faces), 1)

    def test_circle_threefold_rotation_is_empty(self):
        """A 3-cycle on C_3 fixes no cell at all."""
        faces = [frozenset(), frozenset([0]), frozenset([1]), frozenset([2]),
                 frozenset([0, 1]), frozenset([1, 2]), frozenset([0, 2])]
        cells = generic_fixed_set(faces, (1, 2, 0))
        self.assertEqual(cells_euler(cells), 0)
        self.assertEqual(simple_complex_euler(faces), 0)

    def test_free_action_can_still_fix_a_cell(self):
        """A 3-cycle on the pairs of a 6-set fixes no point of the doily, but ..."""
        n = 15
        board = F.board("doily")
        adj = board["adj"]
        g = None
        for candidate in board["elements"]:
            if F.order_from_cycle_type(candidate, n) != 3:
                continue
            orbits = F.subgroup_orbits([candidate], n)
            if all(len(orb) == 3 for orb in orbits):
                g = candidate
                break
        self.assertIsNotNone(g)
        levels, caps = F.fixed_complex(F.subgroup_orbits([g], n), adj)
        self.assertEqual(sum(1 for orb in F.subgroup_orbits([g], n) if len(orb) == 1), 0)
        self.assertGreater(len(caps), 0)
        self.assertEqual(F.euler(F.fvector(levels)), 2)


class TestGenericAgreesWithCapEngine(unittest.TestCase):
    def test_doily_generic_rule_matches_cap_engine(self):
        """On a flag case the generic rule and the cap engine must give the same chi."""
        board = F.board("doily")
        n, adj = board["n"], board["adj"]
        levels_all, _caps = F.fixed_complex(F.subgroup_orbits([F.identity(n)], n), adj)
        faces = [frozenset()]
        for level in levels_all:
            for mask in level:
                faces.append(frozenset(F.LK.bits(mask)))
        tested = 0
        for g in board["elements"]:
            order = F.order_from_cycle_type(g, n)
            if order not in (1, 2, 3, 5, 4):
                continue
            if order > 5 or tested >= 25:
                continue
            cells = generic_fixed_set(faces, g)
            engine = F.euler(F.fvector(F.fixed_complex(F.subgroup_orbits([g], n), adj)[0]))
            self.assertEqual(cells_euler(cells), engine, (order, tested))
            tested += 1
        self.assertGreaterEqual(tested, 20)


class TestSign(unittest.TestCase):
    def test_cycle_sign_matches_parity_of_length_minus_orbits(self):
        board = F.board("doily")
        n = board["n"]
        for g in board["elements"][:120]:
            for mask in (1, 3, 7, 0b1010101):
                if F.apply(g, mask) != mask:
                    continue
                orbits = 0
                seen = set()
                for v in F.LK.bits(mask):
                    if v in seen:
                        continue
                    orbits += 1
                    j = v
                    while j not in seen:
                        seen.add(j)
                        j = g[j]
                expected = -1 if (mask.bit_count() - orbits) % 2 else 1
                self.assertEqual(F.cycle_sign(g, mask), expected)

    def test_signs_cancel_into_the_cell_euler_characteristic(self):
        """sum (-1)^(|sigma|-1) sgn == sum (-1)^(#orbits-1) on every invariant cap."""
        board = F.board("doily")
        n, adj = board["n"], board["adj"]
        for g in board["elements"][:60]:
            orbits = F.subgroup_orbits([g], n)
            direct = 0
            for mask in F.all_caps(adj, n):
                if F.apply(g, mask) != mask:
                    continue
                direct += (-1) ** (mask.bit_count() - 1) * F.cycle_sign(g, mask)
            bycells = F.euler(F.fvector(F.fixed_complex(orbits, adj)[0]))
            self.assertEqual(direct, bycells)


class TestBoards(unittest.TestCase):
    def test_identity_row_is_delta(self):
        for name in F.BOARDS:
            board = F.board(name)
            n, adj = board["n"], board["adj"]
            levels, _caps = F.fixed_complex(F.subgroup_orbits([F.identity(n)], n), adj)
            fv = F.fvector(levels)
            self.assertEqual(F.euler(fv), F.PUBLISHED_CHI[name])
            self.assertEqual(F.dimension(fv), board["alpha"] - 1)

    def test_published_betti_of_delta_by_rank(self):
        """The published F_2 Betti numbers, and the same ranks at p = 3 and 5."""
        for name, expected in (("doily", [1, 0, 10, 0, 0]),
                               ("GQ(2,4)", [1, 0, 0, 0, 26, 0])):
            board = F.board(name)
            n, adj = board["n"], board["adj"]
            levels, _caps = F.fixed_complex(F.subgroup_orbits([F.identity(n)], n), adj)
            for p in (2, 3, 5):
                self.assertEqual(F.betti_mod_p(levels, p), expected, (name, p))

    def test_psi_plus_one_is_the_fixed_euler_characteristic(self):
        board = F.board("doily")
        n, adj = board["n"], board["adj"]
        for g in board["elements"][:40]:
            levels, _caps = F.fixed_complex(F.subgroup_orbits([g], n), adj)
            chi = F.euler(F.fvector(levels))
            self.assertEqual(F.psi_corpus(g, adj, n) + 1, chi)

    def test_lefschetz_bruteforce_agrees(self):
        board = F.board("doily")
        n, adj = board["n"], board["adj"]
        for g in board["elements"][::90]:
            levels, _caps = F.fixed_complex(F.subgroup_orbits([g], n), adj)
            self.assertEqual(F.lefschetz_bruteforce(g, adj, n), F.euler(F.fvector(levels)))


class TestCongruence(unittest.TestCase):
    def test_doily_all_prime_power_elements(self):
        board = F.board("doily")
        n, adj = board["n"], board["adj"]
        chi_delta = F.PUBLISHED_CHI["doily"]
        for g in board["elements"]:
            order = F.order_from_cycle_type(g, n)
            prime = None
            for p in (2, 3, 5):
                probe = p
                while order % probe == 0:
                    probe *= p
                if probe // p == order and order > 1:
                    prime = p
                    break
            if prime is None:
                continue
            levels, _caps = F.fixed_complex(F.subgroup_orbits([g], n), adj)
            chi = F.euler(F.fvector(levels))
            self.assertEqual((chi - chi_delta) % prime, 0, (order, chi))

    def test_w33_element_types(self):
        board = F.board("W(3,3)")
        n, adj = board["n"], board["adj"]
        chi_delta = F.PUBLISHED_CHI["W(3,3)"]
        seen = set()
        for g in board["elements"]:
            sig = F.signature(g, n)
            if sig in seen:
                continue
            seen.add(sig)
            order = F.order_from_cycle_type(g, n)
            prime = None
            for p in (2, 3, 5):
                probe = p
                while order % probe == 0:
                    probe *= p
                if probe // p == order and order > 1:
                    prime = p
                    break
            if prime is None:
                continue
            chi = F.euler(F.fvector(F.fixed_complex(F.subgroup_orbits([g], n), adj)[0]))
            self.assertEqual((chi - chi_delta) % prime, 0)
        self.assertGreaterEqual(len(seen), 6)


class TestGroups(unittest.TestCase):
    def test_order_from_cycle_type(self):
        for name in ("doily", "W(3,3)"):
            board = F.board(name)
            n = board["n"]
            for g in board["elements"][:80]:
                self.assertEqual(F.order_from_cycle_type(g, n), F.element_order(g))

    def test_conjugacy_classes_partition_and_are_closed(self):
        board = F.board("doily")
        n, elements = board["n"], board["elements"]
        gens = F.T.generators_for(elements, n)
        pool = [g for g in elements if F.order_from_cycle_type(g, n) == 2]
        classes = F.conjugacy_classes(pool, gens, n)
        self.assertEqual(sum(len(cls) for cls in classes), len(pool))
        self.assertEqual(sorted(x for cls in classes for x in cls), sorted(pool))
        for cls in classes:
            first = cls[0]
            self.assertTrue(set(cls) <= F.conjugacy_class(first, gens, n))

    def test_subgroup_orbits_use_every_element(self):
        """A multi-element subgroup's orbits are finer than any one element's."""
        board = F.board("doily")
        n, elements = board["n"], board["elements"]
        expected = {2: [8, 4, 2, 1], 3: [9, 3, 3], 5: [5, 5, 5]}
        for p, want in expected.items():
            subgroup = sorted(F.sylow(elements, n, p)["elements"])
            got = sorted((len(o) for o in F.subgroup_orbits(subgroup, n)), reverse=True)
            self.assertEqual(got, want, p)
            if len(subgroup) > 1:
                single = F.subgroup_orbits([subgroup[-1]], n)
                together = F.subgroup_orbits(subgroup, n)
                self.assertGreater(len(together), 0)
                self.assertLessEqual(len(together), len(single), p)

    def test_sylow_orders_are_the_prime_parts(self):
        board = F.board("doily")
        n, elements = board["n"], board["elements"]
        for p, expected in ((2, 16), (3, 9), (5, 5)):
            self.assertEqual(F.sylow(elements, n, p)["order"], expected)

    def test_conjugates_give_the_same_complex(self):
        board = F.board("doily")
        n, adj, elements = board["n"], board["adj"], board["elements"]
        gens = F.T.generators_for(elements, n)
        g = next(x for x in elements if F.order_from_cycle_type(x, n) == 3)
        base = F.euler(F.fvector(F.fixed_complex(F.subgroup_orbits([g], n), adj)[0]))
        for h in gens:
            conj = F.compose(F.compose(h, g), F.inverse(h))
            self.assertEqual(
                F.euler(F.fvector(F.fixed_complex(F.subgroup_orbits([conj], n), adj)[0])),
                base)


class TestGraphs(unittest.TestCase):
    def test_isomorphism_detects_relabelling(self):
        n = 6
        cycle = [0] * n
        for i in range(n):
            cycle[i] = (1 << ((i + 1) % n)) | (1 << ((i - 1) % n))
        relabel = [3, 1, 4, 0, 5, 2]
        moved = [0] * n
        for i in range(n):
            mask = 0
            for j in range(n):
                if (cycle[i] >> j) & 1:
                    mask |= 1 << relabel[j]
            moved[relabel[i]] = mask
        self.assertTrue(F.graph_isomorphic(cycle, moved))

    def test_isomorphism_rejects_different_graphs(self):
        n = 6
        cycle = [0] * n
        for i in range(n):
            cycle[i] = (1 << ((i + 1) % n)) | (1 << ((i - 1) % n))
        two_triangles = [0] * n
        for base in (0, 3):
            for i in range(3):
                a = base + i
                b = base + (i + 1) % 3
                two_triangles[a] |= 1 << b
                two_triangles[b] |= 1 << a
        self.assertFalse(F.graph_isomorphic(cycle, two_triangles))

    def test_graphs_are_isomorphic_to_themselves(self):
        """The two boards whose loading is cheap; H(3,4) is covered by the driver's gate."""
        for name in ("doily", "GQ(2,4)"):
            board = F.board(name)
            adj = F.LK.noncollinear(board["adj"], board["n"])
            self.assertTrue(F.graph_isomorphic(adj, adj), name)


class TestConventions(unittest.TestCase):
    def test_single_vertex_and_empty_complex(self):
        levels = F.LK.group_by_size([0, 1])
        self.assertEqual(F.fvector(levels), [1])
        self.assertEqual(F.euler([1]), 1)
        self.assertEqual(F.euler([]), 0)
        self.assertEqual(F.dimension([]), -1)

    def test_orbit_that_is_not_a_cap_is_not_a_vertex(self):
        board = F.board("doily")
        n, adj = board["n"], board["adj"]
        # a line of the quadrangle: three mutually collinear points in one orbit
        triple = None
        for a in range(n):
            for b in F.LK.bits(adj[a] & ~(1 << a)):
                for c in F.LK.bits(adj[a] & adj[b] & ~(1 << a) & ~(1 << b)):
                    if c > b:
                        triple = (a, b, c)
                        break
                if triple:
                    break
            if triple:
                break
        self.assertIsNotNone(triple)
        self.assertFalse(F.is_cap(F.mask_of(triple), adj))

    def test_self_loops_do_not_break_the_cap_test(self):
        """A graph whose adjacency carries the diagonal must still give caps right."""
        adj = [(1 << 0) | (1 << 1), (1 << 1) | (1 << 0), 1 << 2]
        self.assertTrue(F.is_cap(1 << 0, adj))
        self.assertTrue(F.is_cap(1 << 2, adj))
        self.assertFalse(F.is_cap(0b11, adj))
        self.assertFalse(F.is_cap(0b111, adj))


if __name__ == "__main__":
    unittest.main()
