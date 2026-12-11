"""Tests for round 86's transfer module.

The two integration tests at the end are the ones that matter:

``test_inclusion_expands_invariant_chains`` derives the inclusion matrix a second
time, cell by cell, and compares.  ``transfer.inclusion_columns`` reads one
coefficient per ``H``-orbit (at its reference cell), which is what the
normalisation allows; the test sums over *all* cells of the orbit instead.  The
two agree only because ``coeff`` is a cocycle, so a slip in the reference-cell
convention shows up here and nowhere else.

``test_inclusion_is_a_chain_map`` recomputes both differentials and checks
``d_H i = i d_G``, which is the assertion that makes the transfer argument apply.
"""

import importlib.util
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
R85 = os.path.join(EXP, "w3q-invariant-lattice-20261211")

sys.path.insert(0, HERE)
import transfer as T  # noqa: E402


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


I = _load("invariant86_tests", os.path.join(R85, "invariant.py"))


# ------------------------------------------------------------------- fixtures
def mask(*verts):
    out = 0
    for v in verts:
        out |= 1 << v
    return out


def triangle_levels():
    """The filled triangle on 3 vertices, as bitmask levels."""
    return [
        [mask(0), mask(1), mask(2)],
        [mask(0, 1), mask(1, 2), mask(0, 2)],
        [mask(0, 1, 2)],
    ]


def edge_levels():
    """One edge with its two ends."""
    return [[mask(0), mask(1)], [mask(0, 1)]]


def swap01(n=3):
    out = list(range(n))
    out[0], out[1] = 1, 0
    return tuple(out)


def rotate012(n=3):
    return tuple((i + 1) % 3 if i < 3 else i for i in range(n))


# ----------------------------------------------------------------- arithmetic
class TestArithmetic(unittest.TestCase):
    def test_element_order(self):
        self.assertEqual(T.element_order(tuple(range(4))), 1)
        self.assertEqual(T.element_order(swap01(4)), 2)
        self.assertEqual(T.element_order(rotate012(4)), 3)
        self.assertEqual(T.element_order((1, 2, 3, 0)), 4)
        # A 3-cycle times a transposition on 5 points has order 6.
        self.assertEqual(T.element_order((1, 2, 0, 4, 3)), 6)

    def test_p_power_part(self):
        self.assertEqual(T.p_power_part(51840, 2), 128)
        self.assertEqual(T.p_power_part(51840, 3), 81)
        self.assertEqual(T.p_power_part(51840, 5), 5)
        self.assertEqual(T.p_power_part(51840, 7), 1)
        self.assertEqual(T.p_power_part(1, 2), 1)

    def test_prime_factors(self):
        self.assertEqual(T.prime_factors(1), [])
        self.assertEqual(T.prime_factors(30), [2, 3, 5])
        self.assertEqual(T.prime_factors(128), [2])
        self.assertEqual(T.prime_factors(97), [97])

    def test_order_is_p_power(self):
        self.assertTrue(T.order_is_p_power(1, 2))
        self.assertTrue(T.order_is_p_power(16, 2))
        self.assertFalse(T.order_is_p_power(48, 2))

    def test_exponent(self):
        self.assertEqual(T._exponent(128, 2), 7)
        self.assertEqual(T._exponent(81, 3), 4)
        self.assertEqual(T._exponent(1, 5), 0)


# ---------------------------------------------------------------- sylow search
class TestSylow(unittest.TestCase):
    def test_s3(self):
        """S_3 has order 6: Sylow 2 has order 2, Sylow 3 has order 3."""
        elements = [g for g in _permutations(3)]
        for p, want in ((2, 2), (3, 3)):
            found = T.sylow_subgroup(elements, 3, p)
            self.assertEqual(found["order"], want)
            self.assertEqual(found["index"], 6 // want)
            self.assertEqual(len(found["elements"]), want)

    def test_s4_two(self):
        """S_4 has order 24 = 2^3 * 3, so a Sylow 2 has order 8."""
        elements = [g for g in _permutations(4)]
        found = T.sylow_subgroup(elements, 4, 2)
        self.assertEqual(found["order"], 8)
        self.assertEqual(found["exponent"], 3)
        self.assertEqual(found["index"], 3)

    def test_a4_two(self):
        """A_4 has order 12 = 2^2 * 3, so a Sylow 2 has order 4 (a Klein four)."""
        even = [g for g in _permutations(4) if _sign(g) > 0]
        self.assertEqual(len(even), 12)
        found = T.sylow_subgroup(even, 4, 2)
        self.assertEqual(found["order"], 4)
        # Every nonidentity element of a Klein four group has order 2.
        orders = sorted({T.element_order(g) for g in found["elements"]})
        self.assertEqual(orders, [1, 2])

    def test_rejects_non_divisor(self):
        elements = [g for g in _permutations(3)]
        with self.assertRaises(ValueError):
            T.sylow_subgroup(elements, 3, 5)

    def test_generators_for_closes(self):
        elements = [g for g in _permutations(4)]
        found = T.sylow_subgroup(elements, 4, 2)
        gens = T.generators_for(found["elements"], 4)
        self.assertEqual(T.closure_bounded(gens, 4, 8), found["elements"])

    def test_dead_orbit_needs_an_odd_stabiliser(self):
        """A dead orbit exists for the edge swap and for the fixed triangle."""

        records = T.orbit_records(edge_levels(), [swap01(2)], I)
        # The two vertices form one orbit; both are 0-simplices, always even.
        self.assertEqual(len(records[0]["live"]), 1)
        # The edge is fixed as a set and the swap reverses its orientation.
        self.assertEqual(records[1]["live"], [])
        self.assertIsNone(records[1]["coeffs"][0])

    def test_odd_order_has_no_dead_orbit(self):
        """Statement B: a group of odd order has no orientation-reversing element."""

        # Both fixtures must be stable under the 3-cycle.  The edge level is not
        # (the rotation sends vertex 2 to 0, so it leaves the level) and
        # ``orbit_structure`` then invents a size-3 orbit outside it.
        for levels in (triangle_levels(), [[mask(0), mask(1), mask(2)]]):
            for record in T.orbit_records(levels, [rotate012(3)], I):
                self.assertTrue(record["reps"])
                for orbit in range(len(record["reps"])):
                    self.assertIsNotNone(record["coeffs"][orbit])


# ------------------------------------------------------------- p-primary data
class TestPPrimary(unittest.TestCase):
    def test_p_primary_torsion(self):
        self.assertEqual(T.p_primary_torsion([30], 2), [2])
        self.assertEqual(T.p_primary_torsion([30], 3), [3])
        self.assertEqual(T.p_primary_torsion([30], 5), [5])
        self.assertEqual(T.p_primary_torsion([30], 7), [])
        self.assertEqual(T.p_primary_torsion([6, 1], 2), [2])

    def test_multiset_contains(self):
        self.assertTrue(T.multiset_contains([2, 2, 2, 2], [2, 2]))
        self.assertFalse(T.multiset_contains([2, 2], [2, 2, 2]))
        self.assertTrue(T.multiset_contains([4, 8], [8]))

    def test_split_check_accepts(self):
        fixed = [[3, 0, [6]]]
        local = [[3, 0, [2, 3]]]
        for p in (2, 3):
            out = T.split_check(fixed, local, p)
            self.assertTrue(all(row["rank_ok"] and row["torsion_ok"] for row in out))

    def test_split_check_rejects_missing_torsion(self):
        """A gate that cannot fail is not a gate: this one has to reject."""

        fixed = [[3, 0, [6]]]
        local = [[3, 0, [2]]]
        out = T.split_check(fixed, local, 3)
        self.assertFalse(out[0]["torsion_ok"])

    def test_split_check_rejects_rank_drop(self):
        fixed = [[3, 5, []]]
        local = [[3, 2, []]]
        out = T.split_check(fixed, local, 7)
        self.assertFalse(out[0]["rank_ok"])

    def test_split_check_ignores_other_primes(self):
        fixed = [[3, 1, [6]]]
        local = [[3, 1, [2, 3]]]
        out = T.split_check(fixed, local, 5)
        self.assertTrue(out[0]["rank_ok"] and out[0]["torsion_ok"])


# ------------------------------------------------------------------- inclusion
def _reconstruct(records_local, degree, column):
    """Expand an inclusion column back into a chain, using the local basis.

    The column gives coefficients of local invariant chains; this walks each of
    those chains over all its cells.  Nothing here reads a reference cell of the
    *global* orbit, so a coefficient off by a factor of the orbit size -- the
    inner-product reading ``sum_c coeff_G(c) coeff_H(c)``, which equals
    ``|O'| coeff_G(ref)`` -- shows up as a mismatch.
    """
    out = {}
    for row, value in column.items():
        for cell, sign in records_local[degree]["coeffs"][row].items():
            out[cell] = out.get(cell, 0) + value * sign
    return {cell: value for cell, value in out.items() if value}


class TestInclusion(unittest.TestCase):
    def test_inclusion_reconstructs_invariant_chains(self):
        """Statement C: the column, expanded in the local basis, is ``x_O``.

        The fixtures include ``H`` both trivial and nontrivial (``A_3`` inside
        ``S_3``, and ``H = G``).  With ``H`` trivial every local orbit is a
        single cell and both readings coincide, so a test that only used trivial
        ``H`` could not tell the two normalisations apart.
        """

        cases = (
            (triangle_levels(), [swap01(3)], []),
            (triangle_levels(), [rotate012(3)], []),
            (triangle_levels(), [rotate012(3)], [rotate012(3)]),
            (triangle_levels(), [swap01(3), rotate012(3)], [rotate012(3)]),
            (edge_levels(), [swap01(2)], []),
        )
        for levels, gens_global, gens_local in cases:
            records_global = T.orbit_records(levels, gens_global, I)
            records_local = T.orbit_records(levels, gens_local, I)
            inclusion = T.inclusion_columns(records_global, records_local)
            for degree in range(len(levels)):
                for column, orbit in enumerate(records_global[degree]["live"]):
                    rebuilt = _reconstruct(records_local, degree,
                                           inclusion[degree]["cols"][column])
                    self.assertEqual(rebuilt,
                                     records_global[degree]["coeffs"][orbit],
                                     (len(levels), degree, column))

    def test_the_other_reading_is_actually_different(self):
        """The inner-product reading is |O'| times the right coefficient.

        If the two agreed on every fixture, the reconstruction test could not
        separate them.  On an edge with ``H = G`` the orbit has size 2, the inner
        product is 2 and the coefficient is 1.
        """

        levels = edge_levels()
        records = T.orbit_records(levels, [swap01(2)], I)
        orbit = records[0]["live"][0]
        self.assertEqual(records[0]["sizes"][orbit], 2)
        inner = sum(value * records[0]["coeffs"][orbit][cell]
                    for cell, value in records[0]["coeffs"][orbit].items())
        self.assertEqual(inner, 2)

    def test_inclusion_is_a_chain_map(self):
        """``d_H i = i d_G`` on the small controls, computed twice."""

        cases = (
            (triangle_levels(), [swap01(3)], []),
            (triangle_levels(), [swap01(3), rotate012(3)], [swap01(3)]),
            (triangle_levels(), [swap01(3), rotate012(3)], [rotate012(3)]),
            (edge_levels(), [swap01(2)], []),
        )
        for levels, gens_global, gens_local in cases:
            records_global = T.orbit_records(levels, gens_global, I)
            records_local = T.orbit_records(levels, gens_local, I)
            counts_g, cols_g, _info_g = I.fixed_complex(levels, gens_global)
            counts_l, cols_l, _info_l = I.fixed_complex(levels, gens_local)
            inclusion = T.inclusion_columns(records_global, records_local)
            checked = T.check_inclusion_chain_map(cols_g, cols_l, inclusion)
            # Every live G-orbit in positive degree contributes a column, and the
            # dead ones are not part of C^G at all.  The equality is also a
            # subgroup test: for H not contained in G it fails, because a live
            # G-orbit can then contain a dead H-orbit and the image collapses.
            self.assertEqual(checked, sum(len(records_global[p]["live"])
                                          for p in range(1, len(levels))))

    def test_inclusion_of_the_whole_group_is_the_identity(self):
        """With ``H = G`` the inclusion is the identity matrix."""

        levels = triangle_levels()
        gens = [rotate012(3)]
        records = T.orbit_records(levels, gens, I)
        inclusion = T.inclusion_columns(records, records)
        for degree in range(len(levels)):
            for column, _orbit in enumerate(records[degree]["live"]):
                self.assertEqual(inclusion[degree]["cols"][column], {column: 1})

    def test_dead_global_orbit_has_no_image(self):
        """A dead ``G``-orbit contributes no column, and that is not an error."""

        levels = edge_levels()
        records_global = T.orbit_records(levels, [swap01(2)], I)
        records_local = T.orbit_records(levels, [], I)
        inclusion = T.inclusion_columns(records_global, records_local)
        # Degree 1: the edge orbit is dead, so C^G has no 1-cell at all.
        self.assertEqual(records_global[1]["live"], [])
        self.assertEqual(inclusion[1]["cols"], [])
        # Degree 0: the two vertices are one live orbit and its invariant chain
        # is v0 + v1 (0-simplices never pick up a sign), so with the trivial
        # subgroup the image is one copy of each local vertex.
        self.assertEqual(records_global[0]["coeffs"][0], {mask(0): 1, mask(1): 1})
        self.assertEqual(inclusion[0]["cols"], [{0: 1, 1: 1}])

    def test_liveness_inheritance_check(self):
        """Every ``H``-orbit inside a live ``G``-orbit is live, counted exactly.

        The expected numbers are worked out from the triangle, not from the
        function: with ``H`` trivial every cell is its own orbit, so the count is
        the number of cells covered by live ``G``-orbits; with ``H`` nontrivial it
        is the number of ``H``-orbits there.
        """

        levels = triangle_levels()
        cases = (
            # The vertex swap: both vertex orbits live (3 cells), the edge orbit
            # live (2 cells), the triangle dead (the swap reverses it).
            ([swap01(3)], [], 5),
            # The 3-cycle acts freely on vertices and edges, so all 7 cells.
            ([rotate012(3)], [], 7),
            # H = G: one orbit per degree, all live.
            ([rotate012(3)], [rotate012(3)], 3),
            # S_3 over A_3: every edge orbit of S_3 is dead (the transposition of
            # the edge's own endpoints reverses it), so only the vertex A_3-orbit
            # sits in a live G-orbit.
            ([swap01(3), rotate012(3)], [rotate012(3)], 1),
        )
        for gens_global, gens_local, want in cases:
            records_global = T.orbit_records(levels, gens_global, I)
            records_local = T.orbit_records(levels, gens_local, I)
            self.assertEqual(
                T.check_inclusion_injective_on_orbit_cells(records_global,
                                                           records_local), want,
                (gens_global, gens_local))

    def test_inheritance_is_one_directional(self):
        """A live ``H``-orbit may sit inside a dead ``G``-orbit, and that is fine.

        With ``H`` trivial every cell is a live one-cell orbit while the
        ``G``-orbits can be dead, so the lemma must not be read as an equivalence
        and the check must not raise.
        """

        levels = edge_levels()
        records_global = T.orbit_records(levels, [swap01(2)], I)
        records_local = T.orbit_records(levels, [], I)
        self.assertEqual(records_global[1]["live"], [])
        self.assertEqual(len(records_local[1]["live"]), 1)
        T.check_inclusion_injective_on_orbit_cells(records_global, records_local)


def _permutations(n):
    import itertools
    return itertools.permutations(range(n))


def _sign(perm):
    inversions = sum(1 for i in range(len(perm)) for j in range(i + 1, len(perm))
                     if perm[i] > perm[j])
    return -1 if inversions % 2 else 1


if __name__ == "__main__":
    unittest.main()
