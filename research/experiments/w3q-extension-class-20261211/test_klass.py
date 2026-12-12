"""Controls for round 98's extension class.

The load-bearing controls are the two synthetic cones below.  They are small enough to
compute ``H_1(C_H)`` by hand, and each is also run through **round 89's modulus engine**
(``pairwise.degree_type``), which knows nothing about ``kappa``.  So the formula is
checked against the definition of homology, not against itself.

Control 1 (non-split).  ``L`` is ``Z --0--> Z --2--> Z`` in degrees 2, 1, 0, ``D`` is a
single ``Z/2`` in degree 1, and ``B_2 = 1``.  Then ``H_1(L) = Z/2``, ``ker delta_1 = Z/2``,
``coker delta_2 = H_1(D) = Z/2``, and ``C_H,1 = (Z (+) Z/2) / <(2,1)> = Z/4``.  In that
group ``[(1,0)]`` has order 4 and ``2[(1,0)] = [(0,1)]``, so the class of the middle is the
element ``[(0,1)]`` of ``coker``: non-zero.  ``kappa = 1``.

Control 2 (split).  Same, with ``B_2 = 0``.  Then ``C_H,1 = (Z (+) Z/2)/<(2,0)> = (Z/2)^2``,
elementary, ``kappa = 0``.

Control 3 (the hypothesis is refused, not guessed).  A record where ``H_1(L)`` has a
``Z/4``: ``kappa`` cannot decide the type there, and the module must say ``beyond``.

Controls 4-6 are the F_2 linear algebra the formula rests on, each with a hand answer.
"""

import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
EXPERIMENTS = os.path.dirname(HERE)
for extra in ("w3q-torsion-type-20261211", "w3q-small-complex-order-20261211",
              "w3q-coinvariant-integral-20261211", "w3q-cone-repair-20261211"):
    sys.path.insert(0, os.path.join(EXPERIMENTS, extra))
sys.path.insert(0, HERE)

import klass as K  # noqa: E402
import pairwise as P  # noqa: E402


def record(live, dead, a, b, e, c):
    """Assemble a block record in the format rounds 89-97 use."""
    return {"live_counts": live, "dead_counts": dead,
            "A": a, "B": b, "E": e, "C": c}


def diag_record(scale):
    """The synthetic cone: ``scale`` is ``B_2``, so ``scale = 1`` is the non-split case."""
    return record(
        live=[1, 1, 1], dead=[0, 1, 0],
        a={0: [], 1: [{0: 0}], 2: [{0: 2}]},
        b={1: [{}], 2: [{0: scale}]},
        e={1: [{}], 2: []}, c={1: [{}], 2: []},
    )


class TestSyntheticCone(unittest.TestCase):
    def test_non_split_has_order_four(self):
        data = K.extension_class(diag_record(1), 1)
        self.assertEqual(data["status"], "ok")
        self.assertEqual(data["kappa_rank"], 1)
        factors, free = P.degree_type(diag_record(1), 1)
        self.assertEqual(factors, [4])
        self.assertEqual(free, 0)

    def test_split_is_elementary(self):
        data = K.extension_class(diag_record(0), 1)
        self.assertEqual(data["status"], "ok")
        self.assertEqual(data["kappa_rank"], 0)
        factors, free = P.degree_type(diag_record(0), 1)
        self.assertEqual(sorted(factors), [2, 2])
        self.assertEqual(free, 0)

    def test_kappa_reads_the_class_not_the_order(self):
        # Both controls have |H_1| = 4: the order cannot tell them apart, kappa can.
        factors_ns, _ = P.degree_type(diag_record(1), 1)
        factors_sp, _ = P.degree_type(diag_record(0), 1)
        product = lambda values: 1 if not values else \
            __import__("functools").reduce(lambda a, b: a * b, values)
        self.assertEqual(product(factors_ns), product(factors_sp))
        self.assertNotEqual(sorted(factors_ns), sorted(factors_sp))

    def test_beyond_is_refused(self):
        # H_1(L) = Z/4: A_1 = 0, A_2 = (4).  Round 94's hypothesis fails.
        rec = record(
            live=[1, 1, 1], dead=[0, 1, 0],
            a={0: [], 1: [{0: 0}], 2: [{0: 4}]},
            b={1: [{}], 2: [{0: 1}]},
            e={1: [{}], 2: []}, c={1: [{}], 2: []},
        )
        data = K.extension_class(rec, 1)
        self.assertEqual(data["status"], "beyond")
        self.assertEqual(data["kappa_rank"], 0)
        self.assertIsNone(K.splits(rec, 1))

    def test_trivial_without_two_torsion(self):
        rec = record(
            live=[1, 1, 1], dead=[0, 1, 0],
            a={0: [], 1: [{0: 0}], 2: [{0: 0}]},
            b={1: [{}], 2: [{0: 1}]},
            e={1: [{}], 2: []}, c={1: [{}], 2: []},
        )
        data = K.extension_class(rec, 1)
        self.assertEqual(data["status"], "trivial")
        self.assertTrue(K.splits(rec, 1))


class TestF2(unittest.TestCase):
    def test_kernel_and_rank(self):
        # columns (1,0), (0,1), (1,1): rank 2, kernel spanned by 111.
        columns = [0b01, 0b10, 0b11]
        basis = K.kernel_basis(columns)
        self.assertEqual(len(basis), 1)
        self.assertEqual(basis[0], 0b111)
        self.assertEqual(K.span_rank(columns), 2)

    def test_quotient_dimension(self):
        # span of (1,0,0), (0,1,0) modulo the span of (1,0,0) is one-dimensional.
        cycles = [0b001, 0b010]
        boundaries = [0b001]
        basis = K.quotient_basis(cycles, boundaries)
        self.assertEqual(len(basis), 1)
        self.assertEqual(K.coordinates(basis, 0b010), 1 << 1)
        self.assertIsNone(K.coordinates(basis, 0b100))

    def test_coordinates_round_trip(self):
        cycles = [0b001, 0b010, 0b011]
        basis = K.quotient_basis(cycles, [])
        for vector in (0b001, 0b010, 0b011):
            combination = K.coordinates(basis, vector)
            self.assertIsNotNone(combination)
            rebuilt = 0
            for pivot, hit in basis.items():
                if combination >> pivot & 1:
                    rebuilt ^= hit
            self.assertEqual(rebuilt, vector)


if __name__ == "__main__":
    unittest.main()
