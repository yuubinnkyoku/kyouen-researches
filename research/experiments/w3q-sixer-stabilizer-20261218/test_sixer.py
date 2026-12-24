"""Tests for the sixer-stabiliser round."""
import json
import os
import unittest
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
import run as harness  # noqa: E402
import e6  # noqa: E402
import census  # noqa: E402
import construct  # noqa: E402
import determine  # noqa: E402
import incidence  # noqa: E402
import ledger  # noqa: E402
import orbits  # noqa: E402
import shapes  # noqa: E402
import sixer  # noqa: E402


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ls = e6.lines()
        cls.meet = e6.meet_matrix()
        cls.oracle = e6.TraceOracle()
        cls.group = list(e6.enumerate_group(e6.generators()))
        cls.sixes = sixer.sixers(cls.meet)
        cls.doubles = sixer.double_sixes(cls.sixes, cls.meet)


class SixerTests(Base):
    def test_counts(self):
        self.assertEqual(len(self.sixes), 72)
        self.assertEqual(len(self.doubles), 36)

    def test_every_pairwise_skew_six_is_half_of_a_double_six(self):
        seen = set()
        for a, b in self.doubles:
            seen.add(a)
            seen.add(b)
        self.assertEqual(seen, set(self.sixes))

    def test_partner_of_the_exceptional_sixer_is_the_conic_sixer(self):
        partner = None
        for a, b in self.doubles:
            if a == tuple(range(6)):
                partner = b
        self.assertEqual(partner, tuple(range(21, 27)))

    def test_each_line_meets_ten_others(self):
        for i in range(27):
            self.assertEqual(sum(1 for j in range(27) if i != j and self.meet[i][j] == 1), 10)

    def test_double_six_matching_is_a_perfect_matching(self):
        for a, b in self.doubles:
            missed = []
            for x in a:
                zeros = [y for y in b if self.meet[x][y] == 0]
                self.assertEqual(len(zeros), 1)
                missed.append(zeros[0])
            self.assertEqual(len(set(missed)), 6)


class StabiliserTests(Base):
    def test_orbit_and_stabiliser(self):
        rep = self.sixes[0]
        self.assertEqual(sixer.orbit_size(self.group, rep), 72)
        stab = sixer.stabiliser(self.group, rep)
        self.assertEqual(len(stab), 720)
        self.assertEqual(len({tuple(g[x] for x in rep) for g in stab}), 720)

    def test_double_six_stabiliser_is_round131_group(self):
        # read the artifact instead of re-running the whole harness here
        path = os.path.join(HERE, "output", "model.json")
        with open(path, encoding="utf-8") as fh:
            model = json.load(fh)
        self.assertTrue(model["sixers"]["double_six_stabiliser_equals_round131_group"])
        self.assertEqual(model["sixers"]["double_six_stabiliser_order"], 1440)


class CharacterTests(Base):
    def test_t_equals_fixed_plus_one(self):
        rep = self.sixes[0]
        stab = sixer.stabiliser(self.group, rep)
        for g in stab:
            fixed = sum(1 for x in rep if g[x] == x)
            self.assertEqual(self.oracle.trace(g), fixed + 1)

    def test_trace_set_on_s6(self):
        rep = self.sixes[0]
        stab = sixer.stabiliser(self.group, rep)
        self.assertEqual(sorted(Counter(self.oracle.trace(g) for g in stab)),
                         [1, 2, 3, 4, 5, 7])

    def test_lattice_index_two(self):
        a5 = harness.a5_basis()
        a1 = list(harness.a1_vector())
        self.assertEqual(abs(harness.det_int(harness.gram(a5))), 6)
        self.assertEqual(abs(harness.det_int(harness.gram([a1]))), 2)
        self.assertTrue(all(e6.dot(a, a1) == 0 for a in a5))
        sub = a5 + [a1]
        self.assertEqual(abs(harness.det_int(harness.gram(sub))), 12)
        self.assertEqual((abs(harness.det_int(harness.gram(sub))) / 3) ** 0.5, 2.0)


class ClassTests(Base):
    def test_twenty_five_classes_and_eleven_meet_s6(self):
        classes = sixer.conjugate_classes(self.group, self.oracle)
        self.assertEqual(len(classes), 25)
        meeting = 0
        for (order, ctype, t), members in classes.items():
            if any(sixer.fixes(members[0], s) for s in self.sixes):
                meeting += 1
        self.assertEqual(meeting, 11)

    def test_six_classes_never_have_trace_zero_or_negative(self):
        classes = sixer.conjugate_classes(self.group, self.oracle)
        for (order, ctype, t), members in classes.items():
            if any(sixer.fixes(members[0], s) for s in self.sixes):
                self.assertNotIn(t, (0, -1, -2))

    def test_cycle_type_does_not_determine_the_trace(self):
        classes = sixer.conjugate_classes(self.group, self.oracle)
        by_type = {}
        for (order, ctype, t), members in classes.items():
            by_type.setdefault(tuple(ctype), set()).add(t)
        collisions = {k: v for k, v in by_type.items() if len(v) > 1}
        self.assertGreaterEqual(len(collisions), 3)
        self.assertEqual(collisions[(3,) * 9], {1, -2})

    def test_t_minus_2_admits_no_stable_sixer(self):
        classes = sixer.conjugate_classes(self.group, self.oracle)
        key = (3, (3,) * 9, -2)
        self.assertIn(key, classes)
        rep = classes[key][0]
        self.assertEqual([s for s in self.sixes if sixer.fixes(rep, s)], [])

    def test_four_witnesses_three_inside_s6(self):
        classes = sixer.conjugate_classes(self.group, self.oracle)
        keys = [
            (1, (1,) * 27, 7),
            (2, (2,) * 12 + (1,) * 3, 1),
            (6, (6, 6, 6, 6, 3), 1),
            (3, (3,) * 9, -2),
        ]
        inside = []
        for key in keys:
            self.assertIn(key, classes)
            rep = classes[key][0]
            inside.append(any(sixer.fixes(rep, s) for s in self.sixes))
        self.assertEqual(inside, [True, True, True, False])


class ShapeTests(unittest.TestCase):
    """Six points in general position: exhaustive for q = 2,3,4,5."""

    def test_no_six_arc_for_q2_q3(self):
        self.assertEqual(shapes.classify(2)["six_arcs"], 0)
        self.assertEqual(shapes.classify(3)["six_arcs"], 0)

    def test_q4_all_six_arcs_are_in_general_position(self):
        rec = shapes.classify(4)
        self.assertEqual(rec["six_arcs"], 168)
        self.assertEqual(rec["general_position"], 168)

    def test_q5_six_arcs_are_exactly_the_conics(self):
        rec = shapes.classify(5)
        self.assertEqual(rec["six_arcs"], 5 ** 5 - 5 ** 2)
        self.assertEqual(rec["general_position"], 0)

    def test_general_position_exists_from_q7(self):
        for q in (7, 8, 9):
            self.assertIsNotNone(shapes.random_general_position(q, seed=q))


class OrbitCertificateTests(unittest.TestCase):
    """All eleven classes of S6 certified by six-point configurations over F_7."""

    @classmethod
    def setUpClass(cls):
        cls.recs = orbits.certify_all(q=7)

    def test_all_eleven_certified(self):
        ok = [r for r in self.recs if r.get("ok")]
        self.assertEqual(len(ok), 11)

    def test_each_certificate_reproduces_its_orbit_type(self):
        for r in self.recs:
            self.assertTrue(r["ok"], r["cycle_type"])
            self.assertEqual(tuple(r["induced_s6_cycle_type"]),
                             tuple(sorted(r["cycle_type"], reverse=True)))

    def test_certified_traces_are_the_six_traces(self):
        self.assertEqual(sorted({r["trace"] for r in self.recs}), [1, 2, 3, 4, 5, 7])

    def test_a_six_cycle_acts_on_the_27_lines_as_6_6_6_6_3(self):
        p = orbits.act_on_27([2, 3, 4, 5, 6, 1])
        self.assertEqual(orbits.cycle_type(p), (6, 6, 6, 6, 3))
        self.assertEqual(orbits.order_of(p), 6)


class DetermineTests(unittest.TestCase):
    """Four point counts determine the class; two determine the number of rational lines."""

    @classmethod
    def setUpClass(cls):
        cls.out = determine.analyse()

    def test_distinct_prefix_counts(self):
        self.assertEqual([self.out["distinct_prefixes"][str(k)] for k in (1, 2, 3, 4)],
                         [9, 19, 24, 25])

    def test_minimal_k_is_four_and_three_fails(self):
        self.assertEqual(self.out["k_min_class"], 4)

    def test_m_needs_two_counts(self):
        self.assertEqual(self.out["k_min_m"], 2)
        self.assertFalse(self.out["table"][0]["determines_m"])

    def test_three_count_collision_pair(self):
        pair = self.out["three_term_collision"]["classes"]
        self.assertEqual(len(pair), 2)
        self.assertEqual(sorted(c["t4"] for c in pair), [-1, 7])


class IncidenceTests(unittest.TestCase):
    """The classical counts are class functions, but they do not pin the class."""

    @classmethod
    def setUpClass(cls):
        cls.data = incidence.analyse()
        cls.rows = cls.data["rows"]

    def test_totals_of_the_combinatorial_structures(self):
        self.assertEqual(self.data["planes_total"], 45)
        self.assertEqual(self.data["sixers_total"], 72)
        self.assertEqual(self.data["double_sixes_total"], 36)

    def test_identity_fixes_every_structure(self):
        ident = [r for r in self.rows if r["order"] == 1][0]
        self.assertEqual((ident["lines"], ident["planes"], ident["sixers"],
                          ident["double_sixes"]), (27, 45, 72, 36))

    def test_plane_count_is_finer_than_the_point_count(self):
        self.assertGreater(len({r["planes"] for r in self.rows}),
                           len({r["trace"] for r in self.rows}))

    def test_all_four_counts_leave_exactly_one_pair(self):
        groups = {}
        for r in self.rows:
            groups.setdefault((r["lines"], r["planes"], r["sixers"],
                               r["double_sixes"]), []).append(r)
        coll = [g for g in groups.values() if len(g) > 1]
        self.assertEqual(len(coll), 1)
        self.assertEqual(sorted(r["order"] for r in coll[0]), [6, 12])
        self.assertEqual(sorted(r["trace"] for r in coll[0]), [0, 2])

    def test_plane_action_alone_leaves_a_different_pair(self):
        pa = incidence.separation_multi(self.rows, ["plane_cycle_type"])
        self.assertEqual(pa, 24)
        groups = {}
        for r in self.rows:
            groups.setdefault(tuple(r["plane_cycle_type"]), []).append(r)
        coll = [g for g in groups.values() if len(g) > 1]
        self.assertEqual(len(coll), 1)
        self.assertEqual(sorted(r["trace"] for r in coll[0]), [-1, 3])

    def test_plane_action_plus_the_line_count_separates_all(self):
        self.assertEqual(
            incidence.separation_multi(self.rows, ["plane_cycle_type", "lines"]), 25)
        self.assertEqual(
            incidence.separation_multi(self.rows, ["plane_cycle_type", "double_sixes"]), 25)

    def test_plane_action_plus_the_plane_count_is_still_short(self):
        self.assertEqual(
            incidence.separation_multi(self.rows, ["plane_cycle_type", "planes"]), 24)

    def test_no_single_count_separates_all(self):
        for key in ("lines", "planes", "sixers", "double_sixes"):
            self.assertLess(incidence.separation(self.rows, [key]), 25)


class CensusTests(unittest.TestCase):
    """The order-8 class, realised by an explicit cubic surface over F_2."""

    @classmethod
    def setUpClass(cls):
        cls.w = census.witness_data()

    def test_no_singular_point_of_the_witness_up_to_F16(self):
        self.assertTrue(all(v is None for v in self.w["singular_points"].values()))

    def test_power_sums_1_3_1_minus1_1(self):
        self.assertEqual(self.w["t_sequence"][:5], [1, 3, 1, -1, 1])

    def test_t5_equals_t3_so_U8_is_one(self):
        self.assertEqual(self.w["t_sequence"][4], self.w["t_sequence"][2])

    def test_the_class_is_order_8_type_88821(self):
        self.assertEqual(self.w["class"]["order"], 8)
        self.assertEqual(self.w["class"]["cycle_type"], [8, 8, 8, 2, 1])
        self.assertEqual(self.w["class"]["trace"], 1)

    def test_counts_match_the_trace_formula(self):
        for q in (2, 4, 8, 16, 32):
            n = self.w["counts"][str(q)]
            tn = self.w["t_sequence"][[2, 4, 8, 16, 32].index(q)]
            self.assertEqual(n, 1 + q * q + q * tn)


class F2SixerTableTests(unittest.TestCase):
    """Exhaustive: which orbit types admit six points in general position over F_2."""

    @classmethod
    def setUpClass(cls):
        cls.t = census.sixer_table_f2()["types"]

    def test_orbit_counts(self):
        self.assertEqual(census.sixer_table_f2()["orbit_counts"], {"1": 7, "2": 7, "4": 63})

    def test_the_4_2_type_has_no_general_position(self):
        self.assertEqual(self.t["(4, 2)"]["sets"], 441)
        self.assertEqual(self.t["(4, 2)"]["no_three_collinear"], 84)
        self.assertEqual(self.t["(4, 2)"]["general_position"], 0)

    def test_identity_type_has_no_general_position(self):
        self.assertEqual(self.t["(1, 1, 1, 1, 1, 1)"]["general_position"], 0)

    def test_the_full_table_over_all_eleven_types(self):
        full = census.sixer_table_f2_full()
        positive = {k: v["general_position"] for k, v in full.items()
                    if v["general_position"] > 0}
        self.assertEqual(len(positive), 7)
        failing = sorted(k for k, v in full.items() if v["general_position"] == 0)
        self.assertEqual(failing, ["(1, 1, 1, 1, 1, 1)", "(2, 2, 1, 1)", "(3, 3)", "(4, 2)"])

    def test_six_cycle_and_five_one_are_realisable(self):
        full = census.sixer_table_f2_full()
        self.assertEqual(full["(6,)"]["general_position"], 224)
        self.assertEqual(full["(5, 1)"]["general_position"], 672)

    def test_three_three_is_killed_by_the_conic_condition(self):
        full = census.sixer_table_f2_full()
        self.assertEqual(full["(3, 3)"]["no_three_collinear"], 28)
        self.assertEqual(full["(3, 3)"]["general_position"], 0)

    def test_minimal_field_classification(self):
        mf = census.minimal_field_table()
        self.assertEqual(mf["counts"], {"2": 7, "3": 2, "4": 2})
        self.assertEqual(mf["minimal_q"]["(4, 2)"], 3)
        self.assertEqual(mf["minimal_q"]["(3, 3)"], 3)
        self.assertEqual(mf["minimal_q"]["(2, 2, 1, 1)"], 4)
        self.assertEqual(mf["minimal_q"]["(1, 1, 1, 1, 1, 1)"], 4)
        self.assertTrue(all(v is not None and v <= 4 for v in mf["minimal_q"].values()))

    def test_every_type_has_a_witness_over_F4(self):
        w = census.f4_witnesses()
        self.assertEqual(len(w), 11)
        self.assertTrue(all(w.values()), {k: v for k, v in w.items() if not v})

    def test_three_types_do_admit_general_position(self):
        positive = {k: v["general_position"] for k, v in self.t.items()
                    if v["general_position"] > 0}
        self.assertEqual(positive, {"(4, 1, 1)": 378, "(2, 2, 2)": 7,
                                    "(2, 1, 1, 1, 1)": 7})


class ClassCensusTests(unittest.TestCase):
    """The F_2 census of Frobenius classes (stored data)."""

    @classmethod
    def setUpClass(cls):
        path = os.path.join(HERE, "output", "census_f2.json")
        with open(path, encoding="utf-8") as fh:
            cls.data = json.load(fh)

    def test_sixteen_classes_observed(self):
        consistent = [k for k in self.data["distribution"]
                      if not k.startswith("('inconsistent'")]
        self.assertEqual(len(consistent), 16)

    def test_eight_inconsistent_vectors(self):
        n = sum(v for k, v in self.data["distribution"].items()
                if k.startswith("('inconsistent'"))
        self.assertEqual(n, 8)

    def test_every_witness_satisfies_the_trace_formula(self):
        for k, w in self.data["witnesses"].items():
            if k.startswith("('inconsistent'"):
                continue
            for q, tt in zip((2, 4, 8, 16), w["power_sums"]):
                self.assertEqual(w["counts"][str(q)], 1 + q * q + q * tt)


class ConstructTests(unittest.TestCase):
    """From a six-point configuration to an explicit cubic equation over F_2."""

    @classmethod
    def setUpClass(cls):
        cls.a = construct.construct((2, 2, 2), seed=3)
        cls.b = construct.construct((2, 1, 1, 1, 1), seed=3)

    def test_both_cubics_are_constructed(self):
        for rec in (self.a, self.b):
            self.assertIsNotNone(rec)
            self.assertIn("cubic", rec)
            self.assertGreaterEqual(len(rec["cubic"]), 6)

    def test_counts_match_the_predicted_classes(self):
        import cubic
        import fields
        for rec, expected in ((self.a, (7, 45, 73, 369)), (self.b, (15, 45, 105, 369))):
            terms = [(tuple(e), c) for e, c in rec["cubic"]]
            counts = []
            for q in (2, 4, 8, 16):
                F = fields.gf(q)
                counts.append(cubic.count_points(F, {e: F.mul(F.one, c) for e, c in terms}))
            self.assertEqual(tuple(counts), expected)

    def test_the_two_cubics_agree_at_F4_and_F16_only(self):
        import cubic
        import fields
        def counts(rec):
            terms = [(tuple(e), c) for e, c in rec["cubic"]]
            out = []
            for q in (2, 4, 8, 16):
                F = fields.gf(q)
                out.append(cubic.count_points(F, {e: F.mul(F.one, c) for e, c in terms}))
            return out
        a, b = counts(self.a), counts(self.b)
        self.assertEqual((a[1], a[3]), (b[1], b[3]))
        self.assertNotEqual(a[0], b[0])
        self.assertNotEqual(a[2], b[2])


class LedgerTests(unittest.TestCase):
    """18 of 25 classes are realised over F_2; exactly three have no realisation at all."""

    @classmethod
    def setUpClass(cls):
        cls.out = ledger.compute()

    def test_eighteen_over_f2(self):
        self.assertEqual(self.out["realised_over_f2"], 18)

    def test_three_unrealised_anywhere(self):
        un = self.out["unrealised_anywhere"]
        self.assertEqual(len(un), 3)
        self.assertEqual(sorted((r["order"], r["trace"], r["size"]) for r in un),
                         [(2, -1, 45), (4, 3, 540), (6, -1, 1440)])

    def test_the_four_other_missing_are_S6_with_min_q_3_or_4(self):
        s6 = [r for r in self.out["rows"] if r["s6_type"] is not None]
        self.assertEqual(len(s6), 4)
        self.assertEqual(sorted(r["min_q"] for r in s6), [3, 3, 4, 4])


class SweepTests(unittest.TestCase):
    """The exhaustive F_2 sweep (stored result: about half an hour to recompute)."""

    @classmethod
    def setUpClass(cls):
        path = os.path.join(HERE, "output", "sweep_f2.json")
        with open(path, encoding="utf-8") as fh:
            cls.data = json.load(fh)

    def test_every_cubic_form_was_scanned(self):
        self.assertEqual(self.data["total"], 2 ** 20)

    def test_no_hits(self):
        self.assertEqual(self.data["hits"], [])

    def test_pruning_reached_the_third_stage(self):
        self.assertGreater(self.data["reached_f4"], 100000)
        self.assertGreater(self.data["reached_f8"], 1000)


class SearchF3Tests(unittest.TestCase):
    """The counts admit many pseudo-witnesses at F_3, so the search is not vacuous."""

    @classmethod
    def setUpClass(cls):
        path = os.path.join(HERE, "output", "search_f3.json")
        with open(path, encoding="utf-8") as fh:
            cls.data = json.load(fh)

    def test_the_prefix_is_common(self):
        self.assertGreater(self.data["reached_f27"], 0)

    def test_no_smooth_hit(self):
        self.assertEqual(self.data["smooth_hits"], 0)


class SingularityTests(unittest.TestCase):
    """Four extension levels suffice; one level is not enough."""

    @classmethod
    def setUpClass(cls):
        path = os.path.join(HERE, "output", "singularity_levels.json")
        with open(path, encoding="utf-8") as fh:
            cls.data = json.load(fh)

    def test_some_singular_surfaces_need_level_two(self):
        self.assertGreater(self.data["first_level"].get("2", 0), 0)

    def test_nothing_needs_more_than_four_levels(self):
        self.assertTrue(all(k in ("1", "2", "3", "4") for k in self.data["first_level"]))


class SmoothFourLevelTests(unittest.TestCase):
    """The explicit surfaces are smooth through F_16, the bound proved in K2601."""

    @classmethod
    def setUpClass(cls):
        import construct
        import singularity
        cls.construct = construct
        cls.singularity = singularity

    def test_constructed_cubics_are_smooth_through_F16(self):
        for lam in ((2, 2, 2), (2, 1, 1, 1, 1)):
            rec = self.construct.construct(lam, seed=3)
            terms = [(tuple(e), c) for e, c in rec["cubic"]]
            for q in (2, 8, 16):
                self.assertIsNone(self.singularity.singular_over(q, terms),
                                  "%s singular over F_%d" % (lam, q))


class InconsistentLevelTests(unittest.TestCase):
    """The K2601 bound is attained at level four, five times over."""

    @classmethod
    def setUpClass(cls):
        path = os.path.join(HERE, "output", "inconsistent_levels.json")
        with open(path, encoding="utf-8") as fh:
            cls.data = json.load(fh)

    def test_all_at_level_four(self):
        self.assertEqual(self.data["first_level"], {"16": 5})

    def test_distinct_singular_points(self):
        pts = {tuple(r["first"]["point"]) for r in self.data["rows"]}
        self.assertEqual(len(pts), 5)


class StatsTests(unittest.TestCase):
    """Trace-level near-proportionality, class-level skew."""

    @classmethod
    def setUpClass(cls):
        import stats
        cls.out = stats.analyse()

    def test_trace_minus_one_is_about_half(self):
        tr = {r["trace"]: r for r in self.out["traces"]}
        self.assertGreater(tr[-1]["ratio"], 0.4)
        self.assertLess(tr[-1]["ratio"], 0.65)

    def test_trace_one_is_near_expected(self):
        tr = {r["trace"]: r for r in self.out["traces"]}
        self.assertGreater(tr[1]["ratio"], 0.9)
        self.assertLess(tr[1]["ratio"], 1.2)

    def test_three_classes_share_order_6_trace_2(self):
        same = [r for r in self.out["rows"] if r["order"] == 6 and r["trace"] == 2]
        self.assertEqual(len(same), 3)


class Char3Tests(unittest.TestCase):
    """K2602: no smooth cubic surface over F_3 in our sample."""

    @classmethod
    def setUpClass(cls):
        path = os.path.join(HERE, "output", "char3_observation.json")
        with open(path, encoding="utf-8") as fh:
            cls.data = json.load(fh)

    def test_no_smooth_f3_cubic(self):
        self.assertEqual(self.data["smooth_over_F3"], 0)
        self.assertEqual(self.data["tried"], 2000)

    def test_the_test_finds_the_fermat_smooth_elsewhere(self):
        self.assertTrue(self.data["fermat_smooth_F2"])
        self.assertTrue(self.data["fermat_smooth_F5"])


class CensusF3Tests(unittest.TestCase):
    """The F_3 class distribution (K2902)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "census_f3.json"), encoding="utf-8") as fh:
            cls.d = json.load(fh)
        with open(os.path.join(HERE, "output", "f3_vs_f2.json"), encoding="utf-8") as fh:
            cls.c = json.load(fh)

    def test_1200_tried_674_smooth(self):
        self.assertEqual(self.d["tried"], 1200)
        self.assertEqual(self.d["smooth"], 674)

    def test_fifteen_of_nineteen_prefixes(self):
        self.assertEqual(self.d["buckets_seen"], 15)
        self.assertEqual(self.d["buckets_possible"], 19)

    def test_missing_prefixes_all_have_t2_seven(self):
        missing = [(r["t1"], r["t2"]) for r in self.c["missing3"]]
        self.assertEqual(len(missing), 4)
        self.assertTrue(all(t2 == 7 for _, t2 in missing))

    def test_involution_buckets_barely_occur(self):
        self.assertEqual(self.c["t2_7"]["obs2"], 0)
        self.assertEqual(self.c["t2_7"]["obs3"], 1)

    def test_f3_is_closer_to_uniform_than_f2(self):
        self.assertLess(self.c["chi2_3"], self.c["chi2_2"])
        self.assertLess(self.c["tv3"], self.c["tv2"])


class F4CensusTests(unittest.TestCase):
    """The F_4 class distribution (K2904) and the GF(4) judge validation (K2905)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "census_f4.json"), encoding="utf-8") as fh:
            cls.d = json.load(fh)
        with open(os.path.join(HERE, "output", "census_compare.json"), encoding="utf-8") as fh:
            cls.c = json.load(fh)["by_q"]
        with open(os.path.join(HERE, "output", "gf4_validation.json"), encoding="utf-8") as fh:
            cls.v = json.load(fh)

    def test_600_tried_406_smooth(self):
        self.assertEqual(self.d["tried"], 600)
        self.assertEqual(self.d["smooth"], 406)

    def test_14_of_19_prefixes_20_classes(self):
        self.assertEqual(self.d["buckets_seen"], 14)
        self.assertEqual(self.d["classes_in_seen_buckets"], 20)

    def test_tv_and_chi2_table(self):
        self.assertEqual([self.c[q]["tv"] for q in "234"], [0.144, 0.119, 0.121])
        self.assertEqual([self.c[q]["chi2"] for q in "234"], [73.5, 54.1, 34.6])
        self.assertEqual([self.c[q]["N"] for q in "234"], [654, 674, 406])

    def test_t2_eq_7_grows(self):
        self.assertEqual([self.c[q]["t2_7_obs"] for q in "234"], [0, 1, 3])
        self.assertEqual([self.c[q]["t2_7_exp"] for q in "234"], [11.3, 11.6, 7.0])

    def test_missing_at_q4(self):
        got = sorted(tuple(x) for x in self.c["4"]["missing"])
        self.assertEqual(got, [(-1, 3), (-1, 7), (3, 7), (5, 7), (7, 7)])

    def test_gf4_judge_validated(self):
        self.assertTrue(self.v["fermat_smooth_F4"])
        self.assertEqual(self.v["f2_basechange_agree"], 20)
        self.assertEqual(self.v["f2_basechange_total"], 20)
        self.assertFalse(self.v["disputed_f2_buchberger"])
        self.assertFalse(self.v["disputed_f2_linear"])
        self.assertTrue(self.v["disputed_gf4_smooth"])
        self.assertEqual(len(self.v["disputed_certificates"]), 4)
        self.assertTrue(all(x["verified"] for x in self.v["disputed_certificates"]))


class F5CensusTests(unittest.TestCase):
    """The F_5 class distribution and its size-proportional null calibration (K2906)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "census_f5.json"), encoding="utf-8") as fh:
            cls.d = json.load(fh)
        with open(os.path.join(HERE, "output", "census_compare.json"), encoding="utf-8") as fh:
            cls.c = json.load(fh)["by_q"]
        with open(os.path.join(HERE, "output", "census_null_pvalues.json"), encoding="utf-8") as fh:
            cls.p = json.load(fh)

    def test_300_tried_223_smooth(self):
        self.assertEqual(self.d["tried"], 300)
        self.assertEqual(self.d["smooth"], 223)

    def test_11_of_19_prefixes_17_classes(self):
        self.assertEqual(self.d["buckets_seen"], 11)
        self.assertEqual(self.d["classes_in_seen_buckets"], 17)

    def test_q5_tv_and_chi2(self):
        self.assertEqual(self.c["5"]["N"], 223)
        self.assertEqual(self.c["5"]["tv"], 0.071)
        self.assertEqual(self.c["5"]["chi2"], 12.9)

    def test_q5_is_consistent_with_size_proportional(self):
        self.assertGreater(self.p["5"]["p_tv"], 0.05)
        self.assertGreater(self.p["5"]["p_chi2"], 0.05)

    def test_q2_to_q4_deviate(self):
        for q in "234":
            self.assertLess(self.p[q]["p_tv"], 0.01)

    def test_1_1_deficit_vanishes_at_q5(self):
        r4 = self.c["4"]["per_bucket"]["1,1"]
        r5 = self.c["5"]["per_bucket"]["1,1"]
        self.assertLess(r4[0] / r4[1], 0.8)
        self.assertGreater(r5[0] / r5[1], 0.9)
        self.assertLess(r5[0] / r5[1], 1.3)

    def test_t2_7_at_q5(self):
        self.assertEqual(self.c["5"]["t2_7_obs"], 0)
        self.assertEqual(self.c["5"]["t2_7_exp"], 3.8)


class TraceCensusTests(unittest.TestCase):
    """Trace-level (t_1 only) convergence over q=2..7 (K2907)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "census_trace.json"), encoding="utf-8") as fh:
            cls.d = json.load(fh)
        with open(os.path.join(HERE, "output", "census_compare.json"), encoding="utf-8") as fh:
            cls.c = json.load(fh)["by_q"]
        with open(os.path.join(HERE, "output", "census_null_pvalues.json"), encoding="utf-8") as fh:
            cls.p = json.load(fh)

    def test_expected_trace_sizes(self):
        self.assertEqual(sum(self.d["expected_trace_sizes"].values()), 51840)
        self.assertEqual(len(self.d["expected_trace_sizes"]), 9)

    def test_q5_q7_samples(self):
        self.assertEqual(self.d["by_q"]["5"]["N"], 595)
        self.assertEqual(self.d["by_q"]["5"]["tried"], 800)
        self.assertEqual(self.d["by_q"]["7"]["N"], 506)
        self.assertEqual(self.d["by_q"]["7"]["tried"], 600)

    def test_q2_q3_rejected_q4_onward_consistent(self):
        for q in "23":
            self.assertLess(self.d["by_q"][q]["p_tv"], 0.01)
        for q in ("4", "5", "7"):
            self.assertGreater(self.d["by_q"][q]["p_tv"], 0.05)

    def test_tv_chi2_table(self):
        self.assertEqual([self.d["by_q"][q]["tv"] for q in ("2", "3", "4", "5", "7")],
                         [0.0619, 0.0662, 0.0416, 0.0190, 0.0379])
        self.assertEqual([self.d["by_q"][q]["chi2"] for q in ("2", "3", "4", "5", "7")],
                         [18.78, 17.68, 4.50, 7.98, 7.03])

    def test_q4_trace_ok_but_bucket_rejected(self):
        self.assertGreater(self.d["by_q"]["4"]["p_tv"], 0.05)
        self.assertLess(self.p["4"]["p_tv"], 0.01)

    def test_t5_t7_never_observed(self):
        for q in ("2", "3", "4", "5", "7"):
            self.assertEqual(self.d["by_q"][q]["obs"].get("5", 0), 0)
            self.assertEqual(self.d["by_q"][q]["obs"].get("7", 0), 0)


class LinesVerificationTests(unittest.TestCase):
    """Direct 27-line count check of the F_3 witnesses (K2908)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "lines_verification.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_total_lines_match_gauss_binomial(self):
        self.assertEqual(self.d["total_lines"], self.d["gauss_binom"])
        self.assertEqual(self.d["total_lines"]["27"], 552610)

    def test_fermat_sanity(self):
        self.assertEqual(self.d["sanity"]["fermat_lines_F4"], 27)
        self.assertEqual(self.d["sanity"]["fermat_lines_F2"], 3)

    def test_w1_lines_3_3_3(self):
        w1 = self.d["witnesses"]["w1"]
        self.assertEqual(w1["lines"], {"3": 3, "9": 3, "27": 3})
        self.assertTrue(w1["match"])

    def test_w2_lines_0_0_3(self):
        w2 = self.d["witnesses"]["w2"]
        self.assertEqual(w2["lines"], {"3": 0, "9": 0, "27": 3})
        self.assertTrue(w2["match"])

    def test_fix_signature_3_3_3_unique(self):
        sig = self.d["signature_classes"]["3,3,3"]
        self.assertEqual(len(sig), 1)
        self.assertEqual(sig[0]["trace"], 3)

    def test_fix_signature_0_0_3_four_classes(self):
        sig = self.d["signature_classes"]["0,0,3"]
        self.assertEqual(len(sig), 4)
        self.assertEqual(sum(1 for c in sig if c["trace"] == -1), 1)


class F4SecondBatchTests(unittest.TestCase):
    """Independent F_4 re-sample, combined stats and the (3,3) label correction (K2909)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "census_f4b.json"), encoding="utf-8") as fh:
            cls.d = json.load(fh)
        with open(os.path.join(HERE, "output", "bucket_residuals.json"), encoding="utf-8") as fh:
            cls.r = json.load(fh)
        with open(os.path.join(HERE, "output", "census_compare.json"), encoding="utf-8") as fh:
            cls.c = json.load(fh)["by_q"]

    def test_batch2_600_tried_425_smooth(self):
        self.assertEqual(self.d["tried"], 600)
        self.assertEqual(self.d["smooth"], 425)
        self.assertEqual(self.d["buckets_seen"], 15)
        self.assertEqual(self.d["classes_in_seen_buckets"], 21)

    def test_homogeneous_with_batch1(self):
        b = self.r["f4_batches"]
        self.assertEqual(b["chi2"], 15.56)
        self.assertEqual(b["df"], 14)

    def test_combined_rejects_size_proportional(self):
        cb = self.r["f4_combined"]
        self.assertEqual(cb["N"], 831)
        self.assertEqual(cb["tv"], 0.0942)
        self.assertEqual(cb["chi2"], 41.7)
        self.assertEqual(cb["p_tv"], 0.0)
        self.assertEqual(cb["p_chi2"], 0.02)

    def test_combined_trace_is_consistent(self):
        ct = self.r["f4_combined_trace"]
        self.assertEqual(ct["tv"], 0.0383)
        self.assertEqual(ct["p_tv"], 0.1373)

    def test_3_3_excess_replicated(self):
        b = self.r["f4_batches"]
        self.assertEqual(b["per_bucket"]["3,3"], [17, 18])
        self.assertEqual(self.r["f4_combined"]["ratio"]["3,3"], 1.35)

    def test_3_3_is_not_the_witness_class(self):
        c33 = self.r["composition"]["3,3"][0]
        cm1 = self.r["composition"]["3,-1"][0]
        self.assertEqual(c33["cycle_type"], [4, 4, 4, 4, 4, 2, 1, 1, 1, 1, 1])
        self.assertEqual(c33["size"], 1620)
        self.assertEqual(cm1["cycle_type"], [4, 4, 4, 4, 4, 4, 1, 1, 1])
        self.assertEqual(cm1["size"], 540)

    def test_tv_sequence(self):
        seq = [self.c["2"]["tv"], self.c["3"]["tv"],
               self.r["f4_combined"]["tv"], self.c["5"]["tv"]]
        self.assertEqual(seq, [0.144, 0.119, 0.0942, 0.071])


class DasExactPredictionTests(unittest.TestCase):
    """The exact finite-q formula (Das 2020) against the censuses (K2910)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "das_exact_prediction.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_matched_all_25_classes(self):
        self.assertEqual(self.d["matched"], 25)
        self.assertEqual(self.d["unmatched"], [])

    def test_sum_identity(self):
        self.assertTrue(all(self.d["sum_identity"].values()))

    def test_zero_q2_classes_match_the_ledger(self):
        self.assertTrue(self.d["zero_q2_matches_ledger_missing"])
        self.assertEqual(self.d["ledger_missing_count"], 7)

    def test_zero_class_counts(self):
        self.assertEqual([len(self.d["zero_prob_classes"][q]) for q in "2345"],
                         [7, 3, 0, 1])

    def test_exact_beats_proportional(self):
        for q in "2345":
            self.assertLess(self.d["by_q"][q]["exact"]["tv"],
                            self.d["by_q"][q]["proportional"]["tv"])

    def test_headline_numbers(self):
        ex = self.d["by_q"]
        self.assertEqual(ex["2"]["exact"]["tv"], 0.0473)
        self.assertEqual(ex["2"]["exact"]["p_tv"], 0.377)
        self.assertEqual(ex["4"]["exact"]["tv"], 0.0596)
        self.assertEqual(ex["5"]["exact"]["tv"], 0.0392)
        self.assertEqual(ex["5"]["N"], 674)

    def test_q3_is_borderline(self):
        self.assertEqual(self.d["by_q"]["3"]["exact"]["p_tv"], 0.0097)
        self.assertEqual(self.d["by_q"]["3"]["exact"]["p_chi2"], 0.1623)


class F3SecondBatchTests(unittest.TestCase):
    """Second F_3 batch and the out-of-sample trace-level exact test (K2911)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f3_batch2_test.json"),
                  encoding="utf-8") as fh:
            cls.f = json.load(fh)
        with open(os.path.join(HERE, "output", "das_trace_test.json"),
                  encoding="utf-8") as fh:
            cls.t = json.load(fh)["by_q"]

    def test_batch2_1200_tried_680_smooth(self):
        self.assertEqual(self.f["batch2"]["tried"], 1200)
        self.assertEqual(self.f["batch2"]["smooth"], 680)
        self.assertEqual(self.f["batch2"]["buckets_seen"], 15)

    def test_homogeneity(self):
        self.assertEqual(self.f["homogeneity"]["chi2"], 28.4)
        self.assertEqual(self.f["homogeneity"]["df"], 14)

    def test_batch1_residual_does_not_reproduce(self):
        self.assertEqual(self.f["batch1_exact"]["p_tv"], 0.0113)
        self.assertEqual(self.f["batch2_exact"]["p_tv"], 0.4087)

    def test_combined_exact_fit(self):
        self.assertEqual(self.f["N"], 1354)
        self.assertEqual(self.f["exact"]["tv"], 0.0222)
        self.assertEqual(self.f["exact"]["p_tv"], 0.924)
        self.assertEqual(self.f["proportional"]["tv"], 0.0816)

    def test_q7_out_of_sample_trace_consistent(self):
        self.assertEqual(self.t["7"]["N"], 506)
        self.assertEqual(self.t["7"]["exact"]["tv"], 0.0497)
        self.assertEqual(self.t["7"]["exact"]["p_tv"], 0.126)
        self.assertEqual(self.t["7"]["exact"]["p_chi2"], 0.244)

    def test_exact_improves_trace_at_q2_q4(self):
        self.assertEqual(self.t["2"]["exact"]["p_tv"], 0.122)
        self.assertEqual(self.t["4"]["exact"]["p_tv"], 0.468)
        self.assertLess(self.t["2"]["exact"]["tv"], self.t["2"]["proportional"]["tv"])
        self.assertLess(self.t["4"]["exact"]["tv"], self.t["4"]["proportional"]["tv"])


class DasConsistencyTests(unittest.TestCase):
    """Smooth-form fraction and q=3 trace after batch 2 (K2912)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "das_consistency_checks.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_smooth_fraction_within_one_sigma(self):
        sf = self.d["smooth_fraction"]
        for q in "2345":
            self.assertLess(abs(sf[q]["z"]), 1.0)

    def test_smooth_fraction_values(self):
        sf = self.d["smooth_fraction"]
        self.assertEqual([sf[q]["obs_frac"] for q in "2345"],
                         [0.3009, 0.5642, 0.6925, 0.7489])
        self.assertEqual(sf["2"]["pred"], 0.307617)

    def test_predicted_q2_smooth_count(self):
        sf = self.d["smooth_fraction"]
        self.assertEqual(sf["2"]["pred_count"], 322560)
        self.assertEqual(sf["2"]["total"], 1048576)

    def test_q3_trace_batch2_fits(self):
        qt = self.d["q3_trace"]
        self.assertEqual(qt["batch1"]["p_tv"], 0.007)
        self.assertEqual(qt["batch2"]["p_tv"], 0.473)
        self.assertEqual(qt["combined"]["p_tv"], 0.643)

    def test_q3_trace_combined_beats_proportional(self):
        qt = self.d["q3_trace"]
        self.assertEqual(qt["combined"]["tv"], 0.0174)
        self.assertEqual(qt["combined_prop"]["tv"], 0.0347)


class TableCrosscheckTests(unittest.TestCase):
    """The two model transcriptions of Das Table 1 and which is consistent (K2913)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "table_crosscheck.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_tables_agree_except_three_classes(self):
        self.assertEqual(self.d["n_muse"], 25)
        self.assertEqual(self.d["n_deepseek"], 25)
        self.assertTrue(self.d["same_keys"])
        self.assertTrue(self.d["sizes_agree"])
        self.assertEqual(len(self.d["differences"]), 3)

    def test_differences_are_C9_C24_C25(self):
        keys = {(tuple(x["cycle_type"]), x["trace"]) for x in self.d["differences"]}
        self.assertEqual(keys, {((3,) * 9, 1), ((10, 5, 5, 5, 2), 0),
                                ((12, 6, 4, 4, 1), 2)})

    def test_muse_sum_rule_holds_deepseek_fails(self):
        for q in "23457":
            self.assertTrue(self.d["sum_rule"][q]["muse_ok"])
            self.assertFalse(self.d["sum_rule"][q]["deepseek_ok"])

    def test_deepseek_excess_is_the_stated_polynomial(self):
        for q in "23457":
            diff = self.d["sum_rule"][q]["deepseek"] - self.d["sum_rule"][q]["target"]
            self.assertEqual(diff, 1440 * int(q) ** 3 + 864 * int(q) ** 2
                             + 576 * int(q) - 5760)

    def test_zero_set_at_q2(self):
        z = self.d["zero_q2"]
        self.assertTrue(z["muse_matches"])
        self.assertFalse(z["deepseek_matches"])
        self.assertEqual(z["ledger"], 7)

    def test_deepseek_predicts_C9_at_q2(self):
        c9 = self.d["c9_q2"]
        self.assertEqual(c9["deepseek_P2"], 18)
        self.assertEqual(c9["expected_in_654"], 6.73)
        self.assertEqual(c9["poisson_p_zero"], 0.0012)
        self.assertEqual(c9["muse_P2"], 0)


class LineCountCensusTests(unittest.TestCase):
    """Distribution of the number of rational lines vs the exact prediction (K2914)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "line_count_census.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)["by_q"]

    def test_q2_smooth_count(self):
        self.assertEqual(self.d["2"]["smooth"], 461)
        self.assertEqual(self.d["2"]["tried"], 1500)

    def test_q2_exact_fit(self):
        self.assertEqual(self.d["2"]["exact"]["tv"], 0.0392)
        self.assertEqual(self.d["2"]["exact"]["p_tv"], 0.294)

    def test_q2_proportional_rejected(self):
        self.assertEqual(self.d["2"]["proportional"]["tv"], 0.0968)
        self.assertEqual(self.d["2"]["proportional"]["p_tv"], 0.0003)

    def test_q3_exact_fit(self):
        self.assertEqual(self.d["3"]["smooth"], 458)
        self.assertEqual(self.d["3"]["exact"]["tv"], 0.029)
        self.assertEqual(self.d["3"]["exact"]["p_tv"], 0.5757)

    def test_q2_histogram_only_possible_values(self):
        self.assertEqual(set(self.d["2"]["hist"]), {"0", "1", "2", "3", "5", "9"})

    def test_mean_lines(self):
        self.assertEqual(self.d["2"]["mean_obs"], 1.091)
        self.assertEqual(self.d["3"]["mean_obs"], 1.015)
        self.assertEqual(self.d["2"]["mean_exact"], 1.0)

    def test_q4_and_q5_exact_fit(self):
        self.assertEqual(self.d["4"]["smooth"], 136)
        self.assertEqual(self.d["4"]["exact"]["tv"], 0.0692)
        self.assertEqual(self.d["4"]["exact"]["p_tv"], 0.3317)
        self.assertEqual(self.d["5"]["smooth"], 292)
        self.assertEqual(self.d["5"]["exact"]["tv"], 0.0412)
        self.assertEqual(self.d["5"]["exact"]["p_tv"], 0.472)


class ClassLevelF2Tests(unittest.TestCase):
    """Class-level (25-class) test of the exact formula on the F_2 census (K2915)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "class_level_f2_test.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_N654_16_classes(self):
        self.assertEqual(self.d["N"], 654)
        self.assertEqual(self.d["n_observed_classes"], 16)

    def test_exact_fit(self):
        self.assertEqual(self.d["exact"]["tv"], 0.0539)
        self.assertEqual(self.d["exact"]["p_tv"], 0.3752)
        self.assertEqual(self.d["exact"]["chi2"], 14.3)

    def test_proportional_rejected(self):
        self.assertEqual(self.d["proportional"]["tv"], 0.272)
        self.assertEqual(self.d["proportional"]["p_tv"], 0.0)

    def test_zero_observed_classes(self):
        rs = self.d["residuals"]
        z0 = [r for r in rs if r["obs"] == 0]
        self.assertEqual(len(z0), 9)
        self.assertEqual(sum(1 for r in z0 if r["exp"] == 0.0), 7)

    def test_max_abs_z(self):
        self.assertEqual(round(max(abs(r["z"]) for r in self.d["residuals"]), 2), 1.87)


class JointLinesTraceTests(unittest.TestCase):
    """Joint (t_1, #lines) distribution test of the exact formula (K2916)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "joint_lines_trace.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)["by_q"]

    def test_q2(self):
        self.assertEqual(self.d["2"]["smooth"], 619)
        self.assertEqual(len(self.d["2"]["hist"]), 13)
        self.assertEqual(self.d["2"]["exact"]["tv"], 0.063)
        self.assertEqual(self.d["2"]["exact"]["p_tv"], 0.0877)

    def test_q3(self):
        self.assertEqual(self.d["3"]["smooth"], 570)
        self.assertEqual(len(self.d["3"]["hist"]), 15)
        self.assertEqual(self.d["3"]["exact"]["tv"], 0.0671)
        self.assertEqual(self.d["3"]["exact"]["p_tv"], 0.096)

    def test_proportional_rejected(self):
        for q in ("2", "3"):
            self.assertEqual(self.d[q]["proportional"]["p_tv"], 0.0)


class ArxivTableTests(unittest.TestCase):
    """Direct check of the arXiv (ar5iv) Table 1 against the model transcriptions (K2917)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "arxiv_table1_comparison.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_25_rows(self):
        self.assertEqual(self.d["n_paper_rows"], 25)

    def test_paper_matches_muse(self):
        self.assertEqual(self.d["paper_vs_muse_mismatch"], [])
        self.assertTrue(self.d["paper_muse_sets_equal"])

    def test_paper_differs_from_deepseek_in_three(self):
        self.assertEqual(self.d["paper_vs_deepseek_mismatch_count"], 3)
        self.assertEqual(set(self.d["paper_vs_deepseek_mismatch_labels"]),
                         {"(3^2)", "(1^-1,2,5)", "(1,2^-1,3^-1,4,6)"})

    def test_zeros_column(self):
        self.assertEqual(self.d["zeros_consistent"], 25)
        self.assertEqual(self.d["zeros_inconsistent"], [])


class BigQTraceTests(unittest.TestCase):
    """Trace-level census over F_11 and F_13 (K2918)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "census_trace_big_summary.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_q11_batches(self):
        q11 = self.d["q11"]
        self.assertEqual([b["N"] for b in q11["batches"]], [270, 266, 279])
        self.assertEqual([b["p_tv"] for b in q11["batches"]], [0.001, 0.8203, 0.0293])

    def test_q11_combined(self):
        c = self.d["q11"]["combined"]
        self.assertEqual(c["N"], 815)
        self.assertEqual(c["tv"], 0.0664)
        self.assertEqual(c["p_tv"], 0.0007)

    def test_q11_homogeneity(self):
        self.assertEqual(self.d["q11"]["homogeneity"]["chi2"], 14.16)
        self.assertEqual(self.d["q11"]["homogeneity"]["df"], 10)

    def test_q13(self):
        self.assertEqual(self.d["q13"]["N"], 187)
        self.assertEqual(self.d["q13"]["exact"]["tv"], 0.0714)
        self.assertEqual(self.d["q13"]["exact"]["p_tv"], 0.23)


class BigQ2Tests(unittest.TestCase):
    """q=17,19 and the 4th q=11 batch; combined q=11 over four batches (K2919)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "census_trace_big2_summary.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_q17_and_q19_consistent(self):
        self.assertEqual(self.d["q17"]["N"], 96)
        self.assertEqual(self.d["q17"]["exact"]["p_tv"], 0.406)
        self.assertEqual(self.d["q19"]["N"], 57)
        self.assertEqual(self.d["q19"]["exact"]["p_tv"], 0.507)

    def test_q11_batch4_fits(self):
        self.assertEqual(self.d["q11_batch4"]["N"], 271)
        self.assertEqual(self.d["q11_batch4"]["exact"]["p_tv"], 0.4977)

    def test_q11_all4_combined(self):
        c = self.d["q11_all4"]
        self.assertEqual(c["N"], 1086)
        self.assertEqual(c["exact"]["tv"], 0.0548)
        self.assertEqual(c["exact"]["p_tv"], 0.002)
        self.assertEqual(c["exact"]["p_chi2"], 0.0607)

    def test_q11_all4_homogeneous(self):
        self.assertEqual(self.d["q11_all4"]["homogeneity"]["chi2"], 21.51)
        self.assertEqual(self.d["q11_all4"]["homogeneity"]["df"], 21)


class RealisationStatusTests(unittest.TestCase):
    """Accurate realisation status: 21 explicit cubic equations, 4 existence-only (K2920)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "realisation_status.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_counts(self):
        self.assertEqual(self.d["n_classes"], 25)
        self.assertEqual(self.d["n_explicit_cubic"], 25)
        self.assertEqual(self.d["n_existence_only"], 0)
        self.assertEqual(self.d["existence_only"], [])

    def test_explicit_split(self):
        self.assertEqual(self.d["n_explicit_f2"], 18)
        self.assertEqual(self.d["n_explicit_f3"], 4)
        self.assertEqual(self.d["n_explicit_f4"], 1)
        self.assertEqual(self.d["n_explicit_f5"], 1)
        self.assertEqual(self.d["n_explicit_f9"], 1)


class F3Class33Tests(unittest.TestCase):
    """The S_6 class (3,3) realised explicitly over F_3 (K2921)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f3_witness_3_3.json"),
                  encoding="utf-8") as fh:
            cls.w = json.load(fh)

    def test_witness_counts(self):
        self.assertEqual(self.w["counts"], {"27": 919, "3": 13, "9": 91})
        self.assertEqual((self.w["t1"], self.w["t2"], self.w["t3"]), (1, 1, 7))

    def test_witness_class(self):
        self.assertEqual(self.w["class"]["cycle_type"], "3^9")
        self.assertEqual(self.w["class"]["trace"], 1)
        self.assertEqual(self.w["class"]["size"], 480)

    def test_search_summary(self):
        with open(os.path.join(HERE, "output", "search_class_33_summary.json"),
                  encoding="utf-8") as fh:
            s = json.load(fh)
        self.assertTrue(s["found"])
        self.assertEqual(s["bucket_11_candidates"], 44)
        self.assertEqual(s["t3hist"], {"-2": 25, "1": 18, "7": 1})


class FinalWitnessesTests(unittest.TestCase):
    """Fermat/F4 identity; F3 (4,2) witness; F5 (2^2 1^2) witness (K2922)."""

    def test_fermat_identity(self):
        with open(os.path.join(HERE, "output", "fermat_identity.json"),
                  encoding="utf-8") as fh:
            d = json.load(fh)
        self.assertTrue(d["check"])
        self.assertEqual(d["points_F4"], 45)
        self.assertEqual(d["trace"], 7)
        self.assertEqual(d["lines_F4"], 27)

    def test_f3_witness_4_2(self):
        with open(os.path.join(HERE, "output", "f3_witness_4_2.json"),
                  encoding="utf-8") as fh:
            w = json.load(fh)
        self.assertEqual(w["counts"], {"3": 13, "9": 109})
        self.assertEqual(w["f9_lines"], 7)
        self.assertEqual(w["class"]["cycle_type"], "4^5 2^3 1")
        with open(os.path.join(HERE, "output", "search_class_42_summary.json"),
                  encoding="utf-8") as fh:
            s = json.load(fh)
        self.assertTrue(s["found"])
        self.assertEqual(s["f9_line_hist"], {"3": 2, "7": 1})

    def test_f5_witness_2_2_1_1(self):
        with open(os.path.join(HERE, "output", "f5_witness_2_2_1_1.json"),
                  encoding="utf-8") as fh:
            w = json.load(fh)
        self.assertEqual(w["counts"], {"5": 41, "25": 801})
        self.assertEqual(w["class"]["cycle_type"], "2^10 1^7")
        with open(os.path.join(HERE, "output", "search_class_2211_summary.json"),
                  encoding="utf-8") as fh:
            s = json.load(fh)
        self.assertTrue(s["found"])


class Q3ClassLevelTests(unittest.TestCase):
    """Class-level (bucket (1,1), via t3) test at q=3 (K2923)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "class_level_q3_bucket11_summary.json"),
                  encoding="utf-8") as fh:
            cls.s = json.load(fh)
        with open(os.path.join(HERE, "output", "class_level_q3_bucket11.json"),
                  encoding="utf-8") as fh:
            cls.r = json.load(fh)

    def test_raw_sample(self):
        self.assertEqual(self.r["smooth"], 693)
        self.assertEqual(self.r["bucket_11"], 110)
        self.assertEqual(self.r["t3hist"], {"-2": 80, "1": 30})

    def test_exact_fits_and_prop_rejected(self):
        self.assertEqual(self.s["obs"], {"C9": 0, "C23": 30, "C14": 80})
        self.assertEqual(self.s["exact_chi2"], 1.83)
        self.assertEqual(self.s["exact_p"], 0.3283)
        self.assertEqual(self.s["prop_chi2"], 16.67)
        self.assertEqual(self.s["prop_p"], 0.0006)

    def test_stopped_sample_caveat(self):
        self.assertEqual(self.s["stopped_sample"]["prob_at_least_one_C9_under_exact"], 0.162)


class Q3Bucket13Tests(unittest.TestCase):
    """Class-level test in q=3 bucket (1,3) via #F9-lines, unbiased N=147 (K2924)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "class_level_q3_bucket13_summary.json"),
                  encoding="utf-8") as fh:
            cls.s = json.load(fh)
        with open(os.path.join(HERE, "output", "class_level_q3_bucket13.json"),
                  encoding="utf-8") as fh:
            cls.r = json.load(fh)

    def test_raw_sample(self):
        self.assertEqual(self.r["smooth"], 679)
        self.assertEqual(self.r["bucket_13"], 147)
        self.assertEqual(self.r["f9_line_hist"], {"3": 127, "7": 20})

    def test_exact_fits_and_prop_rejected(self):
        self.assertEqual(self.s["obs"], {"7": 20, "3": 127})
        self.assertEqual(self.s["exact_chi2"], 0.06)
        self.assertEqual(self.s["exact_p"], 0.9081)
        self.assertEqual(self.s["prop_chi2"], 25.74)
        self.assertEqual(self.s["prop_p"], 0.0)

    def test_stopped_sample_caveat(self):
        self.assertEqual(self.s["stopped_sample"]["prob_at_least_one_42_under_exact"], 0.37)


class Q3RemainingTests(unittest.TestCase):
    """Class-level q=3 tests for the remaining multi-class buckets (K2925)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "class_level_q3_remaining_summary.json"),
                  encoding="utf-8") as fh:
            cls.s = json.load(fh)
        with open(os.path.join(HERE, "output", "class_level_q3_remaining.json"),
                  encoding="utf-8") as fh:
            cls.r = json.load(fh)

    def test_raw_sample(self):
        self.assertEqual(self.r["smooth"], 682)
        self.assertEqual(self.r["bucket_counts"], {"-1,1": 34, "0,2": 158, "2,4": 37})

    def test_bucket_24(self):
        b = self.s["by_bucket"]["2,4"]
        self.assertEqual(b["obs"], [5, 32])
        self.assertEqual(b["exact_chi2"], 0.61)
        self.assertEqual(b["exact_p"], 0.5299)
        self.assertEqual(b["prop_p"], 0.0)

    def test_bucket_02(self):
        b = self.s["by_bucket"]["0,2"]
        self.assertEqual(b["obs"], [59, 99])
        self.assertEqual(b["exact_chi2"], 2.48)
        self.assertEqual(b["exact_p"], 0.1295)
        self.assertEqual(b["prop_p"], 0.0)

    def test_bucket_m11(self):
        b = self.s["by_bucket"]["-1,1"]
        self.assertEqual(b["obs"], [20, 14])
        self.assertEqual(b["exact_p"], 0.1305)
        self.assertEqual(b["prop_p"], 0.3901)


class Q11EngineTests(unittest.TestCase):
    """q=11: three-engine agreement, fresh sample, combined five-sample test (K2926)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "q11_engine_agreement.json"),
                  encoding="utf-8") as fh:
            cls.e = json.load(fh)
        with open(os.path.join(HERE, "output", "q11_combined_all.json"),
                  encoding="utf-8") as fh:
            cls.c = json.load(fh)

    def test_three_engines_agree(self):
        self.assertEqual(self.e["disagreements"], 0)
        self.assertEqual(self.e["verdict_patterns"], {"TTT": 260, "FFF": 40})

    def test_fresh_sample_fits(self):
        self.assertEqual(self.e["smooth"], 260)
        self.assertEqual(self.e["exact"]["tv"], 0.0333)
        self.assertEqual(self.e["exact"]["p_tv"], 0.7753)

    def test_combined_five_samples(self):
        self.assertEqual(self.c["N"], 1346)
        self.assertEqual(self.c["exact"]["tv"], 0.0437)
        self.assertEqual(self.c["exact"]["p_tv"], 0.01)
        self.assertEqual(self.c["exact"]["p_chi2"], 0.113)

    def test_combined_homogeneity(self):
        self.assertEqual(self.c["homogeneity"]["chi2"], 27.1)
        self.assertEqual(self.c["homogeneity"]["df"], 24)


class Q11SixthTests(unittest.TestCase):
    """Sixth q=11 trace sample and the six-sample combined test (K2927)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "q11_sixth_sample.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_sixth_sample(self):
        self.assertEqual(self.d["smooth"], 264)
        self.assertEqual(self.d["hist"], {"-1": 21, "0": 66, "1": 95, "2": 75, "3": 7})
        self.assertEqual(self.d["exact"]["tv"], 0.0659)
        self.assertEqual(self.d["exact"]["p_tv"], 0.152)

    def test_combined6(self):
        c = self.d["combined6"]
        self.assertEqual(c["N"], 1610)
        self.assertEqual(c["exact"]["tv"], 0.0414)
        self.assertEqual(c["exact"]["p_tv"], 0.005)
        self.assertEqual(c["exact"]["p_chi2"], 0.0663)

    def test_combined6_prop_rejected(self):
        self.assertEqual(self.d["combined6"]["proportional"]["p_tv"], 0.0007)


class FastCountTests(unittest.TestCase):
    """Fast point counter matches cubic.count_points and is 435x faster at q=64 (K2929)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "fast_count_validation.json"),
                  encoding="utf-8") as fh:
            cls.v = json.load(fh)

    def test_matches_at_all_q(self):
        for q in ("4", "9", "16", "25", "27", "64"):
            self.assertTrue(self.v[q]["match"])

    def test_q64_speedup(self):
        self.assertEqual(self.v["64"]["old_s"], 69.63)
        self.assertEqual(self.v["64"]["new_s"], 0.16)


class Q4ClassLevelTests(unittest.TestCase):
    """First class-level q=4 tests: buckets (1,1) and (0,2) (K2929)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "class_level_q4_buckets_summary.json"),
                  encoding="utf-8") as fh:
            cls.s = json.load(fh)

    def test_bucket_11(self):
        b = self.s["by_bucket"]["1,1"]
        self.assertEqual(b["N"], 63)
        self.assertEqual(b["obs"], [3, 27, 33])
        self.assertEqual(b["exact_p"], 0.0239)
        self.assertEqual(b["prop_p"], 0.9519)

    def test_bucket_02(self):
        b = self.s["by_bucket"]["0,2"]
        self.assertEqual(b["N"], 63)
        self.assertEqual(b["obs"], [25, 38])
        self.assertEqual(b["exact_p"], 0.2601)
        self.assertEqual(b["prop_p"], 0.0227)


class Q4SecondSampleTests(unittest.TestCase):
    """Second q=4 class-level sample + combined sample 1+2 (K2930)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "class_level_q4_buckets2_summary.json"),
                  encoding="utf-8") as fh:
            cls.s = json.load(fh)

    def test_new_buckets_fit_exact(self):
        b = self.s["by_bucket"]
        self.assertEqual(b["2,4"]["obs"], [7, 36])
        self.assertEqual(b["2,4"]["exact_p"], 0.1669)
        self.assertEqual(b["-1,1"]["obs"], [31, 15])
        self.assertEqual(b["-1,1"]["exact_p"], 0.6496)
        self.assertEqual(b["-1,1"]["prop_p"], 0.0254)

    def test_combined_11_tension(self):
        c = self.s["combined12"]["1,1"]
        self.assertEqual(c["N"], 184)
        self.assertEqual(c["obs"], [7, 71, 106])
        self.assertEqual(c["exact_chi2"], 9.41)
        self.assertEqual(c["exact_p"], 0.0121)
        self.assertEqual(c["prop_p"], 0.6844)

    def test_combined_02(self):
        c = self.s["combined12"]["0,2"]
        self.assertEqual(c["N"], 210)
        self.assertEqual(c["exact_p"], 0.3674)
        self.assertEqual(c["prop_p"], 0.0014)


class Q4ThirdSampleTests(unittest.TestCase):
    """Third q=4 class-level sample and the 3-sample combined tests (K2931)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "class_level_q4_buckets3_summary.json"),
                  encoding="utf-8") as fh:
            cls.s = json.load(fh)

    def test_sample3_fits(self):
        b = self.s["by_bucket"]
        self.assertEqual(b["1,1"]["obs"], [2, 55, 79])
        self.assertEqual(b["1,1"]["exact_p"], 0.4441)

    def test_combined3_11_tension(self):
        c = self.s["combined3"]["1,1"]
        self.assertEqual(c["N"], 320)
        self.assertEqual(c["obs"], [9, 126, 185])
        self.assertEqual(c["exact_chi2"], 7.96)
        self.assertEqual(c["exact_p"], 0.0203)
        self.assertEqual(c["prop_p"], 0.2386)

    def test_combined3_other_buckets(self):
        c = self.s["combined3"]
        self.assertEqual(c["0,2"]["exact_p"], 0.3207)
        self.assertEqual(c["-1,1"]["exact_p"], 0.2637)
        self.assertEqual(c["2,4"]["exact_p"], 0.2194)
        self.assertEqual(c["2,4"]["prop_p"], 0.0)


class C9SwapTests(unittest.TestCase):
    """Trace-1 P_C swap hypothesis for the C9 anomaly (K2932)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "c9_swap_check.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_current_table_fits_and_swaps_worse(self):
        self.assertEqual(self.d["current"]["chi2"], 17.6)
        self.assertEqual(self.d["swapC9_2_540"]["chi2"], 30.0)
        self.assertEqual(self.d["swapC9_4_3240"]["chi2"], 47.7)

    def test_bucket_17_and_13_predictions(self):
        self.assertEqual(self.d["obs_17"], 7)
        self.assertEqual(self.d["current"]["bucket_17_expected"], 5.27)
        self.assertEqual(self.d["swapC9_2_540"]["bucket_17_expected"], 2.04)
        self.assertEqual(self.d["obs_13"], 193)
        self.assertEqual(self.d["current"]["bucket_13_expected"], 172.45)
        self.assertEqual(self.d["swapC9_4_3240"]["bucket_13_expected"], 140.0)


class Q4FourthSampleTests(unittest.TestCase):
    """Fourth q=4 class-level sample: the (1,1) tension is resolved (K2933)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "class_level_q4_buckets4_summary.json"),
                  encoding="utf-8") as fh:
            cls.s = json.load(fh)

    def test_sample4_11_fits(self):
        b = self.s["by_bucket"]["1,1"]
        self.assertEqual(b["obs"], [3, 62, 124])
        self.assertEqual(b["exact_chi2"], 0.49)
        self.assertEqual(b["exact_p"], 0.7895)
        self.assertEqual(b["prop_p"], 0.0053)

    def test_combined4_11_resolved(self):
        c = self.s["combined4"]["1,1"]
        self.assertEqual(c["N"], 509)
        self.assertEqual(c["obs"], [12, 188, 309])
        self.assertEqual(c["exact_chi2"], 4.56)
        self.assertEqual(c["exact_p"], 0.0978)
        self.assertEqual(c["prop_p"], 0.0045)

    def test_combined4_all_buckets_support_exact(self):
        c = self.s["combined4"]
        self.assertEqual(c["0,2"]["exact_p"], 0.1164)
        self.assertEqual(c["-1,1"]["exact_p"], 0.3379)
        self.assertEqual(c["2,4"]["exact_p"], 0.4979)


class Q5ClassLevelTests(unittest.TestCase):
    """First q=5 class-level tests via fast_count (#X(F125)) (K2934)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "class_level_q5_buckets_summary.json"),
                  encoding="utf-8") as fh:
            cls.s = json.load(fh)

    def test_bucket_11_marginal(self):
        b = self.s["by_bucket"]["1,1"]
        self.assertEqual(b["N"], 84)
        self.assertEqual(b["obs"], [3, 21, 60])
        self.assertEqual(b["exact_p"], 0.0675)
        self.assertEqual(b["prop_p"], 0.0097)

    def test_other_buckets(self):
        b = self.s["by_bucket"]
        self.assertEqual(b["0,2"]["exact_p"], 0.9143)
        self.assertEqual(b["-1,1"]["exact_p"], 1.0)
        self.assertEqual(b["2,4"]["exact_p"], 0.2675)


class Q4Bucket13Tests(unittest.TestCase):
    """q=4 bucket (1,3) via F16-lines: (4,2) [7] vs order-8 [3] (K2935)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "class_level_q4_bucket13_summary.json"),
                  encoding="utf-8") as fh:
            cls.s = json.load(fh)

    def test_exact_fit_and_prop_rejected(self):
        self.assertEqual(self.s["N"], 85)
        self.assertEqual(self.s["obs"], [18, 67])
        self.assertEqual(self.s["exact_chi2"], 0.07)
        self.assertEqual(self.s["exact_p"], 0.8899)
        self.assertEqual(self.s["prop_chi2"], 5.65)
        self.assertEqual(self.s["prop_p"], 0.0193)


class Q11SeventhTests(unittest.TestCase):
    """Seventh q=11 trace sample and the seven-sample combined test (K2936)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "q11_seventh_sample.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_seventh_sample(self):
        self.assertEqual(self.d["smooth"], 545)
        self.assertEqual(self.d["exact"]["tv"], 0.0423)
        self.assertEqual(self.d["exact"]["p_tv"], 0.2197)

    def test_combined7(self):
        c = self.d["combined7"]
        self.assertEqual(c["N"], 2155)
        self.assertEqual(c["exact"]["tv"], 0.0295)
        self.assertEqual(c["exact"]["p_tv"], 0.0363)
        self.assertEqual(c["exact"]["p_chi2"], 0.1527)

    def test_homogeneity(self):
        self.assertEqual(self.d["combined7"]["homogeneity"]["chi2"], 46.25)
        self.assertEqual(self.d["combined7"]["homogeneity"]["df"], 36)


class FastLinesTests(unittest.TestCase):
    """fast_lines validated against count_lines (K2937)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "fast_lines_validation.json"),
                  encoding="utf-8") as fh:
            cls.v = json.load(fh)

    def test_matches(self):
        self.assertTrue(self.v["9"]["match"])
        self.assertTrue(self.v["16"]["match"])

    def test_q16_speedup(self):
        self.assertEqual(self.v["16"]["slow_s"], 4.84)
        self.assertEqual(self.v["16"]["fast_s"], 0.54)


class Q5Bucket13Tests(unittest.TestCase):
    """q=5 bucket (1,3) class-level test via F25-lines (K2937)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "class_level_q5_bucket13_summary.json"),
                  encoding="utf-8") as fh:
            cls.s = json.load(fh)

    def test_fits_both(self):
        self.assertEqual(self.s["N"], 96)
        self.assertEqual(self.s["obs"], [27, 69])
        self.assertEqual(self.s["exact_chi2"], 1.38)
        self.assertEqual(self.s["exact_p"], 0.2763)
        self.assertEqual(self.s["prop_chi2"], 1.17)
        self.assertEqual(self.s["prop_p"], 0.332)


class JointQ4Tests(unittest.TestCase):
    """Joint (t1, #lines) distribution at q=4 (K2938)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "joint_lines_trace_q4.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_exact_fit_and_prop_rejected(self):
        self.assertEqual(self.d["smooth"], 566)
        self.assertEqual(len(self.d["hist"]), 15)
        self.assertEqual(self.d["exact"]["tv"], 0.0541)
        self.assertEqual(self.d["exact"]["p_tv"], 0.421)
        self.assertEqual(self.d["proportional"]["tv"], 0.0882)
        self.assertEqual(self.d["proportional"]["p_tv"], 0.0083)

    def test_fast_lines_agreement(self):
        self.assertEqual(self.d["fast_lines_agreement_q4"],
                         {"checked": 10, "agree": 10, "disagree": 0})


class Q11EighthTests(unittest.TestCase):
    """Eighth q=11 trace sample: the tension is resolved at N=2694 (K2939)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "q11_eighth_sample.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_eighth_sample(self):
        self.assertEqual(self.d["smooth"], 539)
        self.assertEqual(self.d["exact"]["tv"], 0.0653)
        self.assertEqual(self.d["exact"]["p_tv"], 0.0153)

    def test_combined8_resolved(self):
        c = self.d["combined8"]
        self.assertEqual(c["N"], 2694)
        self.assertEqual(c["exact"]["tv"], 0.0232)
        self.assertEqual(c["exact"]["p_tv"], 0.0897)
        self.assertEqual(c["exact"]["p_chi2"], 0.3613)

    def test_homogeneity(self):
        self.assertEqual(self.d["combined8"]["homogeneity"]["chi2"], 68.57)
        self.assertEqual(self.d["combined8"]["homogeneity"]["df"], 49)


class Q5SecondSampleTests(unittest.TestCase):
    """Second q=5 class-level sample and the combined q=5 tests (K2941)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "class_level_q5_buckets2_summary.json"),
                  encoding="utf-8") as fh:
            cls.s = json.load(fh)

    def test_combined_11(self):
        c = self.s["combined2"]["1,1"]
        self.assertEqual(c["N"], 156)
        self.assertEqual(c["obs"], [4, 57, 95])
        self.assertEqual(c["exact_chi2"], 0.21)
        self.assertEqual(c["exact_p"], 0.925)

    def test_other_buckets(self):
        c = self.s["combined2"]
        self.assertEqual(c["0,2"]["exact_p"], 0.1093)
        self.assertEqual(c["-1,1"]["exact_p"], 1.0)
        self.assertEqual(c["2,4"]["exact_p"], 1.0)
        self.assertEqual(c["2,4"]["prop_p"], 0.0065)


class Q23TraceTests(unittest.TestCase):
    """Trace-level census over F_23 (K2942)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "census_trace_q23.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_q23_fits(self):
        self.assertEqual(self.d["smooth"], 146)
        self.assertEqual(self.d["exact"]["tv"], 0.0448)
        self.assertEqual(self.d["exact"]["p_tv"], 0.7727)


class WitnessTableTests(unittest.TestCase):
    """Canonical explicit-witness table for all 25 classes (K2943)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "witness_table.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_25_rows_points_ok(self):
        self.assertEqual(self.d["n"], 25)
        self.assertTrue(self.d["all_points_ok"])
        self.assertTrue(all(w["points_ok"] for w in self.d["witnesses"]))

    def test_field_split(self):
        from collections import Counter
        cnt = Counter(w["field"] for w in self.d["witnesses"])
        self.assertEqual(cnt, {2: 18, 3: 4, 4: 1, 5: 1, 9: 1})


class JointQ5Tests(unittest.TestCase):
    """Joint (t1, #F5-lines) distribution at q=5 (K2944)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "joint_lines_trace_q5.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_fits(self):
        self.assertEqual(self.d["smooth"], 94)
        self.assertEqual(len(self.d["hist"]), 11)
        self.assertEqual(self.d["exact"]["tv"], 0.1782)
        self.assertEqual(self.d["exact"]["p_tv"], 0.0635)
        self.assertEqual(self.d["exact"]["chi2"], 14.3)
        self.assertEqual(self.d["exact"]["p_chi2"], 0.465)


class SixerFixedTests(unittest.TestCase):
    """S6 classes are exactly the classes fixing a sixer (K2945)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "sixer_fixed_counts.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_counts(self):
        self.assertEqual(self.d["n_sixers"], 72)
        self.assertEqual(self.d["group"], 51840)
        self.assertEqual(self.d["total_fixed_sum"], 51840)
        self.assertEqual(len(self.d["rows"]), 25)

    def test_s6_iff_fixes_sixer(self):
        self.assertTrue(self.d["all_match_orbits"])
        rows = self.d["rows"]
        self.assertEqual(sum(1 for r in rows if r["is_s6_from_orbits"]), 11)
        self.assertTrue(all(r["has_fixed_sixer"] == r["is_s6_from_orbits"] for r in rows))
        self.assertEqual(sum(r["with_fixed_sixer"] for r in rows), 17371)


class TritangentFixedTests(unittest.TestCase):
    """Fixed tritangent-plane counts per class (K2946)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "tritangent_fixed_counts.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_counts(self):
        self.assertEqual(self.d["n_planes"], 45)
        self.assertEqual(self.d["group"], 51840)
        self.assertEqual(self.d["total_fixed_planes"], 51840)
        rows = self.d["rows"]
        self.assertEqual(sum(r["n"] * r["fixed_planes"] for r in rows), 51840)

    def test_not_s6_characterised(self):
        rows = self.d["rows"]
        self.assertTrue(any(r["trace"] == 7 and r["fixed_planes"] == 45 for r in rows))
        self.assertTrue(any(r["fixed_planes"] == 13 for r in rows))
        self.assertTrue(any(r["fixed_planes"] == 0 and r["fixed_sixers"] == 2 for r in rows))


class FieldSpectrumTests(unittest.TestCase):
    """Field-of-definition spectrum of the 25 classes (K2948)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "field_spectrum.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)
        cls.s = cls.d["summary"]
        cls.pc = {r["short_label"]: r for r in cls.d["per_class"]}

    def test_minimal_fields(self):
        self.assertEqual(self.s["n_classes_by_min_q"], {"2": 18, "3": 4, "4": 3})
        self.assertEqual(self.s["classes_by_min_q_short"]["3"],
                         ["C4", "C5", "C9", "C10"])
        self.assertEqual(self.s["classes_by_min_q_short"]["4"],
                         ["C1", "C2", "C3"])

    def test_presence_and_zeros(self):
        self.assertEqual(self.s["missing_counts_by_q_2_3_4_5"],
                         {"2": 7, "3": 3, "4": 0, "5": 1})
        self.assertEqual([self.s["present_class_counts"][str(q)]
                          for q in (2, 3, 4, 5)], [18, 22, 25, 24])
        self.assertEqual(self.pc["C1"]["zeros_small_q"], [2, 3, 5])
        self.assertEqual(self.pc["C1"]["factorisation_text"],
                         "(q - 2)(q - 3)(q - 5)^2")
        self.assertEqual(self.pc["C2"]["zeros_small_q"], [2, 3])
        self.assertEqual(self.pc["C3"]["zeros_small_q"], [2, 3])
        self.assertTrue(all(self.pc[k]["P_at_4"] > 0 for k in self.pc))

    def test_positivity_and_census(self):
        self.assertTrue(self.d["integer_positivity"]["all_positive_for_q_ge_7"])
        self.assertEqual(self.d["integer_positivity"]["explicit_check"]["failures"], [])
        self.assertEqual(self.s["census_f2_observed_distinct_classes"], 16)
        self.assertFalse(self.s["census_f2_observed_any_P2_zero"])
        f3 = self.d["census_crosscheck"]["f3"]
        self.assertEqual(f3["unseen_buckets"],
                         [[-1, 7], [3, 7], [5, 7], [7, 7]])
        self.assertEqual(f3["zero_buckets_observed_total"], 0)


class MinimalFieldWitnessTests(unittest.TestCase):
    """Explicit cubics over the minimal field of definition (K2949)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "minimal_field_witnesses.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)
        with open(os.path.join(HERE, "output", "c3_f4_witness.json"),
                  encoding="utf-8") as fh:
            cls.c3 = json.load(fh)
        with open(os.path.join(HERE, "output", "witness_table.json"),
                  encoding="utf-8") as fh:
            cls.wt = json.load(fh)["witnesses"]
        cls.by = {r["label"]: r for r in cls.d["rows"]}

    def test_field_split(self):
        self.assertEqual(self.d["n"], 25)
        self.assertEqual(self.d["field_counts"], {"2": 18, "3": 4, "4": 3})
        self.assertTrue(self.d["q_min_matches_field_all"])
        self.assertTrue(self.d["all_points_ok"])
        self.assertTrue(self.d["all_prefixes_pin_the_class"])
        self.assertEqual(self.d["minimal_q_breakdown"]["4"], ["C1", "C2", "C3"])

    def test_f4_witness_counts(self):
        self.assertEqual(self.by["C1"]["counts"],
                         {"1": 45, "2": 369, "3": 4545})
        self.assertEqual(self.by["C2"]["counts"],
                         {"1": 29, "2": 369, "3": 4289})
        self.assertEqual(self.by["C3"]["counts"],
                         {"1": 13, "2": 369, "3": 4033})
        self.assertEqual(self.by["C1"]["t_values"], [7, 7, 7])
        self.assertEqual(self.by["C2"]["t_values"], [3, 7, 3])
        self.assertEqual(self.by["C3"]["t_values"], [-1, 7, -1])
        for k in ("C1", "C2", "C3"):
            self.assertIs(self.by[k].get("smooth_over_F4"), True)

    def test_c2_is_base_change_and_c3_is_search(self):
        c18 = [w for w in self.wt if w["order"] == 4 and w["trace"] == 3
               and tuple(sorted(w["cycle_type"], reverse=True))
               == (4, 4, 4, 4, 4, 2, 1, 1, 1, 1, 1)]
        self.assertEqual(len(c18), 1)
        self.assertEqual(self.by["C2"]["coefficients"], c18[0]["coefficients"])
        self.assertEqual(self.by["C3"]["coefficients"], self.c3["coefficients"])
        self.assertEqual(self.c3["trace_sequence"], [-1, 7, -1, 7])
        self.assertEqual(self.c3["verification"]["F256_fast_count"], 67329)
        self.assertEqual(self.c3["counts"],
                         {"4": 13, "16": 369, "64": 4033})
        self.assertTrue(self.c3["verification"]["smooth"]["all_certificates_verified"])


class PowerMapTests(unittest.TestCase):
    """Power maps on the 25 classes and base change (K2948)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "class_power_map.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_base_change_images(self):
        bc = self.d["base_change"]
        self.assertEqual(bc["2->4"]["image"],
                         ["C1", "C2", "C4", "C6", "C8", "C9", "C11", "C12",
                          "C14", "C15"])
        self.assertEqual(len(bc["2->4"]["not_base_change_from_A2"]), 15)
        self.assertIn("C3", bc["2->8"]["image"])

    def test_roots(self):
        roots = self.d["roots"]
        self.assertEqual(roots["C3"]["square_roots"], ["C4"])
        self.assertEqual(roots["C2"]["square_roots"], ["C5", "C18", "C19"])
        self.assertNotIn("C4", self.d["A"]["2"])

    def test_power_monoid(self):
        p = self.d["power"]
        for a in (1, 2, 3):
            for b in (1, 2, 3):
                if a * b > 6:
                    continue
                for l in p["1"]:
                    self.assertEqual(p[str(b)][p[str(a)][l]], p[str(a * b)][l])


class F2IsoClassesTests(unittest.TestCase):
    """Isomorphism classes of smooth cubic surfaces over F_2 (K2950)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f2_isomorphism_classes.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)
        cls.pc = {r["class"]: r for r in cls.d["per_class"]}

    def test_counts(self):
        self.assertEqual(self.d["n_iso_classes"], 36)
        self.assertEqual(self.d["n_forms"], 322560)
        self.assertEqual(sum(r["n_iso"] for r in self.d["per_class"]), 36)
        self.assertEqual(self.d["aut_order_histogram"],
                         {"1": 9, "2": 10, "4": 4, "5": 1, "6": 2, "12": 2,
                          "16": 1, "18": 2, "24": 2, "48": 2, "720": 1})
        self.assertEqual(self.pc["C20"]["n_iso"], 6)
        self.assertEqual(self.pc["C13"]["n_iso"], 4)
        self.assertEqual(self.pc["C16"]["aut_orders"], [720])

    def test_mass_and_checks(self):
        self.assertEqual(self.d["mass_total"], "16")
        self.assertTrue(self.d["checks"]["all_masses_equal_exact_prediction"])
        self.assertTrue(self.d["checks"]["all_form_counts_equal_exact_prediction"])
        self.assertTrue(self.d["checks"]["stabilizer_counts_match_20160_over_orbit_size"])
        self.assertTrue(self.d["checks"]["burnside_equals_bfs_orbits"])
        self.assertEqual(self.d["checks"]["burnside_number_of_orbits"], "36/1")
        self.assertEqual(self.d["checks"]["fixed_smooth_total"], 36 * 20160)

    def test_form_enumeration(self):
        fe = self.d["form_enumeration"]
        self.assertEqual(fe["candidates_t_key_match"], 515895)
        self.assertEqual(fe["smooth"], 322560)
        self.assertEqual(fe["singular_total"], 193335)
        self.assertEqual(fe["singular_at"],
                         {"F2": 192375, "F4": 0, "F8": 960, "F16": 0})
        self.assertTrue(fe["smooth_counts_equal_exact_prediction"])
        self.assertEqual(self.d["checks"]["total_orbits_all_forms_burnside"], 142)
        self.assertEqual(self.d["checks"]["singular_form_orbits"], 106)


class ExactSmoothF2Tests(unittest.TestCase):
    """Exact Buchberger smoothness check of all 322,560 q=2 smooth forms (K2951)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "exact_smooth_f2_all.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_all_smooth(self):
        self.assertEqual(self.d["n_forms"], 322560)
        self.assertTrue(self.d["all_smooth"])
        self.assertEqual(self.d["n_not_smooth"], 0)
        self.assertEqual(self.d["not_smooth_forms"], [])

    def test_negative_controls(self):
        neg = self.d["negative_controls_inconsistent_forms"]
        self.assertEqual(len(neg), 5)
        self.assertTrue(all(x["exact_smooth"] is False for x in neg))
        self.assertEqual(self.d["linear_engine_sample"]["not_smooth"], [])


class VerifyF2IsoTests(unittest.TestCase):
    """Independent verification output for the q=2 isomorphism-class census."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "verify_f2_iso.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_checks(self):
        self.assertTrue(self.d["summary"]["all_checks_passed"])
        self.assertEqual(self.d["summary"]["n_failed"], 0)
        self.assertEqual(self.d["orbits"]["n_orbits"], 36)
        self.assertTrue(self.d["orbits"]["multiset_equal_json"])

    def test_mass_and_burnside(self):
        self.assertTrue(self.d["mass"]["all_classes_mass_ok"])
        self.assertTrue(self.d["burnside"]["burnside_equals_bfs_orbits"])
        self.assertEqual(self.d["burnside"]["burnside_orbits"], "36/1")
        self.assertTrue(self.d["burnside"]["direct_stabilizers_match_orbit_sizes"])


class F2AutStructureTests(unittest.TestCase):
    """Automorphism-group structures of the 36 q=2 classes (K2950)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f2_iso_aut_structures.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_checks(self):
        self.assertEqual(self.d["n_orbits"], 36)
        self.assertTrue(self.d["checks"]["all_36_orbits_processed"])
        self.assertTrue(self.d["checks"]["all_stabilizer_counts_match_aut_order"])
        self.assertEqual(self.d["checks"]["mass_sum_inverse_aut_orders"], "16/1")

    def test_aut720(self):
        r = self.d["rep_720_polynomial"]
        self.assertEqual(r["rep"], 66880)
        self.assertEqual(r["class"], "C16")
        self.assertEqual(r["orbit_size"], 28)
        self.assertEqual(r["f2_point_count"], 15)
        self.assertTrue(r["matches_S6_element_order_distribution"])
        self.assertEqual(r["polynomial"],
                         "x1 x2^2 + x1^2 x2 + x0 x3^2 + x0^2 x3")
        v = r["degree3_forms_vanishing_on_all_15_f2_points"]
        self.assertEqual(v["dimension"], 6)
        self.assertEqual(v["nonzero_forms"], 63)
        self.assertEqual(v["smooth_forms"], 28)

    def test_summary(self):
        sm = {s["aut_order"]: s for s in self.d["summary_by_aut_order"]}
        self.assertEqual(sm[720]["tentative_groups"], ["S6"])
        self.assertEqual(sm[48]["count"], 2)
        self.assertEqual(sm[24]["count"], 2)
        self.assertEqual(sm[1]["count"], 9)


class Q2GeometricFingerprintTests(unittest.TestCase):
    """Rational-geometric fingerprints of the 36 q=2 classes (K2952)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "q2_geometric_fingerprints.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)
        cls.rows = cls.d["rows"]
        cls.by = {r["rep"]: r for r in cls.rows}

    def test_tangent_profile_complete(self):
        sep = self.d["separation"]
        self.assertEqual(sep["tangent_profile"]["n_distinct"], 36)
        self.assertEqual(sep["tangent_profile"]["collisions"], [])
        self.assertEqual(sep["class_alone"]["n_distinct"], 18)
        self.assertEqual(sep["class_and_aut_order"]["n_distinct"], 30)
        self.assertEqual(self.d["n_orbits"], 36)

    def test_c16_and_c17(self):
        c16 = self.by[66880]
        self.assertEqual(c16["class"], "C16")
        self.assertEqual(c16["tangent_profile"], [[3, 7, 15]])
        self.assertEqual(c16["n_eckardt"], 15)
        self.assertEqual(c16["n_lines"], 15)
        self.assertEqual(c16["n_sixers"], 30)
        c17 = self.by[66881]
        self.assertEqual(c17["class"], "C17")
        self.assertEqual(c17["tangent_profile"], [[1, 3, 6], [3, 7, 1]])
        self.assertEqual(c17["n_tritangents_total"], 7)

    def test_histograms(self):
        s = self.d["summary"]
        self.assertEqual(s["n_eckardt_histogram"],
                         {"0": 29, "1": 4, "2": 1, "4": 1, "15": 1})
        self.assertEqual(s["n_split_tritangents_histogram"],
                         {"0": 28, "1": 4, "2": 2, "6": 1, "15": 1})
        self.assertEqual(s["n_orbits_with_eckardt_points"], 7)
        self.assertEqual(s["n_orbits_with_split_tritangents"], 8)


class F4BaseChangeTests(unittest.TestCase):
    """F4 base change of the 36 q=2 classes: 25 F4-isomorphism classes (K2953)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f4_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.geo = json.load(fh)
        with open(os.path.join(HERE, "output", "f4_isomorphism_classes.json"),
                  encoding="utf-8") as fh:
            cls.iso = json.load(fh)
        with open(os.path.join(HERE, "output", "f4_two_point_invariant.json"),
                  encoding="utf-8") as fh:
            cls.pairinv = json.load(fh)
        cls.rows = {r["rep"]: r for r in cls.geo["rows"]}

    def test_square_classes(self):
        part = {p["square_class"]: p["n_f2_orbits"]
                for p in self.geo["partition_by_square_class"]}
        self.assertEqual(part, {"C1": 2, "C2": 3, "C4": 6, "C6": 7, "C8": 2,
                                "C9": 4, "C11": 2, "C12": 4, "C14": 2, "C15": 4})
        self.assertEqual(self.geo["f4_tangent_profile"]["n_distinct"], 24)

    def test_merges_and_unmerged(self):
        self.assertEqual(self.iso["n_f4_isomorphism_classes"], 25)
        self.assertEqual(self.iso["n_merged_groups"], 9)
        self.assertEqual(self.iso["n_f4_tangent_profiles"], 24)
        self.assertEqual(self.iso["unmerged_profile_collisions"], [[73248, 73250]])
        self.assertTrue(self.iso["checks"]["frame_search_73248_73250_exhaustive"])
        self.assertEqual(len(self.iso["isomorphisms"]), 11)

    def test_fermat_merge(self):
        self.assertEqual(self.rows[66880]["tangent_profile_f4"], [[3, 13, 45]])
        self.assertEqual(self.rows[66881]["tangent_profile_f4"], [[3, 13, 45]])
        self.assertEqual(self.geo["identity_class_mass_argument"]["mass_at_4"],
                         "1/25920")
        self.assertEqual(self.rows[66880]["n_eckardt_f4"], 45)
        self.assertEqual(self.rows[66880]["n_lines_f4"], 27)

    def test_two_point_invariant(self):
        self.assertEqual(self.pairinv["n_distinct"], 25)
        self.assertEqual(self.pairinv["n_collision_groups"], 9)
        cert = self.pairinv["certificate_73248_vs_73250"]
        self.assertTrue(cert["distinct"])
        self.assertEqual(cert["73248"],
                         {"0": 78, "1": 196, "2": 234, "3": 52, "5": 32, "8": 8})
        self.assertEqual(cert["73250"],
                         {"0": 74, "1": 200, "2": 238, "3": 48, "5": 32, "8": 8})


class F8BaseChangeTests(unittest.TestCase):
    """F8 base change of the 36 q=2 classes: 12 F8 classes, 30 tangent profiles (K2954)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f8_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition_and_profiles(self):
        self.assertEqual(self.d["f8_frobenius_classes"]["n"], 12)
        self.assertEqual(self.d["f8_tangent_profile"]["n_distinct"], 30)
        self.assertEqual(len(self.d["f8_tangent_profile"]["collision_groups"]), 5)
        self.assertEqual(self.d["f8_two_point_profile"]["n_distinct"], 30)
        self.assertFalse(self.d["f8_two_point_profile"]["refines_tangent_profile"])

    def test_f4_relations_break_at_f8(self):
        self.assertTrue(self.d["f4_isomorphism_comparison"]
                        ["all_f4_merged_pairs_have_distinct_f8_profiles"])
        self.assertEqual(self.d["f4_isomorphism_comparison"]["n_f4_merged_groups"], 9)

    def test_split_and_eckardt(self):
        s = self.d["summary"]
        self.assertEqual(s["orbits_with_27_f8_lines"], [66912, 67195])
        self.assertEqual(s["orbits_with_27_f8_lines_eckardt"], [13, 13])
        self.assertEqual(s["f8_eckardt_histogram"],
                         {"0": 18, "1": 11, "2": 1, "3": 1, "13": 2, "15": 3})
        self.assertEqual(s["f8_lines_histogram"],
                         {"0": 4, "1": 9, "2": 2, "3": 11, "5": 2, "7": 2,
                          "15": 4, "27": 2})


class F8IsomorphismTests(unittest.TestCase):
    """F8-isomorphism classes among the 36 q=2 base changes: exactly 30 (K2955)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f8_isomorphism_classes.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_exactly_30_classes(self):
        self.assertEqual(self.d["n_f8_isomorphism_classes"], 30)
        self.assertEqual(self.d["n_f8_tangent_profiles"], 30)
        self.assertTrue(self.d["profile_complete_for_these_classes"])
        self.assertEqual(self.d["n_merged_groups"], 5)
        self.assertEqual(self.d["n_singletons"], 25)
        self.assertEqual(self.d["profile_groups_split_into_several_classes"], [])

    def test_merged_groups_and_isos(self):
        merged = sorted(sorted(m["members"]) for m in self.d["merged_groups"])
        self.assertEqual(merged, sorted([[66880, 67144, 69968], [66881, 67145],
                                         [66891, 69969], [66912, 67195],
                                         [66913, 67194]]))
        self.assertEqual(len(self.d["isomorphisms"]), 6)
        self.assertTrue(all(x["found"] and x["verified"] is True
                            and x["homogeneous_bad"] == 0
                            for x in self.d["isomorphisms"]))


class F16BaseChangeTests(unittest.TestCase):
    """F16 base change: 7 F16-Frobenius classes, 21/22 profile values (K2956)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f16_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_frobenius_partition(self):
        self.assertEqual(self.d["f16_frobenius_classes"]["n"], 7)
        self.assertEqual(self.d["f16_frobenius_classes"]["sizes"],
                         {"C1": 5, "C3": 6, "C6": 9, "C9": 4, "C11": 6,
                          "C14": 2, "C15": 4})

    def test_profiles_and_bounds(self):
        self.assertEqual(self.d["f16_tangent_profile"]["n_distinct"], 21)
        self.assertEqual(self.d["f16_two_point_profile"]["n_distinct"], 22)
        self.assertTrue(self.d["f16_two_point_profile"]["splits_73248_73250"])
        f4 = self.d["f4_to_f16"]
        self.assertEqual((f4["lower_bound_f16_classes"],
                          f4["upper_bound_f16_classes"]), (22, 25))
        self.assertEqual(len(f4["candidate_merge_pairs"]), 3)

    def test_f8_and_pair(self):
        self.assertTrue(self.d["f8_comparison"]["all_f8_merged_groups_split_at_f16"])
        self.assertTrue(self.d["pair_73248_73250"]["same_f16_profile"])
        self.assertFalse(self.d["pair_73248_73250"]["same_f16_two_point"])


class F16IsomorphismTests(unittest.TestCase):
    """F16-isomorphism classes after resolving 2 of 3 candidate pairs (K2957)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f16_isomorphism_classes.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_bounds_and_classes(self):
        d = self.d
        self.assertEqual(d["n_f16_isomorphism_classes_after_resolved_merges"], 23)
        self.assertEqual(d["n_f16_two_point_values"], 22)
        self.assertEqual((d["bounds"]["lower"], d["bounds"]["upper"]), (22, 23))
        self.assertTrue(d["remaining_candidate_pair"]["open"])
        self.assertEqual(d["remaining_candidate_pair"]["f4_classes"],
                         [[66880, 66881], [66882, 66891]])

    def test_merges_and_isos(self):
        d = self.d
        self.assertEqual(d["n_merged_groups"], 10)
        self.assertEqual(d["n_singletons"], 13)
        self.assertEqual(len(d["isomorphisms"]), 2)
        self.assertTrue(all(x["found"] and x["verified"] is True
                            and x["homogeneous_bad"] == 0
                            for x in d["isomorphisms"]))


class F32BaseChangeTests(unittest.TestCase):
    """F32 base change: 17 F32-Frobenius classes, point/line counts (K2958)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f32_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        self.assertEqual(self.d["f32_frobenius_classes"]["n"], 17)
        self.assertEqual(self.d["lower_bound_f32_classes"], 17)
        self.assertEqual(self.d["f32_frobenius_classes"]["sizes"]["C20"], 6)

    def test_counts(self):
        s = self.d["summary"]
        self.assertEqual(s["orbits_with_27_f32_lines"], [69936, 73248])
        self.assertEqual(s["n_orbits_with_f32_lines"], 24)
        self.assertEqual(s["min_points"], 961)
        self.assertEqual(s["max_points"], 1249)
        self.assertEqual(self.d["line_count_histogram"]["27"], 2)


class F32TangentProfileTests(unittest.TestCase):
    """F32 tangent/two-point profiles: 35 distinct values, one open pair (K2959)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f32_tangent_profiles.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_profiles(self):
        d = self.d
        self.assertEqual(d["f32_tangent_profile"]["n_distinct"], 35)
        self.assertEqual(d["f32_tangent_profile"]["collision_groups"],
                         [[66880, 70162]])
        self.assertEqual(d["f32_two_point_profile"]["n_distinct"], 35)
        self.assertFalse(d["f32_two_point_profile"]["refines_tangent_profile"])

    def test_eckardt_and_bounds(self):
        s = self.d["summary"]
        self.assertEqual(s["e32_eckardt_histogram"],
                         {"0": 27, "1": 4, "2": 1, "4": 1, "5": 1, "15": 2})
        self.assertEqual(s["lower_bound_f32_classes_tangent"], 35)
        self.assertEqual(s["lower_bound_f32_classes_two_point"], 35)


class F64BaseChangeTests(unittest.TestCase):
    """F64 base change: 6 F64-Frobenius classes, F4/F8 closure 21 -> 6..21 (K2960)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f64_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        self.assertEqual(self.d["f64_frobenius_classes"]["n"], 6)
        self.assertEqual(self.d["f64_frobenius_classes"]["sizes"],
                         {"C1": 15, "C2": 5, "C3": 4, "C4": 6, "C11": 2, "C15": 4})

    def test_closure_and_counts(self):
        self.assertEqual(self.d["isomorphism_closure"]["n_components"], 21)
        self.assertEqual((self.d["bounds_f64_classes"]["lower"],
                          self.d["bounds_f64_classes"]["upper"]), (6, 21))
        self.assertEqual(self.d["summary"]["n_orbits_with_27_f64_lines"], 15)
        self.assertEqual(self.d["summary"]["max_points"], 4545)


class F32IsomorphismClassesTests(unittest.TestCase):
    """F32 fully resolved: 35 classes; last collision {66880,70162} is one class (K2961)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f32_isomorphism_classes.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_classes(self):
        d = self.d
        self.assertEqual(d["n_f32_isomorphism_classes"], 35)
        self.assertEqual(d["merged_classes"], [[66880, 70162]])
        self.assertEqual(d["n_singletons"], 34)
        self.assertEqual(d["n_f32_tangent_profiles"], 35)
        self.assertTrue(d["profile_complete_for_these_classes"])

    def test_isomorphism_verified(self):
        iso = self.d["isomorphism"]
        self.assertTrue(iso["verified"])
        self.assertEqual(iso["homogeneous_bad"], 0)
        self.assertTrue(iso["invertible"])
        self.assertTrue(iso["bijection_on_xf32"])
        self.assertEqual(iso["lambda"], 19)
        self.assertEqual(iso["candidate_index"], 137)


class F16FinalIsomorphismTests(unittest.TestCase):
    """F16 fully resolved: 22 classes; two-point complete, profile 21 (K2962)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f16_isomorphism_classes_final.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_classes(self):
        d = self.d
        self.assertEqual(d["n_f16_isomorphism_classes"], 22)
        self.assertEqual(d["n_merged_groups"], 9)
        self.assertEqual(d["n_singletons"], 13)
        self.assertIn([66880, 66881, 66882, 66891], d["merged_groups"])

    def test_invariants_and_isomorphism(self):
        d = self.d
        self.assertEqual(d["n_f16_two_point_values"], 22)
        self.assertTrue(d["two_point_complete"])
        self.assertEqual(d["n_f16_tangent_profiles"], 21)
        self.assertFalse(d["tangent_profile_complete"])
        self.assertEqual(d["profile_collision_classes"], [[[73248], [73250]]])
        iso = d["isomorphism"]
        self.assertTrue(iso["verified"])
        self.assertEqual(iso["lambda"], 10)
        self.assertEqual(iso["candidate_index"], 9)


class F64TangentProfileTests(unittest.TestCase):
    """F64 tangent profiles: 19 distinct values, bounds 19<=N<=21 (K2963)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f64_tangent_profiles.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_profiles(self):
        d = self.d
        self.assertEqual(d["f64_tangent_profile"]["n_distinct"], 19)
        self.assertEqual(d["f64_tangent_profile"]["sizes_histogram"],
                         {"1": 12, "2": 3, "3": 1, "4": 1, "5": 1, "6": 1})
        self.assertEqual(len(d["f64_tangent_profile"]["collision_groups"]), 7)
        self.assertTrue(d["profile_constant_on_closure_components"])
        self.assertEqual(d["n_closure_components"], 21)

    def test_bounds_and_eckardt(self):
        d = self.d
        self.assertEqual((d["bounds_f64_classes"]["lower"],
                          d["bounds_f64_classes"]["upper"]), (19, 21))
        self.assertEqual(d["n_eckardt_f64_histogram"],
                         {"0": 10, "1": 12, "3": 3, "13": 6, "45": 5})


class F128BaseChangeTests(unittest.TestCase):
    """F128 base change: 18 F128-Frobenius classes, direct point counts (K2964)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f128_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f128_frobenius_classes"]["n"], 18)
        self.assertEqual(d["summary"]["lower_bound_f128_classes"], 18)
        self.assertEqual(d["power_map_crosscheck"]["bad"], 0)
        self.assertEqual(d["power_map_crosscheck"]["agree"], 20)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 16129)
        self.assertEqual(d["summary"]["max_points"], 17025)
        self.assertEqual(d["summary"]["n_orbits_with_27_f128_lines"], 0)
        self.assertEqual(d["line_count_histogram"]["0"], 14)
        self.assertEqual(d["point_count_histogram"]["16385"], 8)


class F64TwoPointTests(unittest.TestCase):
    """F64 two-point invariant separates G1/G2 -> N_F64 = 21 exactly (K2965)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f64_two_point_candidates.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_separation(self):
        d = self.d
        groups = [[68121, 68125], [68169, 68173], [73248], [73250]]
        self.assertEqual(d["global_2pt_groups"], groups)
        self.assertEqual(d["local_profile_groups"], groups)
        sep = d["separation"]
        self.assertTrue(sep["G1_components_[68121,68125]_vs_[68169,68173]"]
                        ["separated_by_2pt_or_local"])
        self.assertTrue(sep["G2_73248_vs_73250"]["separated_by_2pt_or_local"])

    def test_bounds(self):
        b = self.d["bounds_f64_classes"]
        self.assertTrue(b["exact"])
        self.assertEqual((b["lower"], b["upper"]), (21, 21))


class F256BaseChangeTests(unittest.TestCase):
    """F256 base change: 6 F256-Frobenius classes, 6<=N<=22 (K2966)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f256_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f256_frobenius_classes"]["n"], 6)
        self.assertEqual(d["f256_frobenius_classes"]["sizes"],
                         {"C1": 11, "C6": 9, "C9": 4, "C11": 6, "C14": 2, "C15": 4})
        self.assertEqual(d["bounds_f256_classes"]["lower"], 6)
        self.assertEqual(d["bounds_f256_classes"]["upper"], 22)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 65025)
        self.assertEqual(d["summary"]["max_points"], 67329)
        self.assertEqual(d["summary"]["n_orbits_with_27_f256_lines"], 11)
        self.assertEqual(d["line_count_histogram"]["27"], 11)


class F512BaseChangeTests(unittest.TestCase):
    """F512 base change by formula: 11 Frobenius classes, 11<=N<=30 (K2967)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f512_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f512_frobenius_classes"]["n"], 11)
        self.assertEqual(d["bounds_f512_classes"]["lower"], 11)
        self.assertEqual(d["bounds_f512_classes"]["upper"], 30)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 261633)
        self.assertEqual(d["summary"]["max_points"], 265729)
        self.assertEqual(d["summary"]["n_orbits_with_27_f512_lines"], 4)
        self.assertEqual(d["summary"]["orbits_with_27_f512_lines"],
                         [66912, 67195, 70193, 72226])


class F16AutCountTests(unittest.TestCase):
    """|Aut_F16(66880)| = 25920 by complete structured enumeration (K2968)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f16_aut_count_66880.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_count(self):
        d = self.d
        self.assertEqual(d["n_aut_f16"], 25920)
        self.assertEqual(len(d["all_hits"]), 25920)
        self.assertEqual(d["lambdas"], {"1": 25920})
        self.assertEqual(d["n_candidates_tested"], 4665600)
        mats = {tuple(map(tuple, h["M"])) for h in d["all_hits"]}
        self.assertEqual(len(mats), 25920)
        self.assertIn(((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)),
                      mats)

    def test_growth(self):
        self.assertEqual(25920 % 720, 0)
        self.assertEqual(25920 // 720, 36)


class F32AutCountTests(unittest.TestCase):
    """|Aut_F32(66880)| = 720 = |Aut_F2(66880)| (no growth over F32) (K2969)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f32_aut_count_66880.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_count(self):
        d = self.d
        self.assertEqual(d["n_aut_f32"], 720)
        self.assertEqual(len(d["all_hits"]), 720)
        self.assertEqual(d["lambdas"], {"1": 720})
        self.assertEqual(d["n_candidates_tested"], 133920)
        mats = {tuple(map(tuple, h["M"])) for h in d["all_hits"]}
        self.assertEqual(len(mats), 720)
        self.assertIn(((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)),
                      mats)

    def test_no_growth(self):
        self.assertEqual(self.d["n_aut_f32"], 720)


class F1024BaseChangeTests(unittest.TestCase):
    """F1024 base change: 9 F1024-Frobenius classes, F4/F32 closure 24 (K2970)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f1024_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f1024_frobenius_classes"]["n"], 9)
        self.assertEqual(d["bounds_f1024_classes"]["lower"], 9)
        self.assertEqual(d["bounds_f1024_classes"]["upper"], 24)
        self.assertEqual(d["isomorphism_closure"]["n_components"], 24)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 1046529)
        self.assertEqual(d["summary"]["max_points"], 1055745)
        self.assertEqual(d["summary"]["n_orbits_with_27_f1024_lines"], 6)
        self.assertEqual(d["summary"]["orbits_with_27_f1024_lines"],
                         [66880, 66881, 69936, 70162, 73248, 73250])


class F64AutCountTests(unittest.TestCase):
    """|Aut_F64(66880)| = 25920 = |Aut_F16(66880)| (K2971)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f64_aut_count_66880.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_count(self):
        d = self.d
        self.assertEqual(d["n_aut_f64"], 25920)
        self.assertEqual(len(d["all_hits"]), 25920)
        self.assertEqual(d["lambdas"], {"1": 25920})
        self.assertEqual(d["n_candidates_tested"], 19595520)
        mats = {tuple(map(tuple, h["M"])) for h in d["all_hits"]}
        self.assertEqual(len(mats), 25920)
        self.assertIn(((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)),
                      mats)

    def test_matches_f16(self):
        self.assertEqual(self.d["n_aut_f64"], 25920)


class F2048BaseChangeTests(unittest.TestCase):
    """F2048 base change via W(E6) g^11: 18 Frobenius classes, same partition as F128 (K2972)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f2048_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f2048_frobenius_classes"]["n"], 18)
        self.assertEqual(d["bounds_f2048_classes"]["lower"], 18)
        self.assertEqual(d["bounds_f2048_classes"]["upper"], 36)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 4190209)
        self.assertEqual(d["summary"]["max_points"], 4204545)
        self.assertEqual(d["summary"]["n_orbits_with_27_f2048_lines"], 0)
        self.assertTrue(d["summary"]["lines_equal_f2_lines"])


class F4096BaseChangeTests(unittest.TestCase):
    """F4096 base change: 4 Frobenius classes, F16/F64 closure 19 (K2973)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f4096_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f4096_frobenius_classes"]["n"], 4)
        self.assertEqual(d["bounds_f4096_classes"]["lower"], 4)
        self.assertEqual(d["bounds_f4096_classes"]["upper"], 19)
        self.assertEqual(d["isomorphism_closure"]["n_components"], 19)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 16769025)
        self.assertEqual(d["summary"]["max_points"], 16805889)
        self.assertEqual(d["summary"]["n_orbits_with_27_f4096_lines"], 24)


class F8192BaseChangeTests(unittest.TestCase):
    """F8192 base change: 18 Frobenius classes, same partition as F128 (K2974)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f8192_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f8192_frobenius_classes"]["n"], 18)
        self.assertTrue(d["g13_class_identity_map"])
        self.assertTrue(d["partition_equals_f128"])
        self.assertEqual(d["bounds_f8192_classes"]["lower"], 18)
        self.assertEqual(d["bounds_f8192_classes"]["upper"], 36)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 67092481)
        self.assertEqual(d["summary"]["max_points"], 67149825)
        self.assertEqual(d["summary"]["n_orbits_with_27_f8192_lines"], 0)


class F16384BaseChangeTests(unittest.TestCase):
    """F16384 base change: 10 Frobenius classes, F4 closure 25 (K2974)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f16384_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f16384_frobenius_classes"]["n"], 10)
        self.assertEqual(d["isomorphism_closure"]["n_components"], 25)
        self.assertEqual(d["bounds_f16384_classes"]["lower"], 10)
        self.assertEqual(d["bounds_f16384_classes"]["upper"], 25)
        self.assertEqual(d["summary"]["orbits_with_27_f16384_lines"], [66880, 66881])

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 268402689)
        self.assertEqual(d["summary"]["max_points"], 268550145)


class F32768BaseChangeTests(unittest.TestCase):
    """F32768 base change: 10 Frobenius classes, F8/F32 closure 29 (K2975)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f32768_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f32768_frobenius_classes"]["n"], 10)
        self.assertEqual(d["isomorphism_closure"]["n_components"], 29)
        self.assertEqual(d["bounds_f32768_classes"]["lower"], 10)
        self.assertEqual(d["bounds_f32768_classes"]["upper"], 29)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 1073676289)
        self.assertEqual(d["summary"]["max_points"], 1073971201)
        self.assertEqual(d["summary"]["orbits_with_27_f32768_lines"],
                         [66912, 67195, 69936, 73248])


class F65536BaseChangeTests(unittest.TestCase):
    """F65536 base change: 6 Frobenius classes (=F256 partition), F16 closure 22 (K2975)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f65536_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f65536_frobenius_classes"]["n"], 6)
        self.assertTrue(d["summary"]["partition_equals_f256"])
        self.assertEqual(d["isomorphism_closure"]["n_components"], 22)
        self.assertEqual(d["bounds_f65536_classes"]["lower"], 6)
        self.assertEqual(d["bounds_f65536_classes"]["upper"], 22)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 4294836225)
        self.assertEqual(d["summary"]["max_points"], 4295426049)
        self.assertEqual(d["summary"]["n_orbits_with_27_f65536_lines"], 11)


class F131072BaseChangeTests(unittest.TestCase):
    """F131072 base change: 18 Frobenius classes, same partition as F128 (K2976)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f131072_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f131072_frobenius_classes"]["n"], 18)
        self.assertTrue(d["partition_equals_f128"])
        self.assertEqual(d["bounds_f131072_classes"]["lower"], 18)
        self.assertEqual(d["bounds_f131072_classes"]["upper"], 36)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 17179607041)
        self.assertEqual(d["summary"]["max_points"], 17180524545)
        self.assertEqual(d["summary"]["n_orbits_with_27_f131072_lines"], 0)


class F262144BaseChangeTests(unittest.TestCase):
    """F262144 base change: 5 Frobenius classes, F8/F64 closure 21 (K2976)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f262144_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f262144_frobenius_classes"]["n"], 5)
        self.assertEqual(d["isomorphism_closure"]["n_components"], 21)
        self.assertEqual(d["bounds_f262144_classes"]["lower"], 5)
        self.assertEqual(d["bounds_f262144_classes"]["upper"], 21)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 68719214593)
        self.assertEqual(d["summary"]["max_points"], 68721311745)
        self.assertEqual(d["summary"]["n_orbits_with_27_f262144_lines"], 17)


class TowerSummaryTests(unittest.TestCase):
    """Consolidated tower table q=2..262144 (K2977)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "tower_summary.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_rows(self):
        d = self.d
        self.assertEqual(len(d["rows"]), 64)
        rows = {r["q"]: r for r in d["rows"]}
        self.assertEqual(rows[2]["n_frobenius_classes"], 18)
        self.assertEqual(rows[2]["n_iso_classes_lower"], 36)
        self.assertEqual(rows[4]["n_frobenius_classes"], 10)
        self.assertEqual(rows[16]["n_frobenius_classes"], 7)
        self.assertEqual(rows[4096]["n_frobenius_classes"], 4)
        self.assertEqual(rows[262144]["n_frobenius_classes"], 5)
        self.assertEqual(rows[524288]["n_frobenius_classes"], 18)
        self.assertEqual(rows[1048576]["n_frobenius_classes"], 6)
        self.assertEqual(rows[2097152]["n_frobenius_classes"], 12)
        self.assertEqual(rows[4194304]["n_frobenius_classes"], 10)
        self.assertEqual(rows[8388608]["n_frobenius_classes"], 18)
        self.assertEqual(rows[16777216]["n_frobenius_classes"], 3)
        self.assertEqual(rows[33554432]["n_frobenius_classes"], 17)
        self.assertEqual(rows[67108864]["n_frobenius_classes"], 10)
        self.assertEqual(rows[134217728]["n_frobenius_classes"], 11)
        self.assertEqual(rows[268435456]["n_frobenius_classes"], 7)
        self.assertEqual(rows[536870912]["n_frobenius_classes"], 18)
        self.assertEqual(rows[1073741824]["n_frobenius_classes"], 5)
        self.assertEqual(rows[2147483648]["n_frobenius_classes"], 18)
        self.assertEqual(rows[4294967296]["n_frobenius_classes"], 6)
        self.assertEqual(rows[8589934592]["n_frobenius_classes"], 12)
        self.assertEqual(rows[17179869184]["n_frobenius_classes"], 10)
        self.assertEqual(rows[34359738368]["n_frobenius_classes"], 17)
        self.assertEqual(rows[68719476736]["n_frobenius_classes"], 3)
        self.assertEqual(rows[137438953472]["n_frobenius_classes"], 18)
        self.assertEqual(rows[274877906944]["n_frobenius_classes"], 10)
        self.assertEqual(rows[549755813888]["n_frobenius_classes"], 12)
        self.assertEqual(rows[1099511627776]["n_frobenius_classes"], 5)
        self.assertEqual(rows[2199023255552]["n_frobenius_classes"], 18)
        self.assertEqual(rows[4398046511104]["n_frobenius_classes"], 6)
        self.assertEqual(rows[8796093022208]["n_frobenius_classes"], 18)
        self.assertEqual(rows[17592186044416]["n_frobenius_classes"], 7)
        self.assertEqual(rows[35184372088832]["n_frobenius_classes"], 9)
        self.assertEqual(rows[70368744177664]["n_frobenius_classes"], 10)
        self.assertEqual(rows[140737488355328]["n_frobenius_classes"], 18)
        self.assertEqual(rows[281474976710656]["n_frobenius_classes"], 3)
        self.assertEqual(rows[562949953421312]["n_frobenius_classes"], 18)
        self.assertEqual(rows[1125899906842624]["n_frobenius_classes"], 9)
        self.assertEqual(rows[2251799813685248]["n_frobenius_classes"], 12)
        self.assertEqual(rows[4503599627370496]["n_frobenius_classes"], 7)
        self.assertEqual(rows[9007199254740992]["n_frobenius_classes"], 18)
        self.assertEqual(rows[18014398509481984]["n_frobenius_classes"], 5)
        self.assertEqual(rows[36028797018963968]["n_frobenius_classes"], 17)
        self.assertEqual(rows[72057594037927936]["n_frobenius_classes"], 6)
        self.assertEqual(rows[144115188075855872]["n_frobenius_classes"], 12)
        self.assertEqual(rows[288230376151711744]["n_frobenius_classes"], 10)
        self.assertEqual(rows[576460752303423488]["n_frobenius_classes"], 18)
        self.assertEqual(rows[1152921504606846976]["n_frobenius_classes"], 3)
        self.assertEqual(rows[2305843009213693952]["n_frobenius_classes"], 18)
        self.assertEqual(rows[4611686018427387904]["n_frobenius_classes"], 10)
        self.assertEqual(rows[9223372036854775808]["n_frobenius_classes"], 11)
        self.assertEqual(rows[18446744073709551616]["n_frobenius_classes"], 6)
        self.assertEqual(rows[16]["n_iso_classes_lower"], 22)
        self.assertTrue(rows[16]["iso_classes_exact"])

    def test_partition_groups(self):
        self.assertEqual(self.d["same_partition_groups"],
                         [[2, 128, 2048, 8192, 131072, 524288, 8388608,
                           536870912, 2147483648, 137438953472,
                           2199023255552, 8796093022208,
                           140737488355328, 562949953421312,
                           9007199254740992, 576460752303423488, 2305843009213693952],
                          [4, 16384, 4194304, 67108864, 17179869184,
                           274877906944, 70368744177664, 288230376151711744,
                           4611686018427387904],
                          [8, 2097152, 8589934592, 549755813888,
                           2251799813685248, 144115188075855872],
                          [16, 268435456, 17592186044416, 4503599627370496],
                          [32, 33554432, 34359738368, 36028797018963968],
                          [64, 4398046511104],
                          [256, 65536, 4294967296, 72057594037927936,
                           18446744073709551616],
                          [512, 134217728, 9223372036854775808],
                          [1024, 1125899906842624],
                          [262144, 18014398509481984],
                          [16777216, 281474976710656]])


class F524288BaseChangeTests(unittest.TestCase):
    """F524288 base change: 18 Frobenius classes, same partition as F128 (K2978)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f524288_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f524288_frobenius_classes"]["n"], 18)
        self.assertTrue(d["partition_equals_f128"])
        self.assertEqual(d["bounds_f524288_classes"]["lower"], 18)
        self.assertEqual(d["bounds_f524288_classes"]["upper"], 36)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 274876858369)
        self.assertEqual(d["summary"]["max_points"], 274880528385)
        self.assertEqual(d["summary"]["n_orbits_with_27_f524288_lines"], 0)


class F1048576BaseChangeTests(unittest.TestCase):
    """F1048576 base change: 6 Frobenius classes, F1024/F16 closure 21 (K2978)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f1048576_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f1048576_frobenius_classes"]["n"], 6)
        self.assertEqual(d["isomorphism_closure"]["n_components"], 21)
        self.assertEqual(d["bounds_f1048576_classes"]["lower"], 6)
        self.assertEqual(d["bounds_f1048576_classes"]["upper"], 21)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 1099509530625)
        self.assertEqual(d["summary"]["max_points"], 1099518967809)
        self.assertEqual(d["summary"]["n_orbits_with_27_f1048576_lines"], 9)


class F2097152BaseChangeTests(unittest.TestCase):
    """F2097152 base change: 12 Frobenius classes, F8 closure 30 (K2979)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f2097152_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f2097152_frobenius_classes"]["n"], 12)
        self.assertEqual(d["isomorphism_closure"]["n_components"], 30)
        self.assertEqual(d["bounds_f2097152_classes"]["lower"], 12)
        self.assertEqual(d["bounds_f2097152_classes"]["upper"], 30)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 4398042316801)
        self.assertEqual(d["summary"]["max_points"], 4398061191169)
        self.assertEqual(d["summary"]["orbits_with_27_f2097152_lines"], [66912, 67195])


class F4194304BaseChangeTests(unittest.TestCase):
    """F4194304 base change: 10 Frobenius classes, same as F4/F16384 (K2979)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f4194304_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f4194304_frobenius_classes"]["n"], 10)
        self.assertTrue(d["partition_equals_f16384"])
        self.assertEqual(d["isomorphism_closure"]["n_components"], 25)
        self.assertEqual(d["bounds_f4194304_classes"]["lower"], 10)
        self.assertEqual(d["bounds_f4194304_classes"]["upper"], 25)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 17592177655809)
        self.assertEqual(d["summary"]["max_points"], 17592215404545)
        self.assertEqual(d["summary"]["orbits_with_27_f4194304_lines"], [66880, 66881])


class F8388608BaseChangeTests(unittest.TestCase):
    """F8388608 base change: 18 Frobenius classes, same partition as F128 (K2980)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f8388608_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f8388608_frobenius_classes"]["n"], 18)
        self.assertTrue(d["partition_equals_f128"])
        self.assertTrue(d["g23_class_identity_map"])
        self.assertEqual(d["bounds_f8388608_classes"]["lower"], 18)
        self.assertEqual(d["bounds_f8388608_classes"]["upper"], 36)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 70368727400449)
        self.assertEqual(d["summary"]["max_points"], 70368786120705)
        self.assertEqual(d["summary"]["n_orbits_with_27_f8388608_lines"], 0)


class F16777216BaseChangeTests(unittest.TestCase):
    """F16777216 base change: 3 Frobenius classes, closure 19 (K2980)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f16777216_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f16777216_frobenius_classes"]["n"], 3)
        self.assertEqual(d["f16777216_frobenius_classes"]["sizes"],
                         {"C1": 30, "C11": 2, "C15": 4})
        self.assertEqual(d["isomorphism_closure"]["n_components"], 19)
        self.assertEqual(d["bounds_f16777216_classes"]["lower"], 3)
        self.assertEqual(d["bounds_f16777216_classes"]["upper"], 19)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 281474943156225)
        self.assertEqual(d["summary"]["max_points"], 281475094151169)
        self.assertEqual(d["summary"]["n_orbits_with_27_f16777216_lines"], 30)


class F33554432BaseChangeTests(unittest.TestCase):
    """F33554432 base change: 17 Frobenius classes, F32 closure 35 (K2981)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f33554432_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f33554432_frobenius_classes"]["n"], 17)
        self.assertEqual(d["isomorphism_closure"]["n_components"], 35)
        self.assertEqual(d["bounds_f33554432_classes"]["lower"], 17)
        self.assertEqual(d["bounds_f33554432_classes"]["upper"], 35)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 1125899839733761)
        self.assertEqual(d["summary"]["max_points"], 1125900141723649)
        self.assertEqual(d["summary"]["orbits_with_27_f33554432_lines"],
                         [69936, 73248])


class F67108864BaseChangeTests(unittest.TestCase):
    """F67108864 base change: 10 Frobenius classes = F4/F16384, closure 25 (K2981)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f67108864_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f67108864_frobenius_classes"]["n"], 10)
        self.assertTrue(d["partition_equals_f16384"])
        self.assertEqual(d["bounds_f67108864_classes"]["lower"], 10)
        self.assertEqual(d["bounds_f67108864_classes"]["upper"], 25)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 4503599493152769)
        self.assertEqual(d["summary"]["max_points"], 4503600097132545)
        self.assertEqual(d["summary"]["orbits_with_27_f67108864_lines"],
                         [66880, 66881])


class F134217728BaseChangeTests(unittest.TestCase):
    """F134217728 base change: 11 Frobenius classes, same partition as F512 (K2982)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f134217728_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f134217728_frobenius_classes"]["n"], 11)
        self.assertTrue(d["partition_equals_f512"])
        self.assertEqual(d["bounds_f134217728_classes"]["lower"], 11)
        self.assertEqual(d["bounds_f134217728_classes"]["upper"], 30)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 18014398375264257)
        self.assertEqual(d["summary"]["max_points"], 18014399449006081)
        self.assertEqual(d["summary"]["orbits_with_27_f134217728_lines"],
                         [66912, 67195, 70193, 72226])


class F268435456BaseChangeTests(unittest.TestCase):
    """F268435456 base change: 7 Frobenius classes, F16/F16384 closure 22 (K2982)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f268435456_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f268435456_frobenius_classes"]["n"], 7)
        self.assertEqual(d["isomorphism_closure"]["n_components"], 22)
        self.assertEqual(d["bounds_f268435456_classes"]["lower"], 7)
        self.assertEqual(d["bounds_f268435456_classes"]["upper"], 22)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 72057593501057025)
        self.assertEqual(d["summary"]["max_points"], 72057595916976129)
        self.assertEqual(d["summary"]["orbits_with_27_f268435456_lines"],
                         [66880, 66881, 66882, 66891, 67920])


class F536870912BaseChangeTests(unittest.TestCase):
    """F536870912 base change: 18 Frobenius classes, same partition as F128 (K2983)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f536870912_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f536870912_frobenius_classes"]["n"], 18)
        self.assertTrue(d["partition_equals_f128"])
        self.assertEqual(d["bounds_f536870912_classes"]["lower"], 18)
        self.assertEqual(d["bounds_f536870912_classes"]["upper"], 36)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 288230375077969921)
        self.assertEqual(d["summary"]["max_points"], 288230378836066305)
        self.assertEqual(d["summary"]["n_orbits_with_27_f536870912_lines"], 0)


class F1073741824BaseChangeTests(unittest.TestCase):
    """F1073741824 base change: 5 Frobenius classes, closure 20 (K2983)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f1073741824_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f1073741824_frobenius_classes"]["n"], 5)
        self.assertEqual(d["isomorphism_closure"]["n_components"], 20)
        self.assertEqual(d["bounds_f1073741824_classes"]["lower"], 5)
        self.assertEqual(d["bounds_f1073741824_classes"]["upper"], 20)
        self.assertEqual(d["summary"]["n_orbits_with_27_f1073741824_lines"], 19)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 1152921502459363329)
        self.assertEqual(d["summary"]["max_points"], 1152921512123039745)


class F2147483648BaseChangeTests(unittest.TestCase):
    """F2147483648 base change: 18 Frobenius classes, same partition as F128 (K2984)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f2147483648_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f2147483648_frobenius_classes"]["n"], 18)
        self.assertTrue(d["partition_equals_f128"])
        self.assertEqual(d["bounds_f2147483648_classes"]["lower"], 18)
        self.assertEqual(d["bounds_f2147483648_classes"]["upper"], 36)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 4611686014132420609)
        self.assertEqual(d["summary"]["max_points"], 4611686029164806145)
        self.assertEqual(d["summary"]["n_orbits_with_27_f2147483648_lines"], 0)


class F4294967296BaseChangeTests(unittest.TestCase):
    """F4294967296 base change: 6 Frobenius classes = F256 partition, closure 22 (K2984)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f4294967296_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f4294967296_frobenius_classes"]["n"], 6)
        self.assertTrue(d["partition_equals_f256"])
        self.assertEqual(d["isomorphism_closure"]["n_components"], 22)
        self.assertEqual(d["bounds_f4294967296_classes"]["lower"], 6)
        self.assertEqual(d["bounds_f4294967296_classes"]["upper"], 22)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 18446744065119617025)
        self.assertEqual(d["summary"]["max_points"], 18446744103774322689)
        self.assertEqual(d["summary"]["n_orbits_with_27_f4294967296_lines"], 11)


class F8589934592BaseChangeTests(unittest.TestCase):
    """F8589934592 base change: 12 Frobenius classes, same as F2097152 (K2985)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f8589934592_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f8589934592_frobenius_classes"]["n"], 12)
        self.assertTrue(d["partition_equals_f2097152"])
        self.assertEqual(d["isomorphism_closure"]["n_components"], 30)
        self.assertEqual(d["bounds_f8589934592_classes"]["lower"], 12)
        self.assertEqual(d["bounds_f8589934592_classes"]["upper"], 30)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 73786976277658337281)
        self.assertEqual(d["summary"]["max_points"], 73786976354967748609)
        self.assertEqual(d["summary"]["orbits_with_27_f8589934592_lines"],
                         [66912, 67195])


class F17179869184BaseChangeTests(unittest.TestCase):
    """F17179869184 base change: 10 Frobenius classes = F4 partition (K2985)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f17179869184_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f17179869184_frobenius_classes"]["n"], 10)
        self.assertTrue(d["partition_equals_f16384"])
        self.assertEqual(d["isomorphism_closure"]["n_components"], 25)
        self.assertEqual(d["bounds_f17179869184_classes"]["lower"], 10)
        self.assertEqual(d["bounds_f17179869184_classes"]["upper"], 25)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 295147905144993087489)
        self.assertEqual(d["summary"]["max_points"], 295147905299611910145)
        self.assertEqual(d["summary"]["orbits_with_27_f17179869184_lines"],
                         [66880, 66881])


class F34359738368BaseChangeTests(unittest.TestCase):
    """F34359738368 base change: 17 Frobenius classes = F33554432 partition (K2986)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f34359738368_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f34359738368_frobenius_classes"]["n"], 17)
        self.assertTrue(d["partition_equals_f33554432"])
        self.assertEqual(d["isomorphism_closure"]["n_components"], 35)
        self.assertEqual(d["bounds_f34359738368_classes"]["lower"], 17)
        self.assertEqual(d["bounds_f34359738368_classes"]["upper"], 35)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 1180591620648691826689)
        self.assertEqual(d["summary"]["max_points"], 1180591620957929472001)
        self.assertEqual(d["summary"]["orbits_with_27_f34359738368_lines"],
                         [69936, 73248])


class F68719476736BaseChangeTests(unittest.TestCase):
    """F68719476736 base change: 3 Frobenius classes, closure 19 (K2986)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f68719476736_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f68719476736_frobenius_classes"]["n"], 3)
        self.assertEqual(d["f68719476736_frobenius_classes"]["sizes"],
                         {"C1": 26, "C3": 6, "C15": 4})
        self.assertEqual(d["isomorphism_closure"]["n_components"], 19)
        self.assertEqual(d["bounds_f68719476736_classes"]["lower"], 3)
        self.assertEqual(d["bounds_f68719476736_classes"]["upper"], 19)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 4722366482800925736961)
        self.assertEqual(d["summary"]["max_points"], 4722366483350681550849)
        self.assertEqual(d["summary"]["n_orbits_with_27_f68719476736_lines"], 26)


class F137438953472BaseChangeTests(unittest.TestCase):
    """F137438953472 base change: 18 Frobenius classes, same partition as F128 (K2987)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f137438953472_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f137438953472_frobenius_classes"]["n"], 18)
        self.assertTrue(d["partition_equals_f128"])
        self.assertEqual(d["bounds_f137438953472_classes"]["lower"], 18)
        self.assertEqual(d["bounds_f137438953472_classes"]["upper"], 36)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 18889465931203702947841)
        self.assertEqual(d["summary"]["max_points"], 18889465932165775622145)
        self.assertEqual(d["summary"]["n_orbits_with_27_f137438953472_lines"], 0)


class F274877906944BaseChangeTests(unittest.TestCase):
    """F274877906944 base change: 10 Frobenius classes = F4/F16384, closure 25 (K2987)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f274877906944_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f274877906944_frobenius_classes"]["n"], 10)
        self.assertTrue(d["partition_equals_f16384"])
        self.assertEqual(d["isomorphism_closure"]["n_components"], 25)
        self.assertEqual(d["bounds_f274877906944_classes"]["lower"], 10)
        self.assertEqual(d["bounds_f274877906944_classes"]["upper"], 25)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 75557863725364567605249)
        self.assertEqual(d["summary"]["max_points"], 75557863727838468767745)
        self.assertEqual(d["summary"]["orbits_with_27_f274877906944_lines"],
                         [66880, 66881])


class F8AutCountTests(unittest.TestCase):
    """|Aut_F8(66880)| = 720 = |Aut_F2(66880)| (no growth over F8) (K2988)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f8_aut_count_66880.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_count(self):
        d = self.d
        self.assertEqual(d["n_aut_f8"], 720)
        self.assertEqual(d["n_distinct_matrices"], 720)
        self.assertEqual(d["lambdas"], {"1": 720})
        self.assertEqual(d["n_candidates_tested"], 30240)
        self.assertEqual(d["n_xpts"], 105)
        self.assertEqual(d["n_lines"], 15)
        self.assertEqual(d["n_eckardt"], 15)
        self.assertTrue(all(x in (0, 1) for h in d["all_hits"]
                            for row in h["M"] for x in row))

    def test_equals_f32_hits(self):
        with open(os.path.join(HERE, "output", "f32_aut_count_66880.json"),
                  encoding="utf-8") as fh:
            f32 = json.load(fh)
        a = {tuple(map(tuple, h["M"])) for h in self.d["all_hits"]}
        b = {tuple(map(tuple, h["M"])) for h in f32["all_hits"]}
        self.assertEqual(a, b)


class F549755813888BaseChangeTests(unittest.TestCase):
    """F549755813888 base change: 12 Frobenius classes, same as F2097152 (K2989)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f549755813888_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f549755813888_frobenius_classes"]["n"], 12)
        self.assertTrue(d["partition_equals_f2097152"])
        self.assertEqual(d["bounds_f549755813888_classes"]["lower"], 12)
        self.assertEqual(d["bounds_f549755813888_classes"]["upper"], 30)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 302231454902557782048769)
        self.assertEqual(d["summary"]["max_points"], 302231454907505584373761)
        self.assertEqual(d["summary"]["orbits_with_27_f549755813888_lines"],
                         [66912, 67195])


class F1099511627776BaseChangeTests(unittest.TestCase):
    """F1099511627776 base change: 5 Frobenius classes, closure 21 (K2989)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f1099511627776_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f1099511627776_frobenius_classes"]["n"], 5)
        self.assertEqual(d["isomorphism_closure"]["n_components"], 21)
        self.assertEqual(d["bounds_f1099511627776_classes"]["lower"], 5)
        self.assertEqual(d["bounds_f1099511627776_classes"]["upper"], 21)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 1208925819612430151450625)
        self.assertEqual(d["summary"]["max_points"], 1208925819622325756100609)
        self.assertEqual(d["summary"]["n_orbits_with_27_f1099511627776_lines"], 15)


class F2199023255552BaseChangeTests(unittest.TestCase):
    """F2199023255552 base change: 18 Frobenius classes, same as F128 (K2990)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f2199023255552_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f2199023255552_frobenius_classes"]["n"], 18)
        self.assertTrue(d["partition_equals_f128"])
        self.assertEqual(d["bounds_f2199023255552_classes"]["lower"], 18)
        self.assertEqual(d["bounds_f2199023255552_classes"]["upper"], 36)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 4835703278454118652313601)
        self.assertEqual(d["summary"]["max_points"], 4835703278469511815102465)
        self.assertEqual(d["summary"]["n_orbits_with_27_f2199023255552_lines"], 0)


class F4398046511104BaseChangeTests(unittest.TestCase):
    """F4398046511104 base change: 6 Frobenius classes = F64 partition, closure 21 (K2990)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f4398046511104_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f4398046511104_frobenius_classes"]["n"], 6)
        self.assertEqual(d["isomorphism_closure"]["n_components"], 21)
        self.assertEqual(d["bounds_f4398046511104_classes"]["lower"], 6)
        self.assertEqual(d["bounds_f4398046511104_classes"]["upper"], 21)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 19342813113825270702276609)
        self.assertEqual(d["summary"]["max_points"], 19342813113864853120876545)
        self.assertEqual(d["summary"]["n_orbits_with_27_f4398046511104_lines"], 15)


class F8796093022208BaseChangeTests(unittest.TestCase):
    """F8796093022208 base change: 18 Frobenius classes, same as F128 (K2991)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f8796093022208_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f8796093022208_frobenius_classes"]["n"], 18)
        self.assertTrue(d["partition_equals_f128"])
        self.assertEqual(d["bounds_f8796093022208_classes"]["lower"], 18)
        self.assertEqual(d["bounds_f8796093022208_classes"]["upper"], 36)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 77371252455318674995150849)
        self.assertEqual(d["summary"]["max_points"], 77371252455380247646306305)
        self.assertEqual(d["summary"]["n_orbits_with_27_f8796093022208_lines"], 0)


class F17592186044416BaseChangeTests(unittest.TestCase):
    """F17592186044416 base change: 7 Frobenius classes = F16 partition, closure 25 (K2991)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f17592186044416_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f17592186044416_frobenius_classes"]["n"], 7)
        self.assertEqual(d["f17592186044416_frobenius_classes"]["sizes"],
                         {"C1": 5, "C3": 6, "C6": 9, "C9": 4, "C11": 6,
                          "C14": 2, "C15": 4})
        self.assertEqual(d["isomorphism_closure"]["n_components"], 25)
        self.assertEqual(d["bounds_f17592186044416_classes"]["lower"], 7)
        self.assertEqual(d["bounds_f17592186044416_classes"]["upper"], 25)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 309485009821309884352692225)
        self.assertEqual(d["summary"]["max_points"], 309485009821468214027091969)
        self.assertEqual(d["summary"]["orbits_with_27_f17592186044416_lines"],
                         [66880, 66881, 66882, 66891, 67920])


class F35184372088832BaseChangeTests(unittest.TestCase):
    """F35184372088832 base change: 9 Frobenius classes, closure 29 (K2992)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f35184372088832_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f35184372088832_frobenius_classes"]["n"], 9)
        self.assertEqual(d["f35184372088832_frobenius_classes"]["sizes"],
                         {"C1": 6, "C2": 2, "C3": 4, "C4": 4, "C16": 6,
                          "C17": 3, "C18": 2, "C19": 3, "C20": 6})
        self.assertEqual(d["isomorphism_closure"]["n_components"], 29)
        self.assertEqual(d["bounds_f35184372088832_classes"]["lower"], 9)
        self.assertEqual(d["bounds_f35184372088832_classes"]["upper"], 29)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 1237940039285345090527035393)
        self.assertEqual(d["summary"]["max_points"], 1237940039285626565503746049)
        self.assertEqual(d["summary"]["orbits_with_27_f35184372088832_lines"],
                         [66912, 67195, 69936, 70193, 72226, 73248])


class F70368744177664BaseChangeTests(unittest.TestCase):
    """F70368744177664 base change: 10 Frobenius classes = F4/F16384, closure 25 (K2992)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f70368744177664_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f70368744177664_frobenius_classes"]["n"], 10)
        self.assertTrue(d["partition_equals_f16384"])
        self.assertEqual(d["isomorphism_closure"]["n_components"], 25)
        self.assertEqual(d["bounds_f70368744177664_classes"]["lower"], 10)
        self.assertEqual(d["bounds_f70368744177664_classes"]["upper"], 25)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 4951760157141380362108141569)
        self.assertEqual(d["summary"]["max_points"], 4951760157142013680805740545)
        self.assertEqual(d["summary"]["orbits_with_27_f70368744177664_lines"],
                         [66880, 66881])


class F140737488355328BaseChangeTests(unittest.TestCase):
    """F140737488355328 base change: 18 Frobenius classes, same as F128 (K2993)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f140737488355328_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f140737488355328_frobenius_classes"]["n"], 18)
        self.assertTrue(d["partition_equals_f128"])
        self.assertEqual(d["bounds_f140737488355328_classes"]["lower"], 18)
        self.assertEqual(d["bounds_f140737488355328_classes"]["upper"], 36)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 19807040628565802923409276929)
        self.assertEqual(d["summary"]["max_points"], 19807040628566788085827764225)
        self.assertEqual(d["summary"]["n_orbits_with_27_f140737488355328_lines"], 0)


class F281474976710656BaseChangeTests(unittest.TestCase):
    """F281474976710656 base change: 3 Frobenius classes = F16777216 partition, closure 19 (K2993)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f281474976710656_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f281474976710656_frobenius_classes"]["n"], 3)
        self.assertEqual(d["f281474976710656_frobenius_classes"]["sizes"],
                         {"C1": 30, "C11": 2, "C15": 4})
        self.assertEqual(d["isomorphism_closure"]["n_components"], 19)
        self.assertEqual(d["bounds_f281474976710656_classes"]["lower"], 3)
        self.assertEqual(d["bounds_f281474976710656_classes"]["upper"], 19)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 79228162514263774643590529025)
        self.assertEqual(d["summary"]["max_points"], 79228162514266307918380924929)
        self.assertEqual(d["summary"]["n_orbits_with_27_f281474976710656_lines"], 30)


class F562949953421312BaseChangeTests(unittest.TestCase):
    """F562949953421312 base change: 18 Frobenius classes, same as F128 (K2994)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f562949953421312_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f562949953421312_frobenius_classes"]["n"], 18)
        self.assertTrue(d["partition_equals_f128"])
        self.assertEqual(d["bounds_f562949953421312_classes"]["lower"], 18)
        self.assertEqual(d["bounds_f562949953421312_classes"]["upper"], 36)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 316912650057056224474268958721)
        self.assertEqual(d["summary"]["max_points"], 316912650057060165123942907905)
        self.assertEqual(d["summary"]["n_orbits_with_27_f562949953421312_lines"], 0)


class F1125899906842624BaseChangeTests(unittest.TestCase):
    """F1125899906842624 base change: 9 Frobenius classes = F1024 partition, closure 24 (K2994)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f1125899906842624_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f1125899906842624_frobenius_classes"]["n"], 9)
        self.assertTrue(d["partition_equals_f1024"])
        self.assertEqual(d["isomorphism_closure"]["n_components"], 24)
        self.assertEqual(d["bounds_f1125899906842624_classes"]["lower"], 9)
        self.assertEqual(d["bounds_f1125899906842624_classes"]["upper"], 24)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 1267650600228227149696889520129)
        self.assertEqual(d["summary"]["max_points"], 1267650600228237282796051103745)
        self.assertEqual(d["summary"]["orbits_with_27_f1125899906842624_lines"],
                         [66880, 66881, 69936, 70162, 73248, 73250])


class F2251799813685248BaseChangeTests(unittest.TestCase):
    """F2251799813685248 base change: 12 Frobenius classes = F2097152, F8 closure 30 (K2995)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f2251799813685248_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f2251799813685248_frobenius_classes"]["n"], 12)
        self.assertTrue(d["partition_equals_f2097152"])
        self.assertEqual(d["isomorphism_closure"]["n_components"], 30)
        self.assertEqual(d["bounds_f2251799813685248_classes"]["lower"], 12)
        self.assertEqual(d["bounds_f2251799813685248_classes"]["upper"], 30)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 5070602400912913102387185451009)
        self.assertEqual(d["summary"]["max_points"], 5070602400912933368585508618241)
        self.assertEqual(d["summary"]["orbits_with_27_f2251799813685248_lines"],
                         [66912, 67195])


class F4503599627370496BaseChangeTests(unittest.TestCase):
    """F4503599627370496 base change: 7 Frobenius classes = F16 group, F4 closure 25 (K2995)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f4503599627370496_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f4503599627370496_frobenius_classes"]["n"], 7)
        self.assertTrue(d["partition_equals_f17592186044416"])
        self.assertEqual(d["isomorphism_closure"]["n_components"], 25)
        self.assertEqual(d["bounds_f4503599627370496_classes"]["lower"], 7)
        self.assertEqual(d["bounds_f4503599627370496_classes"]["upper"], 25)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 20282409603651661416747996545025)
        self.assertEqual(d["summary"]["max_points"], 20282409603651701949144642879489)
        self.assertEqual(d["summary"]["orbits_with_27_f4503599627370496_lines"],
                         [66880, 66881, 66882, 66891, 67920])


class F9007199254740992BaseChangeTests(unittest.TestCase):
    """F9007199254740992 base change: 18 Frobenius classes, same as F128 (K2996)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f9007199254740992_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f9007199254740992_frobenius_classes"]["n"], 18)
        self.assertTrue(d["partition_equals_f128"])
        self.assertEqual(d["bounds_f9007199254740992_classes"]["lower"], 18)
        self.assertEqual(d["bounds_f9007199254740992_classes"]["upper"], 36)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 81129638414606663681390495662081)
        self.assertEqual(d["summary"]["max_points"], 81129638414606726731785278849025)
        self.assertEqual(d["summary"]["n_orbits_with_27_f9007199254740992_lines"], 0)


class F18014398509481984BaseChangeTests(unittest.TestCase):
    """F18014398509481984 base change: 5 Frobenius classes = F262144 partition, closure 21 (K2996)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f18014398509481984_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f18014398509481984_frobenius_classes"]["n"], 5)
        self.assertTrue(d["partition_equals_f262144"])
        self.assertEqual(d["isomorphism_closure"]["n_components"], 21)
        self.assertEqual(d["bounds_f18014398509481984_classes"]["lower"], 5)
        self.assertEqual(d["bounds_f18014398509481984_classes"]["upper"], 21)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 324518553658426708768757511094273)
        self.assertEqual(d["summary"]["max_points"], 324518553658426852883945586950145)
        self.assertEqual(d["summary"]["n_orbits_with_27_f18014398509481984_lines"], 17)


class F36028797018963968BaseChangeTests(unittest.TestCase):
    """F36028797018963968 base change: 17 Frobenius classes = F34359738368, F32 closure 35 (K2997)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f36028797018963968_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f36028797018963968_frobenius_classes"]["n"], 17)
        self.assertTrue(d["partition_equals_f34359738368"])
        self.assertEqual(d["isomorphism_closure"]["n_components"], 35)
        self.assertEqual(d["bounds_f36028797018963968_classes"]["lower"], 17)
        self.assertEqual(d["bounds_f36028797018963968_classes"]["upper"], 35)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 1298074214633706835075030044377089)
        self.assertEqual(d["summary"]["max_points"], 1298074214633707159334203215052801)
        self.assertEqual(d["summary"]["orbits_with_27_f36028797018963968_lines"],
                         [69936, 73248])


class F72057594037927936BaseChangeTests(unittest.TestCase):
    """F72057594037927936 base change: 6 Frobenius classes = F4294967296, closure 22 (K2997)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f72057594037927936_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f72057594037927936_frobenius_classes"]["n"], 6)
        self.assertTrue(d["partition_equals_f4294967296"])
        self.assertEqual(d["isomorphism_closure"]["n_components"], 22)
        self.assertEqual(d["bounds_f72057594037927936_classes"]["lower"], 6)
        self.assertEqual(d["bounds_f72057594037927936_classes"]["upper"], 22)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 5192296858534827484415308253364225)
        self.assertEqual(d["summary"]["max_points"], 5192296858534828132933654594715649)
        self.assertEqual(d["summary"]["orbits_with_27_f72057594037927936_lines"],
                         [66880, 66881, 66882, 66891, 66904, 67920, 67928,
                          68105, 68109, 70192, 78091])


class F144115188075855872BaseChangeTests(unittest.TestCase):
    """F144115188075855872 base change: 12 Frobenius classes = F2097152, F8 closure 30 (K2998)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f144115188075855872_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f144115188075855872_frobenius_classes"]["n"], 12)
        self.assertTrue(d["partition_equals_f2097152"])
        self.assertEqual(d["isomorphism_closure"]["n_components"], 30)
        self.assertEqual(d["bounds_f144115188075855872_classes"]["lower"], 12)
        self.assertEqual(d["bounds_f144115188075855872_classes"]["upper"], 30)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 20769187434139310225891609165168641)
        self.assertEqual(d["summary"]["max_points"], 20769187434139311522928301847871489)
        self.assertEqual(d["summary"]["orbits_with_27_f144115188075855872_lines"],
                         [66912, 67195])


class F288230376151711744BaseChangeTests(unittest.TestCase):
    """F288230376151711744 base change: 10 Frobenius classes = F16384, F4 closure 25 (K2998)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f288230376151711744_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f288230376151711744_frobenius_classes"]["n"], 10)
        self.assertTrue(d["partition_equals_f16384"])
        self.assertEqual(d["isomorphism_closure"]["n_components"], 25)
        self.assertEqual(d["bounds_f288230376151711744_classes"]["lower"], 10)
        self.assertEqual(d["bounds_f288230376151711744_classes"]["upper"], 25)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 83076749736557241480027188964098049)
        self.assertEqual(d["summary"]["max_points"], 83076749736557244074100574329503745)
        self.assertEqual(d["summary"]["orbits_with_27_f288230376151711744_lines"],
                         [66880, 66881])


class F576460752303423488BaseChangeTests(unittest.TestCase):
    """F576460752303423488 base change: 18 Frobenius classes, same as F128 (K2999)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f576460752303423488_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f576460752303423488_frobenius_classes"]["n"], 18)
        self.assertTrue(d["partition_equals_f128"])
        self.assertEqual(d["bounds_f576460752303423488_classes"]["lower"], 18)
        self.assertEqual(d["bounds_f576460752303423488_classes"]["upper"], 36)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 332306998946228967073030260463239169)
        self.assertEqual(d["summary"]["max_points"], 332306998946228971108255526587203585)
        self.assertEqual(d["summary"]["n_orbits_with_27_f576460752303423488_lines"], 0)


class F1152921504606846976BaseChangeTests(unittest.TestCase):
    """F1152921504606846976 base change: 3 Frobenius classes, closure 18 (K2999)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f1152921504606846976_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f1152921504606846976_frobenius_classes"]["n"], 3)
        self.assertEqual(d["f1152921504606846976_frobenius_classes"]["sizes"],
                         {"C1": 28, "C3": 6, "C11": 2})
        self.assertEqual(d["isomorphism_closure"]["n_components"], 18)
        self.assertEqual(d["bounds_f1152921504606846976_classes"]["lower"], 3)
        self.assertEqual(d["bounds_f1152921504606846976_classes"]["upper"], 18)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 1329227995784915870597964051066650625)
        self.assertEqual(d["summary"]["max_points"], 1329227995784915880974257592528273409)
        self.assertEqual(d["summary"]["n_orbits_with_27_f1152921504606846976_lines"], 28)


class AutPropagationTests(unittest.TestCase):
    """Aut propagation across the 60-field tower (K3000)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "aut_propagation.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_even_odd(self):
        d = self.d
        self.assertEqual(d["n_fields"], 60)
        self.assertEqual(d["n_even_degree_fields"], 30)
        self.assertEqual(d["n_odd_degree_fields"], 30)
        self.assertEqual(d["aut_geometric_order"], 25920)
        self.assertEqual(d["aut_f2_order"], 720)
        self.assertTrue(all(d["checks"].values()))
        even = [x for x in d["rows"] if x["f4_subfield"]]
        odd = [x for x in d["rows"] if not x["f4_subfield"]]
        self.assertEqual(len(even), 30)
        self.assertTrue(all(x["aut_exact_predicted"] == 25920 for x in even))
        self.assertTrue(all(x["aut_lower"] == 720 and x["aut_upper"] == 25920
                            for x in odd))
        self.assertTrue(all(x["aut_exact_predicted"] == 720 for x in odd))

    def test_computed_values(self):
        d = self.d
        self.assertEqual(d["computed_aut_by_degree"],
                         {"1": 720, "2": 25920, "3": 720, "4": 25920,
                          "5": 720, "6": 25920})
        self.assertEqual(d["rows"][0]["aut_observed"], 720)
        self.assertEqual(d["rows"][1]["aut_observed"], 25920)


class F2305843009213693952BaseChangeTests(unittest.TestCase):
    """F2305843009213693952 base change: 18 Frobenius classes, same as F128 (K3001)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f2305843009213693952_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f2305843009213693952_frobenius_classes"]["n"], 18)
        self.assertTrue(d["partition_equals_f128"])
        self.assertEqual(d["bounds_f2305843009213693952_classes"]["lower"], 18)
        self.assertEqual(d["bounds_f2305843009213693952_classes"]["upper"], 36)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 5316911983139663487003542222693990401)
        self.assertEqual(d["summary"]["max_points"], 5316911983139663503144443287189848065)
        self.assertEqual(d["summary"]["n_orbits_with_27_f2305843009213693952_lines"], 0)


class F4611686018427387904BaseChangeTests(unittest.TestCase):
    """F4611686018427387904 base change: 10 Frobenius classes = F16384, F4 closure 25 (K3001)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f4611686018427387904_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f4611686018427387904_frobenius_classes"]["n"], 10)
        self.assertTrue(d["partition_equals_f16384"])
        self.assertEqual(d["isomorphism_closure"]["n_components"], 25)
        self.assertEqual(d["bounds_f4611686018427387904_classes"]["lower"], 10)
        self.assertEqual(d["bounds_f4611686018427387904_classes"]["upper"], 25)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 21267647932558653957237540927630737409)
        self.assertEqual(d["summary"]["max_points"], 21267647932558653998742715093477228545)
        self.assertEqual(d["summary"]["orbits_with_27_f4611686018427387904_lines"],
                         [66880, 66881])


class F9223372036854775808BaseChangeTests(unittest.TestCase):
    """F9223372036854775808 base change: 11 Frobenius classes, closure 30 (K3002)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f9223372036854775808_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f9223372036854775808_frobenius_classes"]["n"], 11)
        self.assertEqual(d["f9223372036854775808_frobenius_classes"]["sizes"],
                         {"C1": 4, "C2": 2, "C3": 4, "C4": 4, "C15": 2,
                          "C16": 4, "C17": 3, "C18": 2, "C19": 3, "C20": 6,
                          "C25": 2})
        self.assertEqual(d["isomorphism_closure"]["n_components"], 30)
        self.assertEqual(d["bounds_f9223372036854775808_classes"]["lower"], 11)
        self.assertEqual(d["bounds_f9223372036854775808_classes"]["upper"], 30)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 85070591730234615856620279821087277057)
        self.assertEqual(d["summary"]["max_points"], 85070591730234615930407256115925483521)
        self.assertEqual(d["summary"]["orbits_with_27_f9223372036854775808_lines"],
                         [66912, 67195, 70193, 72226])


class F18446744073709551616BaseChangeTests(unittest.TestCase):
    """F18446744073709551616 base change: 6 Frobenius classes = F4294967296, closure 22 (K3002)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "f18446744073709551616_base_change_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_partition(self):
        d = self.d
        self.assertEqual(d["f18446744073709551616_frobenius_classes"]["n"], 6)
        self.assertTrue(d["partition_equals_f4294967296"])
        self.assertEqual(d["isomorphism_closure"]["n_components"], 22)
        self.assertEqual(d["bounds_f18446744073709551616_classes"]["lower"], 6)
        self.assertEqual(d["bounds_f18446744073709551616_classes"]["upper"], 22)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["summary"]["min_points"], 340282366920938463426481119284349108225)
        self.assertEqual(d["summary"]["max_points"], 340282366920938463592501815947735072769)
        self.assertEqual(d["summary"]["n_orbits_with_27_f18446744073709551616_lines"], 11)


class TowerPeriodicityTests(unittest.TestCase):
    """gcd(d,360) controls the Frobenius class map (K3003)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "tower_periodicity.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_gcd_dependence(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["lcm_orders"], 360)
        self.assertEqual(d["n_divisors_of_360"], 24)
        self.assertEqual(d["n_distinct_class_maps_over_1_360"], 24)
        self.assertEqual(d["n_distinct_class_maps_over_1_64"], 19)

    def test_groups_and_identity(self):
        d = self.d
        self.assertEqual(d["n_gcd_classes_over_1_64"], 19)
        self.assertEqual(d["n_same_partition_groups"], 11)
        self.assertEqual(d["n_singleton_partition_types"], 8)
        self.assertEqual(d["singleton_degrees"], [12, 15, 20, 30, 36, 40, 45, 60])
        self.assertEqual(len(d["identity_degrees"]), 17)
        self.assertEqual(d["identity_degrees"][0], 1)
        self.assertEqual(d["identity_degrees"][-1], 61)


class GcdMissingTypesTests(unittest.TestCase):
    """The five gcd(d,360) types missing from d=1..64 (K3004)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "gcd_missing_types.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_completeness(self):
        d = self.d
        self.assertEqual(d["gcd_types_completed"], [72, 90, 120, 180, 360])
        self.assertTrue(all(d["checks"].values()))
        self.assertTrue(d["checks"]["gcd64_and_missing_cover_24_divisors"])
        self.assertEqual([f["classes"]["n"] for f in d["fields"]],
                         [2, 4, 2, 2, 1])

    def test_fields(self):
        fs = {f["degree"]: f for f in self.d["fields"]}
        self.assertEqual(fs[72]["classes"]["sizes"], {"C1": 32, "C15": 4})
        self.assertEqual(fs[72]["bounds"], {"lower": 2, "upper": 19})
        self.assertEqual(fs[90]["classes"]["sizes"],
                         {"C1": 21, "C2": 5, "C3": 4, "C4": 6})
        self.assertEqual(fs[90]["bounds"], {"lower": 4, "upper": 20})
        self.assertEqual(fs[120]["classes"]["sizes"], {"C1": 34, "C11": 2})
        self.assertEqual(fs[180]["classes"]["sizes"], {"C1": 30, "C3": 6})
        self.assertEqual(fs[360]["classes"]["sizes"], {"C1": 36})
        self.assertEqual(fs[360]["bounds"], {"lower": 1, "upper": 18})
        self.assertEqual(fs[360]["n_27_line_orbits"], 36)


class RefinementPosetTests(unittest.TestCase):
    """Refinement poset of the 24 Frobenius partitions = divisor lattice of 360 (K3005)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "tower_refinement_poset.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_lattice(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["n_types"], 24)
        self.assertEqual(d["level_sizes"], [1, 3, 5, 6, 5, 3, 1])
        self.assertEqual(d["n_covers"], 46)
        self.assertEqual(len(d["refinement_matrix"]), 24)

    def test_blocks(self):
        d = self.d
        bc = d["block_count_by_d"]
        self.assertEqual(bc["1"], 18)
        self.assertEqual(bc["2"], 10)
        self.assertEqual(bc["3"], 12)
        self.assertEqual(bc["6"], 6)
        self.assertEqual(bc["90"], 4)
        self.assertEqual(bc["360"], 1)
        self.assertEqual(d["rank_by_d"]["360"], 6)


class GcdInvariantsTests(unittest.TestCase):
    """Invariants by gcd(d,360) type: blocks, n27, |Aut| (K3006)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "gcd_invariants_table.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_classification(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["n_types"], 24)
        self.assertEqual(d["n_even_types"], 18)
        self.assertEqual(d["n_odd_types"], 6)
        self.assertEqual(d["odd_gcd_types"], [1, 3, 5, 9, 15, 45])

    def test_rows(self):
        by_g = {r["gcd_type"]: r for r in self.d["rows"]}
        self.assertEqual(by_g[1]["n_blocks"], 18)
        self.assertEqual(by_g[1]["n27_C1_block_size"], 0)
        self.assertEqual(by_g[1]["aut_66880"], 720)
        self.assertEqual(by_g[2]["n_blocks"], 10)
        self.assertEqual(by_g[2]["n27_C1_block_size"], 2)
        self.assertEqual(by_g[2]["aut_66880"], 25920)
        self.assertEqual(by_g[72]["n27_C1_block_size"], 32)
        self.assertEqual(by_g[360]["n_blocks"], 1)
        self.assertEqual(by_g[360]["n27_C1_block_size"], 36)


class GcdMapMonoidTests(unittest.TestCase):
    """Composition monoid of the 24 Frobenius class maps (K3007)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "gcd_map_monoid.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_composition(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["n_maps"], 24)
        self.assertEqual(d["composition_rule"], "map_d o map_e = map_{gcd(d*e, 360)}")

    def test_structure(self):
        d = self.d
        self.assertEqual(d["identity"], [1])
        self.assertEqual(d["zero_constant_map"], [360])
        self.assertEqual(d["units"], [1])
        self.assertEqual(d["idempotents"], [1, 5, 8, 9, 40, 45, 72, 360])
        self.assertEqual(d["generators"], [2, 3, 5])
        self.assertEqual(d["generated_set_size"], 24)


class TowerAuditTests(unittest.TestCase):
    """Integrated audit of the tower / gcd-type structure package (K3008)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "tower_audit.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_cross_consistency(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertTrue(all(d["verify_flags"].values()))
        self.assertEqual(d["n_types"], 24)
        self.assertEqual(d["n_types_in_d1_64"], 19)
        self.assertEqual(d["n_covers"], 46)
        self.assertEqual(d["n_idempotents"], 8)

    def test_counts(self):
        d = self.d
        self.assertEqual(d["n_fields_tower"], 64)
        self.assertEqual(d["n_missing_fields"], 5)
        self.assertEqual(d["n_groups"], 11)
        self.assertEqual(d["n_singletons"], 8)
        self.assertEqual(d["core_checks_counts"],
                         {"tower_periodicity": 11, "gcd_missing_types": 6,
                          "tower_refinement_poset": 11,
                          "gcd_invariants_table": 9, "gcd_map_monoid": 8,
                          "aut_propagation": 12})


class GcdDependenceProbeTests(unittest.TestCase):
    """Probe: gcd-dependence = rationality for small groups (K3009)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "gcd_dependence_probe.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_criterion(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertTrue(d["W_E6_rational"])
        self.assertEqual(len(d["results"]), 23)

    def test_small_groups(self):
        by = {r["name"]: r for r in self.d["results"]}
        self.assertTrue(by["S6"]["rational"])
        self.assertFalse(by["A5"]["rational"])
        self.assertTrue(by["D3"]["rational"])
        self.assertTrue(by["D6"]["rational"])
        self.assertFalse(by["D5"]["rational"])
        self.assertTrue(by["W(B4)"]["rational"])
        self.assertTrue(by["W(D4)"]["rational"])


class CrystallographicRationalityTests(unittest.TestCase):
    """Rationality of larger Weyl groups F4, B5, B6, D5, D6 (K3010)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "crystallographic_rationality.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_results(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        r = d["results"]
        self.assertEqual(r["W(F4)"]["order"], 1152)
        self.assertEqual(r["W(F4)"]["n_classes"], 25)
        self.assertTrue(r["W(F4)"]["rational"])
        self.assertEqual(r["W(B6)"]["order"], 46080)
        self.assertEqual(r["W(D6)"]["order"], 23040)
        self.assertTrue(r["W(B6)"]["rational"])
        self.assertTrue(r["W(D6)"]["rational"])

    def test_open_and_h3(self):
        r = self.d["results"]
        self.assertFalse(r["W(H3)"]["rational"])
        self.assertTrue(r["W(E6)"]["rational"])
        self.assertIsNone(r["W(E7)"]["rational"])
        self.assertIsNone(r["W(E8)"]["rational"])
        self.assertIsNone(r["W(H4)"]["rational"])


class H4RationalityTests(unittest.TestCase):
    """W(H4) is non-rational: 14400 elements, 34 classes, exponent 30 (K3011)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "h4_rationality.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_group(self):
        d = self.d
        self.assertEqual(d["order"], 14400)
        self.assertEqual(d["n_roots"], 120)
        self.assertEqual(d["n_classes"], 34)
        self.assertEqual(d["exponent"], 30)
        self.assertTrue(all(d["checks"].values()))

    def test_non_rational(self):
        d = self.d
        self.assertFalse(d["rational"])
        ce = d["counterexample"]
        self.assertIsNotNone(ce)
        from math import gcd
        self.assertEqual(gcd(ce["m"], ce["order"]), 1)


class WeylE7RationalityTests(unittest.TestCase):
    """W(E7), W(B7), W(D7) rational; only W(E8) untested (K3012)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "weyl_e7_rationality.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_e7(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        e7 = d["W(E7)"]
        self.assertEqual(e7["order"], 2903040)
        self.assertEqual(e7["n_classes"], 60)
        self.assertEqual(e7["exponent"], 30)
        self.assertTrue(e7["rational"])

    def test_b7_d7_and_e8(self):
        d = self.d
        self.assertEqual(d["W(B7)"]["order"], 645120)
        self.assertEqual(d["W(B7)"]["n_classes"], 110)
        self.assertTrue(d["W(B7)"]["rational"])
        self.assertEqual(d["W(D7)"]["order"], 322560)
        self.assertEqual(d["W(D7)"]["n_classes"], 55)
        self.assertTrue(d["W(D7)"]["rational"])
        self.assertIsNone(d["W(E8)"]["rational"])


class RationalityOrdersAndE8Tests(unittest.TestCase):
    """Exponent terminology correction + W(E8) sampling probe (K3013)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "rationality_orders_check.json"),
                  encoding="utf-8") as fh:
            cls.oc = json.load(fh)
        with open(os.path.join(HERE, "output", "e8_sampling_probe.json"),
                  encoding="utf-8") as fh:
            cls.e8 = json.load(fh)

    def test_exponent_correction(self):
        d = self.oc
        self.assertTrue(all(d["checks"].values()))
        r = d["rows"]
        self.assertEqual(r["W(E7)"]["max_order"], 30)
        self.assertEqual(r["W(E7)"]["exponent_lcm"], 2520)
        self.assertEqual(r["W(E6)"]["exponent_lcm"], 360)
        self.assertEqual(r["W(H4)"]["exponent_lcm"], 60)
        self.assertEqual(r["W(F4)"]["exponent_lcm"], 24)
        self.assertEqual(r["W(B7)"]["exponent_lcm"], 840)

    def test_e8_sampling(self):
        d = self.e8
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["n_samples"], 100)
        self.assertIsNone(d["witness"])
        self.assertEqual(d["order"], 696729600)


class E8VacuityTests(unittest.TestCase):
    """Char-poly sampling for W(E8) is vacuous: retract K3013 evidence (K3014)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "e8_invariant_vacuity.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_a5_demo(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["A5_charpoly_check"]["elements"], 60)
        self.assertEqual(d["A5_charpoly_check"]["coprime_pairs_checked"], 152)
        self.assertEqual(d["A5_charpoly_check"]["mismatches"], 0)

    def test_retraction(self):
        d = self.d
        self.assertIsNone(d["E8_probe"]["witness"])
        self.assertIn("no evidence", d["retraction"])


class GcdLineInvariantsTests(unittest.TestCase):
    """F_q-rational line count is a gcd(d,360)-type invariant (K3015)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "gcd_line_invariants.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_formula(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["n_fields_checked"], 67)
        self.assertEqual(d["n_rows_checked"], 2412)
        self.assertEqual(d["mismatches"], 0)

    def test_histograms(self):
        h = self.d["line_count_histogram_by_gcd"]
        self.assertEqual(len(h), 24)
        self.assertEqual(h["1"], {"0": 14, "1": 11, "2": 2, "3": 5, "5": 2,
                                  "9": 1, "15": 1})
        self.assertEqual(h["2"], {"0": 12, "1": 2, "2": 4, "3": 6, "7": 3,
                                  "9": 7, "27": 2})
        self.assertEqual(h["360"], {"27": 36})


class GcdClassFunctionTableTests(unittest.TestCase):
    """All W(E6) class functions are gcd-type invariants; trace histograms (K3016)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "gcd_class_function_table.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_counts(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["n_fields_checked"], 63)
        self.assertEqual(d["n_rows_checked"], 2268)
        self.assertEqual(d["trace_mismatches"], 0)
        self.assertEqual(d["point_formula_mismatches"], 0)

    def test_trace_histograms(self):
        h = self.d["t_histogram_by_gcd"]
        self.assertEqual(len(h), 24)
        self.assertEqual(h["1"], {"-2": 1, "-1": 3, "0": 8, "1": 11,
                                  "2": 9, "3": 2, "4": 1, "5": 1})
        self.assertEqual(h["2"], {"-2": 2, "0": 2, "1": 6, "2": 8, "3": 9,
                                  "4": 7, "7": 2})
        self.assertEqual(h["360"], {"7": 36})


class H4GcdFailureTests(unittest.TestCase):
    """Non-rational W(H4): gcd-type dependence fails (K3017)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "h4_gcd_failure.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_failure_counts(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["n_elements"], 14400)
        self.assertEqual(d["n_classes"], 34)
        self.assertEqual(d["n_distinct_signatures"], 18)
        self.assertEqual(d["tau_60"], 12)
        self.assertEqual(d["n_failure_d"], 48)

    def test_pair_1_7(self):
        d = self.d
        self.assertEqual(d["first_pair_same_gcd_diff_signature"], [1, 7, 1])
        self.assertIn(7, d["d_with_gcd60_dependence_failure"])


class GcdSignatureStatisticsTests(unittest.TestCase):
    """gcd-type signature statistics across small groups (K3018)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "gcd_signature_statistics.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_rational(self):
        g = self.d["groups"]
        self.assertTrue(all(self.d["checks"].values()))
        self.assertTrue(g["S6"]["gcd_type_holds"])
        self.assertEqual(g["S6"]["n_distinct_signatures"], 12)
        self.assertEqual(g["W(B4)"]["n_distinct_signatures"], 8)
        self.assertTrue(g["W(D4)"]["gcd_type_holds"])

    def test_nonrational(self):
        g = self.d["groups"]
        self.assertFalse(g["A5"]["gcd_type_holds"])
        self.assertEqual(g["A5"]["n_failing_d"], 12)
        self.assertEqual(g["A6"]["n_distinct_signatures"], 18)
        self.assertFalse(g["D5"]["gcd_type_holds"])
        self.assertEqual(g["W(H3)"]["n_failing_d"], 12)


class E8LiteratureTests(unittest.TestCase):
    """Literature resolution of W(E8) rationality (K3019)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "e8_literature_resolution.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_crystallographic_consistency(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(len(d["crystallographic_tested"]), 10)
        self.assertTrue(all(d["crystallographic_tested"].values()))
        self.assertEqual(len(d["noncrystallographic_tested"]), 3)
        self.assertTrue(all(v is False for v in d["noncrystallographic_tested"].values()))

    def test_e8_resolution(self):
        d = self.d
        self.assertTrue(d["E8"]["resolved"].startswith("rational"))
        self.assertEqual(len(d["sources"]), 2)
        self.assertIn("crystallographic", d["caveat"])


class TwistCountsTests(unittest.TestCase):
    """F_q-isomorphism classes per Frobenius class for q=2..64 (K3020)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "twist_counts.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_sums(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["n_frobenius_classes"],
                         {"2": 18, "4": 10, "8": 12, "16": 7, "32": 17, "64": 6})
        self.assertEqual(d["n_iso_classes_expected"],
                         {"2": 36, "4": 25, "8": 30, "16": 22, "32": 35, "64": 21})

    def test_distributions(self):
        dist = self.d["distribution"]
        self.assertEqual(dist["2"], {"1": 7, "2": 8, "3": 1, "4": 1, "6": 1})
        self.assertEqual(dist["64"], {"2": 1, "3": 2, "4": 2, "5": 1})


class MassFormulaQ2Tests(unittest.TestCase):
    """Mass formula at q=2 on all 18 represented W(E6) classes (K3021)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "mass_formula_q2.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_formula(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["total_mass"], "16")
        self.assertEqual(d["total_forms"], 322560)
        self.assertEqual(d["sum_size_times_P_at_2"], 829440)
        self.assertEqual(len(d["rows"]), 18)

    def test_examples(self):
        r = self.d["rows"]
        self.assertEqual(r["C16"]["mass"], "1/720")
        self.assertEqual(r["C16"]["forms_from_mass"], "28")
        self.assertEqual(r["C13"]["mass"], "9/4")
        self.assertEqual(r["C24"]["mass"], "7/6")


class TraceCharacterTests(unittest.TestCase):
    """Character orthogonality: t = 1 + reflection character (K3022)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "trace_character_check.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_orthogonality(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["sum_absC_t"], 51840)
        self.assertEqual(d["sum_absC_t2"], 103680)
        self.assertEqual(d["inner_t_1"], "1")
        self.assertEqual(d["inner_t_t"], "2")
        self.assertEqual(d["inner_chi_chi"], "1")

    def test_reflection(self):
        d = self.d
        self.assertEqual(d["chi_degree"], 6)
        self.assertEqual(d["reflection_class"], "C16")
        self.assertEqual(d["chi_on_reflection"], 4)


class TracePowerCharacterTests(unittest.TestCase):
    """t_prefix = trace(g^k); chi_k norms and Frobenius-Schur indicator (K3023)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "trace_power_character_check.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_semantics(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["t_prefix_semantics"], {"2": True, "3": True, "4": True})

    def test_inner_products(self):
        d = self.d
        self.assertEqual(d["norms"], {"1": "1", "2": "3", "3": "4", "4": "8"})
        self.assertEqual(d["inner_chi1_chi2"], "0")
        self.assertEqual(d["frobenius_schur_nu"], "1")


class TracePowerGramTests(unittest.TestCase):
    """Gram matrix of chi_k(g)=chi_refl(g^k), k=1..4 (K3024)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "trace_power_gram.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_gram(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["gram_chi_1_to_4"],
                         [[1, 0, 0, 1], [0, 3, 1, 2], [0, 1, 4, 0], [1, 2, 0, 8]])
        self.assertEqual(d["inner_chi_i_trivial"], [0, 1, 0, 1])


class LinePermCharacterTests(unittest.TestCase):
    """27-line permutation character pi = 1 + chi_6 + chi_20 (K3025)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "line_perm_character_check.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_inner_products(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        ip = d["inner_products"]
        self.assertEqual(ip["pi_1"], "1")
        self.assertEqual(ip["pi_pi"], "3")
        self.assertEqual(ip["pi_chi6"], "1")
        self.assertEqual(ip["pi_chi20"], "1")
        self.assertEqual(ip["chi6_chi20"], "0")
        self.assertEqual(ip["chi20_chi20"], "1")

    def test_degrees(self):
        d = self.d
        self.assertEqual(d["chi20_value_set"], [-2, -1, 0, 1, 2, 4, 5, 10, 20])


class SixersPermCharacterTests(unittest.TestCase):
    """sixers_fixed is a transitive permutation character of degree 72 (K3026)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "sixers_perm_character_check.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_permchar(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        ip = d["inner_products"]
        self.assertEqual(ip["f_1"], "1")
        self.assertEqual(ip["f_f"], "5")
        self.assertEqual(ip["f_pi"], "3")
        self.assertEqual(d["f_values"][0], 72)

    def test_rho(self):
        d = self.d
        self.assertEqual(d["rho_degree"], 45)
        self.assertEqual(d["inner_products"]["rho_rho"], "2")
        self.assertEqual(d["inner_products"]["f_chi6"], "1")
        self.assertEqual(d["inner_products"]["f_chi20"], "1")


class AutOrderCensusTests(unittest.TestCase):
    """Aut_F2 order census of the 36 F2-isomorphism classes (K3027)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "aut_order_census.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_distribution(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["aut_order_distribution_orbits"],
                         {"1": 9, "2": 10, "4": 4, "5": 1, "6": 2, "12": 2,
                          "16": 1, "18": 2, "24": 2, "48": 2, "720": 1})
        self.assertEqual(d["rigid_forms"], 181440)
        self.assertEqual(d["total_forms"], 322560)

    def test_forms_by_aut(self):
        d = self.d
        self.assertEqual(d["forms_by_aut_order"]["720"], 28)
        self.assertEqual(d["forms_by_aut_order"]["1"], 181440)
        self.assertEqual(d["total_mass"], "16")


class ClassFunctionInnerProductTableTests(unittest.TestCase):
    """9x9 inner-product table of known W(E6) class functions (K3028)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "class_function_inner_product_table.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_table(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(len(d["names"]), 9)
        self.assertEqual(d["gram"][0], [1, 1, 0, 1, 0, 1, 1, 0, 1])
        self.assertEqual(d["gram"][4], [0, 0, 0, 1, 1, 1, 1, 1, 1])
        self.assertEqual(d["gram"][5], [1, 2, 1, 3, 1, 5, 2, 2, 3])
        self.assertEqual(d["gram"][8], [1, 2, 1, 3, 1, 3, 2, 0, 8])

    def test_symmetric_integer(self):
        g = self.d["gram"]
        for i in range(9):
            for j in range(9):
                self.assertEqual(g[i][j], g[j][i])


class ChiVirtualCorrectionTests(unittest.TestCase):
    """chi_k (k>=2) are virtual class functions, not characters (K3029)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "chi_k_virtual_correction.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_obstruction(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["chi2_degree"], 6)
        self.assertEqual(d["inner_chi2_1"], "1")
        self.assertEqual(d["inner_chi2_chi20"], "1")
        self.assertEqual(d["obstruction"], "1 + 20 = 21 > 6")
        self.assertEqual(d["chi2_negative_classes"],
                         [["C4", -2], ["C11", -3], ["C12", -3], ["C24", -1]])

    def test_negative_values(self):
        d = self.d
        self.assertLess(min(d["chi2_values"]), 0)
        self.assertLess(min(d["chi3_values"]), 0)
        self.assertLess(min(d["chi4_values"]), 0)


class Chi2VirtualDecompositionTests(unittest.TestCase):
    """chi_2 = 1 + chi_20 - psi_15, psi_15 irreducible degree 15 (K3030)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "chi2_virtual_decomposition.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_psi15(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["psi15_degree"], 15)
        self.assertEqual(d["psi15_values"][0], 15)
        self.assertEqual(d["norm1_search"]["degrees"], [1, 6, 15, 20])
        self.assertEqual(d["norm1_search"]["n_distinct_functions"], 4)

    def test_expression(self):
        d = self.d
        self.assertEqual(d["norm1_search"]["by_degree"]["15"]["example"],
                         {"1": 1, "chi20": 1, "chi2": -1})


class AbcdCoefficientsCharactersTests(unittest.TestCase):
    """abcd coefficients of P_C(q) give chi_15a, chi_81, chi_30 (K3034)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "abcd_coefficients_characters.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_new_irreducibles(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["chi15a_values"][0], 15)
        self.assertEqual(d["chi81_values"][0], 81)
        self.assertEqual(d["chi30_values"][0], 30)

    def test_sixers_and_search(self):
        d = self.d
        self.assertEqual(d["sixers_decomposition"],
                         "f = 1 + chi6 + chi15a + chi20 + chi30")
        self.assertEqual(d["norm1_search"]["degrees"], [1, 6, 15, 20, 30, 81])
        self.assertEqual(d["norm1_search"]["n_functions"], 7)


class Norm1FullSearchTests(unittest.TestCase):
    """Exhaustive {-1,0,1}^13 norm-1 search over 13 known class functions (K3032)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "norm1_full_search.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_counts(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["n_combinations"], 1594323)
        self.assertEqual(d["n_hits"], 38)
        self.assertEqual(d["n_distinct_functions"], 7)
        self.assertEqual(d["degrees"], [1, 6, 15, 20, 30, 81])


class InvolutionDegreeConstraintTests(unittest.TestCase):
    """Constraints on remaining W(E6) character degrees from the involution count (K3033)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "involution_degree_constraint.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_involutions(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["n_involutions"], 892)
        self.assertEqual(d["involution_class_sizes"],
                         {"C2": 270, "C3": 45, "C16": 36, "C17": 540})
        self.assertEqual(d["known_sum"], 168)
        self.assertEqual(d["known_sumsq"], 8348)

    def test_remaining(self):
        d = self.d
        self.assertEqual(d["n_remaining_irreducibles"], 18)
        self.assertEqual(d["remaining_sum"], 724)
        self.assertEqual(d["remaining_sumsq"], 43492)


class SignCharacterAndTwistsTests(unittest.TestCase):
    """Sign character from eigenvalue multiplicities; sign twists give 7 new irreducibles (K3035)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "sign_character_and_twists.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_sign(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["sign_minus_classes"],
                         ["C16", "C17", "C18", "C19", "C20",
                          "C21", "C22", "C23", "C24", "C25"])
        self.assertEqual(d["sign_minus_size_sum"], 25920)

    def test_twists(self):
        d = self.d
        self.assertTrue(all(v == "new" for v in d["known_twists"].values()))
        self.assertEqual(d["n_identified_irreducibles"], 14)
        self.assertEqual(d["remaining"], {"count": 11, "sum": 556, "sumsq": 35144})


class W_E6CharacterTableTests(unittest.TestCase):
    """Complete W(E6) character table by character-ring closure (K3036)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "w_e6_character_table.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_degrees(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["n_irreducibles"], 25)
        self.assertEqual(d["degrees"],
                         [1, 1, 6, 6, 10, 15, 15, 15, 15, 20, 20, 20,
                          24, 24, 30, 30, 60, 60, 60, 64, 64, 80, 81, 81, 90])
        self.assertEqual(sum(d["degrees"]), 892)
        self.assertEqual(sum(x * x for x in d["degrees"]), 51840)

    def test_table(self):
        d = self.d
        self.assertEqual(len(d["character_values"]), 25)
        self.assertTrue(all(len(v) == 25 for v in d["character_values"]))
        self.assertEqual(d["iterations_new_degrees"],
                         [[60, 60, 64, 64], [20, 24, 24, 60, 80, 90], [10]])


class CharacterTableVerificationTests(unittest.TestCase):
    """Orthogonality, FS indicators and sign-twist pairing of the W(E6) table (K3037)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "character_table_verification.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_orthogonality_fs(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertTrue(d["row_orthonormal"])
        self.assertTrue(d["column_orthogonality"])
        self.assertEqual(d["fs_indicators"], ["1"] * 25)

    def test_sign_twist(self):
        d = self.d
        self.assertEqual(d["sign_twist_fixed_degrees"], [10, 20, 60, 80, 90])
        self.assertEqual(d["sign_twist_fixed_indices"], [4, 9, 18, 21, 24])
        self.assertEqual(d["sign_twist_pairs"][0], [1])


class ClassMultiplicationCoefficientsTests(unittest.TestCase):
    """Class multiplication coefficients from the full character table (K3038)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "class_multiplication_coefficients.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_counts(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(len(d["N_flat_ijk"]), 15625)
        self.assertTrue(d["checks"]["sum_rule"])
        self.assertTrue(d["checks"]["symmetric_in_i_j"])

    def test_examples(self):
        d = self.d
        self.assertEqual(d["selected"]["N_C16_C16_C1"], 36)
        self.assertEqual(d["selected"]["N_C16_C16_C1_size"], 36)
        self.assertTrue(d["checks"]["N_ii_identity_equals_class_size"])


class ZetaWeilPolynomialTests(unittest.TestCase):
    """Zeta functions and cyclotomic Weil polynomials of the 25 classes (K3054-K3057)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "zeta_weil_polynomials.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_all_checks_and_distinct_L(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["n_distinct_L"], 25)
        self.assertEqual(d["cyclotomic_lcm_all"], 360)
        self.assertEqual(d["cyclotomic_indices_used"], [1, 2, 3, 4, 5, 6, 8, 9, 12])
        self.assertEqual(d["reflection_row_index"], 3)
        self.assertTrue(all(c["self_reciprocal"] for c in d["class_results"].values()))
        self.assertTrue(all(len(c["L_coeffs"]) == 8 for c in d["class_results"].values()))

    def test_isospectral_18_groups_and_sextuple(self):
        iso = d = self.d["isospectral"]
        self.assertEqual(iso["n_groups"], 18)
        self.assertEqual(iso["multiplicity_histogram"],
                         {"1": 7, "2": 8, "3": 1, "4": 1, "6": 1})
        self.assertEqual(iso["twist_counts_q2"],
                         {"1": 7, "2": 8, "3": 1, "4": 1, "6": 1})
        sext = [g for g in iso["groups"] if g["class"] == "C20"]
        self.assertEqual(len(sext), 1)
        self.assertEqual(sext[0]["n_forms"], 6)
        self.assertEqual(sext[0]["reps"], [66904, 67928, 68105, 68109, 70192, 78091])

    def test_minimal_prefix_and_collision(self):
        mp = self.d["minimal_prefix"]
        self.assertEqual(mp["first_separating_k_25_classes"], 4)
        self.assertEqual(mp["first_separating_k_18_f2_classes"], 3)
        self.assertEqual(mp["collisions_at_k3_on_25"], [["C20", "C5"]])
        self.assertEqual(self.d["class_results"]["C5"]["trace_word"][:4], [1, 3, 1, 7])
        self.assertEqual(self.d["class_results"]["C20"]["trace_word"][:4], [1, 3, 1, -1])

    def test_tower_verification_counts(self):
        tv = self.d["tower_verification"]
        self.assertEqual((tv["n_fields"], tv["n_rows"]), (69, 2484))
        self.assertEqual((tv["n_direct_fields"], tv["n_direct_rows"]), (8, 288))
        self.assertEqual((tv["n_formula_only_fields"], tv["n_formula_only_rows"]),
                         (61, 2196))
        self.assertEqual(tv["direct_mismatches"], 0)
        self.assertEqual(tv["formula_only_mismatches"], 0)
        self.assertEqual(self.d["point_count_reconstruction"]["mismatches"], [])
        self.assertEqual(self.d["n27_check"]["mismatches"], [])
        self.assertEqual(len(self.d["mass_extension"]["rows"]), 9)
        self.assertEqual(self.d["mass_extension"]["rows"][0]["total_forms"], 322560)


class ZetaBaseChangeCollisionTests(unittest.TestCase):
    """Base-change collision table of zeta types (K3058)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "zeta_base_change_collisions.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_checks_and_images(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["n_gcd_types"], 24)
        by = {r["gcd_type"]: r for r in d["rows"]}
        self.assertEqual(by[1]["n_images_25_classes"], 25)
        self.assertEqual(by[2]["n_images_25_classes"], 11)
        self.assertEqual(by[2]["n_images_18_f2_classes"], 10)
        self.assertEqual(by[4]["n_images_25_classes"], 7)
        self.assertEqual(by[360]["n_images_25_classes"], 1)
        self.assertTrue(d["refinement_under_divisibility_ok"])
        self.assertTrue(d["tower_nfrob_equals_predicted_zeta_types"])
        self.assertEqual(len(d["tower_fields"]), 69)

    def test_first_merge_histograms(self):
        d = self.d
        self.assertEqual(sum(d["first_merge_degree_25_classes"].values()), 300)
        self.assertEqual(sum(d["first_merge_degree_18_f2_classes"].values()), 153)
        self.assertEqual(sum(d["first_merge_degree_36_f2_forms"].values()), 630)
        self.assertEqual(d["first_merge_degree_36_f2_forms"]["1"], 32)
        self.assertEqual(d["n_pairs_36_already_isospectral_at_q2"], 32)
        self.assertEqual(d["first_merge_degree_25_classes"]["12"], 69)
        self.assertEqual(d["first_merge_degree_25_classes"]["90"], 1)


class ZetaTraceMomentTests(unittest.TestCase):
    """Frobenius-trace moments over all smooth cubic surfaces over F_q (K3059)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "zeta_trace_moments.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_haar_moments_and_coefficients(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        mu = [d["haar_moments_mu"][str(k)] for k in range(11)]
        self.assertEqual(mu, [1, 1, 2, 4, 10, 27, 83, 281, 1059, 4400, 20114])
        self.assertEqual(d["correction_coefficients"]["2"],
                         {"c1": 0, "c2": 0, "c3": -1, "c4": 0})
        self.assertEqual(d["correction_coefficients"]["3"],
                         {"c1": 0, "c2": 0, "c3": -3, "c4": 1})
        self.assertEqual(d["correction_coefficients"]["10"],
                         {"c1": -114115, "c2": 497892, "c3": -1039991,
                          "c4": 817915})

    def test_closed_forms_and_identity(self):
        d = self.d
        self.assertEqual(d["mismatches"], [])
        self.assertEqual(d["n_q_values"], 24)
        self.assertEqual(d["closed_forms"]["k1"], "M_1(q) = 1")
        self.assertEqual(d["closed_forms"]["k2"], "M_2(q) = 2 - q^-3")
        self.assertTrue(d["checks"]["q2_direct_orbit_weighted_matches"])


class SchemeZetaTests(unittest.TestCase):
    """Zeta functions of the 27-line, 72-sixer and 45-tritangent schemes (K3062-K3063)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "scheme_zeta_functions.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_distinct_and_collisions(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(len(d["rows"]), 25)
        self.assertEqual(d["distinct_zeta_types"], {"27": 20, "72": 25, "45": 24})
        self.assertEqual(d["combined_distinct"], 25)
        self.assertEqual(d["collisions"]["72"], [])
        self.assertEqual(d["collisions"]["45"], [["C18", "C19"]])
        self.assertEqual(d["collisions"]["27"],
                         [["C10", "C12", "C23"], ["C11", "C9"],
                          ["C17", "C3"], ["C19", "C5"]])

    def test_character_decompositions(self):
        dec = self.d["character_decompositions"]
        self.assertEqual(dec["27"], [
            {"row": 1, "degree": 1, "multiplicity": 1},
            {"row": 3, "degree": 6, "multiplicity": 1},
            {"row": 11, "degree": 20, "multiplicity": 1}])
        self.assertEqual(dec["72"], [
            {"row": 1, "degree": 1, "multiplicity": 1},
            {"row": 3, "degree": 6, "multiplicity": 1},
            {"row": 8, "degree": 15, "multiplicity": 1},
            {"row": 11, "degree": 20, "multiplicity": 1},
            {"row": 15, "degree": 30, "multiplicity": 1}])
        self.assertEqual(dec["45"], [
            {"row": 1, "degree": 1, "multiplicity": 1},
            {"row": 11, "degree": 20, "multiplicity": 1},
            {"row": 13, "degree": 24, "multiplicity": 1}])

    def test_extension_point_counts_and_fixed(self):
        d = self.d
        ext = d["extension_character_checks"]
        self.assertEqual(ext["n_checked"], 132)
        self.assertEqual(ext["mismatches"], [])
        rows = d["rows"]
        self.assertEqual(sum(r["fixed_27"] * r["size"] for r in rows.values()), 51840)
        self.assertEqual(sum(r["fixed_72"] * r["size"] for r in rows.values()), 51840)
        self.assertEqual(sum(r["fixed_45"] * r["size"] for r in rows.values()), 51840)

    def test_refinement_and_retained_collisions(self):
        d = self.d
        self.assertTrue(all(r["split_by_72"] and r["split_by_45"]
                            for r in d["refinement_of_27_collisions"]))
        self.assertEqual(d["pair_distinct"],
                         {"27+72": 25, "27+45": 25, "72+45": 25})
        self.assertEqual(d["rows"]["C18"]["cycle_type_45"],
                         d["rows"]["C19"]["cycle_type_45"])
        self.assertNotEqual(d["rows"]["C18"]["cycle_type_72"],
                            d["rows"]["C19"]["cycle_type_72"])


class RootDoubleSixTests(unittest.TestCase):
    """E6 roots, double sixes and W(E6)-set isomorphisms (K3064)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "root_double_six_zeta.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_cycle_type_identifications(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(len(d["rows"]), 25)
        for c in d["rows"]:
            self.assertEqual(d["rows"][c]["cycle_type_72_roots"],
                             d["rows"][c]["cycle_type_72_sixers"])
            self.assertEqual(d["rows"][c]["cycle_type_36_rootpairs"],
                             d["rows"][c]["cycle_type_36_doublesix"])
        self.assertTrue(d["checks"]["roots_72_cycle_type_equals_sixers_25"])
        self.assertTrue(d["checks"]["rootpairs_36_cycle_type_equals_doublesix_25"])

    def test_character_decompositions(self):
        d = self.d
        self.assertEqual(d["character_decompositions"]["pi36_doublesix"], [
            {"row": 1, "degree": 1, "multiplicity": 1},
            {"row": 8, "degree": 15, "multiplicity": 1},
            {"row": 11, "degree": 20, "multiplicity": 1}])
        self.assertEqual(len(d["character_decompositions"]["pi72_roots"]), 5)
        self.assertTrue(d["checks"]["pi72_equals_pi36_plus_chi6_plus_chi30"])

    def test_doublesix_collision_and_pair(self):
        d = self.d
        self.assertEqual(d["distinct_doublesix_zeta_types"], 24)
        self.assertEqual(d["doublesix_collisions"], [["C18", "C5"]])
        self.assertEqual(d["pair_36_45_distinct"], 25)
        self.assertEqual(d["pair_36_45_collisions"], [])

    def test_disjoint_profiles_and_burnside(self):
        d = self.d
        self.assertEqual(d["disjoint_sixer_pair_profiles"],
                         {"(2, 2, 2, 5, 5, 5)": 720,
                          "(5, 5, 5, 5, 5, 5)": 36})
        self.assertTrue(d["checks"]["root_fixed_weighted_51840"])
        self.assertTrue(d["checks"]["doublesix_fixed_weighted_51840"])


class ConfigPointStatisticsTests(unittest.TestCase):
    """Arithmetic statistics of configuration points over all F_q forms (K3065)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "config_point_statistics.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_means(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        sc = d["schemes"]
        self.assertEqual(sc["lines27"]["mean_coeffs"], ["1", "0", "0", "0", "0"])
        self.assertEqual(sc["tritangent45"]["mean_coeffs"], ["1", "0", "0", "0", "0"])
        self.assertEqual(sc["doublesix36"]["mean_coeffs"], ["1", "-1", "0", "0", "0"])
        self.assertEqual(sc["sixers72"]["mean_coeffs"], ["1", "-1", "0", "0", "1"])
        self.assertEqual(len(d["q_values_checked"]), 24)

    def test_second_moments_and_cross(self):
        sc = self.d["schemes"]
        self.assertEqual(sc["lines27"]["second_moment_coeffs"],
                         ["3", "-1", "1", "-2", "3"])
        self.assertEqual(sc["doublesix36"]["second_moment_coeffs"],
                         ["3", "-6", "4", "-1", "1"])
        self.assertEqual(sc["tritangent45"]["second_moment_coeffs"],
                         ["3", "-2", "4", "-4", "1"])
        self.assertEqual(sc["sixers72"]["second_moment_coeffs"],
                         ["5", "-10", "11", "-16", "23"])
        self.assertEqual(sc["sixers72"]["trace_cross_coeffs"],
                         ["2", "-2", "1", "-1", "3"])

    def test_verified_and_variance(self):
        d = self.d
        self.assertEqual(d["mismatches"], [])
        self.assertEqual(d["q2_mismatches"], [])
        self.assertTrue(d["checks"]["coefficient_formula_matches_direct_24q"])
        self.assertTrue(d["checks"]["variance_identity_direct"])
        self.assertEqual(d["variance_coeffs"]["sixers72"],
                         ["4", "-8", "10", "-16", "21", "2", "0", "0", "-1"])


class WeylRootSeparationTests(unittest.TestCase):
    """Signed / root-line cycle type vs reflection charpoly across Weyl groups (K3066)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "weyl_root_separation.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_group_orders_and_counts(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        by = {g["name"]: g for g in d["groups"]}
        self.assertEqual((by["B4"]["order"], by["B4"]["n_classes"]), (384, 20))
        self.assertEqual((by["B5"]["order"], by["B5"]["n_classes"]), (3840, 36))
        self.assertEqual((by["D4"]["order"], by["D4"]["n_classes"]), (192, 13))
        self.assertEqual((by["D5"]["order"], by["D5"]["n_classes"]), (1920, 18))
        self.assertEqual((by["B6"]["order"], by["B6"]["n_classes"]), (46080, 65))
        self.assertEqual((by["D6"]["order"], by["D6"]["n_classes"]), (23040, 37))
        self.assertTrue(d["E6_reference"]["both_separate_signed"])

    def test_distinct_counts(self):
        by = {g["name"]: g for g in self.d["groups"]}
        expected = {"A4": (7, 7, 7), "A5": (11, 11, 9), "B4": (14, 17, 12),
                    "B5": (24, 32, 18), "B6": (40, 56, 35), "D4": (9, 9, 5),
                    "D5": (16, 18, 14), "D6": (28, 32, 13)}
        for name, (cp, sg, ln) in expected.items():
            self.assertEqual(by[name]["n_distinct_charpoly"], cp)
            self.assertEqual(by[name]["n_distinct_signed_root_cycle_type"], sg)
            self.assertEqual(by[name]["n_distinct_line_root_cycle_type"], ln)

    def test_refinement_relations(self):
        by = {g["name"]: g for g in self.d["groups"]}
        for g in self.d["groups"]:
            self.assertTrue(g["signed_rootct_refines_charpoly"])
        self.assertTrue(by["D4"]["charpoly_refines_signed_rootct"])
        self.assertEqual(by["D4"]["n_distinct_signed_root_cycle_type"], 9)
        self.assertEqual(by["D4"]["n_distinct_line_root_cycle_type"], 5)
        self.assertEqual(by["D4"]["charpoly_collision_group_sizes"], [3, 3])
        self.assertEqual(by["D4"]["signed_rootct_collision_group_sizes"], [3, 3])
        self.assertEqual(by["D4"]["line_rootct_collision_group_sizes"], [5, 3, 2, 2])
        for name in ("A5", "B4", "B5", "B6", "D4", "D5", "D6"):
            self.assertFalse(by[name]["line_rootct_refines_charpoly"])
        e6 = self.d["E6_reference"]
        self.assertTrue(e6["charpoly_refines_line_rootct"])
        self.assertFalse(e6["line_rootct_refines_charpoly"])
        self.assertTrue(e6["signed_rootct_refines_charpoly"])


class We6SetCensusTests(unittest.TestCase):
    """Separation-power census of 10 natural finite W(E6)-sets (K3069)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "we6_set_census.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_distinct_counts_and_single_separator(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["distinct_counts"],
                         {"lines27": 20, "ds36": 24, "tri45": 24, "sixers72": 25,
                          "int135": 23, "skew216": 23, "pairs351": 20,
                          "flags135": 23, "sixerline432": 20, "dsline432": 20})
        self.assertEqual(d["single_separating_sets"], ["sixers72"])
        self.assertEqual(len(d["pair_separating"]), 24)

    def test_incidence_decompositions(self):
        dec = self.d["character_decompositions"]
        self.assertEqual(dec["int135"], [
            {"row": 1, "degree": 1, "multiplicity": 1},
            {"row": 3, "degree": 6, "multiplicity": 1},
            {"row": 11, "degree": 20, "multiplicity": 2},
            {"row": 13, "degree": 24, "multiplicity": 1},
            {"row": 20, "degree": 64, "multiplicity": 1}])
        self.assertEqual(dec["flags135"], dec["int135"])
        self.assertEqual(dec["skew216"], [
            {"row": 1, "degree": 1, "multiplicity": 1},
            {"row": 3, "degree": 6, "multiplicity": 1},
            {"row": 8, "degree": 15, "multiplicity": 1},
            {"row": 11, "degree": 20, "multiplicity": 2},
            {"row": 15, "degree": 30, "multiplicity": 1},
            {"row": 17, "degree": 60, "multiplicity": 1},
            {"row": 20, "degree": 64, "multiplicity": 1}])
        self.assertEqual(dec["sixerline432"], dec["dsline432"])

    def test_isomorphisms_and_union(self):
        ch = self.d["checks"]
        self.assertTrue(ch["flags135_isomorphic_to_int135_equivariant"])
        self.assertTrue(ch["sixerline432_isomorphic_to_dsline432_equivariant"])
        self.assertTrue(ch["pairs351_is_disjoint_union_int135_skew216"])
        self.assertTrue(ch["all_actions_bijective"])


class ConfigStats10Tests(unittest.TestCase):
    """Configuration point statistics and covariance structure (K3070)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "config_stats_10sets.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_means_and_second_moments(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        sc = d["single"]
        self.assertEqual(len(d["schemes"]), 10)
        for n in d["schemes"]:
            self.assertEqual(sc[n]["mean_coeffs"], d["closed_means"][n])
        self.assertEqual(sc["int135"]["second_moment_coeffs"],
                         ["8", "-13", "37", "-62", "48"])
        self.assertEqual(sc["sixerline432"]["second_moment_coeffs"],
                         ["26", "-113", "371", "-690", "558"])
        self.assertEqual(sc["dsline432"]["trace_cross_coeffs"],
                         ["3", "-4", "7", "-10", "11"])

    def test_cross_and_haar_correlation(self):
        d = self.d
        self.assertEqual(len(d["cross_moments"]), 55)
        self.assertEqual(len(d["covariance_pairs"]), 55)
        self.assertTrue(d["checks"]["all_haar_covariances_nonnegative"])
        self.assertTrue(d["checks"]["all_haar_correlations_positive"])
        self.assertAlmostEqual(float(d["haar_correlation"]["int135|flags135"]),
                               1.0, places=12)
        self.assertAlmostEqual(float(d["haar_correlation"]["sixerline432|dsline432"]),
                               1.0, places=12)
        self.assertAlmostEqual(float(d["haar_correlation"]["int135|pairs351"]),
                               13.0 / 14.0, places=12)

    def test_verification_and_uniform(self):
        d = self.d
        self.assertEqual(d["mismatches"], [])
        self.assertEqual(d["q2_mismatches"], [])
        self.assertEqual(len(d["q_values_checked"]), 24)
        u = d["uniform_over_iso_class_means_q2"]
        self.assertEqual(u["pairs351"], "229/36")
        self.assertEqual(u["sixerline432"], "91/18")
        self.assertEqual(u["flags135"], "13/4")
        self.assertTrue(d["checks"]["uniform_q2_means_known"])


class OddqZetaCheckTests(unittest.TestCase):
    """Direct q=3 geometric check of zeta/L-polynomial predictions (K3071)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "oddq_zeta_check.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)
        with open(os.path.join(HERE, "output", "f9_lines_oddq.json"),
                  encoding="utf-8") as fh:
            cls.f9 = json.load(fh)

    def test_point_counts_match_trace_word(self):
        ws = {w["class"]: w for w in self.d["witnesses"]}
        self.assertTrue(all(self.d["checks"].values()))
        self.assertEqual(set(ws), {"C4", "C9", "C5", "C10"})
        self.assertEqual(
            [(ws[c]["N3"], ws[c]["N9"], ws[c]["N27"], ws[c]["N81"])
             for c in ("C4", "C9", "C5", "C10")],
            [(19, 73, 811, 7129), (13, 91, 919, 6643),
             (13, 109, 757, 7129), (7, 91, 703, 6643)])
        self.assertEqual(ws["C4"]["t_d_direct"], [3, -1, 3, 7])
        self.assertEqual(ws["C9"]["t_d_direct"], [1, 1, 7, 1])
        self.assertEqual(ws["C5"]["t_d_direct"], [1, 3, 1, 7])
        self.assertEqual(ws["C10"]["t_d_direct"], [-1, 1, -1, 1])
        self.assertTrue(all(w["t_d_match"] for w in self.d["witnesses"]))

    def test_line_counts(self):
        ws = {w["class"]: w for w in self.d["witnesses"]}
        f9s = {w["class"]: w for w in self.f9["witnesses"]}
        order = ("C4", "C9", "C5", "C10")
        self.assertEqual([ws[c]["lines_F3_direct"] for c in order],
                         [3, 0, 1, 0])
        self.assertEqual([f9s[c]["lines_F9_direct"] for c in order],
                         [3, 0, 7, 0])
        self.assertTrue(all(ws[c]["lines_F3_match"] for c in order))
        self.assertTrue(all(f9s[c]["match"] for c in order))
        self.assertTrue(self.f9["checks"]["all_F9_line_counts_match"])

    def test_stored_counts(self):
        self.assertTrue(all(w["stored_counts_match"]
                            for w in self.d["witnesses"]))
        self.assertEqual({w["class"]: w["stored_f9_lines"]
                          for w in self.d["witnesses"]}["C5"], 7)
        self.assertTrue(all(w["stored_f9_lines_match"]
                            for w in self.d["witnesses"]))


class BaseChangeCorrelationTests(unittest.TestCase):
    """Base-change autocorrelation E[X_S(C) X_S(C^d)] (K3073)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "base_change_correlation.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_power_map_and_rationality(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertTrue(d["character_values_all_integers"])
        self.assertEqual(d["exponent"], 360)
        self.assertEqual(d["class_orders"], [1, 2, 3, 4, 5, 6, 8, 9, 10, 12])
        got = {int(k): v["power_map_fixed_classes"] for k, v in d["per_d"].items()}
        self.assertEqual(got, {2: 6, 3: 12, 4: 6, 5: 23, 6: 2, 7: 25,
                               8: 6, 9: 12, 10: 5, 11: 25, 12: 2})
        self.assertTrue(d["per_d"]["7"]["all_classes_fixed"])
        self.assertTrue(d["per_d"]["11"]["all_classes_fixed"])

    def test_negative_correlations(self):
        d = self.d
        negs = sorted((r[0], r[1]) for r in d["negative_correlations"])
        self.assertEqual(negs, [
            (5, "flags135"), (5, "int135"), (5, "pairs351"), (5, "tri45"),
            (9, "flags135"), (9, "int135"), (9, "lines27"), (9, "pairs351"),
            (10, "tri45")])
        self.assertTrue(all(v["q2_cov_negative"]
                            for v in d["q2_negative_cases"].values()))
        per5 = d["per_d"]["5"]["schemes"]
        self.assertTrue(per5["tri45"]["cross_equals_second_moment"])
        self.assertTrue(per5["int135"]["cross_equals_second_moment"])
        self.assertTrue(per5["flags135"]["cross_equals_second_moment"])
        self.assertFalse(per5["pairs351"]["cross_equals_second_moment"])

    def test_coeffs_and_q2(self):
        d = self.d
        self.assertEqual(d["mismatches"], [])
        self.assertEqual(d["q2_mismatches"], [])
        self.assertEqual(len(d["q_values_checked"]), 24)
        p2 = d["per_d"]["2"]["schemes"]
        self.assertEqual(p2["lines27"]["mean_d_coeffs"],
                         ["3", "-1", "-1", "2", "-1"])
        self.assertEqual(p2["sixers72"]["mean_d_coeffs"],
                         ["5", "-4", "-3", "4", "-1"])
        self.assertEqual(p2["int135"]["mean_d_coeffs"],
                         ["6", "-5", "-5", "10", "-2"])
        self.assertEqual(p2["lines27"]["cross_coeffs"],
                         ["7", "-5", "-2", "6", "4"])


class BaseChangeCrossCorrelationTests(unittest.TestCase):
    """Base-change cross-scheme correlations E[pi_S(C) pi_T(C^d)] (K3074)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "base_change_cross_correlation.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_sign_census_and_negative_sources(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        per = d["per_d"]
        pos = zero = neg = 0
        for v in per.values():
            for val in v["haar_covariance"].values():
                f = float(val)
                if f < 0:
                    neg += 1
                elif f == 0:
                    zero += 1
                else:
                    pos += 1
        self.assertEqual((pos, zero, neg), (993, 14, 93))
        self.assertEqual(d["negative_counts_by_d"], {"5": 38, "9": 45, "10": 10})

    def test_top_negative_examples(self):
        top = self.d["top_negative_cases"]
        self.assertEqual(top[0][:3], [5, "tri45", "sixers72"])
        self.assertAlmostEqual(top[0][3], -0.2869, places=3)
        self.assertEqual(top[1][:3], [5, "tri45", "sixerline432"])
        self.assertEqual(top[2][:3], [5, "tri45", "dsline432"])
        self.assertAlmostEqual(top[1][3], -0.2821, places=3)

    def test_d7_d11_and_checks(self):
        d = self.d
        self.assertTrue(d["checks"]["d7_d11_corr_equals_K3070_haar_corr"])
        self.assertTrue(d["checks"]["all_coeff_formula_direct_24q"])
        self.assertTrue(d["checks"]["q2_orbit_weighted_matches"])
        self.assertEqual(d["mismatches"], [])
        self.assertEqual(d["q2_mismatches"], [])
        self.assertEqual(len(d["q_values_checked"]), 24)
        self.assertEqual(len(d["per_d"]["2"]["correlation"]), 100)


class AdamsPowerMapTests(unittest.TestCase):
    """Adams/power-map operators on W(E6) class functions (K3075)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "adams_power_map.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_image_rank_fixed(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["image_size"], {
            "2": 11, "3": 13, "4": 7, "5": 23, "6": 6, "7": 25,
            "8": 6, "9": 12, "10": 10, "11": 25, "12": 4})
        self.assertEqual(d["rank_A"], d["image_size"])
        self.assertTrue(d["checks"]["composition_Ae_Ad_eq_A_de"])

    def test_negative_counts_and_carriers(self):
        d = self.d
        negtot = {k: sum(v.values())
                  for k, v in d["negative_counts_n_d"].items()}
        self.assertEqual(negtot, {
            "2": 74, "3": 43, "4": 109, "5": 40, "6": 93, "7": 0,
            "8": 108, "9": 67, "10": 90, "11": 0, "12": 71})
        d5 = d["negative_carriers"]["5"]
        self.assertEqual([x["row"] for x in d5], [12, 13, 19, 20])
        self.assertEqual([x["degree"] for x in d5], [24, 24, 64, 64])
        self.assertEqual([x["min"] for x in d5], [-31, -55, -55, -29])
        self.assertTrue(d["checks"]["d7_d11_A_identity_neg0"])

    def test_cov_dot_and_worst_case(self):
        d = self.d
        self.assertTrue(d["checks"]["cov_dot_formula_all_1100"])
        self.assertTrue(d["checks"]["trivial_mult_equals_K3073_mean"])
        case = d["top_case_contributions"][0]
        self.assertEqual((case["d"], case["S"], case["T"]), (5, "tri45", "sixers72"))
        self.assertEqual(case["cov"], "-9")
        terms = {(t["row"], t["degree"]): t["product"] for t in case["terms"]}
        self.assertEqual(terms.get((11, 20)), 1)
        self.assertEqual(terms.get((13, 24)), -10)
        self.assertEqual(terms.get((1, 1)), 11)


class GcdDivisorBaseChangeTests(unittest.TestCase):
    """GCD-divisor classification of base-change correlations (K3076)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "gcd_divisor_base_change.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_divisors_and_negative_sets(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(len(d["per_g"]), 24)
        self.assertEqual(d["neg_g_same"], [5, 9, 10, 15, 18, 45, 90])
        self.assertEqual(d["neg_g_cross"], [5, 9, 10, 15, 18, 20, 40, 45, 90])
        self.assertTrue(d["checks"]["classpow_depends_only_on_gcd_d_360"])
        self.assertTrue(d["checks"]["consistency_with_K3073_K3074_d2_to_12"])

    def test_counts_table(self):
        per = self.d["per_g"]
        exp = {"5": (4, 38, 1), "9": (4, 45, 13), "10": (1, 10, 0),
               "15": (3, 30, 0), "18": (1, 10, 0), "20": (0, 6, 4),
               "40": (0, 6, 4), "45": (4, 48, 11), "90": (3, 30, 10),
               "36": (0, 0, 10), "72": (0, 0, 60), "180": (0, 0, 40),
               "360": (0, 0, 100)}
        for g, v in exp.items():
            self.assertEqual((per[g]["same_neg_count"],
                              per[g]["cross_neg_count"],
                              per[g]["cross_zero_count"]), v)

    def test_g45_and_specials(self):
        d = self.d
        per = d["per_g"]
        self.assertAlmostEqual(per["45"]["min_same"][1], -0.25, places=6)
        self.assertAlmostEqual(per["45"]["min_cross"][2], -0.2949, places=3)
        self.assertEqual(per["45"]["min_cross"][:2], ["tri45", "sixerline432"])
        self.assertTrue(d["checks"]["g20_40_cross_neg_only"])
        self.assertTrue(d["checks"]["g360_all_zero_cross"])


class ConfigPointDistributionsTests(unittest.TestCase):
    """Exact distributions of configuration point counts (K3085)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "config_point_distributions.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_supports_and_sums(self):
        d = self.d
        sizes = {"lines27": 9, "ds36": 10, "tri45": 12, "sixers72": 7,
                 "int135": 12, "skew216": 9, "pairs351": 11, "flags135": 12,
                 "sixerline432": 8, "dsline432": 8}
        self.assertEqual({S: d["per_scheme"][S]["support_size"]
                          for S in d["schemes"]}, sizes)
        self.assertTrue(d["checks"]["distributions_sum_to_1_coeffwise"])
        self.assertTrue(d["checks"]["q2_distribution_matches_36_orbit_census"])
        self.assertEqual(d["mismatches"], [])
        self.assertEqual(d["q2_mismatches"], [])
        self.assertEqual(sorted(d["per_scheme"]["sixers72"]["values"]),
                         [0, 2, 4, 6, 12, 30, 72])

    def test_zero_probs_and_tv_and_moments(self):
        per = self.d["per_scheme"]
        self.assertEqual(per["lines27"]["q2_probabilities"]["0"], "19/45")
        self.assertEqual(per["lines27"]["haar_probabilities"]["0"], "371/810")
        self.assertEqual(per["sixers72"]["haar_probabilities"]["0"],
                         "34469/51840")
        self.assertEqual(per["ds36"]["tv_to_haar"]["2"], "901/5184")
        self.assertEqual(per["sixers72"]["tv_to_haar"]["2"], "6589/51840")
        self.assertEqual(per["sixerline432"]["tv_to_haar"]["2"], "625/20736")
        self.assertEqual(per["lines27"]["haar_moments_1_to_4"][2:],
                         ["15", "116"])
        self.assertEqual(per["sixers72"]["haar_moments_1_to_4"][2:],
                         ["55", "1345"])
        self.assertEqual(per["sixerline432"]["haar_moments_1_to_4"][2:],
                         ["3066", "825516"])

    def test_symmetry_and_q2(self):
        per = self.d["per_scheme"]
        self.assertEqual(per["flags135"]["distribution_coeffs"],
                         per["int135"]["distribution_coeffs"])
        self.assertEqual(per["sixerline432"]["distribution_coeffs"],
                         per["dsline432"]["distribution_coeffs"])
        self.assertEqual(per["sixerline432"]["q2_probabilities"],
                         per["dsline432"]["q2_probabilities"])
        self.assertEqual(len(self.d["q_values"]), 24)
        for S in self.d["schemes"]:
            tv = per[S]["tv_to_haar"]["128"]
            self.assertLess(float(tv.split("/")[0]) / float(tv.split("/")[1]),
                            0.003)


class IncidenceOperatorsTests(unittest.TestCase):
    """Incidence operator ranks and integer spectra (K3086)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "incidence_operators.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_spectra(self):
        d = self.d
        r = d["results"]
        self.assertTrue(all(d["checks"].values()))
        exp = {
            "L->P": [[15, 1], [6, 20]], "L->DS": [[192, 1], [12, 20]],
            "S->L": [[96, 1], [36, 6], [6, 20]],
            "S->P": [[1440, 1], [36, 20]],
            "P->DS": [[2880, 1], [72, 20]],
            "I135->P": [[3, 45]],
            "F135->P": [[75, 1], [30, 20]],
            "F135->L": [[5, 27]],
            "SF432->P": [[240, 1], [96, 20]],
            "SF432->L": [[16, 27]],
            "SF432->S": [[6, 72]],
        }
        for k, v in exp.items():
            self.assertEqual(r[k]["spectrum_MtM"], v)
            self.assertTrue(r[k]["spectrum_verified"])
        self.assertEqual(r["L->P"]["rank"], 21)
        self.assertEqual(r["S->L"]["rank"], 27)
        self.assertEqual(r["I135->P"]["rank"], 45)
        self.assertEqual(r["SF432->S"]["rank"], 72)

    def test_image_kernel_interpretation(self):
        it = self.d["character_interprets"]
        for k in ("L->P", "L->DS", "S->P", "P->DS", "F135->P", "SF432->P"):
            self.assertEqual(it[k]["image"], [[1, 1, 1], [11, 20, 1]])
        self.assertEqual(it["L->P"]["kernel_source"], [[3, 6, 1]])
        self.assertEqual(it["L->P"]["kernel_target"], [[13, 24, 1]])
        self.assertTrue(all(v["dims_ok"] for v in it.values()))

    def test_full_rank_and_scalar(self):
        r = self.d["results"]
        it = self.d["character_interprets"]
        self.assertEqual(it["S->L"]["image"],
                         [[1, 1, 1], [3, 6, 1], [11, 20, 1]])
        self.assertEqual(r["I135->P"]["verification"], "M^T M = 3 I_45")
        self.assertEqual(r["F135->L"]["spectrum_MtM"], [[5, 27]])
        self.assertEqual(r["SF432->L"]["spectrum_MtM"], [[16, 27]])
        self.assertEqual(r["SF432->S"]["spectrum_MtM"], [[6, 72]])


class IncidenceSnfTests(unittest.TestCase):
    """Smith normal forms / cokernel torsion of incidence operators (K3087)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "incidence_snf.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_invariants_and_ranks(self):
        d = self.d
        m = d["maps"]
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(m["L->P"]["invariant_factors"], [1] * 21)
        self.assertEqual(m["L->DS"]["invariant_factors"],
                         [1] * 6 + [2] * 14 + [4])
        self.assertEqual(m["S->L"]["invariant_factors"],
                         [1] * 21 + [3] * 5 + [18])
        self.assertEqual(m["P->DS"]["invariant_factors"],
                         [2] * 15 + [6] * 5 + [36])
        self.assertEqual(m["I135->P"]["rank"], 45)
        self.assertEqual(m["SF432->S"]["rank"], 72)
        self.assertEqual(m["L->P"]["cokernel_free_rank"], 24)
        self.assertEqual(m["L->DS"]["cokernel_free_rank"], 15)

    def test_torsion(self):
        m = self.d["maps"]
        self.assertEqual(m["L->DS"]["torsion_order"], 65536)
        self.assertEqual(m["S->L"]["torsion_order"], 4374)
        self.assertEqual(m["P->DS"]["torsion_order"], 9172942848)
        self.assertEqual(m["P->DS"]["torsion_primary"],
                         {"2": {"2": 20, "4": 1}, "3": {"3": 5, "9": 1}})
        for k in ("L->P", "I135->P", "F135->P", "F135->L",
                  "SF432->P", "SF432->L", "SF432->S"):
            self.assertEqual(m[k]["torsion_factors"], [])

    def test_kernels(self):
        m = self.d["maps"]
        self.assertEqual(m["L->P"]["kernel_rank"], 6)
        self.assertEqual(m["L->DS"]["kernel_rank"], 6)
        self.assertEqual(m["S->P"]["kernel_rank"], 51)
        self.assertEqual(m["I135->P"]["kernel_rank"], 90)
        self.assertEqual(m["SF432->P"]["kernel_rank"], 411)
        self.assertEqual(m["SF432->S"]["kernel_rank"], 360)

    def test_modular_ranks(self):
        m = self.d["maps"]
        self.assertTrue(all(m[k]["rank_drop_equals_p_divisible"] for k in m))
        self.assertEqual(m["P->DS"]["ranks_mod_p"]["2"], 0)
        self.assertTrue(m["P->DS"]["all_entries_even"])
        self.assertEqual(m["L->DS"]["ranks_mod_p"]["2"], 6)
        self.assertEqual(m["S->L"]["ranks_mod_p"]["3"], 21)
        self.assertEqual(m["S->P"]["ranks_mod_p"]["3"], 15)
        for k in ("L->P", "I135->P", "F135->P", "F135->L",
                  "SF432->P", "SF432->L", "SF432->S"):
            for p in (2, 3, 5, 7, 11, 13):
                self.assertEqual(m[k]["ranks_mod_p"][str(p)], m[k]["rank"])


class TvAsymptoticsTests(unittest.TestCase):
    """Exact large-q asymptotics of TV to Haar (K3088)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "tv_asymptotics.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_d1_d2_and_24q(self):
        d = self.d
        p = d["per_scheme"]
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["mismatches"], [])
        self.assertEqual(len(d["q_values"]), 24)
        self.assertEqual(p["lines27"]["D1_to_D4"][0], "1/16")
        self.assertEqual(p["ds36"]["D1_to_D4"][0], "229/864")
        self.assertEqual(p["sixers72"]["D1_to_D4"][0], "895/3456")
        self.assertEqual(p["sixers72"]["D1_to_D4"][1], "1/640")
        self.assertEqual(p["pairs351"]["D1_to_D4"][0], "5/32")

    def test_constants_and_c1zero(self):
        p = self.d["per_scheme"]
        self.assertEqual(p["skew216"]["constant_probability_values"], [1])
        self.assertEqual(p["pairs351"]["constant_probability_values"], [6])
        self.assertEqual(p["lines27"]["c1_zero_cases"], [[2, 2], [9, 3]])
        self.assertEqual(p["tri45"]["c1_zero_cases"],
                         [[2, 3], [3, 3], [6, 3]])
        self.assertEqual(p["pairs351"]["D1_to_D4"][2:], ["121/864", "0"])

    def test_symmetry_and_d3_d4(self):
        p = self.d["per_scheme"]
        self.assertEqual(p["flags135"], p["int135"])
        self.assertEqual(p["sixerline432"], p["dsline432"])
        self.assertEqual(p["lines27"]["D1_to_D4"][2:], ["-7/432", "-1/8"])
        self.assertEqual(p["sixers72"]["D1_to_D4"][2:],
                         ["-125/10368", "-35/1728"])


class CharacterFingerprintTests(unittest.TestCase):
    """25x10 fixed-point fingerprint matrix: rank, SNF, relations (K3089)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "character_fingerprint_matrix.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_rank_snf_mod_ranks(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["rank_Q"], 7)
        self.assertEqual(d["snf_nonzero"], [1, 1, 1, 1, 1, 2, 2])
        self.assertEqual(d["torsion"], "(Z/2)^2")
        self.assertEqual(d["ranks_mod_p"],
                         {"2": 5, "3": 7, "5": 7, "7": 7, "11": 7, "13": 7})

    def test_relations_and_basis(self):
        d = self.d
        self.assertEqual(d["relations"],
                         [[0, 0, 0, 0, -1, -1, 1, 0, 0, 0],
                          [0, 0, 0, 0, -1, 0, 0, 1, 0, 0],
                          [0, 0, 0, 0, 0, 0, 0, 0, -1, 1]])
        self.assertEqual(d["relation_space_dim"], 3)
        self.assertEqual(d["basis_snf"], [1, 1, 1, 1, 1, 2, 2])
        self.assertEqual(d["basis_columns"],
                         ["lines27", "ds36", "tri45", "sixers72",
                          "int135", "skew216", "sixerline432"])

    def test_multiplicity_matrix(self):
        d = self.d
        self.assertEqual(d["multiplicity_rows"],
                         [1, 3, 6, 8, 11, 13, 15, 17, 20, 23])
        self.assertEqual(d["multiplicity_snf"], [1] * 7)
        self.assertEqual(len(d["multiplicity_matrix"]), 10)


class FingerprintSaturationTests(unittest.TestCase):
    """Parity and saturation of the 25x10 fingerprint lattice (K3090)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "fingerprint_saturation.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_mod2_and_even_columns(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["rank_F2"], 5)
        self.assertEqual(d["pivot_columns"],
                         ["lines27", "ds36", "tri45", "int135", "skew216"])
        self.assertEqual(d["all_even_columns"],
                         ["sixers72", "sixerline432", "dsline432"])

    def test_torsion_generators(self):
        d = self.d
        self.assertEqual(d["w1_coord_in_B"], ["0", "0", "0", "1/2", "0", "0", "0"])
        self.assertEqual(d["w2_coord_in_B"], ["0", "0", "0", "0", "0", "0", "1/2"])
        self.assertTrue(d["checks"]["w1_not_in_L"])
        self.assertTrue(d["checks"]["w2_not_in_L"])
        self.assertTrue(d["checks"]["w1_w2_independent_torsion"])
        self.assertTrue(d["checks"]["index_L_in_sat_4"])

    def test_saturated_basis(self):
        d = self.d
        self.assertEqual(d["snf_saturated_basis"], [1] * 7)
        self.assertEqual(d["saturated_basis_columns"],
                         ["lines27", "ds36", "tri45", "int135", "skew216",
                          "sixers72/2", "sixerline432/2"])
        self.assertTrue(d["checks"]["columns_integer_combos_of_saturated_basis"])


class CharTableModularRanksTests(unittest.TestCase):
    """Modular ranks of the W(E6) character table (K3091)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "char_table_modular_ranks.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_ranks_equal_p_regular(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["ranks"], {"2": 6, "3": 12, "5": 23, "7": 25,
                                      "11": 25, "13": 25})
        self.assertEqual(d["p_regular_counts"], d["ranks"])
        self.assertTrue(d["checks"]["rank_equals_p_regular_classes"])

    def test_nullities_and_all_even(self):
        d = self.d
        self.assertEqual(d["left_nullity"], {"2": 19, "3": 13, "5": 2,
                                             "7": 0, "11": 0, "13": 0})
        self.assertEqual(d["all_divisible_schemes"]["2"],
                         ["sixers72", "sixerline432", "dsline432"])
        for p in ("3", "5", "7", "11", "13"):
            self.assertEqual(d["all_divisible_schemes"][p], [])

    def test_multiplicity_nullspace_and_orders(self):
        d = self.d
        self.assertTrue(d["checks"]["multiplicity_mod_p_nullspace_equivalence"])
        self.assertEqual(d["order_histogram"],
                         {"1": 1, "2": 4, "3": 3, "4": 4, "5": 1, "6": 7,
                          "8": 1, "9": 1, "10": 1, "12": 2})


class ModpFixedPointCongruenceTests(unittest.TestCase):
    """Mod-p fixed-point congruence and p-regular parts (K3092)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "modp_fixed_point_congruence.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_congruence_and_fibers(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["bad_congruences"], [])
        for p in ("2", "3", "5", "7", "11", "13"):
            self.assertEqual(d["per_p"][p]["nonconstant_fibers"], 0)

    def test_distinct_rows_and_collisions(self):
        d = self.d
        per = d["per_p"]
        self.assertEqual([per[p]["num_fibers"] for p in
                          ("2", "3", "5", "7", "11", "13")],
                         [6, 12, 23, 25, 25, 25])
        self.assertEqual([per[p]["distinct_mod_p_rows"] for p in
                          ("2", "3", "5", "7", "11", "13")],
                         [6, 11, 22, 24, 24, 24])
        self.assertEqual(per["2"]["p_regular_collisions"], [])
        self.assertEqual(per["3"]["p_regular_collisions"], [["C3", "C4"]])
        for p in ("5", "7", "11", "13"):
            self.assertEqual(per[p]["p_regular_collisions"], [["C12", "C13"]])

    def test_over_Z_fixed_counts_and_sixers_cycle_type(self):
        d = self.d
        self.assertEqual(d["over_Z_fixed_count_rows"]["distinct"], 24)
        self.assertEqual(d["over_Z_fixed_count_rows"]["collision_groups"],
                         [["C12", "C13"]])
        self.assertEqual(d["sixers_cycle_type_distinct"], 25)


class C12C13SeparationTests(unittest.TestCase):
    """C12/C13 separation gap: equal fixed counts, different cycle types (K3093)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "c12_c13_separation.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_equal_fixed_counts_but_cycle_types_differ(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["C12_C13_common_fixed_counts"]["tri45"], 1)
        self.assertTrue(all(v == 0 for S, v in
                            d["C12_C13_common_fixed_counts"].items()
                            if S != "tri45"))
        self.assertEqual(len(d["C12_C13_cycle_types_differ"]), 10)

    def test_delta_structure(self):
        d = self.d
        self.assertEqual(d["delta_gcd"], 2)
        self.assertEqual(len(d["delta_nonzero_entries"]), 18)
        self.assertTrue(all(v == 0 for v in
                            d["multiplicity_orthogonality"].values()))

    def test_c3_c4_mod3_collision(self):
        d = self.d
        for S, v in d["C3_C4_fixed_count_difference"].items():
            self.assertEqual(v, 12 if S in ("ds36", "tri45", "int135",
                                            "pairs351", "flags135") else 0)
        self.assertEqual(d["C3_C4_column_difference_gcd"], 4)


class SubsetSchemeSeparationTests(unittest.TestCase):
    """k-subset schemes and the C12/C13 gap (K3094)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "subset_scheme_separation.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_min_k(self):
        d = self.d
        p = d["per_scheme"]
        self.assertTrue(all(d["checks"].values()))
        exp = {"lines27": 6, "ds36": 3, "tri45": 2, "sixers72": 6,
               "int135": 3, "skew216": 6, "pairs351": 3, "flags135": 3,
               "sixerline432": 6, "dsline432": 6}
        for S, k in exp.items():
            self.assertEqual(p[S]["min_k_C12_ne_C13"], k)
            self.assertEqual(p[S]["min_k_basic_plus_Fk_separates_25"], k)
        self.assertEqual(p["tri45"]["F_k_C12_C13_at_min"], [4, 0])
        self.assertEqual(p["sixers72"]["F_k_C12_C13_at_min"], [12, 0])

    def test_all_k_union(self):
        p = self.d["per_scheme"]
        self.assertEqual([p[S]["all_k_union_distinct"]
                          for S in ["lines27", "ds36", "tri45", "sixers72",
                                    "int135", "skew216", "pairs351", "flags135",
                                    "sixerline432", "dsline432"]],
                         [20, 24, 24, 25, 23, 23, 20, 23, 20, 20])
        self.assertEqual(p["sixers72"]["all_k_union_distinct"], 25)

    def test_single_max_and_power_set(self):
        p = self.d["per_scheme"]
        self.assertTrue(all(p[S]["max_distinct"] <= 22 for S in p))
        for S in p:
            self.assertNotEqual(p[S]["power_set_C12_C13"][0],
                                p[S]["power_set_C12_C13"][1])


class CharTableSnfTests(unittest.TestCase):
    """Smith normal form of the W(E6) character table (K3095)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "character_table_snf.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_invariants_and_det(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["invariant_factors"],
                         [1] * 6 + [2] * 6 + [6] * 4 + [12] * 2
                         + [24] * 3 + [72, 144, 720, 51840])
        self.assertEqual(d["det_abs"], "63895999874124585369600")
        self.assertEqual(d["det_factorization"], {"2": 41, "3": 19, "5": 2})
        self.assertEqual(d["largest_invariant"], 51840)

    def test_p_divisible_equals_nullity(self):
        d = self.d
        self.assertEqual(d["divisible_by_p"], d["nullity"])
        self.assertEqual(d["nullity"],
                         {"2": 19, "3": 13, "5": 2, "7": 0, "11": 0, "13": 0})
        self.assertEqual(d["ranks_mod_p"],
                         {"2": 6, "3": 12, "5": 23, "7": 25,
                          "11": 25, "13": 25})

    def test_transpose_and_checks(self):
        d = self.d
        self.assertTrue(d["checks"]["snf_transpose_same"])
        self.assertTrue(d["checks"]["det_abs_equals_product"])
        self.assertTrue(d["checks"]["largest_invariant_is_W"])


class PermutationCharacterGramTests(unittest.TestCase):
    """Discriminant 37 of the permutation-character lattice (K3096)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "permutation_character_gram.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_snf_and_discriminant(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["snf"], [1] * 6 + [37])
        self.assertEqual(d["rank"], 7)
        self.assertEqual(d["trace"], 124)
        self.assertTrue(d["checks"]["weighted_gram_equals_mTm"])

    def test_bases(self):
        d = self.d
        self.assertEqual(d["basis_gram_det"], 37)
        self.assertEqual(d["num_bases"], 10)
        self.assertEqual(d["num_7col_subsets"], 120)
        self.assertTrue(d["checks"]["10_bases_110_dependent"])

    def test_minors(self):
        d = self.d
        self.assertEqual(d["minor_counter"], {"-1": 172, "1": 198})
        self.assertEqual(d["sum_squares_minors"], 370)
        self.assertEqual(d["principal_minor_sum"], 370)
        self.assertTrue(d["checks"]["all_minors_pm1_370"])


class RepresentationRingTests(unittest.TestCase):
    """W(E6) representation ring: tensor products, Sym2/Alt2, FS (K3097)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "representation_ring.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_fs_and_tensor_counts(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["fs_indicators"], [1] * 25)
        self.assertEqual(d["nonzero_tensor_entries"], 3352)
        self.assertEqual(len(d["irreducible_tensor_pairs"]), 51)
        self.assertEqual(d["nontrivial_irreducible_tensor_pairs"],
                         [[2, 4, 18], [3, 4, 18]])

    def test_six_tensor_six_and_ten(self):
        d = self.d
        self.assertEqual(d["tensor_products"]["2,2"],
                         {"1": 1, "6": 1, "11": 1})
        self.assertEqual(d["tensor_products"]["2,4"], {"18": 1})

    def test_sym2_alt2(self):
        d = self.d
        self.assertEqual(d["sym2"]["2"], {"1": 1, "11": 1})
        self.assertEqual(d["alt2"]["2"], {"6": 1})
        self.assertEqual(d["tensor_products"]["5,5"],
                         {"1": 1, "5": 1, "6": 1, "11": 1,
                          "13": 1, "17": 1, "24": 1})


class Discriminant37TorsionTests(unittest.TestCase):
    """Explicit 37-torsion generator (K3098)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "discriminant37_torsion_generator.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_hw_37g(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["g_torsion_generator"],
                         [10, 10, 10, 10, 15, 14, 29, 15, 18, 18])
        self.assertEqual(d["H_times_w"],
                         [370, 370, 370, 370, 555, 518, 1073, 555, 666, 666])
        self.assertEqual(d["gcd_g"], 1)

    def test_rank_mod37(self):
        d = self.d
        self.assertEqual(d["rank_H_mod37"], 6)
        self.assertEqual(d["rank_H_plus_g_mod37"], 7)
        self.assertTrue(d["checks"]["rank_H_mod37_6_aug7"])

    def test_relations_and_snf(self):
        d = self.d
        self.assertTrue(d["checks"]["snf_H_1_6_37"])
        self.assertTrue(d["checks"]["g_respects_scheme_relations"])


class SubsetSchemeLatticeTests(unittest.TestCase):
    """Lattice generated by all k-subset scheme characters (K3100)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "subset_scheme_lattice.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_rank_snf_mod_ranks(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["rank"], 25)
        self.assertEqual(d["snf"], [1] * 24 + [2])
        self.assertEqual(d["ranks_mod_p"],
                         {"2": 24, "3": 25, "5": 25, "7": 25})

    def test_support_and_mod2_relation(self):
        d = self.d
        self.assertEqual(d["support_union"], list(range(25)))
        self.assertEqual(len(d["mod2_relation_indices"]), 17)
        self.assertEqual(d["mod2_relation_degrees"],
                         [6, 6, 10, 15, 15, 15, 15, 20, 20,
                          24, 24, 30, 30, 60, 60, 80, 90])

    def test_in_basic_span(self):
        d = self.d
        self.assertEqual(len(d["in_basic_span"]), 11)
        self.assertIn(["lines27", 2], d["in_basic_span"])
        self.assertEqual(sum(1 for S, k in d["in_basic_span"] if k == 1), 10)


class MultisetSchemeLatticeTests(unittest.TestCase):
    """Multiset schemes and the index-2 character lattice (K3101)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "multiset_scheme_lattice.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_rank_snf_same_R(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["rank"], 25)
        self.assertEqual(d["snf"], [1] * 24 + [2])
        self.assertEqual(d["mod2_relation_indices"],
                         [2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16,
                          17, 21, 24])
        self.assertTrue(d["same_R_as_subset"])

    def test_in_basic_span_same(self):
        d = self.d
        self.assertEqual(len(d["in_basic_span"]), 11)
        self.assertIn(["lines27", 2], d["in_basic_span"])
        self.assertEqual(sum(1 for S, k in d["in_basic_span"] if k == 1), 10)

    def test_e2_torsion_and_lattice_description(self):
        d = self.d
        self.assertTrue(d["checks"]["e2_is_2torsion_generator_with_2e2_in_L"])
        self.assertEqual(d["lattice_description"],
                         "L={v in Z^25: sum_{i in R} v_i ==0 mod 2}")
        self.assertEqual(d["torsion_generator"],
                         "e_2 (any e_i with i in R)")


class RMod2CharacterRelationTests(unittest.TestCase):
    """The 17-irrep set R is a mod-2 character-table relation (K3102)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "R_mod2_character_relation.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_sum_zero_mod2(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["sum_R_chi_mod2_per_class"], [0] * 25)
        self.assertEqual(d["R_degrees"],
                         [6, 6, 10, 15, 15, 15, 15, 20, 20,
                          24, 24, 30, 30, 60, 60, 80, 90])

    def test_complement_and_left_nullity(self):
        d = self.d
        self.assertEqual(d["complement"], [0, 1, 9, 18, 19, 20, 22, 23])
        self.assertEqual(d["left_nullity_mod2"], 19)
        self.assertTrue(d["checks"]["rank_F2_6_left_nullity_19"])

    def test_R_weight(self):
        d = self.d
        self.assertEqual(len(d["R"]), 17)
        self.assertTrue(d["checks"]["sum_R_chi_zero_mod2_all_classes"])


class OrderedTupleSchemeLatticeTests(unittest.TestCase):
    """Ordered-tuple (tensor-power) permutation character lattice (K3103)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "ordered_tuple_scheme_lattice.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_rank_snf_index(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["rank"], 23)
        self.assertEqual(d["snf"]["distinct"], [1] * 21 + [3, 30])
        self.assertEqual(d["snf"]["all"], [1] * 21 + [3, 30])
        self.assertEqual(d["index"], 90)

    def test_mod_p_ranks_and_support(self):
        d = self.d
        self.assertEqual(d["ranks_mod_p"]["distinct"],
                         {"2": 22, "3": 21, "5": 22, "7": 23, "11": 23})
        self.assertEqual(d["support_union"], list(range(25)))

    def test_p_divisible_and_same_lattice(self):
        d = self.d
        self.assertTrue(d["checks"]["combined_same_lattice"])
        self.assertTrue(d["checks"]["p_divisible_2_1_3_2_5_1"])


class FullExteriorSymmetricLatticeTests(unittest.TestCase):
    """Full exterior/symmetric power schemes (all k=1..|S|) (K3104)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "full_exterior_symmetric_lattice.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_both_rank25_snf(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        for key in ("exterior", "symmetric"):
            self.assertEqual(d[key]["num_characters"], 1881)
            self.assertEqual(d[key]["rank"], 25)
            self.assertEqual(d[key]["snf"], [1] * 24 + [2])

    def test_ranks_and_R_parity(self):
        d = self.d
        for key in ("exterior", "symmetric"):
            self.assertEqual(d[key]["rank_mod_2_3_5"], [24, 25, 25])
            self.assertTrue(d[key]["R_parity_zero_all"])

    def test_checks(self):
        d = self.d
        self.assertTrue(d["checks"]["both_satisfy_R_parity"])
        self.assertTrue(d["checks"]["both_rank25_snf_1_24_2"])


class OrderedTupleOrthogonalComplementTests(unittest.TestCase):
    """Orthogonal complement of ordered-tuple character lattice (K3105)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "ordered_tuple_orthogonal_complement.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_orthogonality(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertTrue(d["checks"]["orthogonal_to_all_120_pi_k"])
        self.assertTrue(d["checks"]["orthogonal_to_all_120_falling_factorials"])
        self.assertTrue(d["checks"]["orthogonal_to_basic_gram_H"])

    def test_gram(self):
        d = self.d
        self.assertEqual(d["gram"], [[9, 9], [9, 30]])
        self.assertEqual(d["gram_det"], 189)
        self.assertEqual(d["gram_det_factor"], "3^3 * 7")
        self.assertEqual(d["support_sizes"], [9, 21])

    def test_primitive(self):
        d = self.d
        self.assertEqual(d["coord_gcds"], [1, 1])
        self.assertEqual(d["minor_2x2_gcd"], 1)


class HeckeAlgebraDimensionTests(unittest.TestCase):
    """Hecke algebra dimension of the 10 natural permutation modules (K3106)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "hecke_algebra_dimension.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_mi(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["multiplicities_Mi"],
                         [11, 11, 2, 6, 20, 4, 7, 4, 9, 2])
        self.assertEqual(d["sum_Mi"], 76)

    def test_dim_end_and_gram_sum(self):
        d = self.d
        self.assertEqual(d["dim_End_W"], 848)
        self.assertEqual(d["sum_Gram_H_entries"], 848)

    def test_dimV_center(self):
        d = self.d
        self.assertEqual(d["dim_V"], 1881)
        self.assertEqual(d["center_dimension"], 10)


class IsotypicDecCenterTests(unittest.TestCase):
    """Isotypic decomposition of V and center of Hecke algebra (K3107)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "isotypic_decomposition_center.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_isotypic_dims(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["isotypic_dims_Mi_di"],
                         [11, 66, 30, 90, 400, 96, 210, 240, 576, 162])
        self.assertEqual(d["sum_isotypic_dims"], 1881)

    def test_center(self):
        d = self.d
        self.assertEqual(d["center_dimension"], 10)
        self.assertEqual(d["central_idempotent_ranks"],
                         d["isotypic_dims_Mi_di"])

    def test_orbits(self):
        d = self.d
        self.assertEqual(d["num_W_orbits_on_V"], 11)
        self.assertEqual(d["orbit_counts_per_scheme"]["pairs351"], 2)
        self.assertEqual(sum(1 for v in d["orbit_counts_per_scheme"].values()
                             if v == 1), 9)


class TraceConditionalVarianceTests(unittest.TestCase):
    """Variance of configuration counts explained by trace (K3110)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "trace_conditional_variance.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_eta2_selected(self):
        d = self.d
        p = d["per_scheme"]
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(p["sixerline432"]["Haar"]["eta2"], "2014/2275")
        self.assertEqual(p["sixerline432"]["q2"]["eta2"], "47077/48675")
        self.assertEqual(p["lines27"]["Haar"]["eta2"],
                         "86984375/112540428")

    def test_eta2_ge_linear(self):
        p = self.d["per_scheme"]
        self.assertTrue(self.d["checks"]["eta2_ge_R2_all"])
        self.assertEqual(p["ds36"]["Haar"]["linear_R2"], "0")
        self.assertEqual(p["tri45"]["Haar"]["linear_R2"], "0")

    def test_symmetry(self):
        d = self.d
        self.assertTrue(d["checks"]["flags_eq_int"])
        self.assertTrue(d["checks"]["sixerline_eq_dsline"])


class ReflectionLambdaRingTests(unittest.TestCase):
    """Exterior/symmetric powers of the reflection representation (K3112)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "reflection_lambda_ring.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_lambda_powers(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["lambda_powers"],
                         {"1": {"3": 1}, "2": {"6": 1}, "3": {"9": 1},
                          "4": {"5": 1}, "5": {"2": 1}, "6": {"0": 1}})
        self.assertEqual(d["lambda_dims"], [6, 15, 20, 15, 6, 1])

    def test_symmetric_powers(self):
        d = self.d
        self.assertEqual(d["symmetric_powers"]["2"], {"1": 1, "11": 1})
        self.assertEqual(d["symmetric_powers"]["3"],
                         {"3": 1, "11": 1, "15": 1})
        self.assertEqual(d["symmetric_dims"], [6, 21, 56, 126, 252, 462])

    def test_lines27_identity(self):
        d = self.d
        self.assertEqual(d["pi_lines27"], {"1": 1, "3": 1, "11": 1})
        self.assertTrue(d["checks"]["27_lines_V_plus_Sym2"])


class CentralIdempotentsTests(unittest.TestCase):
    """Explicit central idempotents in the class-sum basis (K3113)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "central_idempotents_hecke.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_real_and_orthogonality(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertTrue(d["checks"]["all_classes_real"])
        self.assertTrue(d["checks"]["character_orthogonality"])
        self.assertTrue(d["checks"]["sum_of_10_idempotents_is_support_projector"])

    def test_ranks(self):
        d = self.d
        self.assertEqual(d["rows"],
                         [1, 3, 6, 8, 11, 13, 15, 17, 20, 23])
        self.assertTrue(d["checks"]["e_i_ranks_equal_Mi_di"])
        self.assertEqual(len(d["coefficients_class_sum_basis"]), 10)

    def test_coefficient_shape_and_C1(self):
        from fractions import Fraction
        d = self.d
        self.assertTrue(all(len(v) == 25 for v in
                            d["coefficients_class_sum_basis"].values()))
        self.assertEqual(
            Fraction(d["coefficients_class_sum_basis"]["1"]["C1"]),
            Fraction(1, 51840))


class TraceOrderConditionalVarianceTests(unittest.TestCase):
    """Order vs trace as conditioning invariants (K3115)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "trace_order_conditional_variance.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_haar_order_better(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["order_better_Haar"], ["ds36", "tri45"])
        self.assertEqual(len(d["trace_better_Haar"]), 8)

    def test_q2_and_joint(self):
        d = self.d
        self.assertTrue(d["checks"]["q2_order_better_only_ds_tri_int_flags"])
        self.assertTrue(d["checks"]["joint_ge_both_all"])
        self.assertEqual(len(d["joint_buckets"]), 21)

    def test_joint_values(self):
        p = self.d["per_scheme"]
        self.assertEqual(p["lines27"]["Haar"]["eta2_joint"], "299/320")
        self.assertEqual(p["sixerline432"]["Haar"]["eta2_joint"], "239/250")


class CenterKernelTests(unittest.TestCase):
    """Kernel/image decomposition of Z(C[W]) -> End_W(V) (K3116)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "center_kernel.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_dims_and_absent(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual((d["center_dimension"], d["image_dimension"],
                          d["kernel_dimension"]), (25, 10, 15))
        self.assertEqual(d["absent_rows"],
                         [0, 2, 4, 5, 7, 9, 10, 12, 14, 16, 18, 19,
                          21, 22, 24])
        self.assertEqual(d["absent_degrees"],
                         [1, 6, 10, 15, 15, 20, 20, 24, 30, 60, 60,
                          64, 80, 81, 90])

    def test_kernel_projector(self):
        d = self.d
        self.assertTrue(d["checks"]["kernel_projector_1_minus_support"])
        self.assertEqual(len(d["kernel_projector_coefficients"]), 25)

    def test_ranks(self):
        d = self.d
        self.assertEqual([d["ranks_on_V"][r] for r in
                          [1, 3, 6, 8, 11, 13, 15, 17, 20, 23]],
                         [11, 66, 30, 90, 400, 96, 210, 240, 576, 162])
        self.assertEqual(sum(d["ranks_on_V"]), 1881)


class ReflectionSchurFunctorsTests(unittest.TestCase):
    """Schur functors of the reflection representation (K3117)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "reflection_schur_functors.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_n3(self):
        r = self.d["results"]
        self.assertTrue(all(self.d["checks"].values()))
        self.assertEqual(r["(2, 1)"]["decomposition"], {"3": 1, "20": 1})
        self.assertEqual(r["(3,)"]["decomposition"],
                         {"3": 1, "11": 1, "15": 1})
        self.assertEqual(r["(1, 1, 1)"]["decomposition"], {"9": 1})

    def test_n4(self):
        r = self.d["results"]
        self.assertEqual(r["(3, 1)"]["decomposition"],
                         {"6": 1, "11": 1, "15": 1, "20": 1, "23": 1})
        self.assertEqual(r["(2, 2)"]["decomposition"],
                         {"1": 1, "11": 1, "13": 1, "17": 1})
        self.assertEqual(r["(2, 1, 1)"]["decomposition"],
                         {"6": 1, "24": 1})

    def test_dims_hook_content(self):
        r = self.d["results"]
        self.assertTrue(self.d["checks"]["all_dims_match_hook_content"])
        self.assertEqual([r[k]["dim"] for k in
                          ("(3,)", "(2, 1)", "(1, 1, 1)")], [56, 70, 20])
        self.assertEqual([r[k]["dim"] for k in
                          ("(4,)", "(3, 1)", "(2, 2)", "(2, 1, 1)",
                           "(1, 1, 1, 1)")], [126, 210, 105, 105, 15])


class OrthogonalComplementClassFunctionsTests(unittest.TestCase):
    """Fourier image of v1,v2 as class functions (K3118)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "orthogonal_complement_class_functions.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_fourier_images(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["f1_support"], ["C14"])
        self.assertEqual(d["f2_support"], ["C12", "C13", "C14"])
        self.assertEqual(d["f1"][13], -9)
        self.assertEqual((d["f2"][11], d["f2"][12], d["f2"][13]),
                         (-36, 6, -9))

    def test_orthogonality_and_rows(self):
        d = self.d
        self.assertTrue(d["checks"]["f1_f2_orthogonal_to_all_ordered_tuple_chars"])
        self.assertTrue(d["checks"]["C14_pi_all_zero"])
        self.assertTrue(d["checks"]["C12_C13_pi_identical_only_tri45_1"])

    def test_sizes_and_balance(self):
        d = self.d
        self.assertEqual(d["class_sizes"],
                         {"C12": 720, "C13": 4320, "C14": 5760})
        self.assertTrue(d["checks"]["C12_C13_balance_720x36_eq_4320x6"])


class OrderedTupleSpanCharacterizationTests(unittest.TestCase):
    """Real span of ordered-tuple characters (K3119)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "ordered_tuple_span_characterization.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_C14_zero_C12_eq_C13(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertTrue(d["checks"]["all_ordered_tuple_chars_C14_zero"])
        self.assertTrue(d["checks"]["all_ordered_tuple_chars_C12_eq_C13"])

    def test_rank_and_description(self):
        d = self.d
        self.assertEqual(d["constraint_rank"], 2)
        self.assertEqual(d["character_span_rank"], 23)
        self.assertEqual(d["codimension"], 2)
        self.assertEqual(d["span_description"],
                         "{f in R^25 : f(C14)=0 and f(C12)=f(C13)}")

    def test_saturation_index(self):
        d = self.d
        self.assertEqual(d["num_saturation_basis"], 23)
        self.assertEqual(d["index_in_saturation"], 90)
        self.assertTrue(d["checks"]["L_ord_index_in_saturation_90"])


class InvisibleClassesSignatureTests(unittest.TestCase):
    """Why C12,C13,C14 are invisible to ordered-tuple characters (K3120)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "invisible_classes_signature.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_unique_rows(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["zero_rows"], ["C14"])
        self.assertEqual(d["duplicate_row_groups"], [["C12", "C13"]])
        self.assertEqual(d["C12_C13_row"], [0, 0, 1, 0, 0, 0, 0, 0, 0, 0])

    def test_witnesses(self):
        d = self.d
        self.assertEqual(d["C12_C13_subset_difference_minimal_witnesses"][0],
                         [2, "tri45", 4, 0])
        self.assertEqual(d["C14_subset_nonzero_minimal_witnesses"][0],
                         [3, "tri45", 3])

    def test_rows_C14_zero(self):
        self.assertEqual(self.d["C14_row"], [0] * 10)


class HigherCumulantsTests(unittest.TestCase):
    """Higher cumulants positivity census (K3121)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "higher_cumulants.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_single_kappa(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["singles"]["Haar"]["sixerline432"]["kappa3"],
                         "2990")
        self.assertEqual(d["singles"]["Haar"]["sixerline432"]["kappa4"],
                         "811530")
        self.assertTrue(d["checks"]["single_kappa3_kappa4_positive_both"])

    def test_mixed_220(self):
        d = self.d
        self.assertEqual(len(d["mixed_third_cumulants"]["Haar"]), 220)
        self.assertEqual(len(d["mixed_third_cumulants"]["q2"]), 220)
        self.assertTrue(d["checks"]["mixed_third_220_all_positive_Haar"])
        self.assertTrue(d["checks"]["mixed_third_220_all_positive_q2"])

    def test_symmetry(self):
        d = self.d
        self.assertTrue(d["checks"]["symmetries"])
        self.assertEqual(d["singles"]["Haar"]["flags135"],
                         d["singles"]["Haar"]["int135"])


class CoxeterRegularElementTests(unittest.TestCase):
    """C12,C13,C14 as Coxeter powers / regular order-9 element (K3122)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "c12_c13_c14_coxeter_regular.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_charpolys(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        p = d["characteristic_polynomials_descending"]
        self.assertEqual(p["C13"], [1, 1, 0, -1, 0, 1, 1])
        self.assertEqual(p["C12"], [1, -1, 2, -1, 2, -1, 1])
        self.assertEqual(p["C14"], [1, 0, 0, 1, 0, 0, 1])

    def test_coxeter_powers(self):
        d = self.d
        self.assertTrue(d["checks"]["C13_squared_equals_C12"])
        self.assertTrue(d["checks"]["C14_order9_powers_3_C11_9_C1"])
        self.assertTrue(d["checks"]["C13_powers_Coxeter_pattern"])

    def test_orders_traces(self):
        self.assertTrue(self.d["checks"]["traces_orders"])


class FourthCumulantsTests(unittest.TestCase):
    """Mixed fourth cumulants of configuration counts (K3123)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "fourth_cumulants.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_all_positive(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["summary"]["Haar"]["positive"], 715)
        self.assertEqual(d["summary"]["q2"]["positive"], 715)
        self.assertEqual(d["summary"]["Haar"]["negative"], 0)
        self.assertEqual(d["summary"]["q2"]["negative"], 0)

    def test_minmax(self):
        sm = self.d["summary"]
        self.assertEqual(sm["Haar"]["min"], "57")
        self.assertEqual(sm["Haar"]["max"], "811530")
        self.assertEqual(sm["q2"]["min"], "1561/256")
        self.assertEqual(sm["q2"]["max"], "3248251/128")

    def test_single_S4(self):
        q = self.d["mixed_fourth_cumulants"]["Haar"]
        self.assertEqual(q["lines27|lines27|lines27|lines27"], "59")
        self.assertEqual(
            q["sixerline432|sixerline432|sixerline432|sixerline432"],
            "811530")


class CoxeterActionProfilesTests(unittest.TestCase):
    """Cyclic action profiles of C13, C12, C14 (K3124)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "coxeter_action_profiles.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_C13_profiles(self):
        p = self.d["profiles"]["C13"]
        self.assertTrue(all(self.d["checks"].values()))
        self.assertEqual(p["lines27"]["cycle_type"], [12, 12, 3])
        self.assertEqual(p["sixers72"]["cycle_type"], [12] * 6)
        self.assertEqual(p["tri45"]["cycle_type"],
                         [12, 12, 6, 6, 4, 4, 1])

    def test_C14_free_except_tri45(self):
        d = self.d
        self.assertEqual(d["C14_non9_sets"], {"tri45": {"3": 3, "9": 4}})
        self.assertEqual(d["profiles"]["C14"]["lines27"]["cycle_type"],
                         [9, 9, 9])

    def test_square_and_same_orbits(self):
        d = self.d
        self.assertTrue(d["checks"]["C12_is_square_of_C13_cyclewise"])
        self.assertTrue(d["checks"]["C13_C14_same_orbits_lines_ds_tri"])
        self.assertEqual(d["profiles"]["C12"]["lines27"]["orbit_count"], 5)


class CoxeterBurnsideTests(unittest.TestCase):
    """Burnside orbit-count checks for Coxeter/regular actions (K3125)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "coxeter_burnside_checks.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_burnside_all(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertTrue(d["checks"]["burnside_matches_K3124_all_3x10"])

    def test_power_classes(self):
        pc = self.d["per_class"]
        self.assertEqual(pc["C13"]["power_classes"][:5],
                         ["C1", "C13", "C12", "C4", "C11"])
        self.assertEqual(pc["C14"]["power_classes"][:4],
                         ["C1", "C14", "C14", "C11"])

    def test_lines_fixed_counts(self):
        pc = self.d["per_class"]
        self.assertEqual(pc["C13"]["fixed_counts_by_power"]["lines27"],
                         [27, 0, 0, 3, 0, 0, 3, 0, 0, 3, 0, 0])
        self.assertEqual(pc["C14"]["fixed_counts_by_power"]["lines27"],
                         [27] + [0] * 8)
        self.assertEqual(pc["C12"]["burnside_orbit_counts"]["lines27"], 5)


class CoxeterFixedPlaneGeometryTests(unittest.TestCase):
    """Fixed tritangent plane / 3-cycle geometry (K3128)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "coxeter_fixed_plane_geometry.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_C13_unique_plane(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        fc = d["fixed_counts_and_cycles"]
        self.assertEqual(fc["C13"]["tri45"]["fixed"], 1)
        self.assertEqual(fc["C13"]["lines27"]["cycle_type"], [12, 12, 3])

    def test_C14_3cycles_C11(self):
        fc = self.d["fixed_counts_and_cycles"]
        self.assertEqual(fc["C14"]["tri45"]["cycle_type"],
                         [9, 9, 9, 9, 3, 3, 3])
        self.assertEqual(fc["C11"]["tri45"]["fixed"], 9)

    def test_C12_same_plane(self):
        fc = self.d["fixed_counts_and_cycles"]
        self.assertEqual(fc["C12"]["tri45"]["fixed"], 1)
        self.assertEqual(fc["C12"]["lines27"]["cycle_type"],
                         [6, 6, 6, 6, 3])


class ExplicitCoxeterActionTests(unittest.TestCase):
    """Explicit Coxeter element, fixed tritangent plane, regular9 (K3129)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "explicit_coxeter_action.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_p_fixed_plane(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["coxeter_fixed_plane_index"], 41)
        self.assertEqual(d["coxeter_fixed_plane_lines"], [9, 14, 15])
        self.assertEqual(d["coxeter_line_3cycles"], [[9, 14, 15]])

    def test_p2_and_regular9(self):
        d = self.d
        self.assertEqual(d["coxeter2_fixed_plane_index"], 41)
        self.assertEqual(d["regular9_fixed_planes"], [])
        self.assertEqual(d["regular9_planes_cycle_type"],
                         [9, 9, 9, 9, 3, 3, 3])

    def test_q3_fixed_planes(self):
        d = self.d
        self.assertEqual(len(d["regular9_cube_fixed_planes"]), 9)
        self.assertEqual(sorted(d["regular9_3cycle_planes"]),
                         sorted(d["regular9_cube_fixed_planes"]))


class TritangentPlaneIncidenceTests(unittest.TestCase):
    """Tritangent-plane fixed-point incidence double counting (K3130)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "tritangent_plane_incidence.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_transitive_burnside(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertTrue(d["transitive"])
        self.assertEqual(d["total_pairs"], 51840)

    def test_per_plane_counts(self):
        r = self.d["rows_classes_fixing_planes"]
        self.assertEqual(r["C13"]["per_plane"], 96)
        self.assertEqual(r["C12"]["per_plane"], 16)
        self.assertEqual(r["C11"]["per_plane"], 16)
        self.assertNotIn("C14", r)

    def test_classes(self):
        r = self.d["rows_classes_fixing_planes"]
        self.assertEqual(len(r), 20)
        self.assertEqual(sorted(r, key=lambda c: int(c[1:])), [
            "C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8", "C9", "C10",
            "C11", "C12", "C13", "C16", "C17", "C18", "C19", "C20",
            "C22", "C23"])


class TritangentPlaneGraphTests(unittest.TestCase):
    """Tritangent-plane collinearity graph is SRG(45,12,3,3) (K3131)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "tritangent_plane_graph.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_parameters(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["n"], 45)
        self.assertEqual(d["degree"], 12)
        self.assertEqual(d["line_multiplicities"], [5])
        self.assertEqual(d["lambda"], [3])
        self.assertEqual(d["mu"], [3])

    def test_edges_triangles_traces(self):
        d = self.d
        self.assertEqual(d["edges"], 270)
        self.assertEqual(d["triangles"], 270)
        self.assertEqual(d["traces_A_A2_A3"], [0, 540, 1620])

    def test_spectrum(self):
        self.assertEqual(self.d["spectrum_expected"],
                         {"12": 1, "3": 20, "-3": 24})


class GQLocalSubconstituentTests(unittest.TestCase):
    """Local and distance-2 subconstituents at plane41 (K3132)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "gq_local_subconstituent.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_local_3K4(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["plane_lines"], [9, 14, 15])
        self.assertEqual(d["local_components"],
                         [[3, 20, 39, 40], [9, 26, 35, 38],
                          [12, 17, 30, 44]])
        self.assertEqual(d["local_edges"], 18)

    def test_distance2(self):
        d = self.d
        self.assertEqual(d["distance2_size"], 32)
        self.assertEqual(set(d["distance2_degrees"]), {9})
        self.assertEqual(d["distance2_edges"], 144)
        self.assertEqual(d["distance2_triangles"], 288)

    def test_common_distribution(self):
        self.assertEqual(self.d["distance2_common_neighbor_distribution"],
                         {"0": 16, "2": 288, "3": 192})


class TritangentDistanceTransitiveTests(unittest.TestCase):
    """Tritangent-plane graph is distance-transitive rank 3 (K3137)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "tritangent_distance_transitive.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_orbits(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["group_order"], 51840)
        self.assertEqual(d["stabilizer_order"], 1152)
        self.assertEqual(d["orbit_sizes_on_45"], [1, 12, 32])
        self.assertEqual(d["rank"], 3)

    def test_transitive_layers(self):
        d = self.d
        self.assertEqual(d["orbit_sizes_on_neighbours_12"], [12])
        self.assertEqual(d["orbit_sizes_on_distance2_32"], [32])
        self.assertTrue(d["checks"]["rank_3_distance_transitive"])

    def test_intersection_array(self):
        self.assertEqual(self.d["intersection_array"],
                         {"b0": 12, "b1": 8, "c1": 1, "c2": 3,
                          "a1": 3, "a2": 9})


class PlaneStabilizerWF4Tests(unittest.TestCase):
    """Plane41 stabilizer H is W(F4), kernel K is W(D4) (K3140)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "plane_stabilizer_wf4.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_orders_and_orbits(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual((d["H_order"], d["K_order"], d["image_order"]),
                         (1152, 192, 6))
        self.assertEqual(d["H_orbits_on_27_lines"], [24, 3])
        self.assertEqual(sorted(len(o) for o in d["K_orbits_on_27_lines"]),
                         [1, 1, 1, 8, 8, 8])

    def test_order_distributions(self):
        d = self.d
        self.assertEqual(d["H_order_distribution"],
                         {"1": 1, "2": 139, "3": 80, "4": 228,
                          "6": 464, "8": 144, "12": 96})
        self.assertEqual(d["K_order_distribution"],
                         {"1": 1, "2": 43, "3": 32, "4": 84, "6": 32})
        self.assertEqual(d["H_order_distribution"],
                         d["WF4_order_distribution"])
        self.assertEqual(d["K_order_distribution"],
                         d["WD4_order_distribution"])

    def test_classes_center(self):
        d = self.d
        self.assertEqual(d["H_classes"], 25)
        self.assertEqual(d["WF4_classes"], 25)
        self.assertEqual(d["K_classes"], 13)
        self.assertEqual(d["center_H_order"], 2)
        self.assertEqual(d["center_WF4_order"], 2)


class WF4ShortRootIdentificationTests(unittest.TestCase):
    """H 24-line orbit = 24 short roots of F4; K = long-root W(D4) (K3141)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "wf4_short_root_identification.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_cycle_type_distributions(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["num_H24_cycle_types"], 19)
        self.assertEqual(d["H24_cycle_type_distribution"],
                         d["WF4_short_cycle_type_distribution"])
        self.assertEqual(d["K24_cycle_type_distribution"],
                         d["WD4_short_cycle_type_distribution"])

    def test_orbits(self):
        d = self.d
        self.assertTrue(d["checks"]["H24_and_WF4_short_transitive_24"])
        self.assertTrue(d["checks"]["K24_and_WD4_short_orbits_8_8_8"])
        self.assertTrue(d["checks"]["K24_orbits_8_8_8"])

    def test_wd4_order(self):
        self.assertTrue(self.d["checks"]["WD4_subgroup_order_192"])


class LinePlaneIncidenceTests(unittest.TestCase):
    """27x45 line-tritangent incidence matrix rank21 SNF [1^21] (K3142)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "line_plane_incidence.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_rank_snf(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["rank"], 21)
        self.assertEqual(d["snf"], [1] * 21)

    def test_kernels_and_BBt(self):
        d = self.d
        self.assertEqual(d["left_kernel_dim"], 6)
        self.assertEqual(d["right_kernel_dim"], 24)
        self.assertTrue(d["BBt_is_5I_plus_Schlafli"])
        self.assertEqual(d["BBt_traces"], [135, 945])
        self.assertEqual(d["Schlafli_parameters"],
                         {"degree": 10, "lambda": [1], "mu": [5]})

    def test_irrep_kernels(self):
        d = self.d
        self.assertEqual(d["line_decomposition"],
                         [[1, 1], [3, 1], [11, 1]])
        self.assertEqual(d["tri_decomposition"],
                         [[1, 1], [11, 1], [13, 1]])
        self.assertTrue(d["checks"]["kernels_match_irreps"])


class IncidenceAtlasTests(unittest.TestCase):
    """Incidence matrix atlas for the 10 natural W(E6)-sets (K3143)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "incidence_atlas.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_ranks(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        r = d["results"]
        self.assertEqual(r["ds36"]["rank"], 21)
        self.assertEqual(r["ds36"]["ranks_mod"], {"2": 6, "3": 21, "5": 21})
        self.assertEqual(r["sixers72"]["ranks_mod"],
                         {"2": 26, "3": 21, "5": 27})

    def test_snf(self):
        r = self.d["results"]
        self.assertEqual(r["ds36"]["snf"], [1] * 6 + [2] * 14 + [4])
        self.assertEqual(r["sixers72"]["snf"], [1] * 21 + [3] * 5 + [18])
        self.assertEqual(r["int135"]["snf"], [1] * 26 + [2])

    def test_indices(self):
        r = self.d["results"]
        self.assertEqual(r["ds36"]["snf_index"], str(2 ** 16))
        self.assertEqual(r["sixers72"]["snf_index"], str(4374))
        self.assertEqual(r["flags135"]["snf"], [1] * 27)


class IncidenceKernelModulesTests(unittest.TestCase):
    """W(E6)-module structure of incidence kernels/cokernels (K3144)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "incidence_kernel_modules.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_images_cokernels(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        s = d["sets"]
        self.assertEqual(s["ds36"]["image"], {"1": 1, "11": 1})
        self.assertEqual(s["tri45"]["coker_Q"], {"3": 1})
        self.assertEqual(s["sixers72"]["coker_Q"], {})

    def test_kernels_small(self):
        s = self.d["sets"]
        self.assertEqual(s["ds36"]["kernel"], {"8": 1})
        self.assertEqual(s["tri45"]["kernel"], {"13": 1})
        self.assertEqual(s["sixers72"]["kernel"], {"8": 1, "15": 1})
        self.assertEqual(s["int135"]["kernel"],
                         {"11": 1, "13": 1, "20": 1})

    def test_kernels_large(self):
        s = self.d["sets"]
        self.assertEqual(s["pairs351"]["kernel"],
                         {"1": 1, "3": 1, "8": 1, "11": 3, "13": 1,
                          "15": 1, "17": 1, "20": 2})
        self.assertEqual(s["sixerline432"]["kernel"],
                         s["dsline432"]["kernel"])
        self.assertEqual(s["flags135"]["kernel"], s["int135"]["kernel"])


class IncidenceGramPolynomialsTests(unittest.TestCase):
    """Gram matrices B_S B_S^T are polynomials in I,J,A_Schlafli (K3145)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "incidence_gram_polynomials.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_formulas(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        r = d["results"]
        self.assertEqual(r["ds36"]["formula"],
                         {"cI": 10, "dJ": 6, "eA": 2})
        self.assertEqual(r["tri45"]["formula"],
                         {"cI": 5, "dJ": 0, "eA": 1})
        self.assertEqual(r["sixers72"]["formula"],
                         {"cI": 11, "dJ": 5, "eA": -5})

    def test_spectra(self):
        r = self.d["results"]
        self.assertEqual(r["ds36"]["eigenvalues"],
                         {"192": 1, "12": 20, "0": 6})
        self.assertEqual(r["sixers72"]["eigenvalues"],
                         {"96": 1, "36": 6, "6": 20})
        self.assertEqual(r["int135"]["eigenvalues"],
                         {"20": 1, "11": 20, "5": 6})
        self.assertEqual(r["skew216"]["eigenvalues"],
                         {"32": 1, "14": 20, "20": 6})

    def test_scalar(self):
        r = self.d["results"]
        self.assertEqual(r["pairs351"]["eigenvalues"], {"52": 1, "25": 26})
        self.assertEqual(r["flags135"]["eigenvalues"], {"5": 27})
        self.assertEqual(r["sixerline432"]["eigenvalues"], {"16": 27})


class TritangentCliqueTests(unittest.TestCase):
    """Clique structure of the tritangent-plane graph: 27 maximal K5s (K3146)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "tritangent_cliques.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_counts(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["clique_counts"], {"3": 270, "4": 135, "5": 27})

    def test_maximal_cliques(self):
        d = self.d
        self.assertEqual(d["maximal_clique_size_distribution"], {"5": 27})
        self.assertEqual(d["num_maximal_cliques"], 27)
        self.assertTrue(d["K5_equal_lines"])

    def test_edges(self):
        self.assertTrue(self.d["edges_in_unique_K5"])
        self.assertTrue(self.d["checks"]["every_edge_in_unique_K5"])


class GQOvoidSpreadTests(unittest.TestCase):
    """GQ(4,2) ovoids (200, W-orbits 40+160) and no spread (K3148)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "gq_ovoids_spreads.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_ovoids(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["num_ovoids"], 200)
        self.assertTrue(d["checks"]["all_ovoids_meet_every_line_once"])

    def test_orbits_stabilizers(self):
        d = self.d
        self.assertEqual(d["W_orbit_sizes_on_ovoids"], [40, 160])
        self.assertEqual(d["stabilizer_orders"], [1296, 324])

    def test_per_plane_and_spread(self):
        d = self.d
        self.assertEqual([x["values"] for x in d["ovoids_per_plane_by_orbit"]],
                         [[8], [32]])
        self.assertEqual(d["num_spreads"], 0)


class OvoidStabilizerTests(unittest.TestCase):
    """Stabilizer structure of the two GQ(4,2) ovoid orbits (K3149)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "ovoid_stabilizers.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_orders(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["reps"]["40"]["stabilizer_order"], 1296)
        self.assertEqual(d["reps"]["160"]["stabilizer_order"], 324)
        self.assertEqual(d["reps"]["40"]["order_distribution"],
                         {"1": 1, "2": 117, "3": 98, "4": 54, "6": 450,
                          "8": 324, "9": 144, "12": 108})

    def test_plane_orbits(self):
        d = self.d
        self.assertEqual(d["reps"]["40"]["orbits_on_45_planes_sizes"],
                         [9, 36])
        self.assertEqual(d["reps"]["160"]["orbits_on_45_planes_sizes"],
                         [9, 9, 27])

    def test_transitive(self):
        d = self.d
        self.assertEqual(d["reps"]["40"]["orbits_on_9_ovoid_points_sizes"],
                         [9])
        self.assertEqual(d["reps"]["160"]["orbits_on_27_lines_sizes"], [27])


class OvoidStabilizerInvariantTests(unittest.TestCase):
    """Group invariants of the two GQ(4,2) ovoid stabilizers (K3150)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "ovoid_stabilizer_invariants.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_orders_derived(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        s = d["stabilizers"]
        self.assertEqual(s["40"]["order"], 1296)
        self.assertEqual(s["40"]["derived_order"], 648)
        self.assertEqual(s["160"]["order"], 324)
        self.assertEqual(s["160"]["derived_order"], 81)
        self.assertEqual(s["40"]["center_order"], 1)

    def test_classes_exponents(self):
        s = self.d["stabilizers"]
        self.assertEqual(s["40"]["num_conjugacy_classes"], 18)
        self.assertEqual(s["160"]["num_conjugacy_classes"], 17)
        self.assertEqual(s["40"]["exponent"], 12)
        self.assertEqual(s["160"]["exponent"], 9)
        self.assertEqual(s["160"]["abelianization_order"], 4)
        self.assertEqual(s["160"]["abelianization_exponent"], 2)

    def test_class_sizes(self):
        s = self.d["stabilizers"]
        self.assertEqual(s["40"]["class_sizes"][:5], [1, 2, 9, 18, 24])
        self.assertEqual(s["160"]["class_sizes"][:5], [1, 2, 6, 6, 6])
        self.assertEqual(sum(s["40"]["class_sizes"]), 1296)
        self.assertEqual(sum(s["160"]["class_sizes"]), 324)


class OvoidIntersectionTests(unittest.TestCase):
    """Intersection numbers of the 200 GQ(4,2) ovoids (K3152)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "ovoid_intersections.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_40_splits(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        so = d["same_other"]
        self.assertEqual(so["40"]["same"], {"1": 27, "3": 12})
        self.assertEqual(so["40"]["other"], {"0": 40, "2": 108, "6": 12})

    def test_160_splits(self):
        so = self.d["same_other"]
        self.assertEqual(so["160"]["same"],
                         {"0": 21, "1": 81, "3": 30, "4": 27})
        self.assertEqual(so["160"]["other"], {"0": 10, "2": 27, "6": 3})

    def test_global(self):
        self.assertEqual(self.d["global_pair_intersections"],
                         {"0": 3280, "1": 7020, "2": 4320, "3": 2640,
                          "4": 2160, "6": 480})


class Ovoid40SRGTests(unittest.TestCase):
    """40-orbit GQ(4,2) ovoids form SRG(40,12,2,4) (K3153)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "ovoid40_srg.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_parameters(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["n"], 40)
        self.assertEqual(d["degree"], 12)
        self.assertEqual(d["lambda"], [2])
        self.assertEqual(d["mu"], [4])

    def test_relation_traces(self):
        d = self.d
        self.assertTrue(d["checks"]["A2_minus2A_plus8I_plus4J"])
        self.assertEqual(d["traces"], [0, 480, 960])

    def test_spectrum(self):
        self.assertEqual(self.d["spectrum"],
                         {"12": 1, "2": 24, "-4": 15})


class Ovoid40SubconstituentTests(unittest.TestCase):
    """Subconstituents at a vertex of SRG(40,12,2,4) (K3155)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "ovoid40_subconstituents.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_local_4K3(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(sorted(len(c) for c in d["local_components"]),
                         [3, 3, 3, 3])
        self.assertEqual(d["local_degrees"], [2] * 12)

    def test_distance2(self):
        d = self.d
        self.assertEqual(d["distance2_size"], 27)
        self.assertEqual(set(d["distance2_degrees"]), {8})
        self.assertEqual(d["distance2_edges"], 108)
        self.assertEqual(d["distance2_triangles"], 36)
        self.assertTrue(d["distance2_connected"])

    def test_common_distribution(self):
        self.assertEqual(self.d["distance2_common_neighbor_distribution"],
                         {"0": 27, "1": 108, "3": 216})


class Ovoid40Distance2SchlafliTests(unittest.TestCase):
    """Distance2 graph of SRG40 = Schlafli minus 9 line-triangles (K3157)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "ovoid40_distance2_schlafli_minus_triangles.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_iso_and_stats(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertTrue(d["checks"]["bijection_iso_edges"])
        self.assertEqual(d["stats_B"]["edges"], 108)
        self.assertEqual(d["stats_B"]["triangles"], 36)
        self.assertEqual(d["stats_B"]["traces"], [0, 216, 216])

    def test_groups_and_triangles(self):
        d = self.d
        self.assertEqual(len(d["groups_by_plane"]), 9)
        self.assertEqual(len(d["removed_triangles_lines"]), 9)
        self.assertTrue(
            d["checks"]["groups_by_intersection_plane_map_to_the_9_plane_triangles"])

    def test_iso_witness_size(self):
        iso = self.d["iso_witness_B_vertex_to_line"]
        self.assertEqual(len(iso), 27)
        self.assertEqual(sorted(int(x) for x in iso), list(range(27)))
        self.assertEqual(sorted(iso.values()), list(range(27)))


class Ovoid40CanonicalIsomorphismTests(unittest.TestCase):
    """Exactly 3 group-preserving distance2 isomorphisms (K3158)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "ovoid40_canonical_isomorphism.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_count_three(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["count"], 3)
        self.assertEqual(len(d["isomorphisms"]), 3)

    def test_bijections(self):
        for iso in self.d["isomorphisms"]:
            self.assertEqual(len(iso), 27)
            self.assertEqual(sorted(int(x) for x in iso), list(range(27)))
            self.assertEqual(sorted(iso.values()), list(range(27)))
        self.assertTrue(
            self.d["checks"]["all_are_group_preserving_and_edge_isos"])

    def test_groups(self):
        d = self.d
        self.assertEqual(len(d["groups_by_plane"]), 9)
        self.assertEqual(len(d["plane_lines"]), 9)
        self.assertTrue(all(len(v) == 3 for v in d["plane_lines"].values()))


class Ovoid40TorsorTests(unittest.TestCase):
    """The 3 group-preserving isos are a torsor under order-3 C11 (K3159)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "ovoid40_canonical_iso_torsor.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_pair_orders(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["pair_orders"], [3, 3, 3])

    def test_line_cycles_and_O_planes(self):
        d = self.d
        self.assertEqual(d["line_cycle_type"], [3] * 9)
        self.assertEqual(d["fixed_plane_count"], 9)
        self.assertTrue(d["fixed_planes_equal_O_planes"])

    def test_class_C11(self):
        d = self.d
        self.assertEqual(d["plane_cycle_type"], [1] * 9 + [3] * 12)
        self.assertEqual(d["class_matches"], ["C11"])
        self.assertTrue(d["checks"]["s_in_W_E6"])


class Ovoid40AutomorphismTests(unittest.TestCase):
    """Aut(B)=Aut(S)=S_40 order1296; total isos 1296 (K3160)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "ovoid40_automorphisms.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_aut_orders(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["aut_B"], 1296)
        self.assertEqual(d["aut_S"], 1296)
        self.assertEqual(d["S40_order"], 1296)

    def test_S40_action(self):
        d = self.d
        self.assertEqual(d["S40_orbits_on_B"], [27])
        self.assertEqual(d["S40_kernel_on_B"], 1)

    def test_total_isomorphisms(self):
        d = self.d
        self.assertEqual(d["total_isomorphisms_B_to_S"], 1296)
        self.assertEqual(d["group_preserving_isomorphisms"], 3)


class S40OrbitTests(unittest.TestCase):
    """S_40 orbits on the 200 GQ(4,2) ovoids (K3161)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "ovoid_stabilizer_orbits.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_seven_orbits(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["num_orbits"], 7)
        self.assertEqual(sum(r["size"] for r in d["orbits"]), 200)

    def test_intersection0_split(self):
        sizes = sorted(r["size"] for r in self.d["orbits"]
                       if r["intersection_with_O"] == 0)
        self.assertEqual(sizes, [4, 36])

    def test_stabilizer_orders(self):
        for r in self.d["orbits"]:
            self.assertEqual(r["stabilizer_order"] * r["size"], 1296)


class OvoidParallelClassesTests(unittest.TestCase):
    """The 200 ovoids form 40 parallel classes of 5 disjoint ovoids (K3165)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "ovoid_parallel_classes.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_40_classes(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["num_classes"], 40)
        self.assertEqual(len(d["base_class"]), 5)

    def test_orbit_type(self):
        self.assertEqual(self.d["class_orbit_type"],
                         "1 x 40-orbit + 4 x 160-orbit")

    def test_partition(self):
        d = self.d
        self.assertTrue(d["occurs_once_each"])
        self.assertTrue(
            d["checks"]["each_of_200_ovoids_in_exactly_one_class"])
        self.assertTrue(d["checks"]["each_class_5_disjoint_ovoids_union45"])


class ParallelClassGraphTests(unittest.TestCase):
    """The 40 parallel classes form SRG(40,12,2,4) (K3166)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "ovoid_parallel_class_graph.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_patterns(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["pattern_counts"], {"typeA": 540, "typeB": 240})
        self.assertEqual(d["typeA_rows"][0], [1, 1, 1, 2, 4])

    def test_srg_parameters(self):
        d = self.d
        self.assertEqual(d["degree"], 12)
        self.assertEqual(d["lambda"], [2])
        self.assertEqual(d["mu"], [4])

    def test_bijection(self):
        ch = self.d["checks"]
        self.assertTrue(
            ch["typeB_iff_40orbit_ovoids_intersect3_typeA_intersect1"])
        self.assertTrue(
            ch["natural_bijection_class_to_40orbit_is_SRG_isomorphism"])


class ParallelClassLineTests(unittest.TestCase):
    """GQ(3,3) line system on the 40 parallel classes: 40 maximal K4s (K3167)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "ovoid_parallel_class_lines.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_cliques(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["clique_counts"], {"3": 160, "4": 40, "5": 0})
        self.assertEqual(d["maximal_clique_size_distribution"], {"4": 40})
        self.assertEqual(d["num_maximal_cliques"], 40)

    def test_line_incidence(self):
        d = self.d
        self.assertEqual(d["vertex_k4_counts"], [4])
        self.assertEqual(d["edge_K4_counts"], [1])
        self.assertEqual(len(d["K4s"]), 40)

    def test_edge_cover(self):
        ch = self.d["checks"]
        self.assertTrue(ch["each_vertex_in_4_K4"])
        self.assertTrue(ch["each_edge_in_unique_K4"])
        self.assertTrue(ch["40_K4s_cover_all_240_edges"])


class GQ33SpreadTests(unittest.TestCase):
    """GQ(3,3) on 40 parallel classes: alpha7, 36 spreads, W transitive (K3168)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "gq33_spreads_ovoids.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_alpha(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["alpha"], 7)
        self.assertTrue(d["checks"]["alpha_7_no_ovoid"])

    def test_spreads(self):
        d = self.d
        self.assertEqual(d["num_spreads"], 36)
        self.assertEqual(d["num_spreads_by_orbit"], [36])
        self.assertEqual(d["checks"]["W_orbits_on_spreads"], [36])

    def test_stabilizer(self):
        self.assertEqual(51840 // self.d["num_spreads_by_orbit"][0], 1440)


class GQ33SpreadDoubleSixTests(unittest.TestCase):
    """36 GQ(3,3) spreads and 36 double sixes are isomorphic W-sets (K3169)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "gq33_spreads_double_sixes.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_characters_equal(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["spread_fixed_counts"],
                         d["double_six_fixed_counts"])
        self.assertEqual(len(d["spread_fixed_counts"]), 25)

    def test_fixed_count_multiset(self):
        self.assertEqual(sorted(self.d["spread_fixed_counts"].values()),
                         [0] * 8 + [1] * 4 + [2] * 3 + [3] * 2
                         + [4] * 2 + [6] * 2 + [8, 12, 16, 36])

    def test_reps_and_spreads(self):
        ch = self.d["checks"]
        self.assertTrue(ch["25_class_reps_found"])
        self.assertTrue(ch["36_spreads"])


class ExplicitSpreadDoubleSixBijectionTests(unittest.TestCase):
    """Explicit W(E6)-equivariant bijection 36 spreads <-> 36 ds (K3170)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output",
                               "gq33_spreads_double_sixes_bijection.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_g0_and_groups(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertIsNotNone(d["g0_permutation"])
        self.assertEqual(len(d["g0_permutation"]), 27)
        self.assertTrue(d["checks"]["H_S_order1440"])
        self.assertTrue(d["checks"]["H_D_order1440"])
        self.assertTrue(d["checks"]["g0_exists_with_g0_HD_g0inv_eq_HS"])

    def test_phi_bijection(self):
        phi = self.d["phi_spread_to_ds"]
        self.assertEqual(len(phi), 36)
        self.assertEqual(sorted(int(k) for k in phi), list(range(36)))
        self.assertEqual(sorted(phi.values()), list(range(36)))

    def test_equivariance(self):
        self.assertTrue(
            self.d["checks"]["phi_equivariant_under_6_generators"])


class G0ReflectionTests(unittest.TestCase):
    """The explicit bijection g0 is a reflection (class C16) (K3172)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "output", "g0_reflection.json"),
                  encoding="utf-8") as fh:
            cls.d = json.load(fh)

    def test_cycles_class(self):
        d = self.d
        self.assertTrue(all(d["checks"].values()))
        self.assertEqual(d["g0_order"], 2)
        self.assertEqual(d["g0_lines_cycle_type"], [2] * 6 + [1] * 15)
        self.assertEqual(d["g0_tri_cycle_type"], [2] * 15 + [1] * 15)
        self.assertEqual(d["class_matches"], ["C16"])

    def test_charpoly_reflection(self):
        d = self.d
        self.assertEqual(d["V_charpoly_coeffs"], [1, -4, 5, 0, -5, 4, -1])
        self.assertEqual(d["p1_p2"], [4, 6])


class ArtifactTests(unittest.TestCase):
    def test_artifact_has_no_failed_gate(self):
        path = os.path.join(HERE, "output", "model.json")
        with open(path, encoding="utf-8") as fh:
            model = json.load(fh)
        self.assertEqual(model["gates_failed"], 0)
        self.assertGreaterEqual(model["gates_total"], 30)


if __name__ == "__main__":
    unittest.main()
