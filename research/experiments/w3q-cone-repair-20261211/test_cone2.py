"""Controls for ``cone2.py``: hand-computed complexes with known homology.

Each case is small enough to do by hand, and the expected value is written in the test so a
regression has to argue with the comment rather than with a stored number.

The two shapes that matter:

* the doily's ``delta/Sylow2`` dead complex, where two identical columns of ``E_2`` give a
  one-dimensional ``H_2(D)`` and the *coordinate* vector is the diagonal -- asking for the
  image of that combination returns zero and makes the whole group vanish;
* a cone whose ``L`` is free and whose ``D`` carries a ``Z/2``, where the splitting
  criterion says the extension must be trivial.  The record is the chain complex of a
  two-cell Moore space, so the answer is checkable by hand.
"""

import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import cone2 as K  # noqa: E402


def record(live, dead, a=None, b=None, e=None):
    """A block record in the shape ``blocks.blocks`` produces."""
    return {"live_counts": live, "dead_counts": dead,
            "A": a or {}, "B": b or {}, "C": {}, "E": e or {}}


class TestDeadHomology(unittest.TestCase):
    def doily_delta_sylow2_shape(self):
        """E_2 has two equal columns, E_3 and E_1 are trivial, E_4 hits the last chain."""
        return record([1, 0, 0, 0, 0], [0, 1, 2, 1, 1],
                      e={1: [{}], 2: [{0: 1}, {0: 1}], 3: [{}], 4: [{0: 1}]})

    def test_the_diagonal_is_one_dimension(self):
        cycles, quotient = K.dead_homology(self.doily_delta_sylow2_shape(), 2)
        self.assertEqual(len(cycles), 1)
        self.assertEqual(len(quotient), 1)

    def test_degrees(self):
        rec = self.doily_delta_sylow2_shape()
        self.assertEqual(K.dead_dimensions(rec), [0, 0, 1, 0, 0])

    def test_acyclic_dead_complex(self):
        # D_1 = D_2 = D_3 = F_2^2 and E_2, E_3 are both the identity: contractible
        rec = record([1, 0, 0, 0], [0, 2, 2, 2],
                     e={1: [{}, {}], 2: [{0: 1}, {1: 1}], 3: [{0: 1}, {1: 1}]})
        self.assertEqual(K.dead_dimensions(rec), [0, 0, 0, 0])

    def test_boundary_rank_counts(self):
        # E_3 has three columns of rank two, so it kills the two-cycle space of E_2
        rec = record([1, 0, 0], [0, 2, 3],
                     e={1: [{}, {}], 2: [{0: 1}, {1: 1}],
                        3: [{0: 1}, {1: 1}, {}]})
        self.assertEqual(K.dead_dimensions(rec), [0, 0, 0])


class TestLiveLattice(unittest.TestCase):
    def test_circle(self):
        # one 0-cell, one 1-cell, d_1 = 0
        rec = record([1, 1], [0, 0], a={1: [{}]})
        kernels, _relations, invariants, _generators = K.live_lattice(rec)
        self.assertEqual(len(kernels[1]), 1)
        self.assertEqual([value for value in invariants[1] if value > 1], [])
        self.assertEqual(len(kernels[0]) - len([v for v in invariants[0] if v]), 1)

    def test_zero_row_block_keeps_its_width(self):
        """A block with no rows is not a block with no columns.

        ``dense`` returns ``[]`` for zero height, so the column count has to be passed in;
        without it the kernel of a map out of a zero-dimensional space is reported empty and
        every rank above it is one too low.  ``H(3,4)`` G rows hit exactly this.
        """
        # L_2 = Z^2 mapping into L_1 = 0: both chains are cycles
        rec = record([1, 0, 2], [0, 0, 0], a={1: [], 2: [{}, {}]})
        kernels, _relations, invariants, _generators = K.live_lattice(rec)
        self.assertEqual(len(kernels[2]), 2)
        free = len(kernels[2]) - len([v for v in invariants[2] if v])
        self.assertEqual(free, 2)

    def test_moore_four(self):
        # one 0-cell, one 1-cell, one 2-cell attached with degree 4: H_1 = Z/4
        rec = record([1, 1, 1], [0, 0, 0], a={1: [{}], 2: [{0: 4}]})
        _kernels, _relations, invariants, generators = K.live_lattice(rec)
        self.assertEqual([value for value in invariants[1] if value > 1], [4])
        self.assertEqual([value for value, _ in generators[1]], [4])

    def test_degree_zero_divides_by_d_one(self):
        # two 0-cells joined by an edge: H_0 = Z, not Z^2
        rec = record([2, 1], [0, 0], a={1: [{0: -1, 1: 1}]})
        kernels, _relations, invariants, _generators = K.live_lattice(rec)
        free = len(kernels[0]) - len([v for v in invariants[0] if v])
        self.assertEqual(free, 1)


class TestConnecting(unittest.TestCase):
    def test_columns_reconstruct_the_bridge(self):
        """Every column of delta must be the bridge applied to *that* cycle basis vector.

        This is the check that catches a transposed basis: with the cycle basis written as a
        list of vectors, indexing it as a matrix of rows reproduces the identity basis and
        silently keeps working until a wider row arrives.
        """
        rec = record([1, 3], [3, 0],
                     a={1: [{0: 1}, {0: 1}, {}]},        # A_1 = (1 1 0): cycles satisfy z0 = z1
                     b={1: [{0: 1}, {1: 1}, {2: 1}]})    # three distinct dead coordinates
        kernels = K.live_lattice(rec)[0]
        matrix, _mod2, _relations, target = K.connecting(rec, 1)
        _cycles, quotient = K.dead_homology(rec, 0)
        self.assertEqual(target, len(quotient))
        bridge = K.bridge_masks(rec, 1)
        for j, vector in enumerate(kernels[1]):
            image = 0
            for source, coefficient in enumerate(vector):
                if coefficient % 2:
                    image ^= bridge[source]
            rebuilt = 0
            for i, coordinate in enumerate(quotient):
                if matrix[i][j]:
                    rebuilt ^= coordinate
            self.assertEqual(rebuilt, image, (j, vector))

    def test_mod_two_map_sees_what_the_integral_one_cannot(self):
        """``Z --2--> Z``: no integral cycles, but one mod-2 cycle from ``Tor(H_0)``.

        This is the distinction that cost eight degrees: the integral cycle space is empty,
        so a matrix built on it reports rank 0, while ``H_1(L; F_2)`` is one dimensional and
        the mod-2 connecting map is nonzero.
        """
        rec = record([1, 1], [1, 0],
                     a={1: [{0: 2}]},          # d_1 = 2, so Z_1(L) = 0
                     b={1: [{0: 1}]})          # the bridge reads the single mod-2 cycle
        integral, mod2, _relations, target = K.connecting(rec, 1)
        self.assertEqual(target, 1)
        self.assertEqual(len(integral[0]), 0)      # no integral cycles at all
        self.assertEqual(len(mod2[0]), 1)          # one mod-2 cycle
        self.assertEqual(K.map_rank(integral), 0)
        self.assertEqual(K.map_rank(mod2), 1)

    def test_rank_agrees_with_hand_count(self):
        # z0 = z1 forces the image of (1,1,0) to be e0 + e1, and (0,0,1) gives e2: rank 2
        rec = record([1, 3], [3, 0],
                     a={1: [{0: 1}, {0: 1}, {}]},
                     b={1: [{0: 1}, {1: 1}, {2: 1}]})
        matrix, _mod2, _relations, _target = K.connecting(rec, 1)
        self.assertEqual(K.map_rank(matrix), 2)


class TestPredict(unittest.TestCase):
    def test_moore_four_without_dead_orbits(self):
        rec = record([1, 1, 1], [0, 0, 0], a={1: [{}], 2: [{0: 4}]})
        rows = {row["degree"]: row for row in K.predict(rec)}
        self.assertEqual(rows[0]["rank"], 1)
        self.assertEqual(rows[1]["rank"], 0)
        self.assertEqual(rows[1]["torsion_order"], 4)
        self.assertFalse(rows[1]["live_splits"])

    def test_mod_two_dimension_has_the_tor_term(self):
        """dim H_k(L; F_2) = rank_k + even summands of H_k + even summands of H_(k-1)."""
        rec = record([1, 1, 1], [0, 0, 0], a={1: [{}], 2: [{0: 4}]})
        rows = {row["degree"]: row for row in K.predict(rec)}
        self.assertEqual(rows[0]["live_f2_dimension"], 1)   # H_0 = Z
        self.assertEqual(rows[1]["live_f2_dimension"], 1)   # H_1 = Z/4
        self.assertEqual(rows[2]["live_f2_dimension"], 1)   # Tor of degree 1

    def test_free_l_with_a_dead_two(self):
        """L free, D carrying one Z/2: the criterion predicts a split extension."""
        rec = record([1, 1], [0, 1],
                     a={1: [{}]},             # d_1 = 0, so H_1(L) = Z
                     e={1: [{}]})             # D_1 = Z/2, d^D_1 = 0, so H_1(D) = Z/2
        rows = {row["degree"]: row for row in K.predict(rec)}
        self.assertEqual(rows[1]["rank"], 1)
        self.assertEqual(rows[1]["torsion_order"], 2)
        self.assertTrue(rows[1]["live_splits"])
        self.assertTrue(rows[1]["four_torsion_forbidden"])
        self.assertEqual(rows[1]["coker_dimension"], 1)
        self.assertEqual(rows[1]["kernel_order"], 1)

    def test_coker_dimension_trap(self):
        self.assertEqual(K.coker_dimension([[1]], 1), 0)
        self.assertEqual(K.coker_dimension([[0]], 1), 1)
        self.assertEqual(K.coker_dimension([[1, 1]], 2), 1)

    def test_two_part_exponent(self):
        self.assertEqual(K.two_part_exponent([]), 0)
        self.assertEqual(K.two_part_exponent([2, 2, 4]), 2)
        self.assertEqual(K.two_part_exponent([3]), 0)
        self.assertEqual(K.two_part_exponent([8, 2]), 3)

    def test_four_torsion_count(self):
        self.assertEqual(K.four_torsion_count([2, 2, 4]), 1)
        self.assertEqual(K.four_torsion_count([2, 2]), 0)
        self.assertEqual(K.four_torsion_count([4, 4, 2]), 2)


if __name__ == "__main__":
    unittest.main()
