"""Round 108 controls: the twist must be visible, and eps = 1 must not move.

The suite is built so that the shipped predicates are driven, not re-implemented:

  * the hand witness ``witness()`` is compared against the four complexes computed
    by hand in its docstring, and the two characters must give *different* answers;
  * ``characters()`` must find exactly the trivial character for a simple group and
    exactly two for ``S_6``, and every table it returns must be multiplicative;
  * ``row_for`` with ``eps = 1`` must reproduce round 107's published types;
  * ``gates_eps`` must actually fire when the record or the character is corrupted.

Run:  uv run --locked python -m unittest test_twist -v
"""

import importlib.util
import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
OLD = os.path.join(os.path.dirname(HERE), "w3q-diamond-20261216", "output",
                   "diamond.json")


def load():
    spec = importlib.util.spec_from_file_location("twist", os.path.join(HERE, "twist.py"))
    module = importlib.util.module_from_spec(spec)
    sys.modules["twist"] = module
    spec.loader.exec_module(module)
    return module


T = load()


def doily_rows(side, label="G"):
    """Every character of the doily acting on one side, computed."""
    group = T.C82.board_group("doily")
    elements, n = group["elements"], group["n"]
    levels, m_levels = T.M65.board_complexes("doily")
    lv = m_levels if side == "M" else levels
    roster = {name: (gens, sub, sub_order)
              for name, gens, sub, sub_order in T.roster(len(elements), elements, n)}
    gens, sub, sub_order = roster[label]
    records = [T.B.orbits(level, gens) for level in lv]
    widest = max(len(record["reps"]) for record in records)
    out = []
    for index, table in enumerate(T.characters(elements, T.C82.generators_for(elements, n),
                                               n)):
        eps = T.restriction(table, sub)
        label_eps = "1" if all(value == 1 for value in eps.values()) else "eps%d" % index
        out.append((label_eps, T.row_for("doily", side, label, gens, sub, sub_order, lv,
                                         eps, label_eps, records, widest)))
    return out


class TestWitness(unittest.TestCase):
    def test_hand_computation(self):
        """The four complexes of the two-vertex witness, computed by hand."""
        reports = {r["eps"]: r for r in T.witness()["reports"]}
        self.assertEqual(reports["trivial"]["types"]["C_H"], ["Z^1", "Z/2"])
        self.assertEqual(reports["trivial"]["types"]["C^H"], ["Z^1", "0"])
        self.assertEqual(reports["trivial"]["types"]["Q"], ["0", "0"])
        self.assertEqual(reports["sign"]["types"]["C_H"], ["Z/2", "0"])
        self.assertEqual(reports["sign"]["types"]["C^H"], ["0", "0"])
        self.assertEqual(reports["sign"]["types"]["Q"], ["0", "Z/2"])

    def test_twist_is_not_vacuous(self):
        """A bug that ignored eps would make these equal."""
        reports = {r["eps"]: r for r in T.witness()["reports"]}
        self.assertNotEqual(reports["trivial"]["types"]["C^H"],
                            reports["sign"]["types"]["C^H"])
        self.assertNotEqual(reports["trivial"]["types"]["C_H"],
                            reports["sign"]["types"]["C_H"])

    def test_liveness_flips_on_the_edge_orbit(self):
        """The edge orbit is dead for eps = 1 and live for eps = sgn."""
        reports = {r["eps"]: r for r in T.witness()["reports"]}
        self.assertEqual(reports["trivial"]["record"]["dead_counts"], [0, 1])
        self.assertEqual(reports["sign"]["record"]["dead_counts"], [0, 0])

    def test_collected_coefficient_sets(self):
        """The collected chain is really ``eps``-equivariant, not merely +-1."""
        group = T.C82.board_group("doily")
        elements, n = group["elements"], group["n"]
        gens = T.C82.generators_for(elements, n)
        levels, _m = T.M65.board_complexes("doily")
        records = [T.B.orbits(level, gens) for level in levels]
        for table in T.characters(elements, gens, n):
            record = T.eps_blocks(levels, gens, table, records)
            for degree, level in enumerate(record["per"]):
                for orbit, coeff in enumerate(level["coeffs"]):
                    if coeff is None:
                        continue
                    self.assertTrue(all(abs(value) == 1 for value in coeff.values()))
                    # equivariance on the generators, which is what the propagation
                    # claims: coeff(g c) = eps(g) sgn(g,c) coeff(c) for every c
                    for gen in gens:
                        for cell, value in coeff.items():
                            image = T.B.shuffle(gen, cell)
                            if image in coeff:
                                self.assertEqual(
                                    coeff[image], value * table[gen] * T.B.sign_of(gen, cell))
                for orbit, coeff in enumerate(level["coeffs"]):
                    if coeff is None:
                        self.assertEqual(level["dead"][orbit], True)

    def test_torsion_euler_on_the_witness(self):
        reports = {r["eps"]: r for r in T.witness()["reports"]}
        for report in reports.values():
            complexes, meta = report["complexes"], report["meta"]
            top = len(meta["q_orders"]) - 1
            num, den = T.D.torsion_euler(complexes, top)
            num2, den2 = T.D.chain_euler(meta, top)
            self.assertEqual(num * den2, num2 * den)


class TestCharacters(unittest.TestCase):
    def test_simple_group_has_only_the_trivial_character(self):
        group = T.C82.board_group("W(3,3)")
        elements, n = group["elements"], group["n"]
        tables = T.characters(elements, T.C82.generators_for(elements, n), n)
        self.assertEqual(len(tables), 1)
        self.assertTrue(all(value == 1 for value in tables[0].values()))

    def test_s6_has_exactly_two(self):
        group = T.C82.board_group("doily")
        elements, n = group["elements"], group["n"]
        tables = T.characters(elements, T.C82.generators_for(elements, n), n)
        self.assertEqual(len(tables), 2)
        self.assertEqual(sorted(len([e for e, v in table.items() if v == 1])
                                for table in tables), [360, 720])

    def test_every_table_is_multiplicative(self):
        """Exact, not sampled: a character is determined by its generator values, so
        checking every generator against every element is a complete verification."""
        group = T.C82.board_group("GQ(2,4)")
        elements, n = group["elements"], group["n"]
        gens = T.C82.generators_for(elements, n)
        for table in T.characters(elements, gens, n):
            self.assertEqual(table[T.C82.identity(n)], 1)
            for gen in gens:
                for element in elements:
                    self.assertEqual(table[T.C82.compose(element, gen)],
                                     table[element] * table[gen])

    def test_the_two_characters_are_closed_under_product(self):
        """The character group is a group: a missing product would show here."""
        group = T.C82.board_group("doily")
        elements, n = group["elements"], group["n"]
        tables = T.characters(elements, T.C82.generators_for(elements, n), n)
        signatures = {frozenset(k for k, v in table.items() if v == -1)
                      for table in tables}
        self.assertEqual(len(signatures), len(tables))
        for left in signatures:
            for right in signatures:
                self.assertIn(frozenset(left ^ right), signatures)

    def test_every_group_count_is_pinned(self):
        """34 twisted rows depend on these, so all four are pinned, not two."""
        expected = {"doily": 2, "GQ(2,4)": 2, "W(3,3)": 1, "H(3,4)": 2}
        for name, count in expected.items():
            group = T.C82.board_group(name)
            elements, n = group["elements"], group["n"]
            tables = T.characters(elements, T.C82.generators_for(elements, n), n)
            self.assertEqual(len(tables), count, name)
            kernels = sorted(len([e for e, v in table.items() if v == 1])
                             for table in tables)
            self.assertEqual(kernels[-1], len(elements), name)

    def test_a_sylow_two_has_eight(self):
        group = T.C82.board_group("doily")
        elements, n = group["elements"], group["n"]
        sub = sorted(T.D.T.sylow_subgroup(elements, n, 2)["elements"])
        tables = T.characters(sub, T.C82.generators_for(sub, n), n)
        self.assertEqual(len(tables), 8)
        # seven index-2 subgroups (order 8) and the full group
        self.assertEqual(sorted(len([e for e, v in table.items() if v == 1])
                                for table in tables), [8] * 7 + [16])

    def test_restriction_is_a_character(self):
        group = T.C82.board_group("doily")
        elements, n = group["elements"], group["n"]
        table = T.characters(elements, T.C82.generators_for(elements, n), n)[1]
        found = T.D.T.sylow_subgroup(elements, n, 2)
        sub = sorted(found["elements"])
        eps = T.restriction(table, sub)
        self.assertEqual(len(eps), len(sub))
        for left in sub[::2]:
            for right in sub[::2]:
                self.assertEqual(eps[T.C82.compose(left, right)],
                                 eps[left] * eps[right])


class TestRegressionAgainstRound107(unittest.TestCase):
    """eps = 1 is round 107, so the published types must be reproduced exactly."""

    def setUp(self):
        with open(OLD) as handle:
            old = json.load(handle)
        self.published = {(r["board"], r["side"], r["subgroup"]): r for r in old["rows"]}

    def test_doily_matches_all_five_complexes(self):
        for side in ("M", "delta"):
            rows = doily_rows(side)
            trivial = [row for label, row in rows if label == "1"]
            self.assertEqual(len(trivial), 1)
            expected = self.published[("doily", side, "G")]["types"]
            self.assertEqual(trivial[0]["types"], expected)

    def test_doily_sylow2_matches(self):
        for side in ("M", "delta"):
            rows = doily_rows(side, "Sylow2")
            trivial = [row for label, row in rows if label == "1"]
            self.assertEqual(len(trivial), 1)
            # This row is computed (widest 12), so a skip here would hide a regression.
            self.assertIn("types", trivial[0], "doily Sylow2 unexpectedly out of budget")
            expected = self.published[("doily", side, "Sylow2")]["types"]
            self.assertEqual(trivial[0]["types"], expected)


class TestTwistedRow(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {label: row for label, row in doily_rows("M")}

    def test_no_gate_failures(self):
        for label, row in self.rows.items():
            self.assertEqual(row["failures"], [], label)
            self.assertNotIn("gate_error", row, label)

    def test_q_orders_are_the_scanned_stabiliser_orders(self):
        """Recompute |Stab| from the group, not from the number under test."""
        group = T.C82.board_group("doily")
        elements, n = group["elements"], group["n"]
        levels, m_levels = T.M65.board_complexes("doily")
        gens = T.C82.generators_for(elements, n)
        records = [T.B.orbits(level, gens) for level in m_levels]
        for label, row in self.rows.items():
            table = dict(T.characters(elements, gens, n)[0 if label == "1"
                                                         else int(label[3:])])
            eps = T.restriction(table, elements)
            record = T.eps_blocks(m_levels, gens, eps, records)
            for degree, orders in enumerate(row["q_sizes"]):
                level = record["per"][degree]
                expected = []
                for orbit in level["live"]:
                    rep = level["reps"][orbit]
                    scanned = sum(1 for perm in elements
                                  if T.B.shuffle(perm, rep) == rep)
                    self.assertEqual(scanned, orders[len(expected)])
                    expected.append(scanned)
                self.assertEqual(len(orders), len(expected))

    def test_twisted_row_differs_from_trivial(self):
        trivial, twisted = self.rows["1"], self.rows["eps1"]
        self.assertNotEqual(trivial["types"]["C^H"], twisted["types"]["C^H"])
        self.assertNotEqual(trivial["types"]["Q"], twisted["types"]["Q"])

    def test_the_sign_twist_makes_the_doily_invariant_complex_acyclic(self):
        """Recorded consequence, so a silent regression is caught."""
        twisted = self.rows["eps1"]
        self.assertEqual(twisted["types"]["C^H"], ["0", "0", "0", "0", "0"])
        self.assertEqual(self.rows["1"]["types"]["C^H"], ["Z^1", "0", "0", "0", "0"])


class TestGatesFire(unittest.TestCase):
    """A gate that cannot fail is decoration, so each firing gate is driven here.

    Gate (5), that ``D`` has no odd torsion, cannot fire: ``E`` is a mod-2 block by
    construction, so the check is structural rather than empirical.  It is left in as
    a statement about the model and is not claimed as tested.
    """

    @classmethod
    def setUpClass(cls):
        group = T.C82.board_group("doily")
        cls.elements, cls.n = group["elements"], group["n"]
        cls.levels, cls.m_levels = T.M65.board_complexes("doily")
        cls.gens = T.C82.generators_for(cls.elements, cls.n)
        cls.tables = T.characters(cls.elements, cls.gens, cls.n)
        cls.records = [T.B.orbits(level, cls.gens) for level in cls.levels]

    def build(self, table, levels=None, records=None):
        levels = self.levels if levels is None else levels
        records = self.records if records is None else records
        record = T.eps_blocks(levels, self.gens, table, records)
        complexes, meta = T.D.diamond(record, len(self.elements))
        return record, complexes, meta

    def kinds(self, record, complexes, meta, table, order=None):
        gate = T.gates_eps(record, order or len(self.elements), complexes, meta,
                           self.elements, table)
        return {failure[0] for failure in gate["failures"]}

    def test_wrong_order_is_caught(self):
        record, complexes, meta = self.build(self.tables[0])
        found = self.kinds(record, complexes, meta, self.tables[0],
                           order=len(self.elements) * 2)
        self.assertIn("stab_order", found)

    def test_wrong_character_is_caught(self):
        """A record built for one character, gated against the other."""
        record, complexes, meta = self.build(self.tables[1])
        found = self.kinds(record, complexes, meta, self.tables[0])
        self.assertTrue(found & {"psi_dead_orbit_has_no_witness",
                                 "psi_live_orbit_has_witness"})

    def test_corrupted_invariant_columns_break_the_gauge(self):
        """Gate (1): im t_eps = L_eps, entry by entry."""
        record, complexes, meta = self.build(self.tables[1])
        self.assertEqual(self.kinds(record, complexes, meta, self.tables[1]), set())
        moved = False
        for degree in sorted(meta["inv_columns"]):
            for column in meta["inv_columns"][degree]:
                for row in list(column):
                    column[row] += 1
                    moved = True
                    break
                if moved:
                    break
            if moved:
                break
        self.assertTrue(moved, "no invariant-column entry to corrupt")
        found = self.kinds(record, complexes, meta, self.tables[1])
        self.assertTrue(found & {"im_t_not_L", "im_t_not_L_extra",
                                 "im_t_not_divisible"})

    def test_nonzero_c_block_is_caught(self):
        """Gate (2): the dead-to-live block of the twisted coinvariant complex."""
        record, complexes, meta = self.build(self.tables[0])
        for degree, columns in record["C"].items():
            for column in columns:
                column[0] = 1
        found = self.kinds(record, complexes, meta, self.tables[0])
        self.assertIn("c_block_nonzero", found)

    def test_p_torsion_in_q_is_caught(self):
        """Gate (6): Q's summands divide |H|, so a wrong |H| must trip it."""
        record, complexes, meta = self.build(self.tables[1])
        found = self.kinds(record, complexes, meta, self.tables[1], order=1)
        self.assertIn("q_has_p_torsion", found)

    def test_gate_raising_is_recorded_not_raised(self):
        """A gate that raises must become a failed row, not abort the sweep."""
        original = T.gates_eps

        def explode(*args, **kwargs):
            raise TypeError("simulated")

        T.gates_eps = explode
        try:
            group = T.C82.board_group("doily")
            elements, n = group["elements"], group["n"]
            gens = T.C82.generators_for(elements, n)
            table = T.characters(elements, gens, n)[0]
            row = T.row_for("doily", "M", "G", gens, elements, len(elements),
                            self.m_levels, table, "1",
                            [T.B.orbits(level, gens) for level in self.m_levels])
        finally:
            T.gates_eps = original
        self.assertIn("gate_error", row)
        self.assertEqual(row["failures"], [["gate_raised", "TypeError"]])

    def test_corrupted_column_is_refused(self):
        """A non-boundary column must surface as BoundaryOutsideCycles, not pass."""
        record = T.eps_blocks(self.levels, self.gens, self.tables[0], self.records)
        broken = {key: list(value) for key, value in record.items() if key != "per"}
        broken["per"] = record["per"]
        for block in ("A", "E"):
            broken[block] = {k: [dict(column) for column in value]
                             for k, value in record[block].items()}
        corrupted = False
        for block in ("A", "E"):
            for degree in sorted(broken[block], reverse=True):
                for column in broken[block][degree]:
                    if column:
                        row = next(iter(column))
                        column[row] = column[row] + 1
                        corrupted = True
                        break
                if corrupted:
                    break
            if corrupted:
                break
        self.assertTrue(corrupted, "no nonempty column to corrupt")
        with self.assertRaises(Exception):
            T.D.diamond(broken, len(self.elements))

    def test_dead_flag_is_per_orbit_not_per_face(self):
        """Liveness is decided per orbit, so the flags index the orbit list."""
        for table in self.tables:
            record = T.eps_blocks(self.levels, self.gens, table, self.records)
            for degree, level in enumerate(record["per"]):
                self.assertEqual(len(level["dead"]), len(level["reps"]))
                self.assertEqual(len(level["live"]) + sum(1 for f in level["dead"] if f),
                                 len(level["reps"]))
                self.assertEqual(sum(level["sizes"]), len(self.levels[degree]))


if __name__ == "__main__":
    unittest.main()
