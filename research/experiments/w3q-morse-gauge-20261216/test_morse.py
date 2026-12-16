"""Round 113 tests: the orbit-size obstruction, the gauge corollary, and the collapse.

Each test names the defect it would catch.  ``mutate.py`` breaks one behaviour at a time
and requires the suite to notice.
"""

import importlib.util
import json
import os
import random
import unittest

import engine as E


def load_driver():
    """Load ``run.py`` by path: a module named ``run`` may already be in ``sys.modules``
    from one of the experiment directories on this file's import path."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "run.py")
    spec = importlib.util.spec_from_file_location("r113_driver", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

GAUGE = os.path.join(E.EXP, "w3q-transfer-gauge-20261216", "output", "gauge.json")


def full_alive(counts):
    return {deg: set(range(counts[deg])) for deg in range(len(counts))}


def homology_of(mats, counts):
    return E.V.homology(*E.compact(mats, full_alive(counts)))


def trimmed(rows):
    return [[deg, rank, factors] for deg, rank, factors in rows if rank or factors]


def cols_of(dense):
    height = len(dense)
    width = len(dense[0]) if height else 0
    out = {}
    for j in range(width):
        column = {i: dense[i][j] for i in range(height) if dense[i][j]}
        if column:
            out[j] = column
    return out


def apply(dense, vector):
    height = len(dense)
    width = len(dense[0]) if height else 0
    acc = [0] * height
    for i in range(width):
        if vector[i]:
            for row in range(height):
                acc[row] += dense[row][i] * vector[i]
    return acc


def kernel_vector(dense, width, rng, tries=300):
    for _ in range(tries):
        vector = [rng.choice([-2, -1, 0, 0, 1, 2]) for _ in range(width)]
        if any(vector) and not any(apply(dense, vector)):
            return vector
    return None


def random_complex(rng, depth=3):
    """A chain complex whose matrices are random, with d^2 = 0 by construction."""
    widths = [rng.randint(1, 2)] + [rng.randint(2, 4) for _ in range(depth)]
    first = [[rng.choice([-1, 0, 0, 1, 2]) for _ in range(widths[1])]
             for _ in range(widths[0])]
    mats = {1: cols_of(first)}
    above, above_width = first, widths[1]
    for deg in range(2, depth + 1):
        width = widths[deg]
        dense = [[0] * width for _ in range(above_width)]
        for j in range(width):
            vector = kernel_vector(above, above_width, rng)
            if vector is None:
                return None
            for i in range(above_width):
                dense[i][j] = vector[i]
        mats[deg] = cols_of(dense)
        above, above_width = dense, width
    if E.d2_zero(mats, widths) is not None:
        return None
    return mats, widths


class CollapseEngine(unittest.TestCase):
    def test_circle(self):
        """3-cycle: H_1 must stay Z and the engine must find something to cancel."""
        mats = {1: {0: {0: -1, 1: 1}, 1: {1: -1, 2: 1}, 2: {0: -1, 2: 1}}}
        before = trimmed(homology_of(mats, [3, 3]))
        reduced, alive, steps = E.collapse(mats, [3, 3])
        self.assertEqual(trimmed(E.V.homology(*E.compact(reduced, alive))), before)
        self.assertEqual(before, [[0, 1, []], [1, 1, []]])
        self.assertTrue(steps)

    def test_filled_triangle(self):
        """Contractible: three collapses, leaves one point, H_1 = 0."""
        mats = {1: {0: {0: -1, 1: 1}, 1: {1: -1, 2: 1}, 2: {0: -1, 2: 1}},
                2: {0: {0: 1, 1: 1, 2: -1}}}
        before = trimmed(homology_of(mats, [3, 3, 1]))
        reduced, alive, steps = E.collapse(mats, [3, 3, 1])
        self.assertEqual(trimmed(E.V.homology(*E.compact(reduced, alive))), before)
        self.assertEqual(before, [[0, 1, []]])
        self.assertEqual(len(steps), 3)

    def test_moore_z3(self):
        """Z --3--> Z: the 3 is not a unit, so nothing may be cancelled."""
        mats = {2: {0: {0: 3}}}
        before = trimmed(homology_of(mats, [1, 1, 1]))
        reduced, alive, steps = E.collapse(mats, [1, 1, 1])
        self.assertEqual(trimmed(E.V.homology(*E.compact(reduced, alive))), before)
        self.assertEqual(before, [[0, 1, []], [1, 0, [3]]])
        self.assertEqual(steps, [])

    def test_random_complexes(self):
        """746 random complexes agreed by hand; the suite pins a seeded sample.

        Two and three matrices, so the step that drops the cancelled cell's row from the
        matrix above is exercised, which is the one that is easy to get wrong.
        """
        rng = random.Random(20261216)
        tested = 0
        for depth in (2, 3):
            for _ in range(40):
                made = random_complex(rng, depth)
                if made is None:
                    continue
                mats, sizes = made
                before = trimmed(homology_of(mats, sizes))
                reduced, alive, _steps = E.collapse(mats, sizes)
                after = trimmed(E.V.homology(*E.compact(reduced, alive)))
                self.assertEqual(after, before, "depth %d sizes %s" % (depth, sizes))
                tested += 1
        self.assertGreater(tested, 20, "too few random complexes survived generation")

    def test_d2_gate_actually_fires(self):
        """A gate that never fires is not a gate: d t = a + b with d a = v, d b = 0."""
        mats = {1: {0: {0: 1}}, 2: {0: {0: 1, 1: 1}}}
        self.assertEqual(E.d2_zero(mats, [1, 2, 1]), 2)

    def test_strata_counts_cover_the_orbit_set(self):
        """Sum of the strata must be the number of orbits, or the table is a decoration."""
        record = E.build("GQ(2,4)", "M", "Sylow2")[0]
        for deg in range(1, len(E.counts_from_record(record))):
            strata = E.size_strata(record, deg - 1)
            self.assertEqual(sum(strata.values()),
                             len(record["per"][deg - 1]["live"]), "deg %d" % (deg - 1))

    def test_pivot_row_is_dropped_from_the_matrix_above(self):
        """A stale reference to a cancelled cell would make `d` read the wrong matrix."""
        mats = {1: {0: {0: -1, 1: 1}}, 2: {0: {0: 1}}}
        out = E.naive_cancel(mats, 1, 0, 0)
        self.assertNotIn(0, out[1])
        self.assertNotIn(0, out[2][0], "row of the cancelled cell left behind")


class RealRows(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.reference = json.load(open(GAUGE, encoding="utf-8"))

    def test_orbit_matrix_matches_round106_stored_homology(self):
        """`L`'s homology from `A` alone equals the value round 106 stored."""
        row = None
        for candidate in self.reference["rows"]:
            if (candidate["board"], candidate["side"], candidate["subgroup"]) == \
                    ("doily", "M", "Sylow3"):
                row = candidate
        self.assertIn("homology_live_quotient", row)
        record = E.build("doily", "M", "Sylow3")[0]
        self.assertEqual(trimmed(E.discriminant_homology(record)),
                         trimmed(row["homology_live_quotient"]))

    def test_collapse_keeps_a_real_row(self):
        """Synthetic data is not enough: a real orbit matrix must survive too."""
        record = E.build("GQ(2,4)", "M", "Sylow2")[0]
        counts = E.counts_from_record(record)
        mats = E.sparse_from_record(record)
        self.assertIsNone(E.d2_zero(mats, counts))
        before = trimmed(E.discriminant_homology(record))
        reduced, alive, _steps = E.collapse(mats, counts)
        self.assertEqual(trimmed(E.V.homology(*E.compact(reduced, alive))), before)

    def test_h34_M_G_has_one_unit_and_no_equal_size_pair(self):
        """A_5 = [[-3, -1], [0, 3]]: the -1 is a unit of A but not of dH."""
        record = E.build("H(3,4)", "M", "G")[0]
        scan = E.unit_scan(record, 5)
        self.assertEqual(scan["units"], 1)
        self.assertEqual(scan["equal_units"], 0)
        self.assertEqual(scan["shape"], [2, 2])

    def test_w33_M_G_allows_at_most_one_pair(self):
        """2 units of 8 orbits, exactly 1 of them equal-size: one pair out of four halves.

        Pinned against the census, not guessed: an earlier draft asserted zero and the
        data refuted it.
        """
        record = E.build("W(3,3)", "M", "G")[0]
        scans = [E.unit_scan(record, deg)
                 for deg in range(1, len(E.counts_from_record(record)))]
        self.assertEqual(sum(scan["units"] for scan in scans), 2)
        self.assertEqual(sum(scan["equal_units"] for scan in scans), 1)

    def test_matching_never_exceeds_the_smaller_side(self):
        record = E.build("doily", "M", "Sylow2")[0]
        for deg in range(1, len(E.counts_from_record(record))):
            scan = E.unit_scan(record, deg)
            got = E.max_matching(scan["edges"], scan["shape"][0], scan["shape"][1])
            self.assertLessEqual(got, min(scan["shape"]))

    def test_matching_is_monotone_in_edges(self):
        """Dropping an edge cannot increase a maximum matching."""
        record = E.build("doily", "M", "Sylow2")[0]
        for deg in range(1, len(E.counts_from_record(record))):
            scan = E.unit_scan(record, deg)
            edges = scan["edges"]
            if len(edges) < 3:
                continue
            full = E.max_matching(edges, scan["shape"][0], scan["shape"][1])
            fewer = E.max_matching(edges[:-1], scan["shape"][0], scan["shape"][1])
            self.assertLessEqual(fewer, full)


class CensusArtifact(unittest.TestCase):
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output",
                        "census.json")

    @classmethod
    def setUpClass(cls):
        if not os.path.exists(cls.path):
            raise unittest.SkipTest("census.json not built yet")
        cls.data = json.load(open(cls.path, encoding="utf-8"))

    def test_every_row_squares_to_zero(self):
        """One d^2 failure would invalidate every count in that row."""
        self.assertEqual(self.data["totals"]["d2_bad"], 0)

    def test_equal_size_blocks_agree_entrywise(self):
        """On |O| = |W| the gauge factor is 1, so dH and A must coincide position by
        position.  This is the only place an equivariant cancellation can live."""
        self.assertEqual(self.data["totals"]["equal_block_mismatches"], 0)

    def test_unit_positions_of_the_two_matrices_do_differ(self):
        """The gauge identity is one-directional: dH can be a unit where A is not.

        A row claiming the two unit sets always agree would be refuted by the data, so the
        suite pins that the difference actually occurs.
        """
        self.assertGreater(self.data["totals"]["rows_inv_units_differ_from_equal"], 0)

    def test_collapse_agrees_where_verified(self):
        self.assertEqual(self.data["totals"]["collapse_disagrees"], 0)
        self.assertGreater(self.data["totals"]["collapse_verified"], 0)

    def test_live_counts_agree_with_round106(self):
        rows = json.load(open(GAUGE, encoding="utf-8"))["rows"]
        by_key = {(r["board"], r["side"], r["subgroup"]): r for r in rows}
        for row in self.data["rows"]:
            key = (row["board"], row["side"], row["subgroup"])
            if key in by_key:
                self.assertEqual(row["counts"], by_key[key]["live_counts"], str(key))

    def test_bounds_function(self):
        """The arithmetic of the cap, on values where the two readings differ."""
        driver = load_driver()
        self.assertEqual(driver.bounds(9, 100), (4, 1))
        self.assertEqual(driver.bounds(8, 1), (1, 6))
        self.assertEqual(driver.bounds(0, 0), (0, 0))

    def test_unit_scan_and_equal_blocks_match_the_census(self):
        """A mutation of ``unit_scan`` or of the equal-block test must be visible.

        Two rows, because ``equal ==`` versus ``equal >=`` is equivalent on a row whose
        orbits all sit on one side, and survives on a single small row.
        """
        driver = load_driver()
        for name, side, label in (("GQ(2,4)", "M", "Sylow2"),
                                  ("H(3,4)", "M", "Sylow2")):
            record = E.build(name, side, label)[0]
            stored = None
            for row in self.data["rows"]:
                if (row["board"], row["side"], row["subgroup"]) == (name, side, label):
                    stored = row
            self.assertIsNotNone(stored, str((name, side, label)))
            units = equal = mismatch = 0
            for deg in range(1, len(E.counts_from_record(record))):
                if not record["A"][deg]:
                    continue
                scan = E.unit_scan(record, deg)
                here = stored["degrees"][str(deg)]
                self.assertEqual(scan["units"], here["units"], "units deg %d" % deg)
                self.assertEqual(scan["equal_units"], here["equal_units"],
                                 "equal deg %d" % deg)
                inv = driver.invariant_columns(record, deg, driver.LIMIT_INV)
                if inv is not None:
                    got = E.equal_block_mismatch(record, deg, inv)
                    self.assertEqual(got, here["equal_block_mismatch"],
                                     "mismatch deg %d" % deg)
                    mismatch += got
                else:
                    self.assertIsNone(here["equal_block_mismatch"],
                                      "census measured a degree the test could not")
                units += scan["units"]
                equal += scan["equal_units"]
            self.assertEqual(units, stored["units"], str((name, side, label)))
            self.assertEqual(equal, stored["equal_units"], str((name, side, label)))
            self.assertEqual(mismatch, stored["equal_block_mismatches"],
                             str((name, side, label)))

    def test_equal_size_blocks_agree_without_a_limit(self):
        """The identity itself, not just where the census got round to measuring it.

        No degree limit here, and several rows, so the ``==`` versus ``!=`` break has
        somewhere to show up.
        """
        driver = load_driver()
        for name, side, label in (("doily", "M", "Sylow3"), ("doily", "M", "Sylow2"),
                                  ("GQ(2,4)", "M", "Sylow2")):
            record = E.build(name, side, label)[0]
            for deg in range(1, len(E.counts_from_record(record))):
                if not record["A"][deg]:
                    continue
                inv = driver.invariant_columns(record, deg, 10 ** 6)
                self.assertEqual(E.equal_block_mismatch(record, deg, inv), 0,
                                 "%s/%s/%s deg %d" % (name, side, label, deg))

    def test_strata_keys_are_the_orbit_sizes(self):
        """The strata must be keyed by the real sizes, not by counts of them."""
        record = E.build("GQ(2,4)", "M", "Sylow2")[0]
        for deg in range(len(E.counts_from_record(record))):
            per = record["per"][deg]
            together = {}
            for orbit in per["live"]:
                size = per["sizes"][orbit]
                together[size] = together.get(size, 0) + 1
            self.assertEqual(E.size_strata(record, deg), together, "deg %d" % deg)

    def test_critical_bound_is_arithmetic(self):
        """The pair count is capped by floor(orbits/2): one orbit can serve twice."""
        for row in self.data["rows"]:
            self.assertEqual(row["pair_upper_bound"],
                             min(row["matching_pairs"], row["orbits"] // 2))
            self.assertEqual(row["critical_lower_bound"],
                             row["orbits"] - 2 * row["pair_upper_bound"])

    def test_equal_units_never_exceed_units(self):
        for row in self.data["rows"]:
            self.assertLessEqual(row["equal_units"], row["units"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
