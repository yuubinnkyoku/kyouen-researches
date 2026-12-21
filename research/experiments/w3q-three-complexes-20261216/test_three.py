"""Round 104 controls.

Each test pins one thing this round actually established.  The last one is a negative
control: it must fail on the hypothesis it is written to reject, or none of the others
has content.
"""

import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import probe as P  # noqa: E402

_CACHE = {}


def board(name):
    if name not in _CACHE:
        group = P.C82.board_group(name)
        elements, n = group["elements"], group["n"]
        levels, m_levels = P.M65.board_complexes(name)
        _CACHE[name] = {"n": n, "elements": elements,
                        "gens": P.C82.generators_for(elements, n),
                        "levels": {"M": m_levels, "delta": levels}}
    return _CACHE[name]


def differentials(name, side):
    data = board(name)
    key = (name, side, "diff")
    if key not in _CACHE:
        level = data["levels"][side]
        record = P.B.blocks(level, data["gens"])
        code = {d: P.code_differential(record, level, d)
                for d in range(1, len(level))}
        inv = {d: P.invariant_differential(record["per"], level, d)
               for d in range(1, len(level))}
        coi = {d: P.coinvariant_differential(record["per"], d)
               for d in range(1, len(level))}
        _CACHE[key] = (record, code, inv, coi)
    return _CACHE[key]


def compose(left, right):
    if not left or not right:
        return []
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


class ThreeComplexes(unittest.TestCase):
    def test_trivial_subgroup_the_three_collide(self):
        """Control: for the identity subgroup all three candidate differentials
        must be the plain simplicial boundary.  Without this the ``Ah`` and ``Aq``
        implementations below prove nothing."""
        for name in ("doily", "GQ(2,4)"):
            data = board(name)
            identity = [tuple(range(data["n"]))]
            for side in ("M", "delta"):
                level = data["levels"][side]
                record = P.B.blocks(level, identity)
                for deg in range(1, len(level)):
                    code = P.code_differential(record, level, deg)
                    inv = P.invariant_differential(record["per"], level, deg)
                    coi = P.coinvariant_differential(record["per"], deg)
                    self.assertEqual(code, inv, (name, side, deg))
                    self.assertEqual(code, coi, (name, side, deg))
                self.assertFalse(any(record["dead_counts"]), (name, side))

    def test_all_three_square_to_zero(self):
        """``A_5``, ``Ah_5`` and ``Aq_5`` are all legitimate complexes, so the three
        torsion answers cannot be dismissed as one of them being ill formed."""
        for side in ("M", "delta"):
            _record, code, inv, coi = differentials("H(3,4)", side)
            for tag, maps in (("A", code), ("Ah", inv), ("Aq", coi)):
                for deg in range(2, len(maps) + 1):
                    if maps.get(deg) and maps.get(deg - 1):
                        square = compose(maps[deg - 1], maps[deg])
                        self.assertTrue(all(v == 0 for row in square for v in row),
                                        (side, tag, deg))

    def test_degree_five_is_the_whole_content(self):
        """``H(3,4)/M/G`` has ``live_counts [1,0,0,0,2,2,0,0,0]``, so degree 5 is the
        only nonzero differential and the three answers are three determinants."""
        record, code, inv, coi = differentials("H(3,4)", "M")
        self.assertEqual(record["live_counts"], [1, 0, 0, 0, 2, 2, 0, 0, 0])
        self.assertEqual([d for d in code if code[d] and any(any(r) for r in code[d])],
                         [5])
        self.assertEqual(P.det(code[5]), -9)
        self.assertEqual(P.det(coi[5]), -1)
        self.assertEqual(P.det(inv[5]), -223948800)

    def test_invariant_matrix_refines_to_two_factors(self):
        """``Ah_5 = [[-8640, -8640], [0, 25920]]``: ``d1 = gcd``, ``d2 = det / d1``."""
        _record, _code, inv, _coi = differentials("H(3,4)", "M")
        self.assertEqual(inv[5], [[-8640, -8640], [0, 25920]])
        self.assertEqual([8640, 25920], [8640, 223948800 // 8640])

    def test_odd_primary_parts_coincide(self):
        """The round-88 block ``C = 0`` makes ``0 -> D -> C_H -> L`` exact with ``D`` a
        complex of 2-groups, so ``H_*(C_H)`` and ``H_*(L)`` must agree at every odd
        prime.  This is the type-level form of K2118's rank statement."""
        for side, expected, raw in (("M", [9], [9]), ("delta", [9], [2, 18])):
            record, _code, _inv, _coi = differentials("H(3,4)", side)
            coinvariant = P.I.homology_rows(record)
            row = {r[0]: r for r in coinvariant}
            # an invariant factor 18 is Z/2 (+) Z/9, so the odd part is taken per
            # factor: filtering the factors by parity would drop the 9 entirely.
            self.assertEqual(row[4][2], raw, side)
            odd = []
            for value in row[4][2]:
                rest = value
                while rest % 2 == 0:
                    rest //= 2
                if rest > 1:
                    odd.append(rest)
            self.assertEqual(odd, expected, side)
            self.assertEqual(row[4][1], 0)

    def test_two_primary_part_is_where_they_differ(self):
        """``C_H`` carries ``Z/2`` in degrees 2 and 6 where ``L`` has nothing: the
        difference is exactly 2-primary, and nowhere else."""
        record, _code, _inv, _coi = differentials("H(3,4)", "M")
        row = {r[0]: r for r in P.I.homology_rows(record)}
        self.assertEqual(row[2][2], [2])
        self.assertEqual(row[6][2], [2])
        self.assertEqual(row[2][1], 0)

    def test_negative_control_code_is_not_the_invariant(self):
        """The hypothesis this round rejects: that round 89's ``live`` differential
        *is* the invariant complex.  It fails at degree 5 -- that is the round-99
        confusion, pinned."""
        _record, code, inv, _coi = differentials("H(3,4)", "M")
        self.assertNotEqual(code[5], inv[5])
        self.assertNotEqual(P.det(code[5]), P.det(inv[5]))


if __name__ == "__main__":
    unittest.main()
