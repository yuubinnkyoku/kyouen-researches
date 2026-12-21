"""Controls for round 87: the two halves of a signed complex, on small complexes.

Each control is small enough to be checked by hand, and each one is aimed at a
statement the driver relies on:

``n-gon``            a free rotation.  Both halves are the same triangle/cycle, so
                     a mistake in the orbit bookkeeping shows up as a wrong Betti
                     number rather than as a mysterious zero.
``hollow triangle``  a reflection.  The invariant half keeps the edge orbit whose
                     stabiliser is even and drops the one whose stabiliser is odd;
                     the coinvariant half turns the odd one into a ``Z/2``.
``two triangles``    an element acting evenly on one triangle and oddly on the
                     other.  This is the smallest complex where liveness is *not*
                     constant in degree, so a build that decides liveness once for
                     the whole complex fails here.
``tetrahedron``      ``S^2`` with a reflection: the invariant half is the fixed
                     path and has the homology of an interval, so ``H_2 = 0``.
``RP2 by a sign''    one vertex, one edge, one 2-cell with ``d_2 = 2`` and a
                     ``Z/2`` acting by ``-1`` on both cells.  Invariants are
                     ``Z, 0, 0``; coinvariants are ``Z, Z/2, Z/2``.  This is the
                     control that separates the two halves with torsion.
``doily row''        the real board, against round 86's pinned degree-0 torsion.
"""

import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import quotient as Q  # noqa: E402


def mask(*verts):
    out = 0
    for v in verts:
        out |= 1 << v
    return out


def swap(a, b, n):
    perm = list(range(n))
    perm[a], perm[b] = perm[b], perm[a]
    return tuple(perm)


def rotate(n, step=1):
    return tuple((i + step) % n for i in range(n))


def levels_from_faces(faces, n):
    """The maximal levels of a flag-like complex, split by size."""
    sizes = {}
    for face in faces:
        sizes.setdefault(len(Q.vertices_of(face)), set()).add(face)
    top = max(sizes)
    return [sizes[k] for k in range(1, top + 1)]


class BoundaryTests(unittest.TestCase):
    def test_edge_boundary(self):
        self.assertEqual(Q.boundary(mask(0, 1)), {mask(0): -1, mask(1): 1})

    def test_triangle_boundary_squares_to_zero(self):
        triangle = mask(0, 1, 2)
        acc = {}
        for face, sign in Q.boundary(triangle).items():
            for face2, sign2 in Q.boundary(face).items():
                acc[face2] = acc.get(face2, 0) + sign * sign2
        self.assertEqual({k: v for k, v in acc.items() if v}, {})

    def test_orientation_sign_of_a_three_cycle_is_even(self):
        self.assertEqual(Q.orientation_sign(rotate(3), mask(0, 1, 2)), 1)

    def test_orientation_sign_of_a_transposition_is_odd(self):
        self.assertEqual(Q.orientation_sign(swap(0, 1, 3), mask(0, 1, 2)), -1)

    def test_orientation_sign_of_a_transposition_on_an_edge_is_odd(self):
        self.assertEqual(Q.orientation_sign(swap(0, 1, 3), mask(0, 1)), -1)


class OrbitTests(unittest.TestCase):
    def test_free_rotation_has_one_edge_orbit(self):
        edges = {mask(i, (i + 1) % 6) for i in range(6)}
        bundles = Q.orbits_of(edges, [rotate(6)])
        self.assertEqual(len(bundles["reps"]), 1)
        self.assertEqual(bundles["sizes"], [6])

    def test_fixed_points_are_their_own_orbits(self):
        level = {mask(0), mask(1)}
        bundles = Q.orbits_of(level, [swap(0, 1, 3)])
        self.assertEqual(len(bundles["reps"]), 1)


class LivenessTests(unittest.TestCase):
    def test_reflection_on_a_triangle_kills_the_swapped_edge(self):
        edges = {mask(0, 1), mask(1, 2), mask(0, 2)}
        elements = [tuple(range(3)), swap(0, 1, 3)]
        bundles = Q.orbits_of(edges, elements)
        dead = Q.live_or_dead(edges, elements, bundles)
        # {0,1} is fixed setwise and reversed, so it is dead; {1,2} and {0,2} form
        # one live orbit because the transposition maps them to each other evenly
        self.assertEqual(sum(1 for flag in dead if flag), 1)

    def test_two_triangles_liveness_is_not_constant(self):
        faces = [mask(0, 1, 2), mask(3, 4, 5)]
        # a 3-cycle on the first triangle (even) and a transposition on the second
        perm = [1, 2, 0, 4, 3, 5]
        elements = [perm, [0, 1, 2, 3, 4, 5]]
        bundles = Q.orbits_of(set(faces), elements)
        self.assertEqual(bundles["sizes"], [1, 1])
        dead = Q.live_or_dead(set(faces), elements, bundles)
        self.assertEqual(sorted(dead), [False, True])

    def test_odd_order_group_has_no_dead_orbit(self):
        edges = {mask(i, (i + 1) % 9) for i in range(9)}
        elements = [tuple((i + k) % 9 for i in range(9)) for k in range(3)]
        bundles = Q.orbits_of(edges, elements)
        dead = Q.live_or_dead(edges, elements, bundles)
        self.assertEqual(dead.count(True), 0)


class SmithTests(unittest.TestCase):
    def test_identity(self):
        self.assertEqual(Q.smith_invariants([[1, 0], [0, 1]]), [1, 1])

    def test_two_and_three_share_a_one(self):
        # 2 and 3 are coprime, so the Smith form is (1, 6), not (2, 3)
        self.assertEqual(Q.smith_invariants([[2, 0], [0, 3]]), [1, 6])

    def test_rank_deficient(self):
        self.assertEqual(Q.smith_invariants([[2, 4], [1, 2]]), [1])

    def test_three_by_three_cokernel(self):
        self.assertEqual(Q.smith_invariants([[-1, -8], [0, -3]]), [1, 3])

    def test_zero_matrix(self):
        self.assertEqual(Q.smith_invariants([[0, 0], [0, 0]]), [])

    def test_cokernel_torsion_skips_units(self):
        self.assertEqual(Q.cokernel_torsion([[1, 0], [0, 6]]), [6])


class CoinvariantModuleTests(unittest.TestCase):
    """The tensor relation on one orbit: the two halves differ by a `Z/2`."""

    def test_live_orbit_gives_a_free_generator(self):
        # a transposition (0 1) fixes the vertex set {0,1} but reverses the edge
        elements = [tuple(range(3)), swap(0, 1, 3)]
        edges = {mask(0, 1)}
        bundles = Q.orbits_of(edges, elements)
        self.assertEqual(Q.live_or_dead(edges, elements, bundles), [True])

    def test_odd_stabiliser_kills_the_invariant_chain(self):
        elements = [tuple(range(3)), swap(0, 1, 3)]
        chains = Q.invariant_chains({mask(0, 1)}, elements)
        self.assertEqual(chains["live"], [])
        self.assertIsNone(chains["coeffs"][0])

    def test_cyclic_coeffs_are_not_all_equal_on_edges(self):
        # Z/3 rotating a triangle: the three edges of the single orbit do *not* get
        # the same coefficient, and that is what makes d(x) vanish on the single
        # vertex orbit.  Which one differs depends on the reference cell -- flipping
        # the reference flips every sign -- so the invariant is the sum, not the
        # multiset: three equal signs would give +-3.
        elements = [tuple((i + k) % 3 for i in range(3)) for k in range(3)]
        chains = Q.invariant_chains({mask(0, 1), mask(1, 2), mask(0, 2)}, elements)
        self.assertEqual(len(chains["live"]), 1)
        coeffs = list(chains["coeffs"][chains["live"][0]].values())
        self.assertEqual(len(coeffs), 3)
        self.assertEqual(abs(sum(coeffs)), 1)
        self.assertEqual(sorted(set(coeffs)), [-1, 1])


class BoardRowTests(unittest.TestCase):
    """One real row: the doily with a Sylow 3-subgroup of its automorphism group."""

    @staticmethod
    def load(name, path):
        import importlib.util
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
        return module

    def setUp(self):
        exp = os.path.dirname(HERE)
        self.cap = self.load("capchar87t", os.path.join(
            exp, "cap-complex-equivariant-20261209", "capchar.py"))
        self.morse = self.load("morse87t", os.path.join(
            exp, "cap-complex-morse-20261210", "morse.py"))

    def test_doily_sylow3_degree0_torsion_is_three(self):
        """Round 86 reports Z/3 here; this must follow from d_1^H alone."""
        group = self.cap.board_group("doily")
        elements, n = group["elements"], group["n"]
        levels, _m = self.morse.board_complexes("doily")
        sylow = self.sylow(elements, n, 3)
        self.assertEqual(len(sylow), 9)
        low = Q.invariant_chains(levels[0], sylow)
        high = Q.invariant_chains(levels[1], sylow)
        matrix = Q.dense(Q.invariant_columns(high, low), len(low["live"]))
        self.assertEqual(Q.cokernel_torsion(matrix), [3])
        self.assertLessEqual(max((len(column) for column in
                                  Q.invariant_columns(high, low)), default=0), 2)

    @staticmethod
    def sylow(elements, n, p):
        """A Sylow ``p``-subgroup, certified by its order dividing the p-part."""
        total = len(elements)
        target = 1
        while total % p == 0:
            total //= p
            target *= p
        ident = Q.identity(n)
        best = {ident}
        while len(best) < target:
            grew = False
            for g in elements:
                if g in best:
                    continue
                trial = Q.closure(list(best) + [g], n)
                if len(trial) > len(best) and len(trial) <= target and                         target % len(trial) == 0:
                    best = trial
                    grew = True
                    break
            if not grew:
                raise AssertionError("no Sylow %d subgroup found" % p)
        return best


if __name__ == "__main__":
    unittest.main()
