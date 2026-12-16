"""Tests for the round-122 symmetric-form model of W(3,q) spreads.

Checks are pitched against independent constructions where possible: the
concurrency criterion is compared with a vector-level subspace intersection, the
regulus is certified by solving for a quadratic form through all its lines, and
the point count of ``x0x1 = x2x3`` is brute forced as a calibration of the
counting routine.
"""
import importlib.util
import itertools
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


SM = _load("spreadmodel_tested", os.path.join(HERE, "spreadmodel.py"))

CACHE = {}


def board(q, limit=None, quadric=40):
    key = (q, limit, quadric)
    if key not in CACHE:
        CACHE[key] = SM.census(q, regulus_limit=limit, quadric_limit=quadric)
    return CACHE[key]


def all_points(f):
    out = []
    for vector in itertools.product(f.elements(), repeat=4):
        if all(c == 0 for c in vector):
            continue
        normalised = SM.CAP.normalise(f, vector)
        if normalised is not None and normalised not in out:
            out.append(normalised)
    return out


class TestFields(unittest.TestCase):
    def test_gf4_tables(self):
        f = SM.CAP.GF4()
        self.assertEqual(f.add(2, 3), 1)
        self.assertEqual(f.mul(2, 2), 3)
        self.assertEqual(f.mul(3, 3), 2)
        for a in f.elements():
            if a:
                self.assertEqual(f.mul(a, f.inv(a)), 1)

    def test_subtraction_is_the_field_operation(self):
        """Regression: raw Python ``-`` breaks F_4, whose multiplication is a table."""
        f = SM.CAP.GF4()
        self.assertEqual(f.sub(0, 1), 1)
        self.assertEqual(f.mul(f.sub(1, 3), 2), f.mul(2, 2))

    def test_prime_inverse(self):
        for q in (2, 3, 5, 7):
            f = SM.CAP.Prime(q)
            for a in range(1, q):
                self.assertEqual(f.mul(a, f.inv(a)), 1)


class TestCalibration(unittest.TestCase):
    def test_hyperbolic_quadric_point_count(self):
        """``x0x1 - x2x3 = 0`` is Q+(3,q) and has exactly (q+1)^2 points."""
        for q in (2, 3):
            f = SM.field(q)
            points = all_points(f)
            roots = 0
            for x in points:
                value = f.sub(f.mul(x[0], x[1]), f.mul(x[2], x[3]))
                roots += value == 0
            self.assertEqual(roots, (q + 1) * (q + 1))
            self.assertEqual(len(points), (q ** 4 - 1) // (q - 1))


class TestGates(unittest.TestCase):
    def test_no_gate_fails(self):
        """Mutating a gate is otherwise invisible: the data it guards can look right."""
        for q in (2, 3):
            SM.GATES["passed"] = 0
            SM.GATES["failed"] = 0
            SM.GATES["failures"] = []
            SM.census(q, quadric_limit=20)
            self.assertEqual(SM.GATES["failed"], 0, SM.GATES["failures"])


class TestDoily(unittest.TestCase):
    def test_spreads(self):
        record = board(2)
        self.assertEqual(record["points"], 15)
        self.assertEqual(record["lines"], 15)
        self.assertEqual(record["spreads"], 6)
        self.assertEqual(record["spreads_per_line"], [2])
        self.assertEqual(record["distribution"], {"1": 15})
        self.assertEqual(record["spreads_through_pair"], 1)


class TestCubic(unittest.TestCase):
    def test_census(self):
        record = board(3)
        self.assertEqual(record["points"], 40)
        self.assertEqual(record["spreads"], 36)
        self.assertEqual(record["spreads_per_line"], [9])
        self.assertEqual(record["distribution"], {"1": 360, "4": 270})
        self.assertEqual(record["double_count"], 1440)
        self.assertEqual(record["spreads_through_pair"], 3)

    def test_regulus_is_one_ruling_among_many(self):
        record = board(3)
        self.assertEqual(record["common_sets"]["checked"], 270)
        self.assertEqual(record["common_sets"]["overlap"], {"2": 156, "4": 114})

    def test_every_common_set_is_a_ruling(self):
        record = board(3, quadric=300)
        self.assertEqual(record["quadric"]["checked"], 270)
        self.assertEqual(record["quadric"]["shapes"], {"(1, (16,))": 270})


class TestQuartic(unittest.TestCase):
    def test_census_matches_the_forced_distribution(self):
        record = board(4, limit=12)
        self.assertEqual(record["points"], 85)
        self.assertEqual(record["spreads"], 120)
        self.assertEqual(record["spreads_per_line"], [24])
        self.assertEqual(record["distribution"], {"1": 3060, "5": 4080})
        self.assertEqual(record["double_count"], 23460)
        self.assertEqual(record["spreads_through_pair"], 6)


class TestQuintic(unittest.TestCase):
    def test_census(self):
        record = board(5, limit=20)
        self.assertEqual(record["points"], 156)
        self.assertEqual(record["spreads"], 300)
        self.assertEqual(record["spreads_per_line"], [50])
        self.assertEqual(record["distribution"], {"1": 15600, "6": 29250})
        self.assertEqual(record["double_count"], 191100)
        self.assertEqual(record["spreads_through_pair"], 10)


class TestModel(unittest.TestCase):
    def test_counts(self):
        for q in (2, 3):
            model = board(q)["model"]
            self.assertEqual(model["skew_to_both"], q * q * (q - 1))
            self.assertEqual(model["parametrised"], q * q * (q - 1))
            self.assertTrue(model["image_equals_skew"])
            self.assertTrue(model["parametrisation_injective"])
            self.assertEqual(model["scalar_forms"], q - 1)

    def test_regulus_size(self):
        for q in (2, 3, 5):
            record = board(q, limit=8)
            self.assertEqual(len(record["regulus"]), q + 1)
            self.assertIn(record["skew_pair"][0], record["regulus"])

    def test_concurrency_is_an_independent_intersection(self):
        for q in (2, 3, 4):
            f, space = SM.build(q)
            records = SM.line_records(f, space)
            pair = board(q, limit=6)["skew_pair"]
            geometry = SM.pair_geometry(f, records, pair[0], pair[1])
            _, parametrised = SM.form_model(f, records, geometry, space["index"])
            self.assertEqual(len(parametrised), q * q * (q - 1))
            self.assertEqual(SM.concurrency_mismatches(f, parametrised), 0)

    def test_lambda_beta_is_a_different_line(self):
        """The parameter is the matrix, not its projective class."""
        q = 3
        f, space = SM.build(q)
        records = SM.line_records(f, space)
        geometry = SM.pair_geometry(f, records, 0, 5)
        _, parametrised = SM.form_model(f, records, geometry, space["index"])
        self.assertEqual(len(parametrised), q * q * (q - 1))
        self.assertEqual(len(set(parametrised.values())), len(parametrised))
        self.assertTrue(any(triple[0] != triple[2] for triple in parametrised.values()))


class TestForcedDistribution(unittest.TestCase):
    def test_matches_the_censuses(self):
        self.assertEqual(SM.forced_distribution(2)["1"], 15)
        self.assertEqual(SM.forced_distribution(2)["3"], 0)
        self.assertEqual(SM.forced_distribution(3)["4"], 270)
        self.assertEqual(SM.forced_distribution(4)["5"], 4080)
        self.assertEqual(SM.forced_distribution(5)["6"], 29250)

    def test_integrality(self):
        for q in range(2, 26):
            forced = SM.forced_distribution(q)
            self.assertIsNotNone(forced, "q=%d not integral" % q)
            self.assertEqual(forced["1"] + forced[str(q + 1)], forced["pairs"])

    def test_the_published_q5_double_count_is_wrong(self):
        """K2511 wrote 156*C(25,2) = 46800; 300 spreads of 26 lines force m_L = 50."""
        lines, spreads, per_spread = 156, 300, 26
        self.assertEqual(lines * 50 // per_spread, spreads)
        self.assertEqual(lines * (50 * 49 // 2), 191100)
        self.assertEqual(lines * (25 * 24 // 2), 46800)
        self.assertNotEqual(191100, 46800)


if __name__ == "__main__":
    unittest.main()
