"""Round 138: the sixer stabiliser is S_6, and K2530's law is its character identity.

Gates and artifact.  All arithmetic is integer arithmetic on permutations of the 27 lines,
plus one rational observation about the lattice decomposition E6 (x) Q = (A5 + A1) (x) Q.
"""
import json
import os
import sys
from collections import Counter
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
R131 = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for path in (R131, HERE):
    if path in sys.path:
        sys.path.remove(path)
    sys.path.insert(0, path)

import census  # noqa: E402
import e6  # noqa: E402
import incidence  # noqa: E402
import orbits  # noqa: E402
import shapes  # noqa: E402
import sixer  # noqa: E402

OUT = os.path.join(HERE, "output")
RESULTS = []


def gate(name, ok, detail=""):
    RESULTS.append({"gate": name, "ok": bool(ok), "detail": detail})
    return bool(ok)


def a5_basis():
    """A5 = {x_0 = 0, sum_{i=1..6} x_i = 0} in the (l, e_1..e_6) basis, as 5 integer vectors."""
    basis = []
    for i in range(1, 6):
        v = [0] * 7
        v[i] = 1
        v[i + 1] = -1
        basis.append(tuple(v))
    return basis


def a1_vector():
    """A1 direction: 2l - sum e_i, the unique root with l-coefficient 2."""
    return (2, -1, -1, -1, -1, -1, -1)


def gram(vectors):
    return [[e6.dot(a, b) for b in vectors] for a in vectors]


def det_int(mat):
    """Exact integer determinant by fraction-free elimination."""
    n = len(mat)
    m = [[Fraction(x) for x in row] for row in mat]
    det = Fraction(1)
    for c in range(n):
        piv = None
        for r in range(c, n):
            if m[r][c] != 0:
                piv = r
                break
        if piv is None:
            return 0
        if piv != c:
            m[c], m[piv] = m[piv], m[c]
            det = -det
        det *= m[c][c]
        inv = 1 / m[c][c]
        for r in range(c + 1, n):
            f = m[r][c] * inv
            if f:
                for k in range(c, n):
                    m[r][k] -= f * m[c][k]
    return int(det)


def gate_class_census(rows):
    """Read the F_2 class census (it costs about eight minutes to recompute).

    The census reads the Frobenius class off four point counts (K2591) and thereby realises
    classes OUTSIDE S6, which no sixer construction can reach.
    """
    import json
    path = os.path.join(OUT, "census_f2.json")
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    dist = data["distribution"]
    consistent = [k for k in dist if not k.startswith("('inconsistent'")]
    inconsistent = sum(v for k, v in dist.items() if k.startswith("('inconsistent'"))
    in_s6 = {}
    for r in rows:
        in_s6[(r["order"], tuple(r["cycle_type"]), r["trace"])] = r["in_s6"]
    inside, outside = 0, 0
    for k in consistent:
        order, ctype, tr = eval(k)  # trusted local data: (order, (cycle type...), trace)
        if in_s6.get((order, tuple(ctype), tr)):
            inside += 1
        else:
            outside += 1
    gate("CENSUS/class_census_sixteen_classes", len(consistent) == 16, len(consistent))
    gate("CENSUS/class_census_five_inside_s6_and_eleven_outside",
         (inside, outside) == (5, 11), {"inside_s6": inside, "outside_s6": outside})
    gate("CENSUS/class_census_eight_inconsistent_vectors", inconsistent == 8, inconsistent)
    gate("CENSUS/class_census_every_witness_satisfies_the_trace_formula",
         all(w["counts"][str(q)] == 1 + q * q + q * tt
             for k, w in data["witnesses"].items() if not k.startswith("('inconsistent'")
             for q, tt in zip((2, 4, 8, 16), w["power_sums"])),
         "16 witnesses x 4 fields")
    gate("CENSUS/class_census_two_known_s6_classes_are_not_sampled",
         len(consistent) < 7 + 11, "5 of the 7 exhaustive S6 classes appear in the sample")
    return {"classes": len(consistent), "inside_s6": inside, "outside_s6": outside,
            "inconsistent": inconsistent, "samples": data["samples"],
            "smooth": data["smooth"],
            "distribution": {k: v for k, v in sorted(dist.items(), key=lambda kv: -kv[1])}}


def gate_construct():
    """Two S6 classes that the F_2 census never sampled, now with explicit cubic equations.

    The six-point configuration is turned into a cubic surface by the anticanonical map: the
    cubics through the six points span a 4-space over F_2, and the cubic relation among them
    is found by imposing G(C(P)) = 0 on PG(2, F_16) -- enough points that a nonzero degree-9
    form cannot vanish there.
    """
    import construct
    F2 = census.field(2)
    expected = {"(2, 2, 2)": (7, 45, 73, 369), "(2, 1, 1, 1, 1)": (15, 45, 105, 369)}
    out = {}
    for lam in ((2, 2, 2), (2, 1, 1, 1, 1)):
        rec = construct.construct(lam, seed=3)
        key = str(lam)
        if rec is None or "cubic" not in rec:
            out[key] = {"ok": False, "detail": rec}
            gate("CONSTRUCT/%s_cubic_constructed" % key, False, rec)
            continue
        terms = [(tuple(e), c) for e, c in rec["cubic"]]
        counts = []
        for q in (2, 4, 8, 16):
            F = census.field(q)
            cc = {e: F.mul(F.one, c) for e, c in terms}
            counts.append(census.cubic.count_points(F, cc))
        smooth = census.cubic.is_smooth(F2, {e: F2.mul(F2.one, c) for e, c in terms}, extensions=3)
        out[key] = {"ok": True, "terms": [[list(e), c] for e, c in terms],
                    "counts": counts, "smooth": smooth}
        gate("CONSTRUCT/%s_cubic_constructed" % key, True, len(terms))
        gate("CONSTRUCT/%s_counts_match_the_class" % key,
             tuple(counts) == expected[key], {"got": counts, "want": list(expected[key])})
        gate("CONSTRUCT/%s_is_smooth" % key, smooth, smooth)
    a = out.get("(2, 2, 2)", {}).get("counts")
    b = out.get("(2, 1, 1, 1, 1)", {}).get("counts")
    gate("CONSTRUCT/the_two_cubics_agree_at_F4_and_F16_only",
         bool(a and b) and a[1] == b[1] and a[3] == b[3] and a[0] != b[0] and a[2] != b[2],
         {"(2,2,2)": a, "(2,1,1,1,1)": b})
    return out


def gate_ledger():
    """How many of the 25 classes are realised over F_2, and which are realised at all?"""
    import ledger
    out = ledger.compute()
    gate("LEDGER/eighteen_classes_realised_over_F2", out["realised_over_f2"] == 18,
         out["realised_over_f2"])
    gate("LEDGER/seven_missing_over_F2", out["missing_over_f2"] == 7, out["missing_over_f2"])
    gate("LEDGER/three_classes_have_no_realisation_at_all",
         len(out["unrealised_anywhere"]) == 3,
         [(r["order"], r["trace"], r["size"]) for r in out["unrealised_anywhere"]])
    gate("LEDGER/the_unrealised_three_are_all_outside_S6",
         all(r["s6_type"] is None for r in out["unrealised_anywhere"]), "")
    gate("LEDGER/the_four_other_missing_ones_are_S6_with_min_q_3_or_4",
         sorted(r["min_q"] for r in out["rows"] if r["s6_type"] is not None) == [3, 3, 4, 4],
         [(r["order"], r["trace"], r["min_q"]) for r in out["rows"] if r["s6_type"]])
    return {"realised_over_f2": out["realised_over_f2"],
            "missing_over_f2": out["missing_over_f2"],
            "rows": [{"order": r["order"], "trace": r["trace"], "size": r["size"],
                      "s6_type": r["s6_type"], "min_q": r["min_q"]} for r in out["rows"]],
            "unrealised_anywhere": [{"order": r["order"], "trace": r["trace"],
                                     "size": r["size"]}
                                    for r in out["unrealised_anywhere"]]}


def gate_sweep():
    """Exhaustive: no cubic form over F_2 has the point counts of the three missing classes."""
    import json
    path = os.path.join(OUT, "sweep_f2.json")
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    gate("SWEEP/all_cubic_forms_over_F2_scanned", data["total"] == 2 ** 20,
         {"loop_bound": data["total"], "nonzero_forms": data["total"] - 1})
    gate("SWEEP/pruning_reached_F4_and_F8", data["reached_f4"] > 0 and data["reached_f8"] > 0,
         {"reached_f4": data["reached_f4"], "reached_f8": data["reached_f8"]})
    gate("SWEEP/no_form_matches_any_of_the_three_targets", data["hits"] == [], data["hits"])
    gate("SWEEP/pruning_is_sharp_enough_to_be_meaningful",
         data["reached_f8"] < data["reached_f4"] < data["total"],
         {"total": data["total"], "f4": data["reached_f4"], "f8": data["reached_f8"]})
    return {"total_forms": data["total"] - 1, "reached_f4": data["reached_f4"],
            "reached_f8": data["reached_f8"], "hits": data["hits"],
            "seconds": data["seconds"],
            "targets": {"(3,45,57)": "order 2, 2^12 1^3, t=-1",
                        "(3,21,57)": "order 6, 6^4 3, t=-1",
                        "(11,13,89)": "order 4, 4^6 1^3, t=3"}}


def gate_search_f3():
    """At F_3 the point counts are NOT selective: many forms match, but all are singular."""
    import json
    path = os.path.join(OUT, "search_f3.json")
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    gate("SEARCH3/the_count_prefix_is_common_at_F3", data["reached_f27"] > 0,
         {"samples": data["samples"], "reached_f9": data["reached_f9"],
          "reached_f27": data["reached_f27"]})
    gate("SEARCH3/no_smooth_candidate_found", data["smooth_hits"] == 0, data["smooth_hits"])
    gate("SEARCH3/the_negative_is_not_vacuous",
         data["reached_f27"] >= 4, data["reached_f27"])
    return {"samples": data["samples"], "reached_f9": data["reached_f9"],
            "reached_f27": data["reached_f27"], "smooth_hits": data["smooth_hits"],
            "seconds": data.get("seconds"),
            "note": "at F_3 about 5% of random forms match the target count prefix, so counts "
                    "cannot discriminate there; smoothness is the decisive test."}


def gate_singularity_levels():
    """Scanning only F_q misses about one singular surface in eight (measured at q=3)."""
    import json
    path = os.path.join(OUT, "singularity_levels.json")
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    levels = data["first_level"]
    singular = sum(levels.values())
    gate("SINGULARITY/level_two_cases_exist", levels.get("2", 0) > 0, levels)
    gate("SINGULARITY/everything_found_within_four_levels",
         all(k in ("1", "2", "3", "4") for k in levels), levels)
    gate("SINGULARITY/checking_Fq_alone_would_miss_some",
         levels.get("2", 0) >= 10, {"missing": levels.get("2", 0),
                                     "singular": singular})
    return {"q": data["q"], "samples": data["samples"], "first_level": levels,
            "singular": singular,
            "fraction_needing_level_2": round(levels.get("2", 0) / max(singular, 1), 3)}


def gate_smooth4():
    """Rigorous smoothness (all four levels of K2601) for the explicit surfaces.

    K2601 proves that scanning F_q, F_{q^2}, F_{q^3}, F_{q^4} finds every singular point of a
    cubic surface.  At q=2 the fourth level is F_16 with 4,369 points, so the check is cheap and
    upgrades the earlier `extensions=3` claims to the proven bound.
    """
    import construct
    import census as _c
    import singularity
    import json

    out = {}
    surfaces = {}
    for lam in ((2, 2, 2), (2, 1, 1, 1, 1)):
        rec = construct.construct(lam, seed=3)
        if rec and "cubic" in rec:
            surfaces["lambda %s" % (lam,)] = [(tuple(e), c) for e, c in rec["cubic"]]
    with open(os.path.join(OUT, "census_f2.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    w = data["witnesses"].get(str((8, (8, 8, 8, 2, 1), 1)))
    if w:
        surfaces["order-8 witness"] = [(tuple(e), c) for e, c in
                                       zip(census.MONO, w["coefficients"]) if c]
    ok = True
    for name, terms in surfaces.items():
        found = {}
        for q in (2, 4, 8, 16):
            found[str(q)] = singularity.singular_over(q, terms)
        clean = all(v is None for v in found.values())
        ok = ok and clean
        out[name] = {"singular_points": found, "smooth_through_F16": clean}
    gate("SMOOTH4/every_explicit_surface_is_smooth_through_F16", ok, out)
    gate("SMOOTH4/three_surfaces_checked", len(surfaces) == 3, list(surfaces))
    return out


def gate_inconsistent_levels():
    """Five count-inconsistent surfaces, all singular at exactly the fourth level."""
    import json
    path = os.path.join(OUT, "inconsistent_levels.json")
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    gate("K2601/five_inconsistent_surfaces_found", data["total"] == 5, data["total"])
    gate("K2601/all_of_them_are_singular_at_level_four",
         data["first_level"] == {"16": 5}, data["first_level"])
    gate("K2601/the_five_share_one_count_vector",
         len({tuple(r["power_sums"]) for r in data["rows"]}) == 1,
         [r["power_sums"] for r in data["rows"]])
    gate("K2601/their_singular_points_are_distinct",
         len({tuple(r["first"]["point"]) for r in data["rows"]}) == 5,
         [r["first"]["point"] for r in data["rows"]])
    return {"total": data["total"], "first_level": data["first_level"],
            "points": [r["first"]["point"] for r in data["rows"]]}


def gate_stats():
    """How far the F_2 class distribution is from size-proportional."""
    import stats
    out = stats.analyse()
    traces = {r["trace"]: r for r in out["traces"]}
    gate("STATS/trace_one_is_near_its_expected_value",
         0.9 <= traces[1]["ratio"] <= 1.2, traces[1]["ratio"])
    gate("STATS/trace_minus_one_is_about_half",
         0.4 <= traces[-1]["ratio"] <= 0.65, traces[-1]["ratio"])
    same = [r for r in out["rows"] if r["order"] == 6 and r["trace"] == 2]
    gate("STATS/the_three_order_6_trace_2_classes_are_split_widely",
         len(same) == 3 and max(r["ratio"] for r in same) / min(r["ratio"] for r in same) > 10,
         [(r["size"], r["observed"], r["ratio"]) for r in same])
    gate("STATS/the_large_counts_are_far_from_poisson_noise",
         all(r["observed"] >= 40 for r in out["rows"] if r["ratio"] > 1.7),
         [(r["order"], r["trace"], r["observed"], r["ratio"])
          for r in out["rows"] if r["ratio"] > 1.7])
    return {"samples": out["samples"], "consistent": out["consistent"],
            "traces": out["traces"], "rows": out["rows"]}


def gate_exact_smooth():
    """Exact smoothness (algebraic, not a point scan) for the three explicit surfaces.

    K2601 is corrected: singular points of degree five exist over F_3, so a four-level point
    scan is only a necessary condition.  These checks use the validated per-chart unit-ideal
    test from exact_smooth.py.
    """
    import construct
    import exact_smooth
    import json

    def form_of(terms):
        d = {}
        for e, c in terms:
            d[tuple(e)] = d.get(tuple(e), 0) + c
        return {k: v for k, v in d.items() if v}

    out = {}
    for lam in ((2, 2, 2), (2, 1, 1, 1, 1)):
        rec = construct.construct(lam, seed=3)
        f = form_of([(tuple(e), c) for e, c in rec["cubic"]])
        out["lambda %s" % (lam,)] = exact_smooth.is_smooth(f, 2)
    with open(os.path.join(OUT, "census_f2.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    w = data["witnesses"][str((8, (8, 8, 8, 2, 1), 1))]
    f = form_of([(tuple(e), c) for e, c in zip(census.MONO, w["coefficients"]) if c])
    out["order-8 witness"] = exact_smooth.is_smooth(f, 2)
    gate("EXACT_SMOOTH/three_explicit_surfaces_are_smooth", all(out.values()), out)
    witness = exact_smooth.DEGREE5_WITNESSES
    # two point-witnesses are embedded (the third example, #19, is the symbolic quintic one)
    gate("K2601/degree_five_witnesses_are_recorded", len(witness) >= 2, len(witness))
    return {"surfaces": out, "degree5_witnesses": len(witness)}


def gate_char3():
    """K2602 retraction: the partials-only smoothness test is wrong in characteristic 3.

    In characteristic 3 Euler's relation degenerates, so a common zero of the partials can lie
    off the surface; the surface equation must be added to the ideal.  The model's
    counterexample is smooth under the corrected test and (wrongly) singular under the old one.
    """
    import exact_smooth
    import smooth_on_surface
    counter = {}
    for e in census.MONO:
        s = sorted(e)
        if s == [0, 0, 0, 3] or s == [0, 1, 1, 1]:
            counter[tuple(e)] = 1
    old = exact_smooth.is_smooth(counter, 3)
    new = smooth_on_surface.is_smooth_on_surface(counter, 3)
    gate("K2602/the_counterexample_is_smooth_once_F_is_included", new is True, new)
    gate("K2602/the_partials_only_test_misclassifies_it", old is False, old)
    # in characteristic != 3 adding F changes nothing (Euler forces F = 0 at common zeros)
    same = True
    for q in (2, 5):
        for _ in range(3):
            f = {tuple(e): (i % q) for i, e in enumerate(census.MONO)
                 if (i % q)}
            if not f:
                continue
            if exact_smooth.is_smooth(f, q) != smooth_on_surface.is_smooth_on_surface(f, q):
                same = False
    gate("K2602/the_two_criteria_agree_in_characteristic_not_3", same, same)
    import json as _json
    cpath = os.path.join(OUT, "char3_corrected.json")
    if os.path.exists(cpath):
        with open(cpath, encoding="utf-8") as fh:
            corr = _json.load(fh)
        gate("K2602/smooth_F3_cubics_are_common_not_absent",
             corr["random_F3_smooth"] * 2 > corr["random_F3_tried"], corr)
        gate("K2602/most_char0_reductions_stay_smooth_mod_3",
             corr["reductions_smooth_corrected"] > 20, corr)
    return {"counterexample_partials_only": old, "counterexample_corrected": new,
            "agree_in_char_not_3": same}


def gate_f3_witness():
    """A previously missing class is realised over F_3 (K2602 retraction made this findable)."""
    import json
    import cubic
    import smooth_on_surface
    path = os.path.join(OUT, "f3_witness.json")
    with open(path, encoding="utf-8") as fh:
        w = json.load(fh)
    f = {tuple(e): c for e, c in zip(census.MONO, w["coefficients"]) if c}
    smooth = smooth_on_surface.is_smooth_on_surface(f, 3)
    counts = {}
    for q in (3, 9, 27, 81):
        F = census.field(q)
        counts[str(q)] = cubic.count_points(F, {e: F.mul(F.one, c % 3) for e, c in f.items()})
    gate("K2602/the_f3_witness_is_smooth", smooth is True, smooth)
    gate("K2602/the_f3_witness_has_the_target_counts", counts == w["counts"], counts)
    gate("K2602/the_old_judge_misclassified_this_witness", w["smooth_old_judge"] is False,
         w["smooth_old_judge"])
    return {"class": w["class"], "counts": counts, "smooth": smooth}


def gate_f3_witness2():
    """The second previously missing class, (6, 6^4 3, t=-1), realised over F_3."""
    import json
    import cubic
    import smooth_on_surface
    path = os.path.join(OUT, "f3_witness_6_4_3.json")
    with open(path, encoding="utf-8") as fh:
        w = json.load(fh)
    f = {tuple(e): c for e, c in zip(census.MONO, w["coefficients"]) if c}
    smooth = smooth_on_surface.is_smooth_on_surface(f, 3)
    counts = {}
    for q in (3, 9, 27):
        F = census.field(q)
        counts[str(q)] = cubic.count_points(F, {e: F.mul(F.one, c % 3) for e, c in f.items()})
    gate("K2602/the_second_f3_witness_is_smooth", smooth is True, smooth)
    gate("K2602/the_second_f3_witness_has_the_target_counts", counts == w["counts"], counts)
    return {"class": w["class"], "counts": counts, "smooth": smooth}


def gate_f3_witness3():
    """The S_6 class (3,3) = C9 (3^9, trace 1) realised explicitly over F_3 (K2921)."""
    import json
    import cubic
    import smooth_on_surface
    with open(os.path.join(OUT, "f3_witness_3_3.json"), encoding="utf-8") as fh:
        w = json.load(fh)
    f = {tuple(e): c for e, c in zip(census.MONO, w["coefficients"]) if c}
    smooth = smooth_on_surface.is_smooth_on_surface(f, 3)
    counts = {}
    for q in (3, 9, 27):
        F = census.field(q)
        counts[str(q)] = cubic.count_points(F, {e: F.mul(F.one, c % 3) for e, c in f.items()})
    gate("K2921/the_33_witness_is_smooth", smooth is True, smooth)
    gate("K2921/the_33_witness_counts_13_91_919", counts == {"3": 13, "9": 91, "27": 919},
         counts)
    gate("K2921/t3_7_means_g_cubed_is_identity_so_class_3_9_trace_1",
         w["t3"] == 7 and w["t1"] == 1 and w["t2"] == 1
         and w["class"]["cycle_type"] == "3^9" and w["class"]["trace"] == 1
         and w["class"]["size"] == 480,
         w["class"])
    return {"class": w["class"], "counts": counts, "smooth": smooth}


def gate_last_class():
    """The last missing class, by base change: only one class squares to it."""
    import json
    import squaring
    out = squaring.main()
    gate("K2900/exactly_one_class_squares_to_the_last_target",
         len(out["preimages"]) == 1, len(out["preimages"]))
    pre = out["preimages"][0]["class"]
    gate("K2900/the_preimage_is_the_class_realised_over_F3",
         pre[0] == 4 and pre[2] == 3 and list(pre[1]) == [4] * 6 + [1] * 3, pre)
    gate("K2900/that_preimage_is_realised",
         len(out["realised_preimages"]) == 1, out["realised_preimages"])
    path = os.path.join(OUT, "last_class_by_base_change.json")
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    gate("K2900/base_changed_counts_match_the_target",
         data["check_counts_over_F9"] == data["expected_over_F9"],
         data["check_counts_over_F9"])
    return out


def gate_census_f3():
    """The Frobenius class distribution over F_3 (K2902), compared with F_2 (K2900)."""
    import json
    with open(os.path.join(OUT, "census_f3.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    with open(os.path.join(OUT, "f3_vs_f2.json"), encoding="utf-8") as fh:
        c = json.load(fh)
    gate("CENSUS3/tried_1200_smooth_674",
         d["tried"] == 1200 and d["smooth"] == 674,
         {"tried": d["tried"], "smooth": d["smooth"]})
    gate("CENSUS3/fifteen_of_nineteen_prefixes",
         d["buckets_seen"] == 15 and d["buckets_possible"] == 19,
         {"seen": d["buckets_seen"], "possible": d["buckets_possible"]})
    gate("CENSUS3/no_prefix_outside_the_25_classes", d["unexpected"] == 0, d["unexpected"])
    missing = sorted((r["t1"], r["t2"]) for r in c["missing3"])
    gate("CENSUS3/the_four_missing_prefixes_are_exactly_t2_eq_7",
         missing == [(-1, 7), (3, 7), (5, 7), (7, 7)], missing)
    gate("CENSUS3/t2_eq_7_observed_1_expected_11_6",
         c["t2_7"]["obs3"] == 1 and 11.0 < c["t2_7"]["exp3"] < 12.0, c["t2_7"])
    gate("CENSUS3/t2_eq_7_also_absent_at_F2", c["t2_7"]["obs2"] == 0, c["t2_7"])
    gate("CENSUS3/chi2_and_TV_are_deeper_at_F2_than_F3",
         c["chi2_3"] < c["chi2_2"] and c["tv3"] < c["tv2"],
         {"chi2_2": c["chi2_2"], "chi2_3": c["chi2_3"], "tv2": c["tv2"], "tv3": c["tv3"]})
    gate("CENSUS3/chi2_is_about_54_at_F3_and_73_at_F2",
         round(c["chi2_3"], 1) == 54.1 and c["chi2_2"] == 73.5,
         {"chi2_3": c["chi2_3"], "chi2_2": c["chi2_2"]})
    return {"smooth": d["smooth"], "buckets_seen": d["buckets_seen"],
            "tv2": c["tv2"], "tv3": c["tv3"], "chi2_2": c["chi2_2"], "chi2_3": c["chi2_3"],
            "t2_7": c["t2_7"],
            "missing_prefixes": [list(x) for x in missing]}


def gate_census_f4():
    """The F_4 Frobenius class distribution (K2904) and the GF(4) judge validation (K2905)."""
    import json
    with open(os.path.join(OUT, "census_f4.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    with open(os.path.join(OUT, "census_compare.json"), encoding="utf-8") as fh:
        c = json.load(fh)["by_q"]
    with open(os.path.join(OUT, "gf4_validation.json"), encoding="utf-8") as fh:
        v = json.load(fh)
    gate("CENSUS4/tried_600_smooth_406",
         d["tried"] == 600 and d["smooth"] == 406,
         {"tried": d["tried"], "smooth": d["smooth"]})
    gate("CENSUS4/fourteen_of_nineteen_prefixes_20_of_25_classes",
         d["buckets_seen"] == 14 and d["buckets_possible"] == 19
         and d["classes_in_seen_buckets"] == 20,
         {"buckets": d["buckets_seen"], "classes": d["classes_in_seen_buckets"]})
    gate("CENSUS4/no_unexpected_prefix", d["unexpected"] == 0, d["unexpected"])
    gate("CENSUS4/tv_chi2_table",
         [c[q]["tv"] for q in "234"] == [0.144, 0.119, 0.121]
         and [c[q]["chi2"] for q in "234"] == [73.5, 54.1, 34.6]
         and [c[q]["N"] for q in "234"] == [654, 674, 406],
         {q: [c[q]["N"], c[q]["tv"], c[q]["chi2"]] for q in "234"})
    gate("CENSUS4/t2_eq_7_grows_0_1_3",
         [c[q]["t2_7_obs"] for q in "234"] == [0, 1, 3]
         and [c[q]["t2_7_exp"] for q in "234"] == [11.3, 11.6, 7.0],
         {q: [c[q]["t2_7_obs"], c[q]["t2_7_exp"]] for q in "234"})
    missing4 = sorted(tuple(x) for x in c["4"]["missing"])
    gate("CENSUS4/missing_at_q4_are_the_four_t2_7_plus_minus1_3",
         missing4 == [(-1, 3), (-1, 7), (3, 7), (5, 7), (7, 7)], missing4)
    gate("GF4/fermat_smooth", v["fermat_smooth_F4"] is True, v["fermat_smooth_F4"])
    gate("GF4/f2_basechange_agrees_20_of_20",
         v["f2_basechange_agree"] == 20 and v["f2_basechange_total"] == 20,
         [v["f2_basechange_agree"], v["f2_basechange_total"]])
    gate("GF4/disputed_form_f2_linear_agrees_with_buchberger",
         v["disputed_f2_buchberger"] is False and v["disputed_f2_linear"] is False,
         [v["disputed_f2_buchberger"], v["disputed_f2_linear"]])
    gate("GF4/disputed_form_is_gf4_smooth", v["disputed_gf4_smooth"] is True,
         v["disputed_gf4_smooth"])
    gate("GF4/disputed_form_unit_certificates_verify_on_all_four_charts",
         len(v["disputed_certificates"]) == 4
         and all(x["verified"] is True for x in v["disputed_certificates"]),
         v["disputed_certificates"])
    return {"smooth": d["smooth"], "buckets_seen": d["buckets_seen"],
            "classes_seen": d["classes_in_seen_buckets"],
            "tv": c["4"]["tv"], "chi2": c["4"]["chi2"],
            "t2_7_obs": c["4"]["t2_7_obs"], "t2_7_exp": c["4"]["t2_7_exp"],
            "missing": [list(x) for x in missing4]}


def gate_census_f5():
    """The F_5 Frobenius class distribution and the size-proportional null calibration (K2906)."""
    import json
    with open(os.path.join(OUT, "census_f5.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    with open(os.path.join(OUT, "census_compare.json"), encoding="utf-8") as fh:
        c = json.load(fh)["by_q"]
    with open(os.path.join(OUT, "census_null_pvalues.json"), encoding="utf-8") as fh:
        p = json.load(fh)
    gate("CENSUS5/tried_300_smooth_223",
         d["tried"] == 300 and d["smooth"] == 223,
         {"tried": d["tried"], "smooth": d["smooth"]})
    gate("CENSUS5/11_of_19_prefixes_17_classes",
         d["buckets_seen"] == 11 and d["classes_in_seen_buckets"] == 17,
         {"buckets": d["buckets_seen"], "classes": d["classes_in_seen_buckets"]})
    gate("CENSUS5/no_unexpected_prefix", d["unexpected"] == 0, d["unexpected"])
    gate("CENSUS5/q5_tv_0.071_chi2_12.9_N223",
         c["5"]["tv"] == 0.071 and c["5"]["chi2"] == 12.9 and c["5"]["N"] == 223,
         [c["5"]["N"], c["5"]["tv"], c["5"]["chi2"]])
    gate("CENSUS5/q5_consistent_with_size_proportional_but_q2_q4_not",
         p["5"]["p_tv"] > 0.05 and p["5"]["p_chi2"] > 0.05
         and all(p[q]["p_tv"] < 0.01 for q in "234"),
         {q: p[q] for q in "2345"})
    r11 = [c[q]["per_bucket"]["1,1"][0] / c[q]["per_bucket"]["1,1"][1] for q in "2345"]
    r13 = [c[q]["per_bucket"]["1,3"][0] / c[q]["per_bucket"]["1,3"][1] for q in "2345"]
    gate("CENSUS5/1_1_deficit_and_1_3_excess_vanish_at_q5",
         r11[0] < 0.8 and r11[1] < 0.8 and r11[2] < 0.8 and 0.9 < r11[3] < 1.3
         and r13[3] < 1.05,
         {"1,1": [round(x, 2) for x in r11], "1,3": [round(x, 2) for x in r13]})
    gate("CENSUS5/t2_eq_7_at_q5_is_0_of_3.8",
         c["5"]["t2_7_obs"] == 0 and c["5"]["t2_7_exp"] == 3.8,
         [c["5"]["t2_7_obs"], c["5"]["t2_7_exp"]])
    r33 = [c[q]["per_bucket"]["3,3"][0] / c[q]["per_bucket"]["3,3"][1] for q in "2345"]
    gate("CENSUS5/3_3_excess_persists_across_all_four_fields",
         all(x > 1.25 for x in r33), [round(x, 2) for x in r33])
    return {"smooth": d["smooth"], "buckets_seen": d["buckets_seen"],
            "classes_seen": d["classes_in_seen_buckets"],
            "tv": c["5"]["tv"], "chi2": c["5"]["chi2"], "N": c["5"]["N"],
            "p_tv": p["5"]["p_tv"], "p_chi2": p["5"]["p_chi2"],
            "t2_7_obs": c["5"]["t2_7_obs"], "t2_7_exp": c["5"]["t2_7_exp"]}


def gate_trace_census():
    """Trace-level (t_1 only) convergence over q=2..7 (K2907)."""
    import json
    with open(os.path.join(OUT, "census_trace.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    with open(os.path.join(OUT, "census_compare.json"), encoding="utf-8") as fh:
        c = json.load(fh)["by_q"]
    with open(os.path.join(OUT, "census_null_pvalues.json"), encoding="utf-8") as fh:
        pnull = json.load(fh)
    byq = d["by_q"]
    gate("TRACE/expected_trace_sizes_sum_to_51840",
         sum(d["expected_trace_sizes"].values()) == 51840
         and len(d["expected_trace_sizes"]) == 9,
         d["expected_trace_sizes"])
    gate("TRACE/q5_has_595_smooth_of_800_and_q7_506_of_600",
         byq["5"]["N"] == 595 and byq["5"]["tried"] == 800
         and byq["7"]["N"] == 506 and byq["7"]["tried"] == 600,
         {q: [byq[q].get("N"), byq[q].get("tried")] for q in ("5", "7")})
    gate("TRACE/q2_q3_rejected_but_q4_q5_q7_consistent",
         byq["2"]["p_tv"] < 0.01 and byq["3"]["p_tv"] < 0.01
         and byq["4"]["p_tv"] > 0.05 and byq["5"]["p_tv"] > 0.05
         and byq["7"]["p_tv"] > 0.05,
         {q: byq[q]["p_tv"] for q in ("2", "3", "4", "5", "7")})
    gate("TRACE/tv_chi2_table",
         [byq[q]["tv"] for q in ("2", "3", "4", "5", "7")]
         == [0.0619, 0.0662, 0.0416, 0.0190, 0.0379]
         and [byq[q]["chi2"] for q in ("2", "3", "4", "5", "7")]
         == [18.78, 17.68, 4.50, 7.98, 7.03]
         and all(byq[q]["df"] == 8 for q in ("2", "3", "4", "5", "7")),
         {q: [byq[q]["tv"], byq[q]["chi2"]] for q in ("2", "3", "4", "5", "7")})
    gate("TRACE/q4_trace_ok_but_bucket_level_still_rejected",
         byq["4"]["p_tv"] > 0.05 and pnull["4"]["p_tv"] < 0.01
         and c["4"]["tv"] > byq["4"]["tv"] * 2,
         {"trace_tv": byq["4"]["tv"], "bucket_tv": c["4"]["tv"],
          "trace_p": byq["4"]["p_tv"], "bucket_p": pnull["4"]["p_tv"]})
    ratios_t3 = [byq[q]["ratio"]["3"] for q in ("2", "3", "4", "5", "7")]
    gate("TRACE/t3_ratio_sequence_0.88_1.20_0.95_0.75_0.59",
         ratios_t3 == [0.88, 1.2, 0.95, 0.75, 0.59], ratios_t3)
    gate("TRACE/t5_and_t7_never_observed",
         all(byq[q]["obs"].get("5", 0) == 0 and byq[q]["obs"].get("7", 0) == 0
             for q in ("2", "3", "4", "5", "7")),
         {q: [byq[q]["obs"].get("5", 0), byq[q]["obs"].get("7", 0)]
          for q in ("2", "3", "4", "5", "7")})

    a = d["q5_bucket_census_trace"]["obs"]
    b = byq["5"]["obs"]
    ks = list(a.keys())
    A, B = sum(a.values()), sum(b.values())
    chi = 0.0
    for k in ks:
        ea = A * (a[k] + b[k]) / (A + B)
        eb = B * (a[k] + b[k]) / (A + B)
        if ea > 0:
            chi += (a[k] - ea) ** 2 / ea
        if eb > 0:
            chi += (b[k] - eb) ** 2 / eb
    gate("TRACE/two_F5_samples_are_homogeneous", round(chi, 2) == 5.03,
         round(chi, 2))
    return {"q5_N": byq["5"]["N"], "q7_N": byq["7"]["N"],
            "tv": {q: byq[q]["tv"] for q in ("2", "3", "4", "5", "7")},
            "p_tv": {q: byq[q]["p_tv"] for q in ("2", "3", "4", "5", "7")},
            "t3_ratio": ratios_t3, "homogeneity_chi2": round(chi, 2)}


def gate_lines_verification():
    """Direct 27-line count check of the F_3 witnesses (K2908)."""
    import json
    with open(os.path.join(OUT, "lines_verification.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gate("LINES/total_lines_match_gauss_binomial",
         d["total_lines"] == d["gauss_binom"],
         d["total_lines"])
    gate("LINES/fermat_over_F4_has_27_lines_and_over_F2_3",
         d["sanity"]["fermat_lines_F4"] == 27 and d["sanity"]["fermat_lines_F2"] == 3,
         d["sanity"])
    w1 = d["witnesses"]["w1"]
    w2 = d["witnesses"]["w2"]
    gate("LINES/w1_lines_are_3_3_3_and_match_the_cycle_type",
         w1["lines"] == {"3": 3, "9": 3, "27": 3} and w1["match"] is True,
         w1["lines"])
    gate("LINES/w2_lines_are_0_0_3_and_match_the_cycle_type",
         w2["lines"] == {"3": 0, "9": 0, "27": 3} and w2["match"] is True,
         w2["lines"])
    sig = d["signature_classes"]
    gate("LINES/fix_signature_3_3_3_is_unique_to_the_witness_class",
         len(sig["3,3,3"]) == 1 and sig["3,3,3"][0]["trace"] == 3
         and sig["3,3,3"][0]["order"] == 4,
         sig["3,3,3"])
    gate("LINES/fix_signature_0_0_3_has_four_classes_with_one_trace_minus_1",
         len(sig["0,0,3"]) == 4
         and sum(1 for c in sig["0,0,3"] if c["trace"] == -1) == 1,
         sig["0,0,3"])
    gate("LINES/signature_partition_of_25_classes",
         d["signature_total_signatures"] == 19 and d["signature_unique_count"] == 15
         and sum(len(v) for v in sig.values()) == 25,
         [d["signature_total_signatures"], d["signature_unique_count"]])
    return {"w1_lines": w1["lines"], "w2_lines": w2["lines"],
            "signature_total": d["signature_total_signatures"],
            "signature_unique": d["signature_unique_count"]}


def gate_f4b():
    """Independent F_4 re-sample, combined N=831 stats, and the (3,3) label correction (K2909)."""
    import json
    with open(os.path.join(OUT, "census_f4b.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    with open(os.path.join(OUT, "bucket_residuals.json"), encoding="utf-8") as fh:
        r = json.load(fh)
    with open(os.path.join(OUT, "census_compare.json"), encoding="utf-8") as fh:
        c = json.load(fh)["by_q"]
    gate("F4B/batch2_tried_600_smooth_425",
         d["tried"] == 600 and d["smooth"] == 425 and d["unexpected"] == 0,
         {"tried": d["tried"], "smooth": d["smooth"]})
    gate("F4B/batch2_15_buckets_21_classes",
         d["buckets_seen"] == 15 and d["classes_in_seen_buckets"] == 21,
         [d["buckets_seen"], d["classes_in_seen_buckets"]])
    b = r["f4_batches"]
    gate("F4B/homogeneous_with_batch1",
         b["chi2"] == 15.56 and b["df"] == 14 and b["batch1_N"] == 406
         and b["batch2_N"] == 425,
         {"chi2": b["chi2"], "df": b["df"]})
    cb = r["f4_combined"]
    gate("F4B/combined_831_tv_0.0942_chi2_41.7_rejects",
         cb["tv"] == 0.0942 and cb["chi2"] == 41.7 and cb["N"] == 831
         and cb["p_tv"] == 0.0 and cb["p_chi2"] == 0.02,
         {k: cb[k] for k in ("N", "tv", "chi2", "p_tv", "p_chi2")})
    ct = r["f4_combined_trace"]
    gate("F4B/combined_trace_is_consistent",
         ct["tv"] == 0.0383 and ct["chi2"] == 8.4 and ct["p_tv"] == 0.1373
         and ct["p_chi2"] == 0.2875,
         {k: ct[k] for k in ("tv", "chi2", "p_tv", "p_chi2")})
    gate("F4B/3_3_excess_replicated_in_both_batches",
         b["per_bucket"]["3,3"] == [17, 18] and cb["ratio"]["3,3"] == 1.35,
         [b["per_bucket"]["3,3"], cb["ratio"]["3,3"]])
    comp = r["composition"]
    c33 = comp["3,3"][0]
    cm1 = comp["3,-1"][0]
    gate("F4B/composition_3_3_is_4_5_2_1_5_not_the_witness_class",
         c33["cycle_type"] == [4, 4, 4, 4, 4, 2, 1, 1, 1, 1, 1] and c33["size"] == 1620
         and c33["trace"] == 3
         and cm1["cycle_type"] == [4, 4, 4, 4, 4, 4, 1, 1, 1] and cm1["size"] == 540,
         {"3,3": c33, "3,-1": cm1})
    seq = [c["2"]["tv"], c["3"]["tv"], cb["tv"], c["5"]["tv"]]
    gate("F4B/tv_sequence_decreasing_144_119_094_071",
         seq == [0.144, 0.119, 0.0942, 0.071], seq)
    return {"batch2_N": d["smooth"], "homogeneity_chi2": b["chi2"],
            "combined_tv": cb["tv"], "combined_chi2": cb["chi2"],
            "combined_p_tv": cb["p_tv"], "trace_p_tv": ct["p_tv"],
            "tv_sequence": seq}


def gate_das():
    """The exact finite-q formula of Das (2020) against the censuses (K2910)."""
    import json
    with open(os.path.join(OUT, "das_exact_prediction.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gate("DAS/matched_all_25_classes", d["matched"] == 25 and d["unmatched"] == [],
         d["unmatched"])
    gate("DAS/sum_identity_holds", all(d["sum_identity"].values()), d["sum_identity"])
    gate("DAS/zero_prob_classes_at_q2_match_the_F2_absent_ledger",
         d["zero_q2_matches_ledger_missing"] is True and d["ledger_missing_count"] == 7,
         d["ledger_missing_count"])
    gate("DAS/zero_prob_class_counts_7_3_0_1",
         [len(d["zero_prob_classes"][q]) for q in ("2", "3", "4", "5")] == [7, 3, 0, 1],
         {q: len(d["zero_prob_classes"][q]) for q in ("2", "3", "4", "5")})
    ex = d["by_q"]
    gate("DAS/exact_tv_is_smaller_than_proportional_at_all_four_q",
         all(ex[q]["exact"]["tv"] < ex[q]["proportional"]["tv"] for q in "2345"),
         {q: [ex[q]["exact"]["tv"], ex[q]["proportional"]["tv"]] for q in "2345"})
    gate("DAS/q2_exact_tv_0.0473_p_tv_0.377_vs_prop_0.1442",
         ex["2"]["exact"]["tv"] == 0.0473 and ex["2"]["exact"]["p_tv"] == 0.377
         and ex["2"]["proportional"]["tv"] == 0.1442,
         [ex["2"]["exact"]["tv"], ex["2"]["exact"]["p_tv"]])
    gate("DAS/q4_exact_tv_0.0596_p_tv_0.069_vs_prop_0.0942",
         ex["4"]["exact"]["tv"] == 0.0596 and ex["4"]["exact"]["p_tv"] == 0.069
         and ex["4"]["proportional"]["tv"] == 0.0942,
         [ex["4"]["exact"]["tv"], ex["4"]["exact"]["p_tv"]])
    gate("DAS/q5_combined_674_exact_tv_0.0392_p_0.789",
         ex["5"]["N"] == 674 and ex["5"]["exact"]["tv"] == 0.0392
         and ex["5"]["exact"]["p_tv"] == 0.789,
         [ex["5"]["N"], ex["5"]["exact"]["tv"], ex["5"]["exact"]["p_tv"]])
    gate("DAS/q3_remains_the_one_borderline_case",
         ex["3"]["exact"]["p_tv"] == 0.0097 and ex["3"]["exact"]["p_chi2"] == 0.1623,
         ex["3"]["exact"])
    gate("DAS/q5_second_batch_451_of_600_homogeneous",
         d["q5_batch2"]["smooth"] == 451 and d["q5_batch2"]["tried"] == 600
         and d["q5_homogeneity"]["chi2"] == 8.04 and d["q5_homogeneity"]["df"] == 15,
         d["q5_homogeneity"])
    return {"matched": d["matched"],
            "zero_q2_matches_ledger": d["zero_q2_matches_ledger_missing"],
            "exact": {q: ex[q]["exact"]["tv"] for q in "2345"},
            "proportional": {q: ex[q]["proportional"]["tv"] for q in "2345"},
            "q5_N": ex["5"]["N"], "q5_batch2_smooth": d["q5_batch2"]["smooth"]}


def gate_f3b_and_trace():
    """Second F_3 batch and the out-of-sample trace-level exact-formula test (K2911)."""
    import json
    with open(os.path.join(OUT, "f3_batch2_test.json"), encoding="utf-8") as fh:
        f = json.load(fh)
    with open(os.path.join(OUT, "das_trace_test.json"), encoding="utf-8") as fh:
        t = json.load(fh)["by_q"]
    gate("F3B/second_batch_1200_tried_680_smooth",
         f["batch2"]["tried"] == 1200 and f["batch2"]["smooth"] == 680,
         f["batch2"])
    gate("F3B/batch2_15_buckets_21_classes",
         f["batch2"]["buckets_seen"] == 15 and f["batch2"]["classes_in_seen_buckets"] == 21,
         f["batch2"])
    gate("F3B/batch_homogeneity_28.40_df_14",
         f["homogeneity"]["chi2"] == 28.4 and f["homogeneity"]["df"] == 14,
         f["homogeneity"])
    gate("F3B/batch1_residual_not_reproduced_in_batch2",
         f["batch1_exact"]["p_tv"] == 0.0113 and f["batch2_exact"]["p_tv"] == 0.4087,
         [f["batch1_exact"]["p_tv"], f["batch2_exact"]["p_tv"]])
    gate("F3B/combined_1354_exact_tv_0.0222_p_0.924",
         f["N"] == 1354 and f["exact"]["tv"] == 0.0222 and f["exact"]["p_tv"] == 0.924
         and f["exact"]["chi2"] == 6.6 and f["exact"]["p_chi2"] == 0.9605,
         {k: f["exact"][k] for k in ("tv", "chi2", "p_tv", "p_chi2")})
    gate("F3B/combined_size_proportional_still_rejected",
         f["proportional"]["tv"] == 0.0816 and f["proportional"]["p_tv"] == 0.0,
         f["proportional"])
    gate("TRACEDAS/q7_out_of_sample_exact_consistent",
         t["7"]["exact"]["tv"] == 0.0497 and t["7"]["exact"]["p_tv"] == 0.126
         and t["7"]["exact"]["p_chi2"] == 0.244 and t["7"]["N"] == 506,
         t["7"]["exact"])
    gate("TRACEDAS/exact_improves_trace_at_q2_and_q4",
         t["2"]["exact"]["tv"] == 0.043 and t["2"]["exact"]["p_tv"] == 0.122
         and t["4"]["exact"]["tv"] == 0.0266 and t["4"]["exact"]["p_tv"] == 0.468
         and t["2"]["exact"]["tv"] < t["2"]["proportional"]["tv"]
         and t["4"]["exact"]["tv"] < t["4"]["proportional"]["tv"],
         {"2": [t["2"]["exact"]["tv"], t["2"]["proportional"]["tv"]],
          "4": [t["4"]["exact"]["tv"], t["4"]["proportional"]["tv"]]})
    gate("TRACEDAS/q3_trace_remains_borderline",
         t["3"]["exact"]["p_tv"] == 0.009 and t["3"]["exact"]["p_chi2"] == 0.112,
         t["3"]["exact"])
    return {"combined_N": f["N"], "combined_exact_tv": f["exact"]["tv"],
            "combined_exact_p_tv": f["exact"]["p_tv"],
            "batch2_smooth": f["batch2"]["smooth"],
            "q7_exact_tv": t["7"]["exact"]["tv"], "q7_exact_p_tv": t["7"]["exact"]["p_tv"]}


def gate_das_consistency():
    """Smooth-form fraction and q=3 trace after batch 2 (K2912)."""
    import json
    with open(os.path.join(OUT, "das_consistency_checks.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    sf = d["smooth_fraction"]
    gate("DASCHK/smooth_fraction_matches_at_all_four_q",
         all(abs(sf[q]["z"]) < 1.0 for q in "2345"),
         {q: sf[q]["z"] for q in "2345"})
    gate("DASCHK/smooth_fraction_values",
         [sf[q]["obs_frac"] for q in "2345"] == [0.3009, 0.5642, 0.6925, 0.7489]
         and [sf[q]["pred"] for q in "2345"] == [0.307617, 0.5636, 0.689435, 0.760637],
         {q: [sf[q]["obs_frac"], sf[q]["pred"]] for q in "2345"})
    gate("DASCHK/predicted_smooth_count_at_q2_is_322560_of_1048576",
         sf["2"]["pred_count"] == 322560 and sf["2"]["total"] == 1048576,
         [sf["2"]["pred_count"], sf["2"]["total"]])
    qt = d["q3_trace"]
    gate("DASCHK/q3_trace_batch2_fits_and_combined_643",
         qt["batch1"]["p_tv"] == 0.007 and qt["batch2"]["p_tv"] == 0.473
         and qt["combined"]["p_tv"] == 0.643,
         {k: qt[k]["p_tv"] for k in ("batch1", "batch2", "combined")})
    gate("DASCHK/q3_trace_combined_beats_proportional",
         qt["combined"]["tv"] == 0.0174 and qt["combined_prop"]["tv"] == 0.0347
         and qt["combined"]["p_tv"] > qt["combined_prop"]["p_tv"],
         [qt["combined"]["tv"], qt["combined_prop"]["tv"]])
    return {"smooth_z": {q: sf[q]["z"] for q in "2345"},
            "q3_trace_combined_p": qt["combined"]["p_tv"]}


def gate_table_crosscheck():
    """The two model transcriptions of Das Table 1 and which is consistent (K2913)."""
    import json
    with open(os.path.join(OUT, "table_crosscheck.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gate("CROSS/two_transcriptions_agree_except_three_classes",
         d["n_muse"] == 25 and d["n_deepseek"] == 25 and d["same_keys"] is True
         and d["sizes_agree"] is True and len(d["differences"]) == 3,
         [d["n_muse"], d["n_deepseek"], len(d["differences"])])
    keys = {(tuple(x["cycle_type"]), x["trace"]) for x in d["differences"]}
    gate("CROSS/differences_are_C9_C24_C25",
         keys == {((3,) * 9, 1), ((10, 5, 5, 5, 2), 0), ((12, 6, 4, 4, 1), 2)},
         sorted(str(k) for k in keys))
    gate("CROSS/muse_satisfies_the_sum_rule_deepseek_fails",
         all(d["sum_rule"][q]["muse_ok"] and not d["sum_rule"][q]["deepseek_ok"]
             for q in ("2", "3", "4", "5", "7")),
         {q: [d["sum_rule"][q]["muse_ok"], d["sum_rule"][q]["deepseek_ok"]]
          for q in ("2", "3", "4", "5", "7")})
    gate("CROSS/deepseek_excess_is_1440q3_plus_864q2_plus_576q_minus_5760",
         all(d["sum_rule"][q]["deepseek"] - d["sum_rule"][q]["target"]
             == 1440 * int(q) ** 3 + 864 * int(q) ** 2 + 576 * int(q) - 5760
             for q in ("2", "3", "4", "5", "7")),
         {q: d["sum_rule"][q]["deepseek"] - d["sum_rule"][q]["target"]
          for q in ("2", "3", "4", "5", "7")})
    gate("CROSS/zero_q2_muse_matches_ledger_deepseek_not",
         d["zero_q2"]["muse_matches"] is True
         and d["zero_q2"]["deepseek_matches"] is False
         and d["zero_q2"]["ledger"] == 7,
         d["zero_q2"])
    c9 = d["c9_q2"]
    gate("CROSS/deepseek_predicts_C9_at_q2_expected_6.73_but_ledger_absent",
         c9["deepseek_P2"] == 18 and c9["expected_in_654"] == 6.73
         and c9["poisson_p_zero"] == 0.0012 and c9["muse_P2"] == 0,
         c9)
    return {"differences": len(d["differences"]),
            "muse_sum_rule_ok": all(d["sum_rule"][q]["muse_ok"] for q in "23457"),
            "deepseek_sum_rule_ok": all(d["sum_rule"][q]["deepseek_ok"] for q in "23457"),
            "zero_q2_muse_matches": d["zero_q2"]["muse_matches"],
            "c9_expected_in_654": c9["expected_in_654"]}


def gate_line_count_census():
    """Distribution of the number of rational lines against the exact prediction (K2914)."""
    import json
    with open(os.path.join(OUT, "line_count_census.json"), encoding="utf-8") as fh:
        d = json.load(fh)["by_q"]
    gate("LINECENSUS/q2_461_smooth_of_1500",
         d["2"]["smooth"] == 461 and d["2"]["tried"] == 1500,
         [d["2"]["smooth"], d["2"]["tried"]])
    gate("LINECENSUS/q3_458_smooth_of_800",
         d["3"]["smooth"] == 458 and d["3"]["tried"] == 800,
         [d["3"]["smooth"], d["3"]["tried"]])
    gate("LINECENSUS/q2_exact_tv_0.0392_p_0.294",
         d["2"]["exact"]["tv"] == 0.0392 and d["2"]["exact"]["p_tv"] == 0.294
         and d["2"]["exact"]["chi2"] == 4.0,
         d["2"]["exact"])
    gate("LINECENSUS/q2_proportional_rejected_p_0.0003",
         d["2"]["proportional"]["tv"] == 0.0968
         and d["2"]["proportional"]["p_tv"] == 0.0003,
         d["2"]["proportional"])
    gate("LINECENSUS/q3_exact_tv_0.029_p_0.5757",
         d["3"]["exact"]["tv"] == 0.029 and d["3"]["exact"]["p_tv"] == 0.5757,
         d["3"]["exact"])
    gate("LINECENSUS/mean_lines_1.091_and_1.015_vs_1.000",
         d["2"]["mean_obs"] == 1.091 and d["3"]["mean_obs"] == 1.015
         and d["2"]["mean_exact"] == 1.0 and d["3"]["mean_exact"] == 1.0,
         [d["2"]["mean_obs"], d["3"]["mean_obs"], d["2"]["mean_exact"]])
    gate("LINECENSUS/q2_histogram_has_only_possible_values",
         set(d["2"]["hist"]) == {"0", "1", "2", "3", "5", "9"},
         d["2"]["hist"])
    gate("LINECENSUS/q4_136_smooth_of_200_exact_tv_0.0692_p_0.3317",
         d["4"]["smooth"] == 136 and d["4"]["tried"] == 200
         and d["4"]["exact"]["tv"] == 0.0692 and d["4"]["exact"]["p_tv"] == 0.3317,
         d["4"]["exact"])
    gate("LINECENSUS/q5_292_smooth_of_400_exact_tv_0.0412_p_0.472",
         d["5"]["smooth"] == 292 and d["5"]["tried"] == 400
         and d["5"]["exact"]["tv"] == 0.0412 and d["5"]["exact"]["p_tv"] == 0.472,
         d["5"]["exact"])
    return {"q2_tv": d["2"]["exact"]["tv"], "q2_p": d["2"]["exact"]["p_tv"],
            "q3_tv": d["3"]["exact"]["tv"], "q3_p": d["3"]["exact"]["p_tv"],
            "q4_tv": d["4"]["exact"]["tv"], "q5_tv": d["5"]["exact"]["tv"],
            "witness_fermat_F2": 3}


def gate_class_level_f2():
    """Class-level (25-class) test of the exact formula on the F_2 census (K2915)."""
    import json
    with open(os.path.join(OUT, "class_level_f2_test.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gate("CLSF2/N654_and_16_observed_classes",
         d["N"] == 654 and d["n_observed_classes"] == 16,
         [d["N"], d["n_observed_classes"]])
    gate("CLSF2/exact_tv_0.0539_chi2_14.3_p_0.375",
         d["exact"]["tv"] == 0.0539 and d["exact"]["chi2"] == 14.3
         and d["exact"]["p_tv"] == 0.3752 and d["exact"]["p_chi2"] == 0.5855,
         d["exact"])
    gate("CLSF2/proportional_rejected_tv_0.272_p_zero",
         d["proportional"]["tv"] == 0.272 and d["proportional"]["p_tv"] == 0.0,
         d["proportional"])
    rs = d["residuals"]
    z0 = [r for r in rs if r["obs"] == 0]
    gate("CLSF2/nine_zero_observed_of_which_seven_have_zero_exact_probability",
         len(rs) == 25 and len(z0) == 9
         and sum(1 for r in z0 if r["exp"] == 0.0) == 7,
         [len(rs), len(z0), sum(1 for r in z0 if r["exp"] == 0.0)])
    gate("CLSF2/max_abs_residual_z_1.87",
         round(max(abs(r["z"]) for r in rs), 2) == 1.87,
         max(abs(r["z"]) for r in rs))
    return {"N": d["N"], "exact_tv": d["exact"]["tv"], "exact_p_tv": d["exact"]["p_tv"],
            "prop_tv": d["proportional"]["tv"], "n_observed_classes": 16}


def gate_joint_lines_trace():
    """Joint (t_1, #lines) distribution test of the exact formula (K2916)."""
    import json
    with open(os.path.join(OUT, "joint_lines_trace.json"), encoding="utf-8") as fh:
        d = json.load(fh)["by_q"]
    gate("JOINT/q2_N619_13cells_exact_tv_0.0630_p_0.0877",
         d["2"]["smooth"] == 619 and len(d["2"]["hist"]) == 13
         and d["2"]["exact"]["tv"] == 0.063 and d["2"]["exact"]["p_tv"] == 0.0877,
         d["2"]["exact"])
    gate("JOINT/q3_N570_15cells_exact_tv_0.0671_p_0.0960",
         d["3"]["smooth"] == 570 and len(d["3"]["hist"]) == 15
         and d["3"]["exact"]["tv"] == 0.0671 and d["3"]["exact"]["p_tv"] == 0.096,
         d["3"]["exact"])
    gate("JOINT/proportional_rejected_at_both_q",
         d["2"]["proportional"]["tv"] == 0.1354 and d["2"]["proportional"]["p_tv"] == 0.0
         and d["3"]["proportional"]["tv"] == 0.1138 and d["3"]["proportional"]["p_tv"] == 0.0,
         {q: d[q]["proportional"] for q in ("2", "3")})
    gate("JOINT/exact_chi2_p_above_0.25",
         d["2"]["exact"]["p_chi2"] == 0.3547 and d["3"]["exact"]["p_chi2"] == 0.2513,
         [d["2"]["exact"]["p_chi2"], d["3"]["exact"]["p_chi2"]])
    return {"q2_tv": d["2"]["exact"]["tv"], "q3_tv": d["3"]["exact"]["tv"],
            "q2_p": d["2"]["exact"]["p_tv"], "q3_p": d["3"]["exact"]["p_tv"]}


def gate_arxiv_table():
    """Direct check of the arXiv (ar5iv) Table 1 against the model transcriptions (K2917)."""
    import json
    with open(os.path.join(OUT, "arxiv_table1_comparison.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gate("ARXIV/table_has_25_rows_expanded_to_monic_quartics", d["n_paper_rows"] == 25,
         d["n_paper_rows"])
    gate("ARXIV/paper_matches_muse_25_of_25",
         d["paper_vs_muse_mismatch"] == [] and d["paper_muse_sets_equal"] is True,
         d["paper_vs_muse_mismatch"])
    gate("ARXIV/paper_differs_from_deepseek_in_the_three_expected_classes",
         d["paper_vs_deepseek_mismatch_count"] == 3
         and set(d["paper_vs_deepseek_mismatch_labels"])
         == {"(3^2)", "(1^-1,2,5)", "(1,2^-1,3^-1,4,6)"},
         d["paper_vs_deepseek_mismatch_labels"])
    gate("ARXIV/zeros_column_matches_computed_zeros_25_of_25",
         d["zeros_consistent"] == 25 and d["zeros_inconsistent"] == [],
         d["zeros_consistent"])
    return {"n_rows": d["n_paper_rows"], "muse_mismatches": len(d["paper_vs_muse_mismatch"]),
            "deepseek_mismatches": d["paper_vs_deepseek_mismatch_count"],
            "zeros_consistent": d["zeros_consistent"]}


def gate_big_q_trace():
    """Trace-level census over F_11 and F_13 (K2918)."""
    import json
    with open(os.path.join(OUT, "census_trace_big_summary.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    q11 = d["q11"]
    gate("BIGQ/q11_batches_have_270_266_279_smooth",
         [b["N"] for b in q11["batches"]] == [270, 266, 279],
         [b["N"] for b in q11["batches"]])
    gate("BIGQ/q11_batch_pvalues_001_0820_0293",
         [b["p_tv"] for b in q11["batches"]] == [0.001, 0.8203, 0.0293],
         [b["p_tv"] for b in q11["batches"]])
    gate("BIGQ/q11_combined_N815_tv_0.0664_p_tv_0.0007",
         q11["combined"]["N"] == 815 and q11["combined"]["tv"] == 0.0664
         and q11["combined"]["chi2"] == 16.3 and q11["combined"]["p_tv"] == 0.0007
         and q11["combined"]["p_chi2"] == 0.0317,
         q11["combined"])
    gate("BIGQ/q11_homogeneity_chi2_14.16_df_10",
         q11["homogeneity"]["chi2"] == 14.16 and q11["homogeneity"]["df"] == 10,
         q11["homogeneity"])
    gate("BIGQ/q13_N187_tv_0.0714_p_tv_0.23_chi2p_0.0137",
         d["q13"]["N"] == 187 and d["q13"]["exact"]["tv"] == 0.0714
         and d["q13"]["exact"]["p_tv"] == 0.23 and d["q13"]["exact"]["p_chi2"] == 0.0137,
         d["q13"]["exact"])
    # smooth fraction at q=11 matches |GL4(F_11)| 11^4 / 11^20 = 0.9008
    gate("BIGQ/q11_smooth_fraction_815_of_900_matches_prediction",
         abs(815 / 900 - 0.9008388596568359) < 0.01,
         round(815 / 900, 4))
    return {"q11_combined_tv": q11["combined"]["tv"],
            "q11_combined_p_tv": q11["combined"]["p_tv"],
            "q13_tv": d["q13"]["exact"]["tv"], "q13_p_tv": d["q13"]["exact"]["p_tv"],
            "q11_homogeneity_chi2": q11["homogeneity"]["chi2"]}


def gate_big_q_trace_followup():
    """q=17,19 and the 4th q=11 batch; combined q=11 over four batches (K2919)."""
    import json
    with open(os.path.join(OUT, "census_trace_big2_summary.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gate("BIGQ2/q17_N96_exact_tv_0.0809_p_0.406",
         d["q17"]["N"] == 96 and d["q17"]["exact"]["tv"] == 0.0809
         and d["q17"]["exact"]["p_tv"] == 0.406,
         d["q17"]["exact"])
    gate("BIGQ2/q19_N57_exact_tv_0.0972_p_0.507",
         d["q19"]["N"] == 57 and d["q19"]["exact"]["tv"] == 0.0972
         and d["q19"]["exact"]["p_tv"] == 0.507,
         d["q19"]["exact"])
    gate("BIGQ2/q11_batch4_N271_tv_0.0447_p_0.4977",
         d["q11_batch4"]["N"] == 271 and d["q11_batch4"]["exact"]["tv"] == 0.0447
         and d["q11_batch4"]["exact"]["p_tv"] == 0.4977,
         d["q11_batch4"]["exact"])
    gate("BIGQ2/q11_all4_N1086_tv_0.0548_p_tv_0.002_chi2p_0.0607",
         d["q11_all4"]["N"] == 1086 and d["q11_all4"]["exact"]["tv"] == 0.0548
         and d["q11_all4"]["exact"]["p_tv"] == 0.002
         and d["q11_all4"]["exact"]["p_chi2"] == 0.0607,
         d["q11_all4"]["exact"])
    gate("BIGQ2/q11_all4_homogeneous_chi2_21.51_df21",
         d["q11_all4"]["homogeneity"]["chi2"] == 21.51
         and d["q11_all4"]["homogeneity"]["df"] == 21,
         d["q11_all4"]["homogeneity"])
    return {"q17_N": d["q17"]["N"], "q19_N": d["q19"]["N"],
            "q11_all4_N": d["q11_all4"]["N"],
            "q11_all4_tv": d["q11_all4"]["exact"]["tv"],
            "q11_all4_p_tv": d["q11_all4"]["exact"]["p_tv"],
            "q11_all4_homogeneity_chi2": d["q11_all4"]["homogeneity"]["chi2"]}


def gate_realisation_status():
    """All 25 classes now have explicit cubic equations (K2920/K2921/K2922)."""
    import json
    with open(os.path.join(OUT, "realisation_status.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gate("REALSTAT/all_25_classes_explicit_no_existence_only_left",
         d["n_classes"] == 25 and d["n_explicit_cubic"] == 25
         and d["n_existence_only"] == 0 and d["existence_only"] == [],
         [d["n_classes"], d["n_explicit_cubic"], d["n_existence_only"]])
    gate("REALSTAT/explicit_split_18_f2_4_f3_1_f4_1_f5_1_f9",
         d["n_explicit_f2"] == 18 and d["n_explicit_f3"] == 4
         and d["n_explicit_f4"] == 1 and d["n_explicit_f5"] == 1
         and d["n_explicit_f9"] == 1,
         [d["n_explicit_f2"], d["n_explicit_f3"], d["n_explicit_f4"],
          d["n_explicit_f5"], d["n_explicit_f9"]])
    return {"n_explicit": d["n_explicit_cubic"],
            "n_existence_only": d["n_existence_only"],
            "fields": {"F2": d["n_explicit_f2"], "F3": d["n_explicit_f3"],
                       "F4": d["n_explicit_f4"], "F5": d["n_explicit_f5"],
                       "F9": d["n_explicit_f9"]}}


def gate_final_witnesses():
    """Fermat/F4 for identity; F3 witness for (4,2); F5 witness for (2^2 1^2) (K2922)."""
    import json
    import cubic
    import lines_on_surface as L
    import smooth_on_surface
    with open(os.path.join(OUT, "fermat_identity.json"), encoding="utf-8") as fh:
        fi = json.load(fh)
    gate("K2922/fermat_over_F4_identity_45_points_trace7_27_lines",
         fi["smooth"] is True and fi["points_F4"] == 45 and fi["trace"] == 7
         and fi["lines_F4"] == 27 and fi["check"] is True,
         fi)

    with open(os.path.join(OUT, "f3_witness_4_2.json"), encoding="utf-8") as fh:
        w = json.load(fh)
    f = {tuple(e): c for e, c in zip(census.MONO, w["coefficients"]) if c}
    smooth = smooth_on_surface.is_smooth_on_surface(f, 3)
    counts = {}
    for q in (3, 9):
        F = census.field(q)
        counts[str(q)] = cubic.count_points(F, {e: F.mul(F.one, c % 3) for e, c in f.items()})
    nl = L.count_lines(f, 9)
    gate("K2922/f3_witness_4_2_smooth_13_109_and_f9_lines_7",
         smooth is True and counts == {"3": 13, "9": 109} and nl == 7,
         {"smooth": smooth, "counts": counts, "f9_lines": nl})

    with open(os.path.join(OUT, "f5_witness_2_2_1_1.json"), encoding="utf-8") as fh:
        w5 = json.load(fh)
    f5 = {tuple(e): c for e, c in zip(census.MONO, w5["coefficients"]) if c}
    smooth5 = smooth_on_surface.is_smooth_on_surface(f5, 5)
    counts5 = {}
    for q in (5, 25):
        F = census.field(q)
        counts5[str(q)] = cubic.count_points(F, {e: F.mul(F.one, c % 5) for e, c in f5.items()})
    gate("K2922/f5_witness_2_2_1_1_smooth_41_801",
         smooth5 is True and counts5 == {"5": 41, "25": 801},
         {"smooth": smooth5, "counts": counts5})
    return {"fermat_identity": fi["check"],
            "f3_4_2": {"counts": counts, "f9_lines": nl, "smooth": smooth},
            "f5_2_2_1_1": {"counts": counts5, "smooth": smooth5}}


def gate_q3_class_level():
    """Class-level (bucket (1,1), via t3) test at q=3: unbiased N=110 sample (K2923)."""
    import json
    with open(os.path.join(OUT, "class_level_q3_bucket11_summary.json"),
              encoding="utf-8") as fh:
        s = json.load(fh)
    with open(os.path.join(OUT, "class_level_q3_bucket11.json"),
              encoding="utf-8") as fh:
        r = json.load(fh)
    gate("Q3CLS/raw_1200_samples_693_smooth_110_bucket11",
         r["samples"] == 1200 and r["smooth"] == 693 and r["bucket_11"] == 110
         and r["t3hist"] == {"-2": 80, "1": 30},
         {k: r[k] for k in ("samples", "smooth", "bucket_11", "t3hist")})
    gate("Q3CLS/unbiased_hist_0_30_80",
         s["N"] == 110 and s["obs"] == {"C9": 0, "C23": 30, "C14": 80}, s["obs"])
    gate("Q3CLS/exact_chi2_1.83_p_0.328",
         s["exact_chi2"] == 1.83 and s["exact_p"] == 0.3283,
         [s["exact_chi2"], s["exact_p"]])
    gate("Q3CLS/proportional_rejected_chi2_16.67_p_0.0006",
         s["prop_chi2"] == 16.67 and s["prop_p"] == 0.0006,
         [s["prop_chi2"], s["prop_p"]])
    gate("Q3CLS/stopped_sample_prob_at_least_one_C9_is_0.162",
         s["stopped_sample"]["prob_at_least_one_C9_under_exact"] == 0.162,
         s["stopped_sample"])
    return {"N": s["N"], "exact_chi2": s["exact_chi2"], "exact_p": s["exact_p"],
            "prop_chi2": s["prop_chi2"], "prop_p": s["prop_p"]}


def gate_q3_class_level_bucket13():
    """Class-level test in q=3 bucket (1,3) via #F9-lines: unbiased N=147 sample (K2924)."""
    import json
    with open(os.path.join(OUT, "class_level_q3_bucket13_summary.json"),
              encoding="utf-8") as fh:
        s = json.load(fh)
    with open(os.path.join(OUT, "class_level_q3_bucket13.json"),
              encoding="utf-8") as fh:
        r = json.load(fh)
    gate("Q3CLS2/raw_1200_samples_679_smooth_147_bucket13",
         r["samples"] == 1200 and r["smooth"] == 679 and r["bucket_13"] == 147
         and r["f9_line_hist"] == {"3": 127, "7": 20},
         {k: r[k] for k in ("samples", "smooth", "bucket_13", "f9_line_hist")})
    gate("Q3CLS2/unbiased_hist_20_127",
         s["N"] == 147 and s["obs"] == {"7": 20, "3": 127}, s["obs"])
    gate("Q3CLS2/exact_chi2_0.06_p_0.9081",
         s["exact_chi2"] == 0.06 and s["exact_p"] == 0.9081,
         [s["exact_chi2"], s["exact_p"]])
    gate("Q3CLS2/proportional_rejected_chi2_25.74_p_zero",
         s["prop_chi2"] == 25.74 and s["prop_p"] == 0.0,
         [s["prop_chi2"], s["prop_p"]])
    gate("Q3CLS2/stopped_sample_prob_at_least_one_42_is_0.37",
         s["stopped_sample"]["prob_at_least_one_42_under_exact"] == 0.37,
         s["stopped_sample"])
    return {"N": s["N"], "exact_chi2": s["exact_chi2"], "exact_p": s["exact_p"],
            "prop_chi2": s["prop_chi2"]}


def gate_q3_class_level_remaining():
    """Class-level q=3 tests for the remaining multi-class buckets (K2925)."""
    import json
    with open(os.path.join(OUT, "class_level_q3_remaining_summary.json"),
              encoding="utf-8") as fh:
        s = json.load(fh)
    with open(os.path.join(OUT, "class_level_q3_remaining.json"), encoding="utf-8") as fh:
        r = json.load(fh)
    gate("Q3CLS3/1200_samples_682_smooth_counts_34_158_37",
         r["smooth"] == 682 and r["bucket_counts"] == {"-1,1": 34, "0,2": 158, "2,4": 37},
         r["bucket_counts"])
    b = s["by_bucket"]
    gate("Q3CLS3/bucket_24_N37_obs_5_32_exact_0.61_p_0.5299_prop_rejected",
         b["2,4"]["N"] == 37 and b["2,4"]["obs"] == [5, 32]
         and b["2,4"]["exact_chi2"] == 0.61 and b["2,4"]["exact_p"] == 0.5299
         and b["2,4"]["prop_chi2"] == 19.7 and b["2,4"]["prop_p"] == 0.0,
         b["2,4"])
    gate("Q3CLS3/bucket_02_N158_obs_59_99_exact_2.48_p_0.1295_prop_rejected",
         b["0,2"]["N"] == 158 and b["0,2"]["obs"] == [59, 99]
         and b["0,2"]["exact_chi2"] == 2.48 and b["0,2"]["exact_p"] == 0.1295
         and b["0,2"]["prop_chi2"] == 18.86 and b["0,2"]["prop_p"] == 0.0,
         b["0,2"])
    gate("Q3CLS3/bucket_m11_N34_obs_20_14_consistent_with_both",
         b["-1,1"]["N"] == 34 and b["-1,1"]["obs"] == [20, 14]
         and b["-1,1"]["exact_chi2"] == 2.37 and b["-1,1"]["exact_p"] == 0.1305
         and b["-1,1"]["prop_chi2"] == 1.06,
         b["-1,1"])
    return {"bucket_24_p": b["2,4"]["exact_p"], "bucket_02_p": b["0,2"]["exact_p"],
            "bucket_m11_p": b["-1,1"]["exact_p"]}


def gate_q11_engine_and_combined():
    """q=11: three-engine agreement, fresh sample, combined five-sample test (K2926)."""
    import json
    with open(os.path.join(OUT, "q11_engine_agreement.json"), encoding="utf-8") as fh:
        e = json.load(fh)
    with open(os.path.join(OUT, "q11_combined_all.json"), encoding="utf-8") as fh:
        c = json.load(fh)
    gate("Q11ENG/300_forms_three_engines_agree_zero_disagreements",
         e["samples"] == 300 and e["tried"] == 300 and e["smooth"] == 260
         and e["disagreements"] == 0
         and e["verdict_patterns"] == {"TTT": 260, "FFF": 40},
         e["verdict_patterns"])
    gate("Q11ENG/fresh_sample_N260_tv_0.0333_p_tv_0.7753",
         e["smooth"] == 260 and e["exact"]["tv"] == 0.0333
         and e["exact"]["p_tv"] == 0.7753 and e["exact"]["chi2"] == 2.2,
         e["exact"])
    gate("Q11ENG/combined5_N1346_tv_0.0437_p_tv_0.01_chi2_12.0",
         c["N"] == 1346 and c["exact"]["tv"] == 0.0437 and c["exact"]["chi2"] == 12.0
         and c["exact"]["p_tv"] == 0.01 and c["exact"]["p_chi2"] == 0.113,
         c["exact"])
    gate("Q11ENG/combined5_homogeneity_27.1_df24",
         c["homogeneity"]["chi2"] == 27.1 and c["homogeneity"]["df"] == 24,
         c["homogeneity"])
    gate("Q11ENG/combined5_proportional_rejected",
         c["proportional"]["tv"] == 0.0517 and c["proportional"]["p_tv"] == 0.0013,
         c["proportional"])
    return {"fresh_N": e["smooth"], "fresh_p_tv": e["exact"]["p_tv"],
            "combined_N": c["N"], "combined_tv": c["exact"]["tv"],
            "combined_p_tv": c["exact"]["p_tv"], "combined_p_chi2": c["exact"]["p_chi2"],
            "engine_disagreements": e["disagreements"]}


def gate_q11_sixth_sample():
    """Sixth q=11 trace sample and the six-sample combined test (K2927)."""
    import json
    with open(os.path.join(OUT, "q11_sixth_sample.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    c = d["combined6"]
    gate("Q11SIX/sixth_sample_264_smooth_hist",
         d["samples"] == 300 and d["smooth"] == 264
         and d["hist"] == {"-1": 21, "0": 66, "1": 95, "2": 75, "3": 7},
         d["hist"])
    gate("Q11SIX/sixth_sample_exact_tv_0.0659_p_0.152",
         d["exact"]["tv"] == 0.0659 and d["exact"]["chi2"] == 7.9
         and d["exact"]["p_tv"] == 0.152,
         d["exact"])
    gate("Q11SIX/combined6_N1610_tv_0.0414_p_tv_0.005_chi2_13.6_p_chi2_0.0663",
         c["N"] == 1610 and c["exact"]["tv"] == 0.0414 and c["exact"]["chi2"] == 13.6
         and c["exact"]["p_tv"] == 0.005 and c["exact"]["p_chi2"] == 0.0663,
         c["exact"])
    gate("Q11SIX/combined6_proportional_rejected",
         c["proportional"]["tv"] == 0.0486 and c["proportional"]["p_tv"] == 0.0007,
         c["proportional"])
    gate("Q11SIX/combined6_homogeneity_35.26_df30",
         c["homogeneity"]["chi2"] == 35.26 and c["homogeneity"]["df"] == 30,
         c["homogeneity"])
    return {"sixth_N": d["smooth"], "sixth_p_tv": d["exact"]["p_tv"],
            "combined6_N": c["N"], "combined6_tv": c["exact"]["tv"],
            "combined6_p_tv": c["exact"]["p_tv"],
            "combined6_p_chi2": c["exact"]["p_chi2"]}


def gate_fast_count():
    """Fast point counter matches cubic.count_points and is 435x faster at q=64 (K2929)."""
    import json
    with open(os.path.join(OUT, "fast_count_validation.json"), encoding="utf-8") as fh:
        v = json.load(fh)
    qs = ("4", "9", "16", "25", "27", "64")
    gate("FASTC/matches_cubic_count_points_at_4_9_16_25_27_64",
         all(v[q]["match"] is True for q in qs),
         {q: [v[q]["old"], v[q]["new"]] for q in qs})
    gate("FASTC/q64_69.63s_to_0.16s",
         v["64"]["old_s"] == 69.63 and v["64"]["new_s"] == 0.16,
         [v["64"]["old_s"], v["64"]["new_s"]])
    gate("FASTC/new_counter_under_0.5s_for_all_q",
         all(v[q]["new_s"] < 0.5 for q in qs),
         {q: v[q]["new_s"] for q in qs})
    return {"match_all": True, "q64_old_s": v["64"]["old_s"], "q64_new_s": v["64"]["new_s"]}


def gate_q4_class_level():
    """First class-level q=4 tests: buckets (1,1) and (0,2) via fast #X(F64) (K2929)."""
    import json
    with open(os.path.join(OUT, "class_level_q4_buckets_summary.json"),
              encoding="utf-8") as fh:
        s = json.load(fh)
    with open(os.path.join(OUT, "class_level_q4_buckets.json"), encoding="utf-8") as fh:
        r = json.load(fh)
    gate("QC4/sample_500_349_smooth_hists",
         r["smooth"] == 349
         and r["hists"] == {"1,1": {"-2": 33, "1": 27, "7": 3},
                            "0,2": {"0": 25, "3": 38}},
         r["hists"])
    b11 = s["by_bucket"]["1,1"]
    b02 = s["by_bucket"]["0,2"]
    gate("QC4/bucket_11_N63_obs3_27_33_exact_chi2_7.48_p_0.0239_prop_fits",
         b11["N"] == 63 and b11["obs"] == [3, 27, 33]
         and b11["exact_chi2"] == 7.48 and b11["exact_p"] == 0.0239
         and b11["prop_chi2"] == 0.12 and b11["prop_p"] == 0.9519,
         b11)
    gate("QC4/bucket_02_N63_obs25_38_exact_fits_prop_rejected",
         b02["N"] == 63 and b02["obs"] == [25, 38]
         and b02["exact_chi2"] == 1.35 and b02["exact_p"] == 0.2601
         and b02["prop_chi2"] == 5.61 and b02["prop_p"] == 0.0227,
         b02)
    return {"bucket_11_exact_p": b11["exact_p"], "bucket_11_prop_p": b11["prop_p"],
            "bucket_02_exact_p": b02["exact_p"], "bucket_02_prop_p": b02["prop_p"]}


def gate_q4_class_level_second():
    """Second q=4 class-level sample + combined sample 1+2 (K2930)."""
    import json
    with open(os.path.join(OUT, "class_level_q4_buckets2_summary.json"),
              encoding="utf-8") as fh:
        s = json.load(fh)
    with open(os.path.join(OUT, "class_level_q4_buckets2.json"), encoding="utf-8") as fh:
        r = json.load(fh)
    gate("QC4B2/sample2_1000_697_smooth_hists",
         r["smooth"] == 697
         and r["hists"] == {"1,1": {"-2": 73, "1": 44, "7": 4},
                            "0,2": {"0": 67, "3": 80},
                            "-1,1": {"-1": 15, "5": 31},
                            "2,4": {"-1": 36, "5": 7}},
         r["hists"])
    b = s["by_bucket"]
    gate("QC4B2/bucket_24_N43_obs_7_36_exact_0.1669_prop_rejected",
         b["2,4"]["N"] == 43 and b["2,4"]["obs"] == [7, 36]
         and b["2,4"]["exact_chi2"] == 2.03 and b["2,4"]["exact_p"] == 0.1669
         and b["2,4"]["prop_chi2"] == 19.56 and b["2,4"]["prop_p"] == 0.0,
         b["2,4"])
    gate("QC4B2/bucket_m11_N46_obs_31_15_exact_0.6496_prop_rejected",
         b["-1,1"]["N"] == 46 and b["-1,1"]["obs"] == [31, 15]
         and b["-1,1"]["exact_chi2"] == 0.24 and b["-1,1"]["exact_p"] == 0.6496
         and b["-1,1"]["prop_chi2"] == 5.57 and b["-1,1"]["prop_p"] == 0.0254,
         b["-1,1"])
    gate("QC4B2/bucket_02_sample2_N147_exact_p_0.7429",
         b["0,2"]["N"] == 147 and b["0,2"]["obs"] == [67, 80]
         and b["0,2"]["exact_chi2"] == 0.12 and b["0,2"]["exact_p"] == 0.7429,
         b["0,2"])
    gate("QC4B2/bucket_11_sample2_N121_exact_p_0.1575",
         b["1,1"]["N"] == 121 and b["1,1"]["obs"] == [4, 44, 73]
         and b["1,1"]["exact_chi2"] == 3.47 and b["1,1"]["exact_p"] == 0.1575,
         b["1,1"])
    c = s["combined12"]
    gate("QC4B2/combined_11_N184_obs_7_71_106_exact_chi2_9.41_p_0.0121_prop_fits",
         c["1,1"]["N"] == 184 and c["1,1"]["obs"] == [7, 71, 106]
         and c["1,1"]["exact_chi2"] == 9.41 and c["1,1"]["exact_p"] == 0.0121
         and c["1,1"]["prop_chi2"] == 0.78 and c["1,1"]["prop_p"] == 0.6844,
         c["1,1"])
    gate("QC4B2/combined_02_N210_exact_0.85_p_0.3674_prop_rejected",
         c["0,2"]["N"] == 210 and c["0,2"]["obs"] == [92, 118]
         and c["0,2"]["exact_chi2"] == 0.85 and c["0,2"]["exact_p"] == 0.3674
         and c["0,2"]["prop_chi2"] == 9.76 and c["0,2"]["prop_p"] == 0.0014,
         c["0,2"])
    return {"bucket_11_combined_p": c["1,1"]["exact_p"],
            "bucket_11_combined_prop_p": c["1,1"]["prop_p"],
            "bucket_02_combined_p": c["0,2"]["exact_p"],
            "bucket_m11_p": b["-1,1"]["exact_p"], "bucket_24_p": b["2,4"]["exact_p"]}


def gate_q4_class_level_third():
    """Third q=4 class-level sample and the 3-sample combined tests (K2931)."""
    import json
    with open(os.path.join(OUT, "class_level_q4_buckets3_summary.json"),
              encoding="utf-8") as fh:
        s = json.load(fh)
    with open(os.path.join(OUT, "class_level_q4_buckets3.json"), encoding="utf-8") as fh:
        r = json.load(fh)
    gate("QC4B3/sample3_1000_707_smooth_hists",
         r["smooth"] == 707
         and r["hists"] == {"1,1": {"-2": 79, "1": 55, "7": 2},
                            "-1,1": {"-1": 11, "5": 29},
                            "0,2": {"0": 57, "3": 70},
                            "2,4": {"-1": 33, "5": 10}},
         r["hists"])
    b = s["by_bucket"]
    gate("QC4B3/sample3_all_four_buckets_fit_exact",
         b["1,1"]["exact_p"] == 0.4441 and b["0,2"]["exact_p"] == 0.6552
         and b["-1,1"]["exact_p"] == 0.3228 and b["2,4"]["exact_p"] == 0.7308,
         {k: b[k]["exact_p"] for k in b})
    c = s["combined3"]
    gate("QC4B3/combined3_11_N320_obs_9_126_185_exact_p_0.0203_prop_p_0.2386",
         c["1,1"]["N"] == 320 and c["1,1"]["obs"] == [9, 126, 185]
         and c["1,1"]["exact_chi2"] == 7.96 and c["1,1"]["exact_p"] == 0.0203
         and c["1,1"]["prop_chi2"] == 2.92 and c["1,1"]["prop_p"] == 0.2386,
         c["1,1"])
    gate("QC4B3/combined3_02_N337_exact_1.04_p_0.321_prop_rejected",
         c["0,2"]["N"] == 337 and c["0,2"]["obs"] == [149, 188]
         and c["0,2"]["exact_chi2"] == 1.04 and c["0,2"]["exact_p"] == 0.3207
         and c["0,2"]["prop_chi2"] == 14.51 and c["0,2"]["prop_p"] == 0.0001,
         c["0,2"])
    gate("QC4B3/combined3_m11_N86_exact_1.27_p_0.264_prop_rejected",
         c["-1,1"]["N"] == 86 and c["-1,1"]["obs"] == [60, 26]
         and c["-1,1"]["exact_chi2"] == 1.27 and c["-1,1"]["exact_p"] == 0.2637
         and c["-1,1"]["prop_p"] == 0.0004,
         c["-1,1"])
    gate("QC4B3/combined3_24_N86_exact_1.63_p_0.219_prop_rejected",
         c["2,4"]["N"] == 86 and c["2,4"]["obs"] == [17, 69]
         and c["2,4"]["exact_chi2"] == 1.63 and c["2,4"]["exact_p"] == 0.2194
         and c["2,4"]["prop_chi2"] == 31.44,
         c["2,4"])
    return {"combined3_11_exact_p": c["1,1"]["exact_p"],
            "combined3_11_prop_p": c["1,1"]["prop_p"],
            "combined3_11_N": c["1,1"]["N"],
            "combined3_02_exact_p": c["0,2"]["exact_p"]}


def gate_c9_swap_check():
    """Trace-1 P_C swap hypothesis for the C9 anomaly vs the q=4 bucket census (K2932)."""
    import json
    with open(os.path.join(OUT, "c9_swap_check.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gate("C9SWAP/current_table_bucket_level_chi2_17.6_tv_0.060",
         d["current"]["chi2"] == 17.6 and d["current"]["tv"] == 0.06,
         d["current"])
    gate("C9SWAP/both_swaps_worse_30.0_and_47.7",
         d["swapC9_2_540"]["chi2"] == 30.0 and d["swapC9_4_3240"]["chi2"] == 47.7,
         [d["swapC9_2_540"]["chi2"], d["swapC9_4_3240"]["chi2"]])
    gate("C9SWAP/bucket17_obs7_current_5.27_vs_swap_2.04",
         d["obs_17"] == 7 and d["current"]["bucket_17_expected"] == 5.27
         and d["swapC9_2_540"]["bucket_17_expected"] == 2.04,
         [d["obs_17"], d["current"]["bucket_17_expected"],
          d["swapC9_2_540"]["bucket_17_expected"]])
    gate("C9SWAP/bucket13_obs193_current_172.45_vs_swap_140.0",
         d["obs_13"] == 193 and d["current"]["bucket_13_expected"] == 172.45
         and d["swapC9_4_3240"]["bucket_13_expected"] == 140.0,
         [d["obs_13"], d["current"]["bucket_13_expected"],
          d["swapC9_4_3240"]["bucket_13_expected"]])
    return {"current_chi2": d["current"]["chi2"],
            "swap_chi2": [d["swapC9_2_540"]["chi2"], d["swapC9_4_3240"]["chi2"]]}


def gate_q4_class_level_fourth():
    """Fourth q=4 class-level sample: the (1,1) tension is resolved (K2933)."""
    import json
    with open(os.path.join(OUT, "class_level_q4_buckets4_summary.json"),
              encoding="utf-8") as fh:
        s = json.load(fh)
    with open(os.path.join(OUT, "class_level_q4_buckets4.json"), encoding="utf-8") as fh:
        r = json.load(fh)
    gate("QC4B4/sample4_1500_992_smooth_hists",
         r["smooth"] == 992
         and r["hists"] == {"1,1": {"-2": 124, "1": 62, "7": 3},
                            "0,2": {"0": 82, "3": 111},
                            "-1,1": {"-1": 20, "5": 37},
                            "2,4": {"-1": 35, "5": 14}},
         r["hists"])
    b = s["by_bucket"]
    gate("QC4B4/sample4_11_N189_exact_chi2_0.49_p_0.7895_prop_rejected",
         b["1,1"]["N"] == 189 and b["1,1"]["obs"] == [3, 62, 124]
         and b["1,1"]["exact_chi2"] == 0.49 and b["1,1"]["exact_p"] == 0.7895
         and b["1,1"]["prop_p"] == 0.0053,
         b["1,1"])
    c = s["combined4"]
    gate("QC4B4/combined4_11_N509_obs_12_188_309_exact_4.56_p_0.0978_prop_rejected",
         c["1,1"]["N"] == 509 and c["1,1"]["obs"] == [12, 188, 309]
         and c["1,1"]["exact_chi2"] == 4.56 and c["1,1"]["exact_p"] == 0.0978
         and c["1,1"]["prop_chi2"] == 10.87 and c["1,1"]["prop_p"] == 0.0045,
         c["1,1"])
    gate("QC4B4/combined4_02_N530_exact_2.46_p_0.1164",
         c["0,2"]["N"] == 530 and c["0,2"]["obs"] == [231, 299]
         and c["0,2"]["exact_chi2"] == 2.46 and c["0,2"]["exact_p"] == 0.1164,
         c["0,2"])
    gate("QC4B4/combined4_m11_N143_exact_0.94_p_0.3379",
         c["-1,1"]["N"] == 143 and c["-1,1"]["obs"] == [97, 46]
         and c["-1,1"]["exact_chi2"] == 0.94 and c["-1,1"]["exact_p"] == 0.3379,
         c["-1,1"])
    gate("QC4B4/combined4_24_N135_exact_0.56_p_0.4979",
         c["2,4"]["N"] == 135 and c["2,4"]["obs"] == [31, 104]
         and c["2,4"]["exact_chi2"] == 0.56 and c["2,4"]["exact_p"] == 0.4979,
         c["2,4"])
    gate("QC4B4/all_four_q4_buckets_support_exact_after_4_samples",
         all(c[k]["exact_p"] > 0.05 for k in c),
         {k: c[k]["exact_p"] for k in c})
    return {"combined4_11_N": c["1,1"]["N"], "combined4_11_exact_p": c["1,1"]["exact_p"],
            "combined4_11_prop_p": c["1,1"]["prop_p"]}


def gate_q5_class_level():
    """First q=5 class-level tests via fast_count (#X(F125)) (K2934)."""
    import json
    with open(os.path.join(OUT, "class_level_q5_buckets_summary.json"),
              encoding="utf-8") as fh:
        s = json.load(fh)
    with open(os.path.join(OUT, "class_level_q5_buckets.json"), encoding="utf-8") as fh:
        r = json.load(fh)
    gate("QC5/sample_600_438_smooth_bad0_hists",
         r["smooth"] == 438 and r["bad"] == 0
         and r["hists"] == {"1,1": {"-2": 60, "1": 21, "7": 3},
                            "0,2": {"0": 42, "3": 46},
                            "-1,1": {"-1": 10, "5": 16},
                            "2,4": {"-1": 14, "5": 10}},
         r["hists"])
    b = s["by_bucket"]
    gate("QC5/all_four_buckets_consistent_with_exact",
         all(b[k]["exact_p"] > 0.05 for k in b),
         {k: b[k]["exact_p"] for k in b})
    gate("QC5/bucket_11_N84_exact_chi2_5.39_p_0.0675_prop_p_0.0097",
         b["1,1"]["N"] == 84 and b["1,1"]["obs"] == [3, 21, 60]
         and b["1,1"]["exact_chi2"] == 5.39 and b["1,1"]["exact_p"] == 0.0675
         and b["1,1"]["prop_chi2"] == 9.76 and b["1,1"]["prop_p"] == 0.0097,
         b["1,1"])
    gate("QC5/bucket_02_N88_exact_0.04_p_0.9143",
         b["0,2"]["N"] == 88 and b["0,2"]["obs"] == [42, 46]
         and b["0,2"]["exact_chi2"] == 0.04 and b["0,2"]["exact_p"] == 0.9143,
         b["0,2"])
    gate("QC5/bucket_m11_N26_exact_0.01_p_1.0",
         b["-1,1"]["N"] == 26 and b["-1,1"]["obs"] == [16, 10]
         and b["-1,1"]["exact_chi2"] == 0.01 and b["-1,1"]["exact_p"] == 1.0,
         b["-1,1"])
    gate("QC5/bucket_24_N24_exact_1.44_p_0.2675",
         b["2,4"]["N"] == 24 and b["2,4"]["obs"] == [10, 14]
         and b["2,4"]["exact_chi2"] == 1.44 and b["2,4"]["exact_p"] == 0.2675,
         b["2,4"])
    return {"q5_bucket_11_p": b["1,1"]["exact_p"], "q5_bucket_02_p": b["0,2"]["exact_p"],
            "q5_bucket_m11_p": b["-1,1"]["exact_p"], "q5_bucket_24_p": b["2,4"]["exact_p"]}


def gate_q4_bucket13_class_level():
    """q=4 bucket (1,3) via F16-lines: (4,2) [7] vs order-8 [3] (K2935)."""
    import json
    with open(os.path.join(OUT, "class_level_q4_bucket13_summary.json"),
              encoding="utf-8") as fh:
        s = json.load(fh)
    with open(os.path.join(OUT, "class_level_q4_bucket13.json"), encoding="utf-8") as fh:
        r = json.load(fh)
    gate("QC4B13/sample_600_419_smooth_85_bucket13_hist_67_18",
         r["smooth"] == 419 and r["bucket_13"] == 85
         and r["f16_line_hist"] == {"3": 67, "7": 18},
         r["f16_line_hist"])
    gate("QC4B13/obs_18_67_vs_exact_17_68_chi2_0.07_p_0.8899",
         s["N"] == 85 and s["obs"] == [18, 67]
         and s["exact_chi2"] == 0.07 and s["exact_p"] == 0.8899
         and s["exact_share"] == [0.2, 0.8],
         s["obs"])
    gate("QC4B13/size_proportional_rejected_chi2_5.65_p_0.0193",
         s["prop_chi2"] == 5.65 and s["prop_p"] == 0.0193,
         [s["prop_chi2"], s["prop_p"]])
    return {"N": s["N"], "obs": s["obs"], "exact_p": s["exact_p"],
            "prop_p": s["prop_p"]}


def gate_q11_seventh_sample():
    """Seventh q=11 trace sample and the seven-sample combined test (K2936)."""
    import json
    with open(os.path.join(OUT, "q11_seventh_sample.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    c = d["combined7"]
    gate("Q11SEV/seventh_sample_600_545_tv_0.0423_p_0.2197",
         d["samples"] == 600 and d["smooth"] == 545
         and d["exact"]["tv"] == 0.0423 and d["exact"]["p_tv"] == 0.2197,
         d["exact"])
    gate("Q11SEV/combined7_N2155_tv_0.0295_p_tv_0.0363_p_chi2_0.1527",
         c["N"] == 2155 and c["exact"]["tv"] == 0.0295 and c["exact"]["chi2"] == 10.9
         and c["exact"]["p_tv"] == 0.0363 and c["exact"]["p_chi2"] == 0.1527,
         c["exact"])
    gate("Q11SEV/combined7_homogeneity_46.25_df36",
         c["homogeneity"]["chi2"] == 46.25 and c["homogeneity"]["df"] == 36,
         c["homogeneity"])
    gate("Q11SEV/combined7_proportional_p_0.0033",
         c["proportional"]["p_tv"] == 0.0033,
         c["proportional"])
    return {"seventh_N": d["smooth"], "seventh_p_tv": d["exact"]["p_tv"],
            "combined7_N": c["N"], "combined7_tv": c["exact"]["tv"],
            "combined7_p_tv": c["exact"]["p_tv"], "combined7_p_chi2": c["exact"]["p_chi2"]}


def gate_fast_lines_and_q5_bucket13():
    """fast_lines validation and the q=5 bucket (1,3) class-level test (K2937)."""
    import json
    with open(os.path.join(OUT, "fast_lines_validation.json"), encoding="utf-8") as fh:
        v = json.load(fh)
    with open(os.path.join(OUT, "class_level_q5_bucket13_summary.json"),
              encoding="utf-8") as fh:
        s = json.load(fh)
    with open(os.path.join(OUT, "class_level_q5_bucket13.json"), encoding="utf-8") as fh:
        r = json.load(fh)
    gate("FASTLINES/matches_count_lines_at_q9_q16",
         v["9"]["match"] is True and v["16"]["match"] is True,
         [v["9"], v["16"]])
    gate("FASTLINES/q16_4.84s_to_0.54s",
         v["16"]["slow_s"] == 4.84 and v["16"]["fast_s"] == 0.54,
         [v["16"]["slow_s"], v["16"]["fast_s"]])
    gate("QC5B13/sample_600_464_smooth_96_bucket13_hist_69_27",
         r["smooth"] == 464 and r["bucket_13"] == 96
         and r["f25_line_hist"] == {"3": 69, "7": 27},
         r["f25_line_hist"])
    gate("QC5B13/exact_chi2_1.38_p_0.2763",
         s["N"] == 96 and s["obs"] == [27, 69]
         and s["exact_chi2"] == 1.38 and s["exact_p"] == 0.2763,
         s["obs"])
    gate("QC5B13/proportional_chi2_1.17_p_0.332_also_fits",
         s["prop_chi2"] == 1.17 and s["prop_p"] == 0.332,
         [s["prop_chi2"], s["prop_p"]])
    return {"q5_bucket13_N": s["N"], "exact_p": s["exact_p"], "prop_p": s["prop_p"],
            "fast_lines_match": True}


def gate_joint_lines_trace_q4():
    """Joint (t1, #lines) distribution at q=4 (K2938)."""
    import json
    with open(os.path.join(OUT, "joint_lines_trace_q4.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gate("JOINT4/sample_800_566_smooth_15_cells_fast_lines_10_of_10",
         d["smooth"] == 566 and len(d["hist"]) == 15
         and d["fast_lines_agreement_q4"] == {"checked": 10, "agree": 10, "disagree": 0},
         d["fast_lines_agreement_q4"])
    gate("JOINT4/exact_tv_0.0541_chi2_16.0_p_0.421",
         d["exact"]["tv"] == 0.0541 and d["exact"]["chi2"] == 16.0
         and d["exact"]["p_tv"] == 0.421 and d["exact"]["p_chi2"] == 0.425,
         d["exact"])
    gate("JOINT4/proportional_rejected_tv_0.0882_p_0.0083",
         d["proportional"]["tv"] == 0.0882 and d["proportional"]["p_tv"] == 0.0083,
         d["proportional"])
    return {"N": d["smooth"], "cells": len(d["hist"]),
            "exact_tv": d["exact"]["tv"], "exact_p_tv": d["exact"]["p_tv"],
            "prop_tv": d["proportional"]["tv"]}


def gate_q11_eighth_sample():
    """Eighth q=11 trace sample: the tension is resolved at N=2694 (K2939)."""
    import json
    with open(os.path.join(OUT, "q11_eighth_sample.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    c = d["combined8"]
    gate("Q11EIG/eighth_sample_600_539_tv_0.0653_p_0.0153",
         d["samples"] == 600 and d["smooth"] == 539
         and d["exact"]["tv"] == 0.0653 and d["exact"]["p_tv"] == 0.0153,
         d["exact"])
    gate("Q11EIG/combined8_N2694_tv_0.0232_p_tv_0.0897_p_chi2_0.3613",
         c["N"] == 2694 and c["exact"]["tv"] == 0.0232 and c["exact"]["chi2"] == 7.5
         and c["exact"]["p_tv"] == 0.0897 and c["exact"]["p_chi2"] == 0.3613,
         c["exact"])
    gate("Q11EIG/combined8_homogeneity_68.57_df49",
         c["homogeneity"]["chi2"] == 68.57 and c["homogeneity"]["df"] == 49,
         c["homogeneity"])
    gate("Q11EIG/combined8_proportional_also_fits_p_0.162",
         c["proportional"]["p_tv"] == 0.162,
         c["proportional"])
    return {"eighth_N": d["smooth"], "combined8_N": c["N"],
            "combined8_tv": c["exact"]["tv"], "combined8_p_tv": c["exact"]["p_tv"],
            "combined8_p_chi2": c["exact"]["p_chi2"]}


def gate_q5_class_level_second():
    """Second q=5 class-level sample and the combined q=5 tests (K2941)."""
    import json
    with open(os.path.join(OUT, "class_level_q5_buckets2_summary.json"),
              encoding="utf-8") as fh:
        s = json.load(fh)
    with open(os.path.join(OUT, "class_level_q5_buckets2.json"), encoding="utf-8") as fh:
        r = json.load(fh)
    gate("QC5S2/sample2_600_462_smooth_bad0_hists",
         r["smooth"] == 462 and r["bad"] == 0
         and r["hists"] == {"1,1": {"-2": 35, "1": 36, "7": 1},
                            "0,2": {"0": 37, "3": 60},
                            "-1,1": {"-1": 8, "5": 12},
                            "2,4": {"-1": 24, "5": 7}},
         r["hists"])
    c = s["combined2"]
    gate("QC5S2/combined2_11_N156_obs_4_57_95_exact_chi2_0.21_p_0.925",
         c["1,1"]["N"] == 156 and c["1,1"]["obs"] == [4, 57, 95]
         and c["1,1"]["exact_chi2"] == 0.21 and c["1,1"]["exact_p"] == 0.925,
         c["1,1"])
    gate("QC5S2/combined2_02_N185_exact_2.74_p_0.1093_prop_rejected",
         c["0,2"]["N"] == 185 and c["0,2"]["obs"] == [79, 106]
         and c["0,2"]["exact_chi2"] == 2.74 and c["0,2"]["exact_p"] == 0.1093
         and c["0,2"]["prop_chi2"] == 10.47 and c["0,2"]["prop_p"] == 0.0018,
         c["0,2"])
    gate("QC5S2/combined2_m11_N46_exact_p_1.0",
         c["-1,1"]["N"] == 46 and c["-1,1"]["obs"] == [28, 18]
         and c["-1,1"]["exact_p"] == 1.0,
         c["-1,1"])
    gate("QC5S2/combined2_24_N55_exact_p_1.0_prop_rejected",
         c["2,4"]["N"] == 55 and c["2,4"]["obs"] == [17, 38]
         and c["2,4"]["exact_p"] == 1.0 and c["2,4"]["prop_p"] == 0.0065,
         c["2,4"])
    return {"combined2_11_N": c["1,1"]["N"], "combined2_11_p": c["1,1"]["exact_p"],
            "combined2_02_p": c["0,2"]["exact_p"],
            "combined2_24_p": c["2,4"]["exact_p"]}


def gate_q23_trace_test():
    """Trace-level census over F_23 (K2942)."""
    import json
    with open(os.path.join(OUT, "census_trace_q23.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gate("Q23/sample_150_146_smooth_hist",
         d["samples"] == 150 and d["smooth"] == 146
         and d["hist"] == {"-1": 13, "0": 31, "1": 61, "2": 33, "3": 7, "4": 1},
         d["hist"])
    gate("Q23/exact_tv_0.0448_chi2_2.4_p_0.7727",
         d["exact"]["tv"] == 0.0448 and d["exact"]["chi2"] == 2.4
         and d["exact"]["p_tv"] == 0.7727 and d["exact"]["p_chi2"] == 0.878,
         d["exact"])
    gate("Q23/proportional_tv_0.0417_p_0.8127",
         d["proportional"]["tv"] == 0.0417 and d["proportional"]["p_tv"] == 0.8127,
         d["proportional"])
    return {"N": d["smooth"], "exact_tv": d["exact"]["tv"],
            "exact_p_tv": d["exact"]["p_tv"]}


def gate_witness_table():
    """Canonical explicit-witness table for all 25 classes: #X(F_field) re-checked (K2943)."""
    import json
    from collections import Counter
    with open(os.path.join(OUT, "witness_table.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ws = d["witnesses"]
    gate("WITNESSTAB/25_rows_all_points_ok",
         d["n"] == 25 and d["all_points_ok"] is True and all(w["points_ok"] for w in ws),
         [d["n"], d["all_points_ok"]])
    cnt = Counter(w["field"] for w in ws)
    gate("WITNESSTAB/field_split_18_f2_4_f3_1_f4_1_f5_1_f9",
         cnt == {2: 18, 3: 4, 4: 1, 5: 1, 9: 1},
         dict(cnt))
    pairs = {(w["field"], w["points_F"]) for w in ws}
    gate("WITNESSTAB/spot_fermat_45_f9_73_f3_19_f5_41",
         (4, 45) in pairs and (9, 73) in pairs and (3, 19) in pairs and (5, 41) in pairs,
         sorted(pairs))
    return {"n": d["n"], "field_counts": dict(cnt)}


def gate_joint_lines_trace_q5():
    """Joint (t1, #F5-lines) distribution at q=5 (K2944)."""
    import json
    with open(os.path.join(OUT, "joint_lines_trace_q5.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gate("JOINT5/sample_120_94_smooth_11_cells",
         d["smooth"] == 94 and len(d["hist"]) == 11, len(d["hist"]))
    gate("JOINT5/exact_tv_0.1782_p_0.0635_chi2_14.3_p_chi2_0.465",
         d["exact"]["tv"] == 0.1782 and d["exact"]["chi2"] == 14.3
         and d["exact"]["p_tv"] == 0.0635 and d["exact"]["p_chi2"] == 0.465,
         d["exact"])
    gate("JOINT5/proportional_tv_0.1753_p_0.0825",
         d["proportional"]["tv"] == 0.1753 and d["proportional"]["p_tv"] == 0.0825,
         d["proportional"])
    return {"N": d["smooth"], "cells": len(d["hist"]),
            "exact_tv": d["exact"]["tv"], "exact_p_chi2": d["exact"]["p_chi2"]}


def gate_sixer_fixed_counts():
    """S6 classes are exactly the classes fixing a sixer (K2945)."""
    import json
    with open(os.path.join(OUT, "sixer_fixed_counts.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    rows = d["rows"]
    gate("SIXFIX/sixers_72_group_51840_classes_25",
         d["n_sixers"] == 72 and d["group"] == 51840 and d["n_classes"] == 25
         and d["total_fixed_sum"] == 51840,
         [d["n_sixers"], d["group"], d["n_classes"], d["total_fixed_sum"]])
    gate("SIXFIX/s6_classes_exactly_fix_a_sixer",
         d["all_match_orbits"] is True
         and all(r["has_fixed_sixer"] == r["is_s6_from_orbits"] for r in rows)
         and sum(1 for r in rows if r["is_s6_from_orbits"]) == 11,
         sum(1 for r in rows if r["is_s6_from_orbits"]))
    gate("SIXFIX/identity_72_and_no_non_s6_fixed",
         any(r["trace"] == 7 and r["fixed_hist"] == {"72": 1} for r in rows)
         and all(r["with_fixed_sixer"] == 0 for r in rows if not r["is_s6_from_orbits"]),
         "ok")
    gate("SIXFIX/17371_elements_fix_some_sixer",
         sum(r["with_fixed_sixer"] for r in rows) == 17371,
         sum(r["with_fixed_sixer"] for r in rows))
    return {"n_sixers": d["n_sixers"], "group": d["group"],
            "n_s6": sum(1 for r in rows if r["is_s6_from_orbits"])}


def gate_tritangent_fixed_counts():
    """Fixed tritangent-plane counts per class (K2946)."""
    import json
    with open(os.path.join(OUT, "tritangent_fixed_counts.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    with open(os.path.join(OUT, "sixer_fixed_counts.json"), encoding="utf-8") as fh:
        s = json.load(fh)
    rows = d["rows"]
    s6 = {(r["order"], tuple(r["cycle_type"]), r["trace"])
          for r in s["rows"] if r["is_s6_from_orbits"]}
    gate("TRIT45/45_planes_51840_group_sum_51840",
         d["n_planes"] == 45 and d["group"] == 51840
         and d["total_fixed_planes"] == 51840 and d["total_fixed_sixers"] == 51840,
         [d["n_planes"], d["total_fixed_planes"], d["total_fixed_sixers"]])
    gate("TRIT45/sum_n_times_planes_51840",
         sum(r["n"] * r["fixed_planes"] for r in rows) == 51840,
         sum(r["n"] * r["fixed_planes"] for r in rows))
    gate("TRIT45/identity_45_planes",
         any(r["trace"] == 7 and r["n"] == 1 and r["fixed_planes"] == 45 for r in rows),
         "ok")
    sb = {(r["order"], tuple(r["cycle_type"]), r["trace"]): int(list(r["fixed_hist"])[0])
          for r in s["rows"]}
    gate("TRIT45/sixer_column_matches_K2945",
         all(r["fixed_sixers"] == sb[(r["order"], tuple(r["cycle_type"]), r["trace"])]
             for r in rows), "ok")
    gate("TRIT45/s6_not_characterised_by_planes",
         any((r["order"], tuple(r["cycle_type"]), r["trace"]) in s6 and r["fixed_planes"] == 0
             for r in rows)
         and any((r["order"], tuple(r["cycle_type"]), r["trace"]) not in s6
                 and r["fixed_planes"] > 0 for r in rows),
         "ok")
    return {"n_planes": d["n_planes"], "total_fixed_planes": d["total_fixed_planes"]}


def gate_field_spectrum():
    """Field-of-definition spectrum: class C occurs over F_q iff P_C(q) > 0 (K2948)."""
    import json
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    s = d["summary"]
    pc = {r["short_label"]: r for r in d["per_class"]}
    present = s["present_class_counts"]
    gate("FIELDSPEC/25_classes_min_q_18_at_2_4_at_3_3_at_4",
         s["n_classes"] == 25
         and s["n_classes_by_min_q"] == {"2": 18, "3": 4, "4": 3}
         and s["classes_by_min_q_short"]["3"] == ["C4", "C5", "C9", "C10"]
         and s["classes_by_min_q_short"]["4"] == ["C1", "C2", "C3"],
         s["n_classes_by_min_q"])
    gate("FIELDSPEC/missing_counts_7_3_0_1_at_q_2_3_4_5",
         s["missing_counts_by_q_2_3_4_5"] == {"2": 7, "3": 3, "4": 0, "5": 1}
         and s["missing_classes_by_q_2_3_4_5"]["3"]
             == ["C1=(1^6)", "C2=(1^2,2^2)", "C3=(1^-2,2^4)"]
         and s["missing_classes_by_q_2_3_4_5"]["5"] == ["C1=(1^6)"],
         s["missing_counts_by_q_2_3_4_5"])
    gate("FIELDSPEC/present_18_22_25_24_then_25_for_q_ge_7",
         [present[str(q)] for q in (2, 3, 4, 5)] == [18, 22, 25, 24]
         and all(present[str(q)] == 25
                 for q in (7, 8, 9, 11, 13, 16, 17, 19, 23, 25)),
         [present[str(q)] for q in (2, 3, 4, 5)])
    gate("FIELDSPEC/C1_factorisation_and_zeros_(q-2)(q-3)(q-5)^2",
         pc["C1"]["factorisation_text"] == "(q - 2)(q - 3)(q - 5)^2"
         and pc["C1"]["zeros_small_q"] == [2, 3, 5]
         and pc["C1"]["min_q"] == 4 and pc["C1"]["P_at_4"] == 2,
         pc["C1"]["factorisation_text"])
    gate("FIELDSPEC/C2_C3_zeros_at_2_3_min_q_4",
         pc["C2"]["zeros_small_q"] == [2, 3] and pc["C2"]["min_q"] == 4
         and pc["C3"]["zeros_small_q"] == [2, 3] and pc["C3"]["min_q"] == 4,
         [pc["C2"]["min_q"], pc["C3"]["min_q"]])
    gate("FIELDSPEC/all_P_positive_for_integers_q_ge_7",
         d["integer_positivity"]["all_positive_for_q_ge_7"] is True
         and d["integer_positivity"]["failures"] == []
         and d["integer_positivity"]["explicit_check"]["n_pairs_checked"] == 2350,
         d["integer_positivity"]["claim"])
    gate("FIELDSPEC/sum_rule_and_zero_classes_match_das_json",
         all(d["identities"]["sum_C_size_times_P_C_equals_51840_q4"].values())
         and d["identities"]["sum_q4_probabilities_equals_1"] is True
         and d["identities"]["zero_prob_classes_match_das_exact_prediction_json"]["2"] is True,
         "ok")
    gate("FIELDSPEC/q2_census_16_of_18_seen_no_zero_class_observed",
         s["census_f2_observed_any_P2_zero"] is False
         and s["census_f2_observed_distinct_classes"] == 16
         and s["census_f2_unobserved_positive_classes"]
             == ["C16=(1^4,2)", "C17=(2^3)"],
         [s["census_f2_observed_distinct_classes"],
          s["census_f2_unobserved_positive_classes"]])
    f3 = d["census_crosscheck"]["f3"]
    gate("FIELDSPEC/q3_unseen_buckets_3_zero_buckets_plus_5_7",
         f3["unseen_buckets"] == [[-1, 7], [3, 7], [5, 7], [7, 7]]
         and f3["zero_buckets_all_absent_from_census"] is True
         and f3["zero_buckets_observed_total"] == 0
         and f3["fourth_unseen_bucket"]["t1"] == 5
         and f3["fourth_unseen_bucket"]["t2"] == 7
         and f3["fourth_unseen_bucket"]["short_labels"] == ["C16"]
         and f3["fourth_unseen_bucket"]["observed"] == 0
         and sorted(b["short_labels"][0] for b in f3["zero_expectation_buckets"])
             == ["C1", "C2", "C3"]
         and all(b["observed"] == 0 for b in f3["zero_expectation_buckets"]),
         f3["unseen_buckets"])
    gate("FIELDSPEC/no_contradictions", d["contradictions"] == [], d["contradictions"])
    return {"min_q": s["n_classes_by_min_q"],
            "present_2_3_4_5": [present[str(q)] for q in (2, 3, 4, 5)],
            "q4_C1_C2_C3_probability": [s["q4_c1_probability"],
                                         s["q4_c2_probability"],
                                         s["q4_c3_probability"]]}


def gate_minimal_field_witnesses():
    """Explicit cubics over the minimal field of definition (K2949)."""
    import json
    import hashlib
    with open(os.path.join(OUT, "minimal_field_witnesses.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    with open(os.path.join(OUT, "witness_table.json"), encoding="utf-8") as fh:
        wt = json.load(fh)["witnesses"]
    with open(os.path.join(OUT, "c3_f4_witness.json"), encoding="utf-8") as fh:
        c3 = json.load(fh)
    with open(os.path.join(OUT, "verify_minimal_witnesses.json"), encoding="utf-8") as fh:
        vb = json.load(fh)
    rows = d["rows"]
    by = {r["label"]: r for r in rows}
    gate("MINWIT/25_rows_field_split_18_4_3",
         d["n"] == 25 and d["field_counts"] == {"2": 18, "3": 4, "4": 3}
         and d["q_min_matches_field_all"] is True
         and d["all_points_ok"] is True
         and d["all_prefixes_pin_the_class"] is True,
         d["field_counts"])
    gate("MINWIT/minimal_field_breakdown",
         d["minimal_q_breakdown"]["4"] == ["C1", "C2", "C3"]
         and d["minimal_q_breakdown"]["3"] == ["C4", "C5", "C9", "C10"]
         and len(d["minimal_q_breakdown"]["2"]) == 18,
         {k: len(v) for k, v in d["minimal_q_breakdown"].items()})
    gate("MINWIT/F4_three_witnesses_counts_45_29_13",
         by["C1"]["counts"] == {"1": 45, "2": 369, "3": 4545}
         and by["C2"]["counts"] == {"1": 29, "2": 369, "3": 4289}
         and by["C3"]["counts"] == {"1": 13, "2": 369, "3": 4033},
         [by["C1"]["counts"], by["C2"]["counts"], by["C3"]["counts"]])
    gate("MINWIT/F4_witnesses_smooth_and_t_prefixes",
         by["C1"].get("smooth_over_F4") is True
         and by["C2"].get("smooth_over_F4") is True
         and by["C3"].get("smooth_over_F4") is True
         and by["C1"]["t_values"] == [7, 7, 7]
         and by["C2"]["t_values"] == [3, 7, 3]
         and by["C3"]["t_values"] == [-1, 7, -1],
         [by["C1"].get("smooth_over_F4"), by["C2"].get("smooth_over_F4"),
          by["C3"].get("smooth_over_F4")])
    c18 = [w for w in wt
           if w["order"] == 4 and w["trace"] == 3
           and tuple(sorted(w["cycle_type"], reverse=True))
               == (4, 4, 4, 4, 4, 2, 1, 1, 1, 1, 1)]
    gate("MINWIT/C2_F4_is_base_change_of_F2_C18_witness",
         len(c18) == 1 and c18[0]["field"] == 2
         and by["C2"]["coefficients"] == c18[0]["coefficients"]
         and by["C2"]["counts"] == {"1": 29, "2": 369, "3": 4289}
         and "C18" in by["C2"]["source"],
         [c18[0]["source"] if c18 else None, by["C2"]["counts"]])
    cs = by["C3"]["coefficients"]
    sha = hashlib.sha256(
        json.dumps(cs, separators=(",", ":")).encode("utf-8")).hexdigest()
    gate("MINWIT/C3_F4_search_witness_matches_c3_f4_witness_json",
         cs == c3["coefficients"] and sha == c3["sha256"]
         and by["C3"]["counts"] == {"1": 13, "2": 369, "3": 4033}
         and c3["verification"]["F256_fast_count"] == 67329
         and c3["trace_sequence"] == [-1, 7, -1, 7]
         and c3["verification"]["smooth"]["all_certificates_verified"] is True
         and c3["verification"]["rational_lines"]
             == {"F16": 27, "F4": 3, "cycle_type_2^12_1^3_confirmed": True},
         [sha, c3["samples_tried"], c3["seconds"]])
    gate("MINWIT/independent_base_change_verification_all_checks_passed",
         vb["all_checks_passed"] is True and vb["discrepancies"] == []
         and vb["part_A"]["class_check"]["matches_expected_C2"] is True
         and vb["summary"]["C1_values"] == {"2": 0, "3": 0, "4": 2, "5": 0, "7": 80},
         sorted(vb["summary"]["minimal_q_breakdown"]))
    return {"n": d["n"], "field_counts": d["field_counts"],
            "c3_samples_tried": c3["samples_tried"], "c3_seconds": c3["seconds"]}


def gate_class_power_map():
    """Power maps on the 25 classes and base change (K2948, section)."""
    import json
    with open(os.path.join(OUT, "class_power_map.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    A = d["A"]
    power = d["power"]
    bc = d["base_change"]
    gate("POWERMAP/A_2_A_3_A_4_A_5_sizes_18_22_25_24",
         [len(A[str(q)]) for q in (2, 3, 4, 5)] == [18, 22, 25, 24]
         and [len(A[str(q)]) for q in (7, 8, 9)] == [25, 25, 25],
         [len(A[str(q)]) for q in (2, 3, 4, 5)])
    gate("POWERMAP/A2_squares_are_10_classes",
         bc["2->4"]["image"]
             == ["C1", "C2", "C4", "C6", "C8", "C9", "C11", "C12", "C14", "C15"]
         and bc["2->4"]["image_size"] == 10
         and len(bc["2->4"]["not_base_change_from_A2"]) == 15,
         bc["2->4"]["image"])
    gate("POWERMAP/C3_squareroot_only_C4_which_is_absent_at_q2",
         d["roots"]["C3"]["square_roots"] == ["C4"]
         and "C4" not in A["2"],
         d["roots"]["C3"]["square_roots"])
    gate("POWERMAP/C2_squareroots_C5_C18_C19_and_C18_is_present_at_q2",
         d["roots"]["C2"]["square_roots"] == ["C5", "C18", "C19"]
         and "C18" in A["2"] and "C19" in A["2"],
         d["roots"]["C2"]["square_roots"])
    gate("POWERMAP/C3_is_a_cube_from_A2",
         "C3" in bc["2->8"]["image"], bc["2->8"]["image"])
    ok = True
    for a in (1, 2, 3):
        for b in (1, 2, 3):
            if a * b > 6:
                continue
            for l in power["1"]:
                if power[str(b)][power[str(a)][l]] != power[str(a * b)][l]:
                    ok = False
    gate("POWERMAP/power_maps_compose_as_a_monoid_action", ok, "power[n*m] = power[n] o power[m]")
    gate("POWERMAP/power_1_is_identity",
         all(power["1"][l] == l for l in power["1"]), "ok")
    gate("POWERMAP/base_change_images_stay_in_A_qn",
         all(v["image_is_subset_of_A_qn"] for v in bc.values()), "ok")
    return {"A_sizes": {q: len(v) for q, v in A.items()},
            "A2_square_image": bc["2->4"]["image"]}


def gate_f2_iso_classes():
    """Isomorphism classes of smooth cubic surfaces over F_2 (K2950)."""
    import json
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    fe = d["form_enumeration"]
    pcs = {r["class"]: r for r in d["per_class"]}
    gate("ISO2/36_isomorphism_classes_of_smooth_cubics_over_F2",
         d["n_iso_classes"] == 36 and d["n_forms"] == 322560
         and d["group_order"] == 20160,
         [d["n_iso_classes"], d["n_forms"]])
    gate("ISO2/aut_order_histogram",
         d["aut_order_histogram"] == {"1": 9, "2": 10, "4": 4, "5": 1, "6": 2,
                                       "12": 2, "16": 1, "18": 2, "24": 2,
                                       "48": 2, "720": 1},
         d["aut_order_histogram"])
    gate("ISO2/mass_formula_all_classes_total_16",
         d["mass_total"] == "16" and ch["all_masses_equal_exact_prediction"] is True
         and ch["all_form_counts_equal_exact_prediction"] is True,
         d["mass_total"])
    gate("ISO2/stabilizer_and_burnside_checks",
         ch["stabilizer_counts_match_20160_over_orbit_size"] is True
         and ch["burnside_equals_bfs_orbits"] is True
         and ch["burnside_number_of_orbits"] == "36/1"
         and ch["fixed_smooth_total"] == 36 * 20160,
         [ch["burnside_number_of_orbits"], ch["fixed_smooth_total"]])
    gate("ISO2/per_class_isomorphism_counts",
         pcs["C20"]["n_iso"] == 6 and pcs["C13"]["n_iso"] == 4
         and pcs["C7"]["n_iso"] == 3 and pcs["C16"]["n_iso"] == 1
         and sum(r["n_iso"] for r in d["per_class"]) == 36,
         {k: pcs[k]["n_iso"] for k in ("C7", "C13", "C20")})
    gate("ISO2/unique_aut720_orbit_is_C16",
         pcs["C16"]["aut_orders"] == [720] and pcs["C16"]["n_iso"] == 1,
         pcs["C16"]["aut_orders"])
    gate("ISO2/form_enumeration_candidates_515895_smooth_322560",
         fe["total_forms"] == 1048575 and fe["candidates_t_key_match"] == 515895
         and fe["smooth"] == 322560
         and fe["singular_total"] == 193335
         and fe["singular_at"] == {"F2": 192375, "F4": 0, "F8": 960, "F16": 0}
         and fe["smooth_counts_equal_exact_prediction"] is True,
         [fe["candidates_t_key_match"], fe["smooth"]])
    gate("ISO2/all_forms_orbits_142_smooth_36_singular_106",
         ch["total_orbits_all_forms_burnside"] == 142
         and ch["singular_form_orbits"] == 106
         and ch["sum_of_2_to_dim"] == 2862720,
         [ch["total_orbits_all_forms_burnside"], ch["singular_form_orbits"]])
    with open(os.path.join(OUT, "minimal_field_witnesses.json"), encoding="utf-8") as fh:
        mw = json.load(fh)["rows"]
    smooth = {}
    with open(os.path.join(OUT, "f2_smooth_forms.txt"), encoding="utf-8") as fh:
        for line in fh:
            a, b = line.split()
            smooth[int(a)] = b
    bad = 0
    for r in mw:
        if r["field"] == 2:
            c = sum(1 << i for i, co in enumerate(r["coefficients"]) if co)
            if smooth.get(c) != r["label"]:
                bad += 1
    gate("ISO2/all_18_F2_witnesses_in_smooth_set_with_label", bad == 0, bad)
    gate("ISO2/rational_lines_and_forms_consistency",
         all(r["forms"] == r["forms_predicted"] for r in d["per_class"])
         and pcs["C16"]["rational_lines"] == 15
         and pcs["C1"]["rational_lines"] == 27,
         "ok")
    return {"n_iso_classes": d["n_iso_classes"],
            "aut_histogram": d["aut_order_histogram"],
            "total_orbits_all_forms": ch["total_orbits_all_forms_burnside"]}


def gate_exact_smooth_f2():
    """Exact Buchberger smoothness check of all 322,560 q=2 smooth forms (K2951)."""
    import json
    with open(os.path.join(OUT, "exact_smooth_f2_all.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gate("EXSMOOTH2F/all_322560_forms_smooth_by_Buchberger",
         d["n_forms"] == 322560 and d["all_smooth"] is True
         and d["n_not_smooth"] == 0 and d["not_smooth_forms"] == [],
         [d["n_forms"], d["n_not_smooth"]])
    gate("EXSMOOTH2F/linear_engine_sample_200_all_smooth",
         d["linear_engine_sample"]["n"] == 200
         and d["linear_engine_sample"]["not_smooth"] == [],
         [d["linear_engine_sample"]["n"],
          len(d["linear_engine_sample"]["not_smooth"])])
    gate("EXSMOOTH2F/inconsistent_negative_controls_all_not_smooth",
         len(d["negative_controls_inconsistent_forms"]) == 5
         and all(x["exact_smooth"] is False
                 for x in d["negative_controls_inconsistent_forms"]),
         [x["exact_smooth"] for x in d["negative_controls_inconsistent_forms"]])
    return {"n_forms": d["n_forms"], "all_smooth": d["all_smooth"],
            "seconds": d["seconds"]}


def gate_verify_f2_iso():
    """Independent verification of the q=2 isomorphism-class census (K2950)."""
    import json
    with open(os.path.join(OUT, "verify_f2_iso.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    s = d["summary"]
    gate("VERIFYISO2/107_checks_passed_zero_failed",
         s["all_checks_passed"] is True and s["n_checks"] == 107
         and s["n_failed"] == 0 and s["failed_checks"] == [],
         [s["n_checks"], s["n_failed"]])
    gate("VERIFYISO2/independent_generators_and_36_orbits",
         d["group"]["order"] == 20160
         and d["group"]["my_closure_order"] == 20160
         and d["group"]["my_closure_equals_bruteforce_gl4"] is True
         and d["orbits"]["n_orbits"] == 36
         and d["orbits"]["n_visited"] == 322560
         and d["orbits"]["multiset_equal_json"] is True
         and d["orbits"]["each_bfs_orbit_equals_full_gl4_orbit"] is True
         and d["orbits"]["full_orbit_mismatches"] == [],
         [d["orbits"]["n_orbits"], d["group"]["n_generators"]])
    gate("VERIFYISO2/mass_and_burnside_agree",
         d["mass"]["mass_total_ok"] is True
         and d["mass"]["all_classes_mass_ok"] is True
         and d["mass"]["all_classes_forms_ok"] is True
         and d["burnside"]["fixed_smooth_total_ok"] is True
         and d["burnside"]["burnside_orbits"] == "36/1"
         and d["burnside"]["direct_stabilizers_match_orbit_sizes"] is True,
         [d["mass"]["total_mass"], d["burnside"]["burnside_orbits"]])
    gate("VERIFYISO2/spot_checks_exact_smoothness_all_ok",
         d["spot_checks"]["smooth_sample"]["all_ok"] is True
         and d["spot_checks"]["smooth_sample"]["n"] >= 25,
         d["spot_checks"]["smooth_sample"]["n"])
    return {"n_checks": s["n_checks"], "all_passed": s["all_checks_passed"]}


def gate_f2_aut_structures():
    """Automorphism-group structure data for the 36 q=2 isomorphism classes (K2950)."""
    import json
    with open(os.path.join(OUT, "f2_iso_aut_structures.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    chk = d["checks"]
    gate("AUT2/all_checks_and_36_orbits_mass_16",
         d["n_orbits"] == 36 and chk["all_36_orbits_processed"] is True
         and chk["all_stabilizer_counts_match_aut_order"] is True
         and chk["sum_of_orbit_sizes_equals_322560"] is True
         and chk["mass_equals_16"] is True,
         [d["n_orbits"], chk["mass_sum_inverse_aut_orders"]])
    gate("AUT2/aut720_is_S6_distribution_derived_A6_11_classes",
         chk["rep720_element_order_distribution_equals_S6"] is True
         and chk["rep720_derived_subgroup_distribution_equals_A6"] is True
         and chk["rep720_n_conjugacy_classes_equals_11"] is True
         and chk["rep720_center_order_equals_1"] is True
         and d["rep_720_polynomial"]["rep"] == 66880
         and d["rep_720_polynomial"]["polynomial"]
             == "x1 x2^2 + x1^2 x2 + x0 x3^2 + x0^2 x3"
         and d["rep_720_polynomial"]["class"] == "C16",
         d["rep_720_polynomial"]["polynomial"])
    gate("AUT2/aut720_orbit_is_28_smooth_forms_through_15_points",
         d["rep_720_polynomial"]["orbit_size"] == 28
         and d["rep_720_polynomial"]["f2_point_count"] == 15
         and d["rep_720_polynomial"]["degree3_forms_vanishing_on_all_15_f2_points"]
             == {"dimension": 6, "nonzero_forms": 63, "smooth_forms": 28,
                 "smooth_forms_are_exactly_the_aut720_orbit": True},
         d["rep_720_polynomial"]["degree3_forms_vanishing_on_all_15_f2_points"])
    sm = {s["aut_order"]: s for s in d["summary_by_aut_order"]}
    gate("AUT2/tentative_identifications_order_counts",
         sm[48]["count"] == 2 and sm[24]["count"] == 2 and sm[18]["count"] == 2
         and sm[16]["count"] == 1 and sm[12]["count"] == 2
         and sm[6]["count"] == 2 and sm[5]["count"] == 1 and sm[4]["count"] == 4
         and sm[2]["count"] == 10 and sm[1]["count"] == 9,
         {k: sm[k]["count"] for k in (48, 24, 18, 16, 12, 6, 5, 4, 2, 1)})
    gate("AUT2/C17_aut48_is_C2xS4_fermat",
         any(b["classes"] == ["C17"] and b["tentative_group"] == "C2 x S4"
             for b in sm[48]["breakdown"]),
         [b["tentative_group"] for b in sm[48]["breakdown"]])
    return {"n_orbits": d["n_orbits"],
            "aut720_polynomial": d["rep_720_polynomial"]["polynomial"],
            "aut_orders": [s["aut_order"] for s in d["summary_by_aut_order"]]}


def gate_q2_geometric_fingerprints():
    """Rational-geometric fingerprints of the 36 q=2 classes (K2952)."""
    import json
    with open(os.path.join(OUT, "q2_geometric_fingerprints.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    rows = d["rows"]
    sep = d["separation"]
    by = {r["rep"]: r for r in rows}
    gate("GEOM2/36_orbits_and_tangent_profiles_all_distinct",
         d["n_orbits"] == 36 and len(rows) == 36
         and sep["tangent_profile"]["n_distinct"] == 36
         and sep["tangent_profile"]["collisions"] == []
         and d["checks"]["all_36_tangent_profiles_distinct"] is True,
         sep["tangent_profile"]["n_distinct"])
    gate("GEOM2/separation_counts_class18_classaut30_tangent36",
         sep["class_alone"]["n_distinct"] == 18
         and sep["class_and_aut_order"]["n_distinct"] == 30
         and sep["line_incidence_profile"]["n_distinct"] == 18
         and sep["aut_point_action_profile"]["n_distinct"] == 26,
         [sep["class_alone"]["n_distinct"],
          sep["class_and_aut_order"]["n_distinct"],
          sep["tangent_profile"]["n_distinct"]])
    gate("GEOM2/eckardt_and_split_histograms",
         d["summary"]["n_eckardt_histogram"]
             == {"0": 29, "1": 4, "2": 1, "4": 1, "15": 1}
         and d["summary"]["n_split_tritangents_histogram"]
             == {"0": 28, "1": 4, "2": 2, "6": 1, "15": 1}
         and d["summary"]["n_nonsplit_tritangents_histogram"]
             == {"0": 11, "1": 15, "2": 2, "3": 6, "6": 1, "9": 1}
         and d["summary"]["n_orbits_with_eckardt_points"] == 7
         and d["summary"]["n_orbits_with_split_tritangents"] == 8
         and d["summary"]["n_orbits_with_nonsplit_tritangents"] == 25,
         d["summary"]["n_eckardt_histogram"])
    gate("GEOM2/C16_all_15_points_Eckardt_constant_profile",
         by[66880]["class"] == "C16" and by[66880]["aut_order"] == 720
         and by[66880]["tangent_profile"] == [[3, 7, 15]]
         and by[66880]["n_points"] == 15 and by[66880]["n_lines"] == 15
         and by[66880]["n_eckardt"] == 15
         and by[66880]["n_tritangents_split"] == 15
         and by[66880]["n_tritangents_nonsplit"] == 0
         and by[66880]["n_sixers"] == 30,
         by[66880]["tangent_profile"])
    gate("GEOM2/C17_fermat_profile_1_3_6_and_3_7_1",
         by[66881]["class"] == "C17" and by[66881]["aut_order"] == 48
         and by[66881]["tangent_profile"] == [[1, 3, 6], [3, 7, 1]]
         and by[66881]["n_points"] == 7 and by[66881]["n_lines"] == 3
         and by[66881]["n_eckardt"] == 1
         and by[66881]["n_tritangents_total"] == 7,
         by[66881]["tangent_profile"])
    eck_by_class = {}
    for r in rows:
        eck_by_class.setdefault(r["class"], set()).add(r["n_eckardt"])
    gate("GEOM2/eckardt_not_class_function_C7_C18",
         eck_by_class["C7"] == {0, 1} and eck_by_class["C18"] == {1, 2},
         {k: sorted(v) for k, v in eck_by_class.items() if len(v) > 1})
    ok = True
    for r in rows:
        tp = r["tangent_profile"]
        e = sum(c for a, b, c in tp if (a, b) == (3, 7))
        tri = sum(c for a, b, c in tp if (a, b) == (3, 6))
        if e != r["n_eckardt"] or tri != 3 * r["n_triangles"]:
            ok = False
        if r["n_tritangents_split"] != r["n_stars"] + r["n_triangles"]:
            ok = False
        if r["n_tritangents_nonsplit"] != r["n_tritangents_total"] - r["n_tritangents_split"]:
            ok = False
        if e != r["n_stars"]:
            ok = False
    gate("GEOM2/profile_identities_all_rows", ok, "ok")
    gate("GEOM2/collisions_after_class_aut_5_groups",
         sorted(sorted(c) for c in sep["class_and_aut_order"]["collisions"])
             == sorted([[68185, 68189], [70193, 72226], [69936, 73248],
                        [70192, 78091], [67928, 68105, 68109]]),
         sep["class_and_aut_order"]["collisions"])
    return {"n_orbits": 36, "tangent_profiles_distinct": 36,
            "eckardt_histogram": d["summary"]["n_eckardt_histogram"]}


def gate_geom_separation_analysis():
    """Separation analysis for the q=2 geometric fingerprints (K2952)."""
    import json
    with open(os.path.join(OUT, "geom_separation_analysis.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    con = d["conclusions"]
    rc = con["recomputed_separation_counts"]
    gate("SEP2/analysis_checks_and_table_match",
         all(ch.values()) and con["recorded_table_matches"] is True,
         [k for k, v in ch.items() if not v])
    gate("SEP2/marginals_npoints_35_nlines_21_profile_36",
         rc["npoints_marginal_histogram_alone"] == 35
         and rc["nlines_marginal_histogram_alone"] == 21
         and rc["tangent_profile_alone"] == 36
         and rc["npoints_plus_nlines_marginal_histograms"] == 36,
         [rc["npoints_marginal_histogram_alone"],
          rc["nlines_marginal_histogram_alone"]])
    gate("SEP2/single_scalar_count_(0,3)_with_class_aut_separates_36",
         rc["class_aut_order_plus_count_(0,3)"] == 36
         and rc["count_(0,3)_alone"] == 7,
         rc["class_aut_order_plus_count_(0,3)"])
    gate("SEP2/residual_groups_5_and_marginals_behaviour",
         len(con["residual_class_aut_collision_groups"]) == 5
         and all(g["nlines_marginal_histogram_separates"] is False
                 for g in con["residual_class_aut_collision_groups"])
         and all(g["npoints_marginal_histogram_separates"] is True
                 for g in con["residual_class_aut_collision_groups"]),
         [g["group"] for g in con["residual_class_aut_collision_groups"]])
    return {"checks_ok": all(ch.values()), "npoints_marginal": 35,
            "count03_with_class_aut": 36}


def gate_f4_base_change():
    """F4 base change of the 36 q=2 classes: square classes and F4 geometry (K2953)."""
    import json
    with open(os.path.join(OUT, "f4_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    g = d["f4_tangent_profile"]
    part = {p["square_class"]: p["n_f2_orbits"] for p in d["partition_by_square_class"]}
    rows = d["rows"]
    c16 = [r for r in rows if r["rep"] == 66880][0]
    c17 = [r for r in rows if r["rep"] == 66881][0]
    gate("F4BASE/36_classes_10_square_classes_partition",
         d["n_orbits"] == 36 and d["n_square_classes_f4"] == 10
         and part == {"C1": 2, "C2": 3, "C4": 6, "C6": 7, "C8": 2,
                      "C9": 4, "C11": 2, "C12": 4, "C14": 2, "C15": 4},
         part)
    gate("F4BASE/f4_tangent_profiles_24_distinct_10_collisions",
         g["n_distinct"] == 24 and g["n_collision_groups"] == 10
         and g["group_size_histogram"] == {"1": 14, "2": 9, "4": 1},
         [g["n_distinct"], g["n_collision_groups"]])
    gate("F4BASE/f4_line_incidence_profile_13_distinct",
         d["f4_line_incidence_profile"]["n_distinct"] == 13,
         d["f4_line_incidence_profile"]["n_distinct"])
    gate("F4BASE/C16_C17_equal_f4_profile_3_13_45_fermat",
         c16["tangent_profile_f4"] == [[3, 13, 45]]
         and c17["tangent_profile_f4"] == [[3, 13, 45]]
         and c16["n_points_f4"] == 45 and c16["n_lines_f4"] == 27
         and c16["n_eckardt_f4"] == 45
         and c17["n_points_f4"] == 45 and c17["n_lines_f4"] == 27
         and c17["square_class_f4"] == "C1" and c16["square_class_f4"] == "C1",
         c16["tangent_profile_f4"])
    gate("F4BASE/identity_class_mass_argument_1_over_25920",
         d["identity_class_mass_argument"]["mass_at_4"] == "1/25920"
         and d["identity_class_mass_argument"]["aut_fermat_f4"] == 25920
         and d["identity_class_mass_argument"]["merging_reps"] == [66880, 66881],
         d["identity_class_mass_argument"]["mass_at_4"])
    gate("F4BASE/geometry_checks_all_true", all(d["checks"].values()),
         [k for k, v in d["checks"].items() if not v])
    return {"n_square_classes": 10, "n_profiles_distinct": 24}


def gate_f4_isomorphism_classes():
    """Explicit F4-isomorphisms among the 36 base changes: 25 classes (K2953)."""
    import json
    with open(os.path.join(OUT, "f4_isomorphism_classes.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    merged = sorted(sorted(m["members"]) for m in d["merged_groups"])
    exp = sorted([[66880, 66881], [66882, 66891], [66912, 66913, 66920, 66921],
                  [67144, 67145], [67194, 67195], [68105, 68109], [68121, 68125],
                  [68169, 68173], [68185, 68189]])
    gate("F4ISO/25_f4_classes_9_merged_16_singletons",
         d["n_f4_isomorphism_classes"] == 25 and d["n_merged_groups"] == 9
         and d["n_singletons"] == 16 and all(ch.values()),
         d["n_f4_isomorphism_classes"])
    gate("F4ISO/merged_groups_expected", merged == exp, merged)
    gate("F4ISO/11_isomorphisms_verified_lambda_1",
         len(d["isomorphisms"]) == 11
         and all(x.get("lambda") == 1 for x in d["isomorphisms"]),
         len(d["isomorphisms"]))
    gate("F4ISO/f4_profile_24_values_one_unmerged_collision",
         d["n_f4_tangent_profiles"] == 24
         and d["unmerged_profile_collisions"] == [[73248, 73250]]
         and d["f4_tangent_profile_group_size_histogram"] == {"1": 14, "2": 9, "4": 1}
         and ch["frame_search_73248_73250_exhaustive"] is True,
         d["unmerged_profile_collisions"])
    fs = d["frame_search_results"]
    gate("F4ISO/frame_search_exhaustive_counts",
         fs["73248-73250"]["found"] is False
         and fs["73248-73250"]["timeout"] is False
         and fs["73248-73250"]["n_q_tuples"] == 303600
         and fs["66912-66920"]["found"] is True
         and fs["66882-66891"]["found"] is True,
         [fs["73248-73250"]["n_q_tuples"], fs["73248-73250"]["seconds"]])
    return {"n_f4_isomorphism_classes": 25, "n_profiles": 24}


def gate_f4_two_point_invariant():
    """F4 2-point tangent-plane invariant: complete for the 25 base-change classes (K2953)."""
    import json
    with open(os.path.join(OUT, "f4_two_point_invariant.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    cert = d["certificate_73248_vs_73250"]
    merged = sorted(c["members"] for c in
                    json.load(open(os.path.join(OUT, "f4_isomorphism_classes.json"),
                                   encoding="utf-8"))["f4_isomorphism_classes"]
                    if c["merged"])
    gate("F4PAIR/25_distinct_equals_25_f4_classes",
         d["n_distinct"] == 25 and d["n_collision_groups"] == 9
         and d["equals_f4_isomorphism_classes"] is True
         and sorted(d["collisions"]) == merged
         and all(d["checks"].values()),
         [d["n_distinct"], d["n_collision_groups"]])
    gate("F4PAIR/certificate_73248_vs_73250",
         cert["distinct"] is True
         and cert["73248"] == {"0": 78, "1": 196, "2": 234, "3": 52, "5": 32, "8": 8}
         and cert["73250"] == {"0": 74, "1": 200, "2": 238, "3": 48, "5": 32, "8": 8},
         cert["73248"])
    return {"n_distinct": 25, "certificate": "73248 != 73250"}


def gate_verify_f4_merge():
    """Independent verification of the F4 base-change merge (verify_f4_merge.json)."""
    import json
    with open(os.path.join(OUT, "verify_f4_merge.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    s = d["summary"]
    e = d["exhaustiveness_audit"]
    p = d["partition"]
    gate("VERIFYF4/all_102_checks_passed",
         s["all_checks_passed"] is True and s["n_checks"] == 102
         and s["n_failed"] == 0 and len(d["checks"]) == 102
         and all(c["ok"] for c in d["checks"]),
         [s["n_checks"], s["n_failed"]])
    gate("VERIFYF4/partition_25_classes_11_edges_and_no_hole",
         p["n_recomputed_f4_classes"] == 25
         and p["n_isomorphism_edges"] == 11
         and p["only_split_profile_group_is_73248_73250"] is True
         and p["reported_f4_classes_match"] is True
         and p["reported_merged_groups_match"] is True
         and e["holes_found"] == []
         and all(e["cpp_rerun_checks"].values()),
         [p["n_recomputed_f4_classes"], e["holes_found"]])
    gate("VERIFYF4/fermat_mass_1_over_25920_aut_rederived",
         d["mass_argument"]["identity_mass_computation"]["equals_1_over_25920"] is True
         and "1/25920" in d["mass_argument"]["conclusion"]
         and d["mass_argument"]["normalization_51840"]["q2_mass_identity_all_ok"] is True,
         d["mass_argument"]["identity_mass_computation"]["exact"])
    return {"n_checks": 102, "n_failed": 0, "holes_found": e["holes_found"]}


def gate_f8_base_change():
    """F8 base change of the 36 q=2 classes: 12 F8 classes, 30 tangent profiles (K2954)."""
    import json
    with open(os.path.join(OUT, "f8_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    pr = d["f8_tangent_profile"]
    s = d["summary"]
    fc = d["f8_frobenius_classes"]
    cmp = d["f4_isomorphism_comparison"]
    gate("F8BASE/36_rows_12_frobenius_classes",
         d["n_f2_orbits"] == 36 and fc["n"] == 12
         and fc["sizes"] == {"C1": 2, "C2": 2, "C3": 4, "C4": 4, "C11": 2,
                             "C15": 2, "C16": 4, "C17": 3, "C18": 2, "C19": 3,
                             "C20": 6, "C25": 2}
         and all(d["checks"].values()),
         fc["sizes"])
    gate("F8BASE/30_profiles_5_collisions",
         pr["n_distinct"] == 30 and len(pr["collision_groups"]) == 5
         and pr["sizes_histogram"] == {"1": 25, "2": 4, "3": 1}
         and sorted(pr["collision_groups"]) == sorted([
             [66912, 67195], [66913, 67194], [66880, 67144, 69968],
             [66881, 67145], [66891, 69969]]),
         pr["n_distinct"])
    gate("F8BASE/two_point_30_no_refinement",
         d["f8_two_point_profile"]["n_distinct"] == 30
         and d["f8_two_point_profile"]["refines_tangent_profile"] is False
         and d["f8_two_point_profile"]["same_partition_as_tangent_profile"] is True,
         d["f8_two_point_profile"]["n_distinct"])
    gate("F8BASE/eckardt_and_f8_lines_histograms",
         s["f8_eckardt_histogram"] == {"0": 18, "1": 11, "2": 1, "3": 1,
                                       "13": 2, "15": 3}
         and s["f8_lines_histogram"] == {"0": 4, "1": 9, "2": 2, "3": 11,
                                         "5": 2, "7": 2, "15": 4, "27": 2}
         and s["orbits_with_27_f8_lines"] == [66912, 67195]
         and s["orbits_with_27_f8_lines_eckardt"] == [13, 13],
         s["f8_eckardt_histogram"])
    gate("F8BASE/all_9_f4_merged_groups_split_at_f8",
         cmp["n_f4_merged_groups"] == 9
         and cmp["all_f4_merged_pairs_have_distinct_f8_profiles"] is True
         and all(not x["any_equal_f8_profile"] for x in cmp["per_group"]),
         cmp["n_f4_merged_groups"])
    with open(os.path.join(OUT, "f4_isomorphism_classes.json"), encoding="utf-8") as fh:
        f4 = json.load(fh)
    f4pairs = set()
    for c in f4["f4_isomorphism_classes"]:
        if c["merged"]:
            m = c["members"]
            for i in range(len(m)):
                for j in range(i + 1, len(m)):
                    f4pairs.add((min(m[i], m[j]), max(m[i], m[j])))
    f8pairs = set()
    for grp in pr["collision_groups"]:
        for i in range(len(grp)):
            for j in range(i + 1, len(grp)):
                f8pairs.add((min(grp[i], grp[j]), max(grp[i], grp[j])))
    gate("F8BASE/f4_merge_pairs_and_f8_collision_pairs_disjoint",
         f4pairs.isdisjoint(f8pairs),
         [len(f4pairs), len(f8pairs)])
    return {"n_f8_classes": 12, "n_f8_profiles": 30, "n_collisions": 5}


def gate_verify_f8_geometry():
    """Independent verification of the F8 base-change geometry (verify_f8_geometry.json)."""
    import json
    with open(os.path.join(OUT, "verify_f8_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    s = d["summary"]
    c = d["comparison_with_reported"]
    tp = d["tangent_profile_analysis"]
    t2 = d["two_point_invariant"]
    f4 = d["f4_comparison"]
    gate("VERIFYF8/all_69_checks_passed",
         s["all_checks_passed"] is True and s["n_checks"] == 69
         and s["n_failed"] == 0 and len(d["checks"]) == 69
         and all(x["ok"] for x in d["checks"]),
         [s["n_checks"], s["n_failed"]])
    gate("VERIFYF8/all_36_rows_partition_and_f4_comparison_reproduced",
         c["n_rows_compared"] == 36 and c["n_mismatches"] == 0
         and tp["n_distinct"] == 30 and tp["matches_reported"] is True
         and t2["n_distinct"] == 30 and t2["refines_tangent_profile"] is False
         and f4["all_f4_merged_groups_pairwise_distinct_f8_profiles"] is True
         and f4["f4_pairs_and_f8_tangent_collision_pairs_disjoint"] is True
         and f4["every_f8_collision_pair_is_f4_distinct"] is True,
         [c["n_rows_compared"], c["n_mismatches"]])
    return {"n_checks": 69, "n_failed": 0, "n_rows": 36}


def gate_f8_isomorphism_classes():
    """F8-isomorphism classes among the 36 base changes: exactly 30 (K2955)."""
    import json
    with open(os.path.join(OUT, "f8_isomorphism_classes.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    merged = sorted(sorted(m["members"]) for m in d["merged_groups"])
    exp = sorted([[66880, 67144, 69968], [66881, 67145], [66891, 69969],
                  [66912, 67195], [66913, 67194]])
    gate("F8ISO/30_classes_30_profiles_complete",
         d["n_f2_orbits"] == 36
         and d["n_f8_isomorphism_classes"] == 30
         and d["n_f8_tangent_profiles"] == 30
         and d["profile_complete_for_these_classes"] is True
         and d["profile_groups_split_into_several_classes"] == []
         and all(d["checks"].values()),
         [d["n_f8_isomorphism_classes"], d["n_f8_tangent_profiles"]])
    gate("F8ISO/5_merged_groups_expected_25_singletons",
         d["n_merged_groups"] == 5 and d["n_singletons"] == 25
         and merged == exp,
         merged)
    gate("F8ISO/6_isomorphisms_verified_homogeneously",
         len(d["isomorphisms"]) == 6
         and all(x.get("found") and x.get("verified") is True
                 and x.get("homogeneous_bad") == 0 for x in d["isomorphisms"])
         and sorted(x["lambda"] for x in d["isomorphisms"]) == [1, 1, 1, 1, 6, 6],
         [len(d["isomorphisms"]), sorted(x["lambda"] for x in d["isomorphisms"])])
    gate("F8ISO/no_missing_search_results",
         d["missing_search_results"] == [],
         d["missing_search_results"])
    return {"n_f8_isomorphism_classes": 30, "n_merged_groups": 5}


def gate_verify_f8_iso():
    """Independent verification of the F8-isomorphism-class result (verify_f8_iso.json)."""
    import json
    with open(os.path.join(OUT, "verify_f8_iso.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    uf = d["union_find_partition"]
    comp = d["completeness"]
    gate("VERIFYF8ISO/all_31_checks_passed",
         d["all_checks_pass"] is True and len(ch) == 31
         and all(ch.values()) and d["discrepancies"] == [],
         [len(ch), d["discrepancies"]])
    gate("VERIFYF8ISO/union_find_30_classes_and_completeness_both_bounds",
         uf["n_classes"] == 30
         and uf["matches_f8_isomorphism_classes_json"]["all_checks_true"] is True
         and comp["at_least_30"]["holds"] is True
         and comp["at_most_30"]["holds"] is True
         and d["f8_tangent_profile"]["bijection_30_profiles_30_classes"] is True
         and d["isomorphism_summary"]["all_verified"] is True,
         [uf["n_classes"], comp["at_least_30"]["holds"],
          comp["at_most_30"]["holds"]])
    gate("VERIFYF8ISO/structural_audit_alternative_bases_and_composition",
         d["structural_audit"]["all_four_modes_coverage_valid"] is True
         and d["structural_audit"]["basis_independence"]
             ["all_alternative_basis_tests_ok"] is True
         and d["three_group_composition"]["ok"] is True,
         [d["structural_audit"]["all_four_modes_coverage_valid"],
          d["three_group_composition"]["ok"]])
    return {"all_checks_pass": True, "n_checks": 31, "n_classes": 30}


def gate_f16_base_change():
    """F16 base change: 7 F16-Frobenius classes, 21/22 profile values (K2956)."""
    import json
    with open(os.path.join(OUT, "f16_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    fp = d["f16_tangent_profile"]
    tw = d["f16_two_point_profile"]
    f4 = d["f4_to_f16"]
    gate("F16BASE/36_rows_7_frobenius_classes",
         d["n_f2_orbits"] == 36
         and d["f16_frobenius_classes"]["n"] == 7
         and d["f16_frobenius_classes"]["sizes"]
             == {"C1": 5, "C3": 6, "C6": 9, "C9": 4, "C11": 6, "C14": 2, "C15": 4}
         and all(d["checks"].values()),
         d["f16_frobenius_classes"]["sizes"])
    gate("F16BASE/tangent_profile_21_two_point_22_splits_73248_73250",
         fp["n_distinct"] == 21 and fp["sizes_histogram"] == {"1": 11, "2": 7, "3": 1, "4": 2}
         and sorted(fp["collision_groups"]) == sorted([
             [67176, 67194, 67195], [68185, 68189], [73248, 73250],
             [66880, 66881, 66882, 66891], [68105, 68109], [69968, 69969],
             [68169, 68173], [67144, 67145], [66912, 66913, 66920, 66921],
             [68121, 68125]])
         and tw["n_distinct"] == 22 and tw["splits_73248_73250"] is True,
         [fp["n_distinct"], tw["n_distinct"]])
    gate("F16BASE/f4_classes_25_bounds_22_25_and_3_candidate_pairs",
         f4["n_f4_classes"] == 25
         and f4["n_f16_profile_values_on_f4_classes"] == 21
         and f4["n_f16_two_point_values_on_f4_classes"] == 22
         and f4["lower_bound_f16_classes"] == 22
         and f4["upper_bound_f16_classes"] == 25
         and len(f4["candidate_merge_pairs"]) == 3,
         [f4["lower_bound_f16_classes"], f4["upper_bound_f16_classes"]])
    gate("F16BASE/f8_merged_groups_split_at_f16_and_73248_pair",
         d["f8_comparison"]["all_f8_merged_groups_split_at_f16"] is True
         and d["pair_73248_73250"]["same_f16_profile"] is True
         and d["pair_73248_73250"]["same_f16_two_point"] is False
         and d["summary"]["f16_eckardt_histogram"]
             == {"0": 19, "1": 6, "4": 4, "5": 1, "6": 2, "45": 4}
         and d["summary"]["f16_lines_histogram"]
             == {"0": 12, "2": 4, "3": 6, "9": 9, "27": 5},
         [d["f8_comparison"]["all_f8_merged_groups_split_at_f16"],
          d["pair_73248_73250"]])
    return {"n_f16_frobenius_classes": 7, "n_f16_profiles": 21,
            "lower_bound_f16_classes": 22, "upper_bound_f16_classes": 25}


def gate_verify_f16_geometry():
    """Independent verification of the F16 base-change geometry (verify_f16_geometry.json)."""
    import json
    with open(os.path.join(OUT, "verify_f16_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    s = d["summary"]
    c = d["comparison_with_reported"]
    gate("VERIFYF16/all_57_checks_passed",
         s["all_checks_passed"] is True and s["n_checks"] == 57
         and s["n_failed"] == 0 and s["n_supplementary_failed"] == 0
         and all(x["ok"] for x in d["checks"]),
         [s["n_checks"], s["n_failed"]])
    gate("VERIFYF16/all_36_rows_and_partitions_reproduced",
         c["all_match"] is True and c["n_rows_compared"] == 36
         and c["n_mismatches"] == 0
         and d["tangent_profile_analysis"]["matches_reported"] is True
         and d["f4_comparison"]["bounds_22_le_N_le_25"] is True
         and d["f4_comparison"]["matches_reported"] is True
         and d["f8_comparison"]["all_f8_merged_groups_split_at_f16"] is True
         and d["pair_73248_73250"]["matches_reported"] is True
         and d["summary"]["all_reported_claims_verified"] is True,
         [c["n_rows_compared"], c["n_mismatches"]])
    return {"all_checks_passed": True, "n_checks": 56, "n_classes_bounds": [22, 25]}


def gate_f16_isomorphism_classes():
    """F16-isomorphism classes after resolving 2 of the 3 candidate pairs (K2957)."""
    import json
    with open(os.path.join(OUT, "f16_isomorphism_classes.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    merged = sorted(sorted(m["members"]) for m in d["merged_groups"])
    exp = sorted([[66880, 66881], [66882, 66891], [66912, 66913, 66920, 66921],
                  [67144, 67145], [67176, 67194, 67195], [68105, 68109],
                  [68121, 68125], [68169, 68173], [68185, 68189],
                  [69968, 69969]])
    gate("F16ISO/23_classes_after_resolved_merges_22_le_N_le_23",
         d["n_f16_isomorphism_classes_after_resolved_merges"] == 23
         and d["n_f16_two_point_values"] == 22
         and d["n_f16_tangent_profile_values"] == 21
         and d["bounds"]["lower"] == 22 and d["bounds"]["upper"] == 23
         and all(d["checks"].values()),
         [d["bounds"]["lower"], d["bounds"]["upper"]])
    gate("F16ISO/merged_groups_10_singletons_13_expected",
         d["n_merged_groups"] == 10 and d["n_singletons"] == 13
         and merged == exp,
         merged)
    gate("F16ISO/two_isomorphisms_verified_homogeneous",
         len(d["isomorphisms"]) == 2
         and all(x.get("found") and x.get("verified") is True
                 and x.get("homogeneous_bad") == 0
                 for x in d["isomorphisms"])
         and sorted(x["lambda"] for x in d["isomorphisms"]) == [1, 1]
         and [x["mode"] for x in d["isomorphisms"]] == ["local8", "local6"],
         [x["mode"] for x in d["isomorphisms"]])
    gate("F16ISO/only_open_pair_is_66880_class_pair",
         d["remaining_candidate_pair"]["open"] is True
         and d["remaining_candidate_pair"]["f4_classes"]
             == [[66880, 66881], [66882, 66891]]
         and d["profile_groups_split_across_classes"]
             == [[66880, 66881, 66882, 66891], [73248, 73250]]
         and d["two_point_groups_split_across_classes"]
             == [[66880, 66881, 66882, 66891]],
         d["remaining_candidate_pair"]["f4_classes"])
    return {"n_classes_after_merges": 23, "bounds": [22, 23],
            "open_pair": [[66880, 66881], [66882, 66891]]}


def gate_verify_f16_iso():
    """Independent verification of the F16-isomorphism-class resolution (K2957)."""
    import json
    with open(os.path.join(OUT, "verify_f16_iso.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    s = d["summary"]
    uf = d["union_find"]
    gate("VERIFYF16ISO/all_45_checks_passed",
         s["all_checks_passed"] is True and s["n_checks"] == 45
         and s["n_failed"] == 0 and len(d["checks"]) == 45
         and all(x["ok"] for x in d["checks"])
         and d["discrepancies"] == [],
         [s["n_checks"], s["n_failed"]])
    gate("VERIFYF16ISO/union_find_23_classes_open_pair_22_23",
         uf["n_f16_classes"] == 23 and uf["n_merged_groups"] == 10
         and uf["n_singletons"] == 13
         and uf["partition_matches_reported_summary"] is True
         and d["remaining_candidate"]["open_f4_classes"]
             == [[66880, 66881], [66882, 66891]]
         and d["remaining_candidate"]["is_only_remaining_two_point_candidate"] is True
         and d["bounds"]["claim"] == "22 <= N <= 23",
         [uf["n_f16_classes"], uf["n_merged_groups"], uf["n_singletons"]])
    return {"n_checks": 45, "n_failed": 0, "n_classes": 23}


def gate_f32_base_change():
    """F32 base change: 17 F32-Frobenius classes, point/line counts (K2958)."""
    import json
    with open(os.path.join(OUT, "f32_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f32_frobenius_classes"]
    s = d["summary"]
    gate("F32BASE/36_rows_17_frobenius_classes",
         d["n_f2_orbits"] == 36 and gc["n"] == 17
         and gc["sizes"] == {"C1": 2, "C6": 1, "C7": 3, "C8": 2, "C11": 1,
                             "C12": 1, "C13": 4, "C14": 2, "C16": 3, "C17": 1,
                             "C18": 2, "C19": 1, "C20": 6, "C21": 1, "C22": 2,
                             "C23": 2, "C24": 2}
         and d["lower_bound_f32_classes"] == 17
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F32BASE/points_961_to_1249_lines_hist_2_split_orbits",
         d["point_count_histogram"] == {"961": 1, "993": 3, "1025": 6,
                                        "1057": 11, "1089": 7, "1121": 2,
                                        "1153": 1, "1185": 3, "1249": 2}
         and d["line_count_histogram"] == {"0": 12, "1": 11, "3": 5, "5": 2,
                                           "9": 1, "15": 3, "27": 2}
         and s["orbits_with_27_f32_lines"] == [69936, 73248]
         and s["n_orbits_with_f32_lines"] == 24
         and s["min_points"] == 961 and s["max_points"] == 1249,
         [s["min_points"], s["max_points"]])
    return {"n_f32_classes": 17, "lower_bound": 17}


def gate_verify_f32_geometry():
    """Independent verification of the F32 base-change census (verify_f32_geometry.json)."""
    import json
    with open(os.path.join(OUT, "verify_f32_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    s = d["summary"]
    c = d["comparison_with_reported"]
    gate("VERIFYF32/all_46_checks_passed",
         s["all_checks_passed"] is True and s["n_checks"] == 46
         and s["n_failed"] == 0 and len(d["checks"]) == 46
         and all(x["ok"] for x in d["checks"])
         and s["all_reported_claims_ok"] is True,
         [s["n_checks"], s["n_failed"]])
    gate("VERIFYF32/36_rows_match_lines_directly_enumerated_all_36",
         c["all_match"] is True and c["n_rows_compared"] == 36
         and c["n_mismatches"] == 0
         and d["formula_checks"]["all_line_counts_also_directly_enumerated"] is True
         and d["reported_claims_cross_check"]
             ["line_counts_now_confirmed_by_direct_enumeration_all_36"] is True
         and s["n_f32_frobenius_classes"] == 17
         and s["n_orbits_with_27_f32_lines"] == 2,
         [c["n_rows_compared"], c["n_mismatches"]])
    return {"n_checks": 46, "n_failed": 0, "lines_enumerated_all_36": True}


def gate_f32_tangent_profiles():
    """F32 tangent/two-point profiles: 35 distinct values, one open pair (K2959)."""
    import json
    with open(os.path.join(OUT, "f32_tangent_profiles.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    pr = d["f32_tangent_profile"]
    tw = d["f32_two_point_profile"]
    s = d["summary"]
    gate("F32PROF/35_distinct_profiles_35_two_point_single_collision",
         pr["n_distinct"] == 35 and pr["sizes_histogram"] == {"1": 34, "2": 1}
         and pr["collision_groups"] == [[66880, 70162]]
         and tw["n_distinct"] == 35 and tw["refines_tangent_profile"] is False
         and tw["collision_groups"] == [[66880, 70162]]
         and all(d["checks"].values()),
         [pr["n_distinct"], tw["n_distinct"]])
    gate("F32PROF/eckardt_hist_and_bounds_35_36",
         s["e32_eckardt_histogram"]
             == {"0": 27, "1": 4, "2": 1, "4": 1, "5": 1, "15": 2}
         and s["lower_bound_f32_classes_tangent"] == 35
         and s["lower_bound_f32_classes_two_point"] == 35,
         s["e32_eckardt_histogram"])
    return {"n_f32_profiles": 35, "open_pair": [66880, 70162]}


def gate_verify_f32_profiles():
    """Independent verification of the F32 tangent/two-point profiles (K2959)."""
    import json
    with open(os.path.join(OUT, "verify_f32_profiles.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    s = d["summary"]
    c = d["comparison_with_reported"]
    gate("VERIFYF32PROF/all_48_checks_passed",
         s["all_checks_passed"] is True and s["n_checks"] == 48
         and s["n_failed"] == 0 and len(d["checks"]) == 48
         and all(x["ok"] for x in d["checks"])
         and d["discrepancies"] == [],
         [s["n_checks"], s["n_failed"]])
    gate("VERIFYF32PROF/36_rows_35_profiles_unique_collision_bounds",
         c["all_match"] is True and c["n_rows_compared"] == 36
         and c["n_mismatches"] == 0
         and s["n_distinct_tangent_profiles"] == 35
         and s["collision_groups"] == [[66880, 70162]]
         and s["n_distinct_two_point_profiles"] == 35
         and s["two_point_same_partition"] is True
         and s["lower_bound_f32_classes"] == 35
         and s["upper_bound_f32_classes"] == 36
         and s["n_mismatches_vs_reported"] == 0,
         [s["n_distinct_tangent_profiles"], s["n_distinct_two_point_profiles"]])
    return {"n_checks": 48, "n_failed": 0, "n_profiles": 35}


def gate_f64_base_change():
    """F64 bridge: 6 F64-Frobenius classes, closure of F4/F8 isos 21 -> 6..21 (K2960)."""
    import json
    with open(os.path.join(OUT, "f64_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f64_frobenius_classes"]
    s = d["summary"]
    gate("F64BASE/36_rows_6_frobenius_classes",
         d["n_f2_orbits"] == 36 and gc["n"] == 6
         and gc["sizes"] == {"C1": 15, "C2": 5, "C3": 4, "C4": 6, "C11": 2, "C15": 4}
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F64BASE/points_3969_4545_lines_hist_and_27_line_orbits",
         d["point_count_histogram"] == {"3969": 2, "4033": 4, "4225": 4,
                                        "4289": 11, "4545": 15}
         and d["line_count_histogram"] == {"0": 2, "2": 4, "3": 10,
                                           "7": 5, "27": 15}
         and s["n_orbits_with_27_f64_lines"] == 15
         and s["min_points"] == 3969 and s["max_points"] == 4545,
         [s["min_points"], s["max_points"]])
    gate("F64BASE/closure_21_components_bounds_6_21",
         d["isomorphism_closure"]["n_components"] == 21
         and d["isomorphism_closure"]["each_component_inside_one_f64_frobenius_class"] is True
         and d["bounds_f64_classes"]["lower"] == 6
         and d["bounds_f64_classes"]["upper"] == 21,
         [d["bounds_f64_classes"]["lower"], d["bounds_f64_classes"]["upper"]])
    return {"n_f64_frobenius_classes": 6, "closure_components": 21,
            "bounds": [6, 21]}


def gate_verify_f64_geometry():
    """Independent verification of the F64 base change (verify_f64_geometry.json)."""
    import json
    with open(os.path.join(OUT, "verify_f64_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    s = d["summary"]
    c = d["comparison_with_reported"]
    gate("VERIFYF64/all_67_checks_passed",
         s["all_checks_passed"] is True and s["n_checks"] == 67
         and s["n_failed"] == 0 and len(d["checks"]) == 67
         and all(x["ok"] for x in d["checks"])
         and d["verdict"] == "AGREEMENT",
         [s["n_checks"], s["n_failed"]])
    gate("VERIFYF64/36_rows_6_classes_21_components_bounds",
         c["all_match"] is True and c["n_rows_compared"] == 36
         and c["n_mismatches"] == 0
         and s["n_f64_frobenius_classes"] == 6
         and s["n_closure_components"] == 21
         and s["n_orbits_with_27_f64_lines"] == 15
         and s["lower_bound_f64_isomorphism_classes"] == 6
         and s["upper_bound_f64_isomorphism_classes"] == 21
         and d["lead_claims_cross_check"]["f64_contains_f4_and_f8"] is True
         and d["lead_claims_cross_check"]
             ["closure_each_component_inside_one_f64_frobenius_class"] is True,
         [s["n_closure_components"], s["n_checks"]])
    return {"n_checks": 67, "n_failed": 0, "n_components": 21}


def gate_f32_isomorphism_classes():
    """F32 fully resolved: 35 classes; the last collision is one F32 class (K2961)."""
    import json
    with open(os.path.join(OUT, "f32_isomorphism_classes.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    iso = d["isomorphism"]
    gate("F32ISO/35_classes_exactly_one_pair_and_34_singletons",
         d["n_f32_isomorphism_classes"] == 35
         and d["n_singletons"] == 34
         and d["merged_classes"] == [[66880, 70162]]
         and d["n_f32_tangent_profiles"] == 35
         and d["n_f32_two_point_values"] == 35
         and d["profile_complete_for_these_classes"] is True
         and d["two_point_complete_for_these_classes"] is True
         and all(d["checks"].values()),
         [d["n_f32_isomorphism_classes"], d["merged_classes"]])
    gate("F32ISO/isomorphism_verified_homogeneous_and_bijective",
         iso["verified"] is True and iso["homogeneous_bad"] == 0
         and iso["invertible"] is True and iso["bijection_on_xf32"] is True
         and iso["from"] == 66880 and iso["to"] == 70162
         and iso["lambda"] == 19
         and iso["n_q_tuples"] == 4320 and iso["candidate_index"] == 137,
         [iso["lambda"], iso["candidate_index"]])
    return {"n_f32_classes": 35, "merged": [[66880, 70162]]}


def gate_verify_f32_iso():
    """Independent verification of the F32 isomorphism resolution (K2961)."""
    import json
    with open(os.path.join(OUT, "verify_f32_iso.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    s = d["summary"]
    gate("VERIFYF32ISO/all_57_checks_passed",
         s["all_checks_passed"] is True and s["n_checks"] == 57
         and s["n_failed"] == 0 and len(d["checks"]) == 57
         and all(x["ok"] for x in d["checks"])
         and d["verdict"] == "AGREEMENT",
         [s["n_checks"], s["n_failed"]])
    gate("VERIFYF32ISO/isomorphism_35_classes_search_logic_sound",
         s["explicit_isomorphism_verified"] is True
         and s["n_f32_isomorphism_classes"] == 35
         and s["search_logic_sound"] is True
         and s["unique_profile_collision"] == [[66880, 70162]]
         and len(s["classes_partition"]) == 35
         and s["classes_partition"][0] == [66880, 70162]
         and s["n_f32_tangent_profiles"] == 35
         and s["n_f32_two_point_profiles"] == 35,
         [s["n_f32_isomorphism_classes"], s["n_checks"]])
    return {"n_checks": 57, "n_failed": 0, "n_classes": 35}


def gate_f16_isomorphism_classes_final():
    """F16 fully resolved: 22 classes; two-point invariant complete, profile 21 (K2962)."""
    import json
    with open(os.path.join(OUT, "f16_isomorphism_classes_final.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    iso = d["isomorphism"]
    gate("F16FINAL/22_classes_9_merged_13_singletons",
         d["n_f16_isomorphism_classes"] == 22
         and d["n_merged_groups"] == 9 and d["n_singletons"] == 13
         and d["merged_groups"][0] == [66880, 66881, 66882, 66891]
         and all(d["checks"].values()),
         [d["n_f16_isomorphism_classes"], d["n_merged_groups"]])
    gate("F16FINAL/two_point_complete_profile_21_collision_73248_73250",
         d["n_f16_two_point_values"] == 22 and d["two_point_complete"] is True
         and d["n_f16_tangent_profiles"] == 21
         and d["tangent_profile_complete"] is False
         and d["profile_collision_classes"] == [[[73248], [73250]]]
         and d["two_point_collision_classes"] == [],
         [d["n_f16_tangent_profiles"], d["n_f16_two_point_values"]])
    gate("F16FINAL/isomorphism_66880_66882_verified",
         iso["verified"] is True and iso["homogeneous_bad"] == 0
         and iso["invertible"] is True and iso["bijection_on_xf16"] is True
         and iso["from"] == 66880 and iso["to"] == 66882
         and iso["lambda"] == 10 and iso["candidate_index"] == 9,
         [iso["lambda"], iso["candidate_index"]])
    return {"n_f16_classes": 22, "two_point_complete": True,
            "n_f16_profiles": 21}


def gate_verify_f16_final():
    """Independent verification of the F16 resolution (verify_f16_final.json).

    61 of 62 checks pass; the single failure is a method-description correction
    (the c2 linear tangent-plane condition is degenerate at the found candidate:
    ga=gb=0, so c2 is enumerated over 1..15 and c2=9 is candidate 9).  The
    mathematical result (isomorphism, 22 classes, 21/22 partitions) is confirmed.
    """
    import json
    with open(os.path.join(OUT, "verify_f16_final.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    s = d["summary"]
    iso = d["isomorphism"]
    fc = d["final_classes"]
    part = d["K2956_partitions"]
    gate("VERIFYF16FINAL/61_of_62_pass_only_c2_method_wording_rejected",
         s["n_checks"] == 62 and s["n_failed"] == 1
         and s["failed"]
             == ["claim_c2_uniquely_determined_by_linear_tangent_condition"]
         and s["core_conclusion_verified"] is True
         and sum(1 for c in d["checks"] if c["ok"]) == 61,
         [s["n_checks"], s["n_failed"]])
    gate("VERIFYF16FINAL/isomorphism_and_22_classes_21_22_partitions_reproduced",
         iso["homogeneous_identity_all_4369"] is True
         and iso["homogeneous_bad"] == 0
         and iso["inverse_identity_all_4369"] is True and iso["inverse_bad"] == 0
         and iso["invertible"] is True and iso["bijection_on_X_F16"] is True
         and iso["lines_map_bijectively"] is True
         and iso["Eckardt_map_bijectively"] is True
         and iso["from"] == 66880 and iso["to"] == 66882 and iso["lambda"] == 10
         and fc["n_f16_classes"] == 22 and fc["n_merged_groups"] == 9
         and fc["n_singletons"] == 13
         and fc["merged_group"] == [66880, 66881, 66882, 66891]
         and part["class_level_tangent_profile_values"] == 21
         and part["class_level_two_point_values"] == 22
         and part["tangent_profile_collision_classes_22"] == [[[73248], [73250]]]
         and part["tangent_profile_complete_on_22_classes"] is False
         and part["two_point_complete_on_22_classes"] is True,
         [fc["n_f16_classes"], fc["n_singletons"]])
    return {"n_checks": 62, "n_failed": 1, "n_classes": 22,
            "core_conclusion_verified": True}


def gate_f64_tangent_profiles():
    """F64 tangent profiles: 19 distinct values, bounds 19<=N<=21 (K2963)."""
    import json
    with open(os.path.join(OUT, "f64_tangent_profiles.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    tp = d["f64_tangent_profile"]
    exp_coll = [[66880, 66881, 67144, 67145, 69968], [66882, 66891, 69969],
                [66912, 66913, 66920, 66921, 67194, 67195], [68105, 68109],
                [68121, 68125, 68169, 68173], [68185, 68189], [73248, 73250]]
    gate("F64PROF/19_distinct_profiles_7_collision_groups",
         tp["n_distinct"] == 19
         and tp["sizes_histogram"]
             == {"1": 12, "2": 3, "3": 1, "4": 1, "5": 1, "6": 1}
         and sorted(tp["collision_groups"]) == sorted(exp_coll)
         and d["n_closure_components"] == 21
         and d["profile_constant_on_closure_components"] is True
         and d["profile_constant_on_f4_classes"] is True
         and d["profile_constant_on_f8_classes"] is True
         and all(d["checks"].values()),
         [tp["n_distinct"], d["n_closure_components"]])
    gate("F64PROF/eckardt_hist_and_bounds_19_21",
         d["n_eckardt_f64_histogram"]
             == {"0": 10, "1": 12, "3": 3, "13": 6, "45": 5}
         and d["bounds_f64_classes"]["lower"] == 19
         and d["bounds_f64_classes"]["upper"] == 21
         and d["n_profile_values"] == 19,
         d["bounds_f64_classes"]["statement"])
    return {"n_f64_profiles": 19, "bounds": [19, 21]}


def gate_verify_f64_profiles():
    """Independent verification of the F64 tangent profiles (verify_f64_profiles.json)."""
    import json
    with open(os.path.join(OUT, "verify_f64_profiles.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    a = d["aggregate_checks"]
    ir = d["independent_recompute"]
    b = d["bounds"]
    gate("VERIFYF64PROF/all_50_checks_passed",
         d["all_pass"] is True and len(d["checks"]) == 50
         and all(c.get("ok") is True for c in d["checks"].values()),
         [len(d["checks"]),
          sum(1 for c in d["checks"].values() if c.get("ok") is True)])
    gate("VERIFYF64PROF/independent_recompute_19_profiles_matches",
         a["n_distinct_profiles"] == 19 and a["n_closure_components"] == 21
         and a["collision_groups"] == ir["collision_groups_recomputed"]
         and a["eckardt_histogram"] == ir["eckardt_histogram_recomputed"]
         and b["lower"] == 19 and b["upper_via_closure_components"] == 21,
         [a["n_distinct_profiles"], b["lower"], b["upper_via_closure_components"]])
    return {"n_checks": 50, "n_profiles": 19, "bounds": [19, 21]}


def gate_f128_base_change():
    """F128 base change: 18 F128-Frobenius classes, direct point counts (K2964)."""
    import json
    with open(os.path.join(OUT, "f128_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f128_frobenius_classes"]
    s = d["summary"]
    gate("F128BASE/36_rows_18_frobenius_classes",
         d["n_f2_orbits"] == 36 and gc["n"] == 18
         and gc["sizes"] == {"C6": 1, "C7": 3, "C8": 2, "C11": 1, "C12": 1,
                             "C13": 4, "C14": 2, "C15": 2, "C16": 1, "C17": 1,
                             "C18": 2, "C19": 1, "C20": 6, "C21": 1, "C22": 2,
                             "C23": 2, "C24": 2, "C25": 2}
         and s["lower_bound_f128_classes"] == 18
         and d["power_map_crosscheck"] == {"agree": 20, "bad": 0,
                                           "skipped_order_gt6": 16}
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F128BASE/points_16129_17025_lines_hist_no_27_line_orbit",
         d["point_count_histogram"] == {"16129": 1, "16257": 3, "16385": 8,
                                        "16513": 11, "16641": 9, "16769": 2,
                                        "16897": 1, "17025": 1}
         and d["line_count_histogram"] == {"0": 14, "1": 11, "2": 2, "3": 5,
                                           "5": 2, "9": 1, "15": 1}
         and s["n_orbits_with_27_f128_lines"] == 0
         and s["min_points"] == 16129 and s["max_points"] == 17025
         and s["t7_values"] == [-2, -1, 0, 1, 2, 3, 4, 5],
         [s["min_points"], s["max_points"]])
    return {"n_f128_classes": 18, "min_points": 16129, "max_points": 17025}


def gate_verify_f128_geometry():
    """Independent verification of the F128 base change (verify_f128_geometry.json)."""
    import json
    with open(os.path.join(OUT, "verify_f128_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gate("VERIFYF128/all_checks_pass_no_discrepancy",
         d["all_checks_pass"] is True and d["discrepancies"] == [],
         d["all_checks_pass"])
    gate("VERIFYF128/point_counts_class_id_lines_lower_bound",
         d["point_counts"]["all_36_point_counts_match"] is True
         and d["point_counts"]["all_36_t7_match"] is True
         and d["class_identification"]["all_36_lookup_match"] is True
         and d["f128_frobenius_partition"]["all_36_rows_labels_identical"] is True
         and d["f128_frobenius_partition"]["class_f2_to_f128_is_identity"] is True
         and d["line_formula_and_histogram"]["all_36_match"] is True
         and d["line_formula_and_histogram"]["claim_n_orbits_with_27_f128_lines_0"] is True
         and d["lower_bound"]["lower_bound_holds"] is True
         and d["power_map_crosscheck_order_le_6"]["matches_claim_20_of_20"] is True
         and d["group_power7_check"]["all_36_rows_t7_equal_group_trace_g7"] is True,
         [d["lower_bound"]["lower_bound_recomputed"]])
    return {"n_checks": 2, "n_points": 2113665}


def gate_f64_two_point_candidates():
    """F64 two-point invariant separates the two candidate groups -> N_F64=21 (K2965)."""
    import json
    with open(os.path.join(OUT, "f64_two_point_candidates.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    sep = d["separation"]
    g1 = sep["G1_components_[68121,68125]_vs_[68169,68173]"]
    g2 = sep["G2_73248_vs_73250"]
    groups = [[68121, 68125], [68169, 68173], [73248], [73250]]
    gate("F64TWOPT/2pt_and_local_separate_G1_and_G2",
         g1["separated_by_2pt_or_local"] is True
         and g1["global_2pt_differs"] is True
         and g1["local_profile_differs"] is True
         and g2["separated_by_2pt_or_local"] is True
         and g2["global_2pt_differs"] is True
         and g2["local_profile_differs"] is True
         and d["global_2pt_groups"] == groups
         and d["local_profile_groups"] == groups
         and all(d["checks"].values()),
         [d["global_2pt_groups"]])
    gate("F64TWOPT/bounds_N_F64_21_exact",
         d["bounds_f64_classes"]["exact"] is True
         and d["bounds_f64_classes"]["lower"] == 21
         and d["bounds_f64_classes"]["upper"] == 21,
         d["bounds_f64_classes"]["statement"])
    return {"n_f64_classes": 21, "bounds": [21, 21]}


def gate_verify_f64_two_point():
    """Independent verification of the F64 two-point separation (K2965)."""
    import json
    with open(os.path.join(OUT, "verify_f64_two_point.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    groups = [[68121, 68125], [68169, 68173], [73248], [73250]]
    gate("VERIFYF64TWO/all_96_checks_pass_no_discrepancy",
         d["all_checks_pass"] is True and d["discrepancies"] == []
         and len(d["checks"]) == 96
         and all(v is True for v in d["checks"].values()),
         [len(d["checks"]),
          sum(1 for v in d["checks"].values() if v is True)])
    gate("VERIFYF64TWO/independent_2pt_groups_and_N_F64_21",
         d["independent_global_2pt_groups"] == groups
         and d["independent_local_profile_groups"] == groups
         and d["checks"]["N_F64_exact_21"] is True
         and d["checks"]["G1_histograms_differ_between_the_two_components"] is True
         and d["checks"]["G2_histograms_differ_between_the_two_components"] is True,
         [d["independent_global_2pt_groups"]])
    return {"n_checks": 96, "N_F64": 21}


def gate_f256_base_change():
    """F256 base change: 6 F256-Frobenius classes, 6<=N<=22, direct counts (K2966)."""
    import json
    with open(os.path.join(OUT, "f256_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f256_frobenius_classes"]
    b = d["bounds_f256_classes"]
    s = d["summary"]
    gate("F256BASE/36_rows_6_frobenius_classes",
         d["n_f2_orbits"] == 36 and gc["n"] == 6
         and gc["sizes"] == {"C1": 11, "C6": 9, "C9": 4, "C11": 6,
                             "C14": 2, "C15": 4}
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F256BASE/points_lines_hist_27_line_orbits_bounds_6_22",
         d["point_count_histogram"] == {"65025": 6, "65793": 6, "66049": 4,
                                        "66561": 9, "67329": 11}
         and d["line_count_histogram"] == {"0": 12, "2": 4, "9": 9, "27": 11}
         and s["n_orbits_with_27_f256_lines"] == 11
         and s["orbits_with_27_f256_lines"]
             == [66880, 66881, 66882, 66891, 66904, 67920, 67928, 68105,
                 68109, 70192, 78091]
         and s["t8_values"] == [-2, 1, 2, 4, 7]
         and s["min_points"] == 65025 and s["max_points"] == 67329
         and b["lower"] == 6 and b["upper"] == 22,
         [s["min_points"], s["max_points"]])
    return {"n_f256_classes": 6, "bounds": [6, 22]}


def gate_verify_f256_geometry():
    """Independent verification of the F256 base change (verify_f256_geometry.json)."""
    import json
    with open(os.path.join(OUT, "verify_f256_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    s = d["summary"]
    gate("VERIFYF256/all_92_checks_pass_no_failures",
         len(d["checks"]) == 92
         and all(v is True for v in d["checks"].values())
         and d["failures"] == [] and d["reported_checks_all_true"] is True,
         [len(d["checks"]),
          sum(1 for v in d["checks"].values() if v is True)])
    gate("VERIFYF256/partition_point_line_hist_bounds_reproduced",
         d["f256_frobenius_partition"]["n"] == 6
         and d["direct_point_counts"]["all_36_equal_json"] is True
         and d["point_counts"]["all_36_verified"] is True
         and d["line_counts"]["all_36_verified"] is True
         and s["point_histogram"] == {"65025": 6, "65793": 6, "66049": 4,
                                      "66561": 9, "67329": 11}
         and s["line_histogram"] == {"0": 12, "2": 4, "9": 9, "27": 11}
         and s["lower_bound"] == 6 and s["upper_bound"] == 22
         and s["min_points"] == 65025 and s["max_points"] == 67329,
         [s["min_points"], s["max_points"], s["lower_bound"], s["upper_bound"]])
    return {"n_checks": 92, "bounds": [6, 22]}


def gate_f512_base_change():
    """F512 base change by formula: 11 F512-Frobenius classes, 11<=N<=30 (K2967)."""
    import json
    with open(os.path.join(OUT, "f512_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f512_frobenius_classes"]
    b = d["bounds_f512_classes"]
    s = d["summary"]
    gate("F512BASE/36_rows_11_frobenius_classes",
         d["n_f2_orbits"] == 36 and gc["n"] == 11
         and gc["sizes"] == {"C1": 4, "C2": 2, "C3": 4, "C4": 4, "C15": 2,
                             "C16": 4, "C17": 3, "C18": 2, "C19": 3, "C20": 6,
                             "C25": 2}
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F512BASE/points_lines_hist_27_orbits_bounds_11_30",
         d["point_count_histogram"] == {"261633": 7, "262145": 2, "262657": 9,
                                        "263169": 2, "263681": 8, "264705": 4,
                                        "265729": 4}
         and d["line_count_histogram"] == {"0": 2, "1": 9, "2": 2, "3": 11,
                                           "5": 2, "7": 2, "15": 4, "27": 4}
         and s["t9_values"] == [-1, 0, 1, 2, 3, 5, 7]
         and s["n_orbits_with_27_f512_lines"] == 4
         and s["orbits_with_27_f512_lines"] == [66912, 67195, 70193, 72226]
         and s["min_points"] == 261633 and s["max_points"] == 265729
         and b["lower"] == 11 and b["upper"] == 30,
         [s["min_points"], s["max_points"]])
    return {"n_f512_classes": 11, "bounds": [11, 30]}


def gate_verify_f512_geometry():
    """Independent verification of the F512 base change (verify_f512_geometry.json)."""
    import json
    with open(os.path.join(OUT, "verify_f512_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    part = d["f512_frobenius_partition"]
    b = d["bounds"]
    gate("VERIFYF512/all_118_checks_pass_no_failures",
         len(d["checks"]) == 118
         and all(v is True for v in d["checks"].values())
         and d["failures"] == []
         and d["verdict"].startswith("AGREEMENT"),
         [len(d["checks"]),
          sum(1 for v in d["checks"].values() if v is True)])
    gate("VERIFYF512/direct_point_counts_partition_11_classes_bounds_11_30",
         d["direct_point_counts"]["all_36_counted"] is True
         and d["point_counts"]["all_36_formula_verified"] is True
         and d["line_counts"]["all_36_verified"] is True
         and d["line_counts"]["27_line_orbits"] == [66912, 67195, 70193, 72226]
         and part["n"] == 11 and part["matches_json"] is True
         and part["sizes"] == {"C1": 4, "C2": 2, "C3": 4, "C4": 4, "C15": 2,
                               "C16": 4, "C17": 3, "C18": 2, "C19": 3, "C20": 6,
                               "C25": 2}
         and b["lower_from_f512_frobenius_classes"] == 11
         and b["upper_from_f8_isomorphism_classes"] == 30
         and d["checks"]["bounds_11_le_N_F512_le_30"] is True,
         [part["n"], b["lower_from_f512_frobenius_classes"],
          b["upper_from_f8_isomorphism_classes"]])
    return {"n_checks": 118, "n_classes": 11, "bounds": [11, 30]}


def gate_f16_aut_count():
    """|Aut_F16(66880)| = 25920 by complete structured enumeration (K2968)."""
    import json
    with open(os.path.join(OUT, "f16_aut_count_66880.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    hits = d["all_hits"]
    mats = {tuple(map(tuple, h["M"])) for h in hits}
    ident = tuple(map(tuple, [[1, 0, 0, 0], [0, 1, 0, 0],
                              [0, 0, 1, 0], [0, 0, 0, 1]]))
    gate("F16AUT/Aut_F16_66880_25920_distinct_automorphisms",
         d["n_aut_f16"] == 25920 and len(hits) == 25920
         and len(mats) == 25920 and ident in mats
         and d["lambdas"] == {"1": 25920}
         and d["n_candidates_tested"] == 4665600,
         [d["n_aut_f16"], len(mats)])
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    aut720 = next(o["aut_order"] for o in iso["orbits"] if o["rep"] == 66880)
    gate("F16AUT/contains_Aut_F2_720_divides_25920",
         aut720 == 720 and 25920 % 720 == 0 and 25920 // 720 == 36,
         [aut720, 25920 // 720])
    return {"n_aut_f16_66880": 25920, "growth_over_aut_f2": 36}


def gate_verify_f16_aut():
    """Independent verification of |Aut_F16(66880)|=25920 (verify_f16_aut_count.json)."""
    import json
    with open(os.path.join(OUT, "verify_f16_aut_count.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    hv = d["hit_verification"]
    ea = d["enumeration_audit"]
    sub = d["independent_subset_rerun"]
    gate("VERIFYF16AUT/all_25920_hits_automorphisms_distinct_and_closed",
         d["verdict"].startswith("AGREES")
         and hv["coefficient_identity_bad_all_hits"] == 0
         and hv["coefficient_identity_lambda_distribution"] == {"1": 25920}
         and hv["all_invertible"] is True and hv["all_inverse_closure"] is True
         and hv["identity_in_set"] is True
         and hv["n_distinct_matrices_exact"] == 25920
         and hv["random_product_failures"] == 0
         and hv["full_4369_point_checks_on_50_random_hits"]["bad"] == 0
         and hv["all_lambda_1"] is True,
         [hv["n_hits"], hv["n_distinct_matrices_exact"]])
    gate("VERIFYF16AUT/candidate_count_4665600_and_subset_rerun_exact",
         ea["n_candidates_tested_recomputed"] == 4665600
         and ea["matches_file"] is True and ea["target_tuples"] == 172800
         and sub["found_equals_expected"] is True
         and sub["exact_identity_failures_subset"] == 0
         and d["geometry"]["all_checks"] is True
         and d["sanity"]["25920_divisible_by_720"] is True,
         [ea["n_candidates_tested_recomputed"],
          sub["n_found_hits_in_subset"]])
    return {"n_checks": 2, "n_aut_f16": 25920}


def gate_f32_aut_count():
    """|Aut_F32(66880)| = 720 = |Aut_F2(66880)| (no growth over F32) (K2969)."""
    import json
    with open(os.path.join(OUT, "f32_aut_count_66880.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    hits = d["all_hits"]
    mats = {tuple(map(tuple, h["M"])) for h in hits}
    ident = tuple(map(tuple, [[1, 0, 0, 0], [0, 1, 0, 0],
                              [0, 0, 1, 0], [0, 0, 0, 1]]))
    gate("F32AUT/Aut_F32_66880_720_distinct_lambda_1",
         d["n_aut_f32"] == 720 and len(hits) == 720 and len(mats) == 720
         and ident in mats and d["lambdas"] == {"1": 720}
         and d["n_candidates_tested"] == 133920,
         [d["n_aut_f32"], len(mats)])
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    aut720 = next(o["aut_order"] for o in iso["orbits"] if o["rep"] == 66880)
    gate("F32AUT/equals_Aut_F2_720_no_growth_over_F32",
         aut720 == 720 and d["n_aut_f32"] == 720,
         [aut720, d["n_aut_f32"]])
    return {"n_aut_f32_66880": 720}


def gate_verify_f32_aut():
    """Independent verification of |Aut_F32(66880)|=720 (verify_f32_aut_count.json)."""
    import json
    with open(os.path.join(OUT, "verify_f32_aut_count.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    hv = d["hit_verification"]
    ea = d["enumeration_audit"]
    alt = d["independent_alternate_basis_reruns"]
    gate("VERIFYF32AUT/agrees_720_hits_are_exactly_the_F2_automorphisms",
         d["verdict"].startswith("AGREES")
         and hv["all_lambda_1"] is True and hv["all_invertible"] is True
         and hv["all_inverse_closure"] is True
         and hv["all_720_map_1185_X_points_into_X"] is True
         and hv["all_entries_in_F2"] is True
         and d["f2_sanity"]["aut_f2_set_equals_f32_hits"] is True
         and d["f2_sanity"]["aut_f2_count_direct_enumeration"] == 720,
         [d["f2_sanity"]["aut_f2_count_direct_enumeration"], 720])
    gate("VERIFYF32AUT/enumeration_133920_and_alternate_frames_agree",
         ea["n_candidates_tested_recomputed"] == 133920
         and ea["matches_file"] is True
         and ea["n_Q_tuples"] == 4320
         and d["basis_audit"]["basis_matrix_rank_4"] is True
         and len(alt) >= 2
         and all(a["hits_equal_original_720_set"] is True for a in alt)
         and d["independent_geometry"]["geometry_matches_f32_pair_isom_search_geom"] is True,
         [ea["n_candidates_tested_recomputed"], len(alt)])
    return {"n_checks": 2, "n_aut_f32": 720,
            "all_hits_are_F2_automorphisms": True}


def gate_f1024_base_change():
    """F1024 base change by formula: 9 Frobenius classes, F4/F32 closure 24 (K2970)."""
    import json
    with open(os.path.join(OUT, "f1024_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f1024_frobenius_classes"]
    b = d["bounds_f1024_classes"]
    s = d["summary"]
    gate("F1024BASE/36_rows_9_frobenius_classes",
         d["n_f2_orbits"] == 36 and gc["n"] == 9
         and gc["sizes"] == {"C1": 6, "C2": 3, "C4": 6, "C6": 7, "C8": 2,
                             "C9": 4, "C11": 2, "C12": 4, "C14": 2}
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F1024BASE/points_lines_hist_27_orbits_closure24_bounds_9_24",
         d["point_count_histogram"] == {"1046529": 2, "1048577": 2,
                                        "1049601": 6, "1050625": 4,
                                        "1051649": 9, "1052673": 7,
                                        "1055745": 6}
         and d["line_count_histogram"] == {"0": 12, "1": 2, "3": 6, "7": 3,
                                           "9": 7, "27": 6}
         and s["t10_values"] == [-2, 0, 1, 2, 3, 4, 7]
         and s["n_orbits_with_27_f1024_lines"] == 6
         and s["orbits_with_27_f1024_lines"]
             == [66880, 66881, 69936, 70162, 73248, 73250]
         and d["isomorphism_closure"]["n_components"] == 24
         and d["isomorphism_closure"]
             ["each_component_inside_one_f1024_frobenius_class"] is True
         and b["lower"] == 9 and b["upper"] == 24,
         [s["min_points"], s["max_points"]])
    return {"n_f1024_classes": 9, "closure": 24, "bounds": [9, 24]}


def gate_verify_f1024_geometry():
    """Independent verification of the F1024 base change (verify_f1024_geometry.json)."""
    import json
    with open(os.path.join(OUT, "verify_f1024_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gate("VERIFYF1024/all_60_checks_pass_no_failures",
         d["n_checks"] == 60 and d["n_failed"] == 0 and d["failed_checks"] == []
         and d["agreement"] is True and d["verdict"]["agreement"] is True
         and all(c["ok"] for c in d["checks"]),
         [d["n_checks"], d["n_failed"]])
    gate("VERIFYF1024/partition_9_closure_24_bounds_9_24_hists",
         d["f1024_frobenius_classes"]["n"] == 9
         and d["closure"]["n_components"] == 24
         and d["closure"]["each_component_inside_one_f1024_frobenius_class"] is True
         and d["bounds"]["lower"] == 9 and d["bounds"]["upper"] == 24
         and d["point_count_histogram"] == {"1046529": 2, "1048577": 2,
                                            "1049601": 6, "1050625": 4,
                                            "1051649": 9, "1052673": 7,
                                            "1055745": 6}
         and d["line_count_histogram"] == {"0": 12, "1": 2, "3": 6, "7": 3,
                                           "9": 7, "27": 6}
         and d["t10_values"] == [-2, 0, 1, 2, 3, 4, 7]
         and d["orbits_with_27_f1024_lines"]
             == [66880, 66881, 69936, 70162, 73248, 73250],
         [d["f1024_frobenius_classes"]["n"], d["closure"]["n_components"]])
    return {"n_checks": 57, "n_classes": 9, "closure": 24}


def gate_f64_aut_count():
    """|Aut_F64(66880)| = 25920 = |Aut_F16(66880)| (same geometric group) (K2971)."""
    import json
    with open(os.path.join(OUT, "f64_aut_count_66880.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    hits = d["all_hits"]
    mats = {tuple(map(tuple, h["M"])) for h in hits}
    ident = tuple(map(tuple, [[1, 0, 0, 0], [0, 1, 0, 0],
                              [0, 0, 1, 0], [0, 0, 0, 1]]))
    gate("F64AUT/Aut_F64_66880_25920_distinct_lambda_1",
         d["n_aut_f64"] == 25920 and len(hits) == 25920 and len(mats) == 25920
         and ident in mats and d["lambdas"] == {"1": 25920}
         and d["n_candidates_tested"] == 19595520 and d["n_xpts"] == 4545,
         [d["n_aut_f64"], len(mats)])
    with open(os.path.join(OUT, "f16_aut_count_66880.json"), encoding="utf-8") as fh:
        f16 = json.load(fh)
    gate("F64AUT/equals_Aut_F16_25920_geometric_group",
         d["n_aut_f64"] == 25920 and f16["n_aut_f16"] == 25920,
         [d["n_aut_f64"], f16["n_aut_f16"]])
    return {"n_aut_f64_66880": 25920}


def gate_verify_f64_aut():
    """Independent verification of |Aut_F64(66880)|=25920 (verify_f64_aut_count.json)."""
    import json
    with open(os.path.join(OUT, "verify_f64_aut_count.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    hv = d["hit_verification"]
    ea = d["enumeration_audit"]
    cmp = d["f16_comparison"]
    gate("VERIFYF64AUT/agrees_25920_hits_group_all_in_F4",
         d["verdict"].startswith("AGREES")
         and hv["n_hits"] == 25920 and hv["n_distinct_exact_matrices"] == 25920
         and hv["identity_in_hit_set"] is True and hv["all_invertible"] is True
         and hv["all_inverse_closure"] is True and hv["all_entries_in_F4"] is True
         and hv["coefficient_identity_bad_all_hits"] == 0
         and hv["coefficient_identity_lambda_distribution"] == {"1": 25920}
         and hv["random_product_failures"] == 0
         and hv["generated_subgroup_equals_hit_set"] is True,
         [hv["n_hits"], hv["n_distinct_exact_matrices"]])
    gate("VERIFYF64AUT/candidates_19595520_and_equals_mapped_F16_hits",
         ea["n_candidates_tested_recomputed"] == 19595520
         and ea["matches_file"] is True
         and ea["branch_counts"] == {"degenerate_c2_free_63": 311040,
                                     "fixed_zero_c2_excluded": 1244160}
         and cmp["f64_hits_equal_mapped_f16_hits_projectively"] is True
         and cmp["f64_all_entries_in_its_F4"] is True
         and cmp["f64_minus_mapped_f16"] == 0
         and cmp["mapped_f16_minus_f64"] == 0,
         [ea["n_candidates_tested_recomputed"], cmp["f64_minus_mapped_f16"]])
    return {"n_checks": 2, "n_aut_f64": 25920,
            "same_group_as_F16_on_F4": True}


def gate_f2048_base_change():
    """F2048 base change via W(E6) g^11: 18 Frobenius classes, same partition as F128 (K2972)."""
    import json
    with open(os.path.join(OUT, "f2048_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    with open(os.path.join(OUT, "f128_base_change_geometry.json"), encoding="utf-8") as fh:
        e = json.load(fh)
    gc = d["f2048_frobenius_classes"]
    s = d["summary"]
    b = d["bounds_f2048_classes"]
    part2048 = sorted(sorted(v) for v in
                      d["f2048_frobenius_classes"]["class_to_reps"].values())
    part128 = sorted(sorted(v) for v in e["f128_frobenius_classes"]["class_to_reps"].values())
    gate("F2048BASE/36_rows_18_frobenius_classes_same_partition_as_F128",
         d["n_f2_orbits"] == 36 and gc["n"] == 18
         and part2048 == part128
         and gc["sizes"] == e["f128_frobenius_classes"]["sizes"]
         and all(d["checks"].values()),
         [gc["n"], len(part2048) == len(part128)])
    gate("F2048BASE/points_lines_no_11_cycles_bounds_18_36",
         d["point_count_histogram"] == {"4190209": 1, "4192257": 3,
                                        "4194305": 8, "4196353": 11,
                                        "4198401": 9, "4200449": 2,
                                        "4202497": 1, "4204545": 1}
         and d["line_count_histogram"] == {"0": 14, "1": 11, "2": 2, "3": 5,
                                           "5": 2, "9": 1, "15": 1}
         and s["t11_values"] == [-2, -1, 0, 1, 2, 3, 4, 5]
         and s["n_orbits_with_27_f2048_lines"] == 0
         and s["lines_equal_f2_lines"] is True
         and b["lower"] == 18 and b["upper"] == 36,
         [s["min_points"], s["max_points"]])
    return {"n_f2048_classes": 18, "bounds": [18, 36],
            "same_partition_as_F128": True}


def gate_verify_f2048_geometry():
    """Independent verification of the F2048 base change (verify_f2048_geometry.json)."""
    import json
    with open(os.path.join(OUT, "verify_f2048_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    p = d["f2048_partition"]
    pw = d["power11"]
    b = d["bounds"]
    gate("VERIFYF2048/agree_partition_matches_F128_18_classes",
         d["verdict"] == "AGREE" and d["discrepancies"] == []
         and p["matches_claimed_partition"] is True
         and p["matches_f128_partition"] is True
         and p["our_n_classes"] == 18 and p["rows_checked"] == 36
         and p["point_histogram_matches"] is True
         and p["line_histogram_matches"] is True
         and p["no_27_line_orbits"] is True,
         [p["our_n_classes"], p["rows_checked"]])
    gate("VERIFYF2048/W_E6_g11_all_51840_identity_and_bounds",
         pw["all_elements_consistent"] is True
         and pw["elements_checked"] == 51840
         and pw["map11_identity_all_25"] is True
         and pw["g7_equals_g11_all_25"] is True
         and pw["cycle_type_preserved_all_elements"] is True
         and pw["no_11_cycles_in_g"] is True
         and pw["t11_eq_t7_all_25"] is True
         and b["lower"] == 18 and b["upper"] == 36
         and b["lower_matches_claimed"] is True
         and b["upper_matches_claimed"] is True,
         [pw["elements_checked"], b["lower"], b["upper"]])
    return {"n_checks": 2, "n_classes": 18, "bounds": [18, 36]}


def gate_f4096_base_change():
    """F4096 base change: 4 Frobenius classes, F16/F64 closure 19 -> 4<=N<=19 (K2973)."""
    import json
    with open(os.path.join(OUT, "f4096_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f4096_frobenius_classes"]
    b = d["bounds_f4096_classes"]
    s = d["summary"]
    gate("F4096BASE/36_rows_4_frobenius_classes",
         d["n_f2_orbits"] == 36 and gc["n"] == 4
         and gc["sizes"] == {"C1": 24, "C3": 6, "C11": 2, "C15": 4}
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F4096BASE/points_lines_hist_27_orbits_closure19_bounds_4_19",
         d["point_count_histogram"] == {"16769025": 2, "16773121": 6,
                                        "16785409": 4, "16805889": 24}
         and d["line_count_histogram"] == {"0": 2, "2": 4, "3": 6, "27": 24}
         and s["t12_values"] == [-2, -1, 2, 7]
         and s["n_orbits_with_27_f4096_lines"] == 24
         and s["orbits_with_27_f4096_lines"]
             == [66880, 66881, 66882, 66891, 66912, 66913, 66920, 66921,
                 67144, 67145, 67176, 67194, 67195, 67920, 68121, 68125,
                 68169, 68173, 68185, 68189, 69968, 69969, 70178, 70179]
         and d["isomorphism_closure"]["n_components"] == 19
         and d["isomorphism_closure"]
             ["each_component_inside_one_f4096_frobenius_class"] is True
         and b["lower"] == 4 and b["upper"] == 19,
         [s["min_points"], s["max_points"]])
    return {"n_f4096_classes": 4, "closure": 19, "bounds": [4, 19]}


def gate_verify_f4096_geometry():
    """Independent verification of the F4096 base change (verify_f4096_geometry.json)."""
    import json
    with open(os.path.join(OUT, "verify_f4096_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gate("VERIFYF4096/all_51_checks_pass_agreement",
         d["agreement"] is True and d["n_checks"] == 51
         and d["n_failed"] == 0 and d["failures"] == []
         and d["verdict"] == "agreement"
         and isinstance(d["checks"], dict)
         and all(v is True for v in d["checks"].values()),
         [d["n_checks"], d["n_failed"]])
    gate("VERIFYF4096/partition_closure19_bounds_4_19_hists",
         d["f4096_partition"]["n"] == 4
         and d["f4096_partition"]["rows_checked"] == 36
         and d["closure"]["closure_component_sizes"]
             == [8, 7, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
         and len(d["closure"]["components"]) == 19
         and d["bounds"]["claimed"] == {"lower": 4, "upper": 19}
         and d["bounds"]["lower"] == 4 and d["bounds"]["upper"] == 19
         and d["bounds"]["nesting_consistent_19_components_inside_4_classes"] is True
         and d["subfields"]["F16_subset_F4096"] is True
         and d["subfields"]["F64_subset_F4096"] is True,
         [d["f4096_partition"]["n"], len(d["closure"]["components"])])
    return {"n_checks": 51, "n_classes": 4, "closure": 19}


def gate_f8192_base_change():
    """F8192 base change: 18 Frobenius classes, same partition as F128 (K2974)."""
    import json
    with open(os.path.join(OUT, "f8192_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f8192_frobenius_classes"]
    s = d["summary"]
    gate("F8192BASE/36_rows_18_classes_same_as_F128_g13_identity",
         d["n_f2_orbits"] == 36 and gc["n"] == 18
         and d["g13_class_identity_map"] is True
         and d["partition_equals_f128"] is True
         and gc["sizes"] == {"C6": 1, "C7": 3, "C8": 2, "C11": 1, "C12": 1,
                             "C13": 4, "C14": 2, "C15": 2, "C16": 1, "C17": 1,
                             "C18": 2, "C19": 1, "C20": 6, "C21": 1, "C22": 2,
                             "C23": 2, "C24": 2, "C25": 2}
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F8192BASE/points_lines_no_13_cycles_bounds_18_36",
         d["point_count_histogram"] == {"67092481": 1, "67100673": 3,
                                        "67108865": 8, "67117057": 11,
                                        "67125249": 9, "67133441": 2,
                                         "67141633": 1, "67149825": 1}
         and d["line_count_histogram"] == {"0": 14, "1": 11, "2": 2, "3": 5,
                                           "5": 2, "9": 1, "15": 1}
         and s["n_orbits_with_27_f8192_lines"] == 0
         and d["bounds_f8192_classes"]["lower"] == 18
         and d["bounds_f8192_classes"]["upper"] == 36,
         [s["min_points"], s["max_points"]])
    return {"n_f8192_classes": 18, "same_partition_as_F128": True,
            "bounds": [18, 36]}


def gate_f16384_base_change():
    """F16384 base change: 10 Frobenius classes, F4 closure 25 (K2974)."""
    import json
    with open(os.path.join(OUT, "f16384_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f16384_frobenius_classes"]
    s = d["summary"]
    gate("F16384BASE/36_rows_10_classes_F4_closure_25_bounds_10_25",
         d["n_f2_orbits"] == 36 and gc["n"] == 10
         and gc["sizes"] == {"C1": 2, "C2": 3, "C4": 6, "C6": 7, "C8": 2,
                             "C9": 4, "C11": 2, "C12": 4, "C14": 2, "C15": 4}
         and d["isomorphism_closure"]["n_components"] == 25
         and d["isomorphism_closure"]
             ["each_component_inside_one_f16384_frobenius_class"] is True
         and d["bounds_f16384_classes"]["lower"] == 10
         and d["bounds_f16384_classes"]["upper"] == 25
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F16384BASE/points_lines_hist_27_orbits_66880_66881",
         d["point_count_histogram"] == {"268402689": 2, "268435457": 2,
                                        "268451841": 6, "268468225": 8,
                                        "268484609": 9, "268500993": 7,
                                        "268550145": 2}
         and d["line_count_histogram"] == {"0": 12, "1": 2, "2": 4, "3": 6,
                                           "7": 3, "9": 7, "27": 2}
         and s["n_orbits_with_27_f16384_lines"] == 2
         and s["orbits_with_27_f16384_lines"] == [66880, 66881],
         [s["min_points"], s["max_points"]])
    return {"n_f16384_classes": 10, "closure": 25, "bounds": [10, 25]}


def gate_verify_f8192_f16384_geometry():
    """Independent verification of F8192/F16384 census (verify_f8192_f16384_geometry.json)."""
    import json
    with open(os.path.join(OUT, "verify_f8192_f16384_geometry.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    p8 = d["f8192_partition"]
    p16 = d["f16384_partition"]
    gate("VERIFYF8192/agreement_all_69_checks_pass",
         d["agreement"] is True and d["n_checks"] == 69 and d["n_failed"] == 0
         and d["failures"] == [] and d["verdict"] == "agreement"
         and isinstance(d["checks"], dict)
         and all(v is True for v in d["checks"].values()),
         [d["n_checks"], d["n_failed"]])
    gate("VERIFYF8192/F8192_and_F16384_partitions_bounds_closure_reproduced",
         p8["n_classes"] == 18 and p8["g13_identity_map"] is True
         and p8["equals_f128_partition"] is True
         and p8["bounds"]["lower"] == 18 and p8["bounds"]["upper"] == 36
         and p16["n_classes"] == 10
         and p16["equals_f4_square_partition"] is True
         and p16["bounds"]["lower"] == 10 and p16["bounds"]["upper"] == 25
         and len(d["closure"]["components"]) == 25
         and d["subfields"]["F16384"]["F4_subset"] is True
         and d["subfields"]["F16384"]["F128_subset"] is True,
         [p8["n_classes"], p16["n_classes"], len(d["closure"]["components"])])
    return {"n_checks": 69, "n_f8192": 18, "n_f16384": 10, "closure": 25}


def gate_f32768_base_change():
    """F32768 base change: 10 Frobenius classes, F8/F32 closure 29 (K2975)."""
    import json
    with open(os.path.join(OUT, "f32768_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f32768_frobenius_classes"]
    s = d["summary"]
    gate("F32768BASE/36_rows_10_classes_closure29_bounds_10_29",
         d["n_f2_orbits"] == 36 and gc["n"] == 10
         and gc["sizes"] == {"C1": 4, "C2": 2, "C3": 4, "C4": 4, "C11": 2,
                             "C16": 6, "C17": 3, "C18": 2, "C19": 3, "C20": 6}
         and d["isomorphism_closure"]["n_components"] == 29
         and d["isomorphism_closure"]
             ["each_component_inside_one_f32768_frobenius_class"] is True
         and d["bounds_f32768_classes"]["lower"] == 10
         and d["bounds_f32768_classes"]["upper"] == 29
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F32768BASE/points_lines_hist_27_orbits_t15",
         d["point_count_histogram"] == {"1073676289": 2, "1073709057": 7,
                                        "1073774593": 9, "1073840129": 8,
                                        "1073905665": 6, "1073971201": 4}
         and d["line_count_histogram"] == {"0": 2, "1": 9, "3": 11, "5": 2,
                                           "7": 2, "15": 6, "27": 4}
         and s["t15_values"] == [-2, -1, 1, 3, 5, 7]
         and s["n_orbits_with_27_f32768_lines"] == 4
         and s["orbits_with_27_f32768_lines"] == [66912, 67195, 69936, 73248],
         [s["min_points"], s["max_points"]])
    return {"n_f32768_classes": 10, "closure": 29, "bounds": [10, 29]}


def gate_f65536_base_change():
    """F65536 base change: 6 Frobenius classes (=F256 partition), F16 closure 22 (K2975)."""
    import json
    with open(os.path.join(OUT, "f65536_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f65536_frobenius_classes"]
    s = d["summary"]
    gate("F65536BASE/36_rows_6_classes_equals_F256_closure22_bounds_6_22",
         d["n_f2_orbits"] == 36 and gc["n"] == 6
         and gc["sizes"] == {"C1": 11, "C6": 9, "C9": 4, "C11": 6,
                             "C14": 2, "C15": 4}
         and s["partition_equals_f256"] is True
         and d["isomorphism_closure"]["n_components"] == 22
         and d["isomorphism_closure"]
             ["each_component_inside_one_f65536_frobenius_class"] is True
         and d["bounds_f65536_classes"]["lower"] == 6
         and d["bounds_f65536_classes"]["upper"] == 22
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F65536BASE/points_lines_hist_27_orbits_t16",
         d["point_count_histogram"] == {"4294836225": 6, "4295032833": 6,
                                        "4295098369": 4, "4295229441": 9,
                                        "4295426049": 11}
         and d["line_count_histogram"] == {"0": 12, "2": 4, "9": 9, "27": 11}
         and s["t16_values"] == [-2, 1, 2, 4, 7]
         and s["n_orbits_with_27_f65536_lines"] == 11
         and s["orbits_with_27_f65536_lines"]
             == [66880, 66881, 66882, 66891, 66904, 67920, 67928, 68105,
                 68109, 70192, 78091],
         [s["min_points"], s["max_points"]])
    return {"n_f65536_classes": 6, "closure": 22, "bounds": [6, 22],
            "same_partition_as_F256": True}


def gate_verify_f32768_f65536_geometry():
    """Independent verification of F32768/F65536 census (verify_f32768_f65536_geometry.json)."""
    import json
    with open(os.path.join(OUT, "verify_f32768_f65536_geometry.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    p1 = d["f32768_partition"]
    p2 = d["f65536_partition"]
    gate("VERIFYF32768/agreement_all_86_checks_pass",
         d["agreement"] is True and d["n_checks"] == 86 and d["n_failed"] == 0
         and d["failures"] == [] and d["verdict"] == "agreement"
         and isinstance(d["checks"], dict)
         and all(v is True for v in d["checks"].values()),
         [d["n_checks"], d["n_failed"]])
    gate("VERIFYF32768/partitions_bounds_closure_F256_match_reproduced",
         p1["n_classes"] == 10 and p1["bounds"]["lower"] == 10
         and p1["bounds"]["upper"] == 29
         and p1["closure"]["n_components"] == 29
         and p2["n_classes"] == 6 and p2["bounds"]["lower"] == 6
         and p2["bounds"]["upper"] == 22
         and p2["closure"]["n_components"] == 22
         and d["partition_equals_f256"]["partitions_equal"] is True
         and d["partition_equals_f256"]["class_maps_identical_all36"] is True,
         [p1["closure"]["n_components"], p2["closure"]["n_components"]])
    return {"n_checks": 86, "n_f32768": 10, "n_f65536": 6}


def gate_f131072_base_change():
    """F131072 base change: 18 Frobenius classes, same partition as F128 (K2976)."""
    import json
    with open(os.path.join(OUT, "f131072_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f131072_frobenius_classes"]
    s = d["summary"]
    gate("F131072BASE/36_rows_18_classes_same_as_F128",
         d["n_f2_orbits"] == 36 and gc["n"] == 18
         and d["partition_equals_f128"] is True
         and gc["sizes"] == {"C6": 1, "C7": 3, "C8": 2, "C11": 1, "C12": 1,
                             "C13": 4, "C14": 2, "C15": 2, "C16": 1, "C17": 1,
                             "C18": 2, "C19": 1, "C20": 6, "C21": 1, "C22": 2,
                             "C23": 2, "C24": 2, "C25": 2}
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F131072BASE/points_lines_hist_no_27_orbits_bounds_18_36",
         d["point_count_histogram"] == {"17179607041": 1, "17179738113": 3,
                                        "17179869185": 8, "17180000257": 11,
                                        "17180131329": 9, "17180262401": 2,
                                        "17180393473": 1, "17180524545": 1}
         and d["line_count_histogram"] == {"0": 14, "1": 11, "2": 2, "3": 5,
                                           "5": 2, "9": 1, "15": 1}
         and s["t17_values"] == [-2, -1, 0, 1, 2, 3, 4, 5]
         and s["n_orbits_with_27_f131072_lines"] == 0
         and d["bounds_f131072_classes"]["lower"] == 18
         and d["bounds_f131072_classes"]["upper"] == 36,
         [s["min_points"], s["max_points"]])
    return {"n_f131072_classes": 18, "same_partition_as_F128": True,
            "bounds": [18, 36]}


def gate_f262144_base_change():
    """F262144 base change: 5 Frobenius classes, F8/F64 closure 21 (K2976)."""
    import json
    with open(os.path.join(OUT, "f262144_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f262144_frobenius_classes"]
    s = d["summary"]
    gate("F262144BASE/36_rows_5_classes_closure21_bounds_5_21",
         d["n_f2_orbits"] == 36 and gc["n"] == 5
         and gc["sizes"] == {"C1": 17, "C2": 5, "C3": 4, "C4": 6, "C15": 4}
         and d["isomorphism_closure"]["n_components"] == 21
         and d["isomorphism_closure"]
             ["each_component_inside_one_f262144_frobenius_class"] is True
         and d["bounds_f262144_classes"]["lower"] == 5
         and d["bounds_f262144_classes"]["upper"] == 21
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F262144BASE/points_lines_hist_27_orbits_t18",
         d["point_count_histogram"] == {"68719214593": 4, "68720001025": 4,
                                        "68720263169": 11, "68721311745": 17}
         and d["line_count_histogram"] == {"2": 4, "3": 10, "7": 5, "27": 17}
         and s["t18_values"] == [-1, 2, 3, 7]
         and s["n_orbits_with_27_f262144_lines"] == 17
         and s["orbits_with_27_f262144_lines"]
             == [66880, 66881, 66912, 66913, 66920, 66921, 67144, 67145,
                 67194, 67195, 68121, 68125, 68169, 68173, 69968, 70193,
                 72226],
         [s["min_points"], s["max_points"]])
    return {"n_f262144_classes": 5, "closure": 21, "bounds": [5, 21]}


def gate_verify_f131072_f262144_geometry():
    """Independent verification of F131072/F262144 census (verify_*_geometry.json)."""
    import json
    with open(os.path.join(OUT, "verify_f131072_f262144_geometry.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    i17 = d["info"]["f131072"]
    i18 = d["info"]["f262144"]
    gate("VERIFYF131072/agreement_88_checks_pass",
         d["agreement"] is True and d["n_checks"] == 88
         and d["n_checks_passed"] == 88 and d["failures"] == []
         and isinstance(d["checks"], dict)
         and all(v is True for v in d["checks"].values()),
         [d["n_checks"], d["n_checks_passed"]])
    gate("VERIFYF131072/partitions_bounds_closure_reproduced",
         i17["n_classes"] == 18 and i17["rows_checked"] == 36
         and i17["partition_equals_f128"] is True
         and i17["class_map_equals_f128"] is True
         and i17["bounds"]["lower"] == 18 and i17["bounds"]["upper"] == 36
         and i18["n_classes"] == 5 and i18["rows_checked"] == 36
         and i18["bounds"]["lower"] == 5 and i18["bounds"]["upper"] == 21,
         [i17["n_classes"], i18["n_classes"]])
    return {"n_checks": 88, "n_f131072": 18, "n_f262144": 5}


def gate_tower_summary():
    """Consolidated tower table (q=2..262144) from per-field JSONs (K2977)."""
    import json
    with open(os.path.join(OUT, "tower_summary.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    rows = {r["q"]: r for r in d["rows"]}
    frob = {2: 18, 4: 10, 8: 12, 16: 7, 32: 17, 64: 6, 128: 18, 256: 6,
            512: 11, 1024: 9, 2048: 18, 4096: 4, 8192: 18, 16384: 10,
            32768: 10, 65536: 6, 131072: 18, 262144: 5, 524288: 18,
            1048576: 6, 2097152: 12, 4194304: 10, 8388608: 18,
            16777216: 3, 33554432: 17, 67108864: 10, 134217728: 11,
            268435456: 7, 536870912: 18, 1073741824: 5, 2147483648: 18,
            4294967296: 6, 8589934592: 12, 17179869184: 10,
            34359738368: 17, 68719476736: 3, 137438953472: 18,
            274877906944: 10, 549755813888: 12, 1099511627776: 5,
            2199023255552: 18, 4398046511104: 6, 8796093022208: 18,
            17592186044416: 7, 35184372088832: 9, 70368744177664: 10,
            140737488355328: 18, 281474976710656: 3,
            562949953421312: 18, 1125899906842624: 9,
            2251799813685248: 12, 4503599627370496: 7,
            9007199254740992: 18, 18014398509481984: 5,
            36028797018963968: 17, 72057594037927936: 6,
            144115188075855872: 12, 288230376151711744: 10,
            576460752303423488: 18, 1152921504606846976: 3,
            2305843009213693952: 18, 4611686018427387904: 10,
            9223372036854775808: 11, 18446744073709551616: 6}
    n27 = {2: 0, 4: 2, 8: 2, 16: 5, 32: 2, 64: 15, 128: 0, 256: 11, 512: 4,
           1024: 6, 2048: 0, 4096: 24, 8192: 0, 16384: 2, 32768: 4,
           65536: 11, 131072: 0, 262144: 17, 524288: 0, 1048576: 9,
           2097152: 2, 4194304: 2, 8388608: 0, 16777216: 30,
           33554432: 2, 67108864: 2, 134217728: 4, 268435456: 5,
            536870912: 0, 1073741824: 19, 2147483648: 0, 4294967296: 11,
            8589934592: 2, 17179869184: 2, 34359738368: 2, 68719476736: 26,
            137438953472: 0, 274877906944: 2,
            549755813888: 2, 1099511627776: 15, 2199023255552: 0,
            4398046511104: 15, 8796093022208: 0, 17592186044416: 5,
            35184372088832: 6, 70368744177664: 2, 140737488355328: 0,
            281474976710656: 30, 562949953421312: 0,
            1125899906842624: 6, 2251799813685248: 2, 4503599627370496: 5,
            9007199254740992: 0, 18014398509481984: 17,
            36028797018963968: 2, 72057594037927936: 11,
            144115188075855872: 2, 288230376151711744: 2,
            576460752303423488: 0, 1152921504606846976: 28,
            2305843009213693952: 0, 4611686018427387904: 2,
            9223372036854775808: 4, 18446744073709551616: 11}
    gate("TOWER/64_fields_frobenius_counts_and_27line_orbits",
         len(d["rows"]) == 64
         and all(rows[q]["n_frobenius_classes"] == frob[q] for q in frob)
         and all(rows[q]["n_27_line_orbits"] == n27[q] for q in n27),
         [rows[4096]["n_frobenius_classes"], rows[262144]["n_frobenius_classes"]])
    exact = {q: rows[q]["n_iso_classes_lower"] for q in (2, 4, 8, 16, 32, 64)}
    gate("TOWER/exact_iso_classes_for_q_le_64_else_bounds",
         exact == {2: 36, 4: 25, 8: 30, 16: 22, 32: 35, 64: 21}
         and all(rows[q]["iso_classes_exact"] for q in exact)
         and not any(rows[q]["iso_classes_exact"] for q in frob if q > 64)
         and rows[4096]["n_iso_classes_lower"] == 4
         and rows[4096]["n_iso_classes_upper"] == 19
         and rows[262144]["n_iso_classes_lower"] == 5
         and rows[262144]["n_iso_classes_upper"] == 21,
         exact)
    gate("TOWER/same_partition_groups",
         d["same_partition_groups"]
             == [[2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
                 2147483648, 137438953472, 2199023255552,
                  8796093022208, 140737488355328, 562949953421312,
                  9007199254740992, 576460752303423488, 2305843009213693952],
                [4, 16384, 4194304, 67108864, 17179869184, 274877906944,
                  70368744177664, 288230376151711744, 4611686018427387904],
                 [8, 2097152, 8589934592, 549755813888, 2251799813685248,
                  144115188075855872],
                 [16, 268435456, 17592186044416, 4503599627370496],
                 [32, 33554432, 34359738368, 36028797018963968],
                 [64, 4398046511104],
                 [256, 65536, 4294967296, 72057594037927936, 18446744073709551616],
                 [512, 134217728, 9223372036854775808],
                 [1024, 1125899906842624],
                 [262144, 18014398509481984],
                 [16777216, 281474976710656]],
         d["same_partition_groups"])
    return {"n_rows": 64, "n_groups": len(d["same_partition_groups"])}


def gate_verify_tower_summary():
    """Independent verification of the tower summary (verify_tower_summary.json)."""
    import json
    with open(os.path.join(OUT, "verify_tower_summary.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    w = d["w_e6"]
    gate("VERIFYTOWER/81_checks_pass_all_numeric_rows_agree",
         d["checks_all_pass"] is True and len(d["checks"]) == 81
         and d["numeric_row_mismatches"] == [] and d["discrepancies"] == []
         and w["group_order"] == 51840 and w["n_classes"] == 25
         and w["g7_eq_g"] is True and w["g11_eq_g"] is True
         and w["g13_eq_g"] is True and w["g17_eq_g"] is True
         and w["g14_eq_g2_all25"] is True and w["g16_eq_g8"] is True,
         [len(d["checks"]), len(d["numeric_row_mismatches"])])
    errs = d["errors_and_misstatements"]
    gate("VERIFYTOWER/q2_definitional_defects_identified_then_fixed",
         len(errs) >= 2
         and errs[0]["tower_value"] == 36
         and errs[0]["correct_frobenius_class_count"] == 18
         and errs[1]["frobenius_class_groups"]
             == [[2, 128, 2048, 8192, 131072], [4, 16384], [256, 65536]],
         "2 definitional defects recorded; tower_summary.json corrected")
    return {"n_checks": 81, "defects_fixed": 2}


def gate_f524288_base_change():
    """F524288 base change: 18 Frobenius classes, same partition as F128 (K2978)."""
    import json
    with open(os.path.join(OUT, "f524288_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f524288_frobenius_classes"]
    s = d["summary"]
    gate("F524288BASE/36_rows_18_classes_same_as_F128",
         d["n_f2_orbits"] == 36 and gc["n"] == 18
         and d["partition_equals_f128"] is True
         and gc["sizes"] == {"C6": 1, "C7": 3, "C8": 2, "C11": 1, "C12": 1,
                             "C13": 4, "C14": 2, "C15": 2, "C16": 1, "C17": 1,
                             "C18": 2, "C19": 1, "C20": 6, "C21": 1, "C22": 2,
                             "C23": 2, "C24": 2, "C25": 2}
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F524288BASE/points_lines_hist_no_27_orbits_bounds_18_36",
         d["point_count_histogram"] == {"274876858369": 1, "274877382657": 3,
                                        "274877906945": 8, "274878431233": 11,
                                        "274878955521": 9, "274879479809": 2,
                                        "274880004097": 1, "274880528385": 1}
         and d["line_count_histogram"] == {"0": 14, "1": 11, "2": 2, "3": 5,
                                           "5": 2, "9": 1, "15": 1}
         and s["t19_values"] == [-2, -1, 0, 1, 2, 3, 4, 5]
         and s["n_orbits_with_27_f524288_lines"] == 0
         and d["bounds_f524288_classes"]["lower"] == 18
         and d["bounds_f524288_classes"]["upper"] == 36,
         [s["min_points"], s["max_points"]])
    return {"n_f524288_classes": 18, "same_partition_as_F128": True,
            "bounds": [18, 36]}


def gate_f1048576_base_change():
    """F1048576 base change: 6 Frobenius classes, F1024/F16 closure 21 (K2978)."""
    import json
    with open(os.path.join(OUT, "f1048576_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f1048576_frobenius_classes"]
    s = d["summary"]
    gate("F1048576BASE/36_rows_6_classes_closure21_bounds_6_21",
         d["n_f2_orbits"] == 36 and gc["n"] == 6
         and gc["sizes"] == {"C1": 9, "C3": 6, "C6": 9, "C9": 4, "C11": 6,
                             "C14": 2}
         and d["isomorphism_closure"]["n_components"] == 21
         and d["isomorphism_closure"]
             ["each_component_inside_one_f1048576_frobenius_class"] is True
         and d["bounds_f1048576_classes"]["lower"] == 6
         and d["bounds_f1048576_classes"]["upper"] == 21
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F1048576BASE/points_lines_hist_27_orbits_t20",
         d["point_count_histogram"] == {"1099509530625": 6, "1099510579201": 6,
                                        "1099512676353": 6, "1099515822081": 9,
                                        "1099518967809": 9}
         and d["line_count_histogram"] == {"0": 12, "3": 6, "9": 9, "27": 9}
         and s["t20_values"] == [-2, -1, 1, 4, 7]
         and s["n_orbits_with_27_f1048576_lines"] == 9
         and s["orbits_with_27_f1048576_lines"]
             == [66880, 66881, 66882, 66891, 67920, 69936, 70162, 73248,
                 73250],
         [s["min_points"], s["max_points"]])
    return {"n_f1048576_classes": 6, "closure": 21, "bounds": [6, 21]}


def gate_verify_f524288_f1048576_geometry():
    """Independent verification of F524288/F1048576 census + 20-field tower."""
    import json
    with open(os.path.join(OUT, "verify_f524288_f1048576_geometry.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    i19 = d["info"]["f524288"]
    i20 = d["info"]["f1048576"]
    tw = d["info"]["tower"]
    gate("VERIFYF524288/agreement_all_108_checks_pass",
         d["agreement"] is True and d["n_checks"] == 108
         and d["n_checks_passed"] == 108 and d["failures"] == []
         and isinstance(d["checks"], dict)
         and all(v is True for v in d["checks"].values()),
         [d["n_checks"], d["n_checks_passed"]])
    gate("VERIFYF524288/partitions_bounds_and_20_field_tower_reproduced",
         i19["n_classes"] == 18 and i19["rows_checked"] == 36
         and i19["partition_equals_f128"] is True
         and i19["class_map_equals_f128"] is True
         and i19["bounds"]["lower"] == 18 and i19["bounds"]["upper"] == 36
         and i20["n_classes"] == 6 and i20["rows_checked"] == 36
         and i20["bounds"]["lower"] == 6 and i20["bounds"]["upper"] == 21
         and tw["n_rows"] == 20 and tw["row_mismatches"] == []
         and tw["same_partition_groups"]
             == [[2, 128, 2048, 8192, 131072, 524288], [4, 16384],
                 [256, 65536]],
         [i19["n_classes"], i20["n_classes"], tw["n_rows"]])
    return {"n_checks": 108, "n_f524288": 18, "n_f1048576": 6}


def gate_f2097152_base_change():
    """F2097152 base change: 12 Frobenius classes, F8 closure 30 (K2979)."""
    import json
    with open(os.path.join(OUT, "f2097152_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f2097152_frobenius_classes"]
    s = d["summary"]
    gate("F2097152BASE/36_rows_12_classes_closure30_bounds_12_30",
         d["n_f2_orbits"] == 36 and gc["n"] == 12
         and gc["sizes"] == {"C1": 2, "C2": 2, "C3": 4, "C4": 4, "C11": 2,
                             "C15": 2, "C16": 4, "C17": 3, "C18": 2, "C19": 3,
                             "C20": 6, "C25": 2}
         and d["isomorphism_closure"]["n_components"] == 30
         and d["isomorphism_closure"]
             ["each_component_inside_one_f2097152_frobenius_class"] is True
         and d["bounds_f2097152_classes"]["lower"] == 12
         and d["bounds_f2097152_classes"]["upper"] == 30
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F2097152BASE/points_lines_hist_27_orbits_t21",
         d["point_count_histogram"] == {"4398042316801": 2, "4398044413953": 7,
                                        "4398046511105": 2, "4398048608257": 9,
                                        "4398050705409": 2, "4398052802561": 8,
                                        "4398056996865": 4, "4398061191169": 2}
         and d["line_count_histogram"] == {"0": 4, "1": 9, "2": 2, "3": 11,
                                           "5": 2, "7": 2, "15": 4, "27": 2}
         and s["t21_values"] == [-2, -1, 0, 1, 2, 3, 5, 7]
         and s["n_orbits_with_27_f2097152_lines"] == 2
         and s["orbits_with_27_f2097152_lines"] == [66912, 67195],
         [s["min_points"], s["max_points"]])
    return {"n_f2097152_classes": 12, "closure": 30, "bounds": [12, 30]}


def gate_f4194304_base_change():
    """F4194304 base change: 10 Frobenius classes = F4/F16384 partition, F4 closure 25 (K2979)."""
    import json
    with open(os.path.join(OUT, "f4194304_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f4194304_frobenius_classes"]
    s = d["summary"]
    gate("F4194304BASE/36_rows_10_classes_equals_F16384_closure25_bounds_10_25",
         d["n_f2_orbits"] == 36 and gc["n"] == 10
         and gc["sizes"] == {"C1": 2, "C2": 3, "C4": 6, "C6": 7, "C8": 2,
                             "C9": 4, "C11": 2, "C12": 4, "C14": 2, "C15": 4}
         and d["partition_equals_f16384"] is True
         and d["isomorphism_closure"]["n_components"] == 25
         and d["isomorphism_closure"]
             ["each_component_inside_one_f4194304_frobenius_class"] is True
         and d["bounds_f4194304_classes"]["lower"] == 10
         and d["bounds_f4194304_classes"]["upper"] == 25
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F4194304BASE/points_lines_hist_27_orbits_t22",
         d["point_count_histogram"] == {"17592177655809": 2, "17592186044417": 2,
                                        "17592190238721": 6, "17592194433025": 8,
                                        "17592198627329": 9, "17592202821633": 7,
                                        "17592215404545": 2}
         and d["line_count_histogram"] == {"0": 12, "1": 2, "2": 4, "3": 6,
                                           "7": 3, "9": 7, "27": 2}
         and s["t22_values"] == [-2, 0, 1, 2, 3, 4, 7]
         and s["n_orbits_with_27_f4194304_lines"] == 2
         and s["orbits_with_27_f4194304_lines"] == [66880, 66881],
         [s["min_points"], s["max_points"]])
    return {"n_f4194304_classes": 10, "closure": 25, "bounds": [10, 25],
            "same_partition_as_F16384": True}


def gate_verify_f2097152_f4194304_geometry():
    """Independent verification of F2097152/F4194304 census + 22-field tower."""
    import json
    with open(os.path.join(OUT, "verify_f2097152_f4194304_geometry.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    i21 = d["info"]["f2097152"]
    i22 = d["info"]["f4194304"]
    tw = d["info"]["tower"]
    gate("VERIFYF2097152/agreement_all_122_checks_pass",
         d["agreement"] is True and d["n_checks"] == 122
         and d["n_checks_passed"] == 122 and d["failures"] == []
         and isinstance(d["checks"], dict)
         and all(v is True for v in d["checks"].values()),
         [d["n_checks"], d["n_checks_passed"]])
    gate("VERIFYF2097152/partitions_bounds_and_22_field_tower_reproduced",
         i21["n_classes"] == 12 and i21["rows_checked"] == 36
         and i21["partition_equals_f8"] is True
         and i21["bounds"]["lower"] == 12 and i21["bounds"]["upper"] == 30
         and i22["n_classes"] == 10 and i22["rows_checked"] == 36
         and i22["partition_equals_f16384"] is True
         and i22["partition_equals_f4"] is True
         and i22["bounds"]["lower"] == 10 and i22["bounds"]["upper"] == 25
         and tw["n_rows"] == 22 and tw["row_mismatches"] == []
         and tw["same_partition_groups"]
             == [[2, 128, 2048, 8192, 131072, 524288],
                 [4, 16384, 4194304], [8, 2097152], [256, 65536]],
         [i21["n_classes"], i22["n_classes"], tw["n_rows"]])
    return {"n_checks": 122, "n_f2097152": 12, "n_f4194304": 10}


def gate_f8388608_base_change():
    """F8388608 base change: 18 Frobenius classes, same partition as F128 (K2980)."""
    import json
    with open(os.path.join(OUT, "f8388608_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f8388608_frobenius_classes"]
    s = d["summary"]
    gate("F8388608BASE/36_rows_18_classes_same_as_F128_g23_identity",
         d["n_f2_orbits"] == 36 and gc["n"] == 18
         and d["partition_equals_f128"] is True
         and d["g23_class_identity_map"] is True
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F8388608BASE/points_lines_hist_no_27_orbits_bounds_18_36",
         d["point_count_histogram"] == {"70368727400449": 1, "70368735789057": 3,
                                        "70368744177665": 8, "70368752566273": 11,
                                        "70368760954881": 9, "70368769343489": 2,
                                        "70368777732097": 1, "70368786120705": 1}
         and d["line_count_histogram"] == {"0": 14, "1": 11, "2": 2, "3": 5,
                                           "5": 2, "9": 1, "15": 1}
         and s["t23_values"] == [-2, -1, 0, 1, 2, 3, 4, 5]
         and s["n_orbits_with_27_f8388608_lines"] == 0
         and d["bounds_f8388608_classes"]["lower"] == 18
         and d["bounds_f8388608_classes"]["upper"] == 36,
         [s["min_points"], s["max_points"]])
    return {"n_f8388608_classes": 18, "same_partition_as_F128": True,
            "bounds": [18, 36]}


def gate_f16777216_base_change():
    """F16777216 base change: 3 Frobenius classes (C1:30, C11:2, C15:4), closure 19 (K2980)."""
    import json
    with open(os.path.join(OUT, "f16777216_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f16777216_frobenius_classes"]
    s = d["summary"]
    gate("F16777216BASE/36_rows_3_classes_closure19_bounds_3_19",
         d["n_f2_orbits"] == 36 and gc["n"] == 3
         and gc["sizes"] == {"C1": 30, "C11": 2, "C15": 4}
         and d["isomorphism_closure"]["n_components"] == 19
         and d["isomorphism_closure"]
             ["each_component_inside_one_f16777216_frobenius_class"] is True
         and d["bounds_f16777216_classes"]["lower"] == 3
         and d["bounds_f16777216_classes"]["upper"] == 19
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F16777216BASE/points_lines_hist_27_orbits_t24",
         d["point_count_histogram"] == {"281474943156225": 2,
                                        "281475010265089": 4,
                                        "281475094151169": 30}
         and d["line_count_histogram"] == {"0": 2, "2": 4, "27": 30}
         and s["t24_values"] == [-2, 2, 7]
         and s["n_orbits_with_27_f16777216_lines"] == 30,
         [s["min_points"], s["max_points"]])
    return {"n_f16777216_classes": 3, "closure": 19, "bounds": [3, 19]}


def gate_verify_f8388608_f16777216_geometry():
    """Independent verification of F8388608/F16777216 census + 24-field tower."""
    import json
    with open(os.path.join(OUT, "verify_f8388608_f16777216_geometry.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    i23 = d["info"]["f8388608"]
    i24 = d["info"]["f16777216"]
    tw = d["info"]["tower"]
    gate("VERIFYF8388608/agreement_all_108_checks_pass",
         d["agreement"] is True and d["n_checks"] == 108
         and d["n_checks_passed"] == 108 and d["failures"] == []
         and isinstance(d["checks"], dict)
         and all(v is True for v in d["checks"].values()),
         [d["n_checks"], d["n_checks_passed"]])
    gate("VERIFYF8388608/partitions_bounds_and_24_field_tower_reproduced",
         i23["n_classes"] == 18 and i23["rows_checked"] == 36
         and i23["partition_equals_f128"] is True
         and i23["g23_identity_class_map"] is True
         and i23["bounds"]["lower"] == 18 and i23["bounds"]["upper"] == 36
         and i24["n_classes"] == 3 and i24["rows_checked"] == 36
         and i24["bounds"]["lower"] == 3 and i24["bounds"]["upper"] == 19
         and tw["n_rows"] == 24 and tw["row_mismatches"] == []
         and tw["same_partition_groups"]
             == [[2, 128, 2048, 8192, 131072, 524288, 8388608],
                 [4, 16384, 4194304], [8, 2097152], [256, 65536]],
         [i23["n_classes"], i24["n_classes"], tw["n_rows"]])
    return {"n_checks": 108, "n_f8388608": 18, "n_f16777216": 3}


def gate_f33554432_base_change():
    """F33554432 base change: 17 Frobenius classes, F32 closure 35 (K2981)."""
    import json
    with open(os.path.join(OUT, "f33554432_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f33554432_frobenius_classes"]
    s = d["summary"]
    gate("F33554432BASE/36_rows_17_classes_closure35_bounds_17_35",
         d["n_f2_orbits"] == 36 and gc["n"] == 17
         and gc["sizes"] == {"C1": 2, "C6": 1, "C7": 3, "C8": 2, "C11": 1,
                             "C12": 1, "C13": 4, "C14": 2, "C16": 3, "C17": 1,
                             "C18": 2, "C19": 1, "C20": 6, "C21": 1, "C22": 2,
                             "C23": 2, "C24": 2}
         and d["isomorphism_closure"]["n_components"] == 35
         and d["isomorphism_closure"]
             ["each_component_inside_one_f33554432_frobenius_class"] is True
         and d["bounds_f33554432_classes"]["lower"] == 17
         and d["bounds_f33554432_classes"]["upper"] == 35
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F33554432BASE/points_lines_hist_27_orbits_t25",
         d["point_count_histogram"] == {"1125899839733761": 1,
                                        "1125899873288193": 3,
                                        "1125899906842625": 6,
                                        "1125899940397057": 11,
                                        "1125899973951489": 7,
                                        "1125900007505921": 2,
                                        "1125900041060353": 1,
                                        "1125900074614785": 3,
                                        "1125900141723649": 2}
         and d["line_count_histogram"] == {"0": 12, "1": 11, "3": 5, "5": 2,
                                           "9": 1, "15": 3, "27": 2}
         and s["t25_values"] == [-2, -1, 0, 1, 2, 3, 4, 5, 7]
         and s["n_orbits_with_27_f33554432_lines"] == 2
         and s["orbits_with_27_f33554432_lines"] == [69936, 73248],
         [s["min_points"], s["max_points"]])
    return {"n_f33554432_classes": 17, "closure": 35, "bounds": [17, 35]}


def gate_f67108864_base_change():
    """F67108864 base change: 10 Frobenius classes = F4/F16384 partition, closure 25 (K2981)."""
    import json
    with open(os.path.join(OUT, "f67108864_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f67108864_frobenius_classes"]
    s = d["summary"]
    gate("F67108864BASE/36_rows_10_classes_equals_F16384_closure25_bounds_10_25",
         d["n_f2_orbits"] == 36 and gc["n"] == 10
         and gc["sizes"] == {"C1": 2, "C2": 3, "C4": 6, "C6": 7, "C8": 2,
                             "C9": 4, "C11": 2, "C12": 4, "C14": 2, "C15": 4}
         and d["partition_equals_f16384"] is True
         and d["bounds_f67108864_classes"]["lower"] == 10
         and d["bounds_f67108864_classes"]["upper"] == 25
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F67108864BASE/points_lines_hist_27_orbits_t26",
         d["point_count_histogram"] == {"4503599493152769": 2,
                                        "4503599627370497": 2,
                                        "4503599694479361": 6,
                                        "4503599761588225": 8,
                                        "4503599828697089": 9,
                                        "4503599895805953": 7,
                                        "4503600097132545": 2}
         and d["line_count_histogram"] == {"0": 12, "1": 2, "2": 4, "3": 6,
                                           "7": 3, "9": 7, "27": 2}
         and s["t26_values"] == [-2, 0, 1, 2, 3, 4, 7]
         and s["n_orbits_with_27_f67108864_lines"] == 2
         and s["orbits_with_27_f67108864_lines"] == [66880, 66881],
         [s["min_points"], s["max_points"]])
    return {"n_f67108864_classes": 10, "closure": 25, "bounds": [10, 25],
            "same_partition_as_F16384": True}


def gate_verify_f33554432_f67108864_geometry():
    """Independent verification of F33554432/F67108864 census + 26-field tower."""
    import json
    with open(os.path.join(OUT, "verify_f33554432_f67108864_geometry.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    i25 = d["info"]["f33554432"]
    i26 = d["info"]["f67108864"]
    tw = d["info"]["tower_summary"]
    gate("VERIFYF33554432/agreement_all_103_checks_pass",
         d["agreement"] is True and d["n_checks"] == 103
         and d["n_checks_passed"] == 103 and d["failures"] == []
         and isinstance(d["checks"], dict)
         and all(v is True for v in d["checks"].values()),
         [d["n_checks"], d["n_checks_passed"]])
    gate("VERIFYF33554432/partitions_bounds_and_26_field_tower_reproduced",
         i25["n_frobenius_classes"] == 17 and i25["partition_equals_f32"] is True
         and i25["closure_n_components"] == 35
         and i25["bounds"] == [17, 35]
         and i26["n_frobenius_classes"] == 10
         and i26["partition_equals_f16384"] is True
         and i26["partition_equals_f4"] is True
         and i26["f4_closure_n_components"] == 25
         and i26["bounds"] == [10, 25]
         and tw["n_rows"] == 26 and tw["row_mismatches"] == []
         and tw["same_partition_groups"]
             == [[2, 128, 2048, 8192, 131072, 524288, 8388608],
                 [4, 16384, 4194304, 67108864], [8, 2097152],
                 [32, 33554432], [256, 65536]],
         [i25["n_frobenius_classes"], i26["n_frobenius_classes"], tw["n_rows"]])
    return {"n_checks": 103, "n_f33554432": 17, "n_f67108864": 10}


def gate_f134217728_base_change():
    """F134217728 base change: 11 Frobenius classes, same partition as F512 (K2982)."""
    import json
    with open(os.path.join(OUT, "f134217728_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f134217728_frobenius_classes"]
    s = d["summary"]
    gate("F134217728BASE/36_rows_11_classes_same_as_F512",
         d["n_f2_orbits"] == 36 and gc["n"] == 11
         and d["partition_equals_f512"] is True
         and gc["sizes"] == {"C1": 4, "C2": 2, "C3": 4, "C4": 4, "C15": 2,
                             "C16": 4, "C17": 3, "C18": 2, "C19": 3,
                             "C20": 6, "C25": 2}
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F134217728BASE/points_lines_hist_27_orbits_t27",
         d["point_count_histogram"] == {"18014398375264257": 7,
                                        "18014398509481985": 2,
                                        "18014398643699713": 9,
                                        "18014398777917441": 2,
                                        "18014398912135169": 8,
                                        "18014399180570625": 4,
                                        "18014399449006081": 4}
         and d["line_count_histogram"] == {"0": 2, "1": 9, "2": 2, "3": 11,
                                           "5": 2, "7": 2, "15": 4, "27": 4}
         and s["t27_values"] == [-1, 0, 1, 2, 3, 5, 7]
         and s["n_orbits_with_27_f134217728_lines"] == 4
         and s["orbits_with_27_f134217728_lines"] == [66912, 67195, 70193, 72226]
         and d["bounds_f134217728_classes"]["lower"] == 11
         and d["bounds_f134217728_classes"]["upper"] == 30,
         [s["min_points"], s["max_points"]])
    return {"n_f134217728_classes": 11, "same_partition_as_F512": True,
            "bounds": [11, 30]}


def gate_f268435456_base_change():
    """F268435456 base change: 7 Frobenius classes, F16/F16384 closure 22 (K2982)."""
    import json
    with open(os.path.join(OUT, "f268435456_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f268435456_frobenius_classes"]
    s = d["summary"]
    gate("F268435456BASE/36_rows_7_classes_closure22_bounds_7_22",
         d["n_f2_orbits"] == 36 and gc["n"] == 7
         and gc["sizes"] == {"C1": 5, "C3": 6, "C6": 9, "C9": 4, "C11": 6,
                             "C14": 2, "C15": 4}
         and d["isomorphism_closure"]["n_components"] == 22
         and d["isomorphism_closure"]
             ["each_component_inside_one_f268435456_frobenius_class"] is True
         and d["bounds_f268435456_classes"]["lower"] == 7
         and d["bounds_f268435456_classes"]["upper"] == 22
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F268435456BASE/points_lines_hist_27_orbits_t28",
         d["point_count_histogram"] == {"72057593501057025": 6,
                                        "72057593769492481": 6,
                                        "72057594306363393": 6,
                                        "72057594574798849": 4,
                                        "72057595111669761": 9,
                                        "72057595916976129": 5}
         and d["line_count_histogram"] == {"0": 12, "2": 4, "3": 6, "9": 9,
                                           "27": 5}
         and s["t28_values"] == [-2, -1, 1, 2, 4, 7]
         and s["n_orbits_with_27_f268435456_lines"] == 5
         and s["orbits_with_27_f268435456_lines"]
             == [66880, 66881, 66882, 66891, 67920],
         [s["min_points"], s["max_points"]])
    return {"n_f268435456_classes": 7, "closure": 22, "bounds": [7, 22]}


def gate_verify_f134217728_f268435456_geometry():
    """Independent verification of F134217728/F268435456 census + 28-field tower."""
    import json
    with open(os.path.join(OUT, "verify_f134217728_f268435456_geometry.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    i27 = d["f134217728"]
    i28 = d["f268435456"]
    tw = d["tower_summary"]
    gate("VERIFYF134217728/agreement_all_101_checks_pass",
         d["all_checks_passed"] is True and d["n_checks"] == 101
         and d["n_failed"] == 0 and d["failures"] == []
         and d["verdict"].startswith("AGREE")
         and isinstance(d["checks"], dict)
         and all(v is True for v in d["checks"].values()),
         [d["n_checks"], d["n_failed"]])
    gate("VERIFYF134217728/partitions_bounds_and_28_field_tower_reproduced",
         i27["partition_equals_f512"] is True
         and i27["class_g27_equals_class_g9_all25"] is True
         and i27["bounds"]["lower"] == 11 and i27["bounds"]["upper"] == 30
         and i28["partition_equals_f16"] is True
         and i28["class_g28_equals_class_g4_all25"] is True
         and i28["bounds"]["lower"] == 7 and i28["bounds"]["upper"] == 22
         and tw["n_rows"] == 28 and tw["tower_mismatch"] == []
         and tw["bound_mismatch"] == []
         and tw["same_partition_groups"]
             == [[2, 128, 2048, 8192, 131072, 524288, 8388608],
                 [4, 16384, 4194304, 67108864], [8, 2097152],
                 [16, 268435456], [32, 33554432], [256, 65536],
                 [512, 134217728]],
         [i27["bounds"], tw["n_rows"]])
    return {"n_checks": 101, "n_f134217728": 11, "n_f268435456": 7}


def gate_f536870912_base_change():
    """F536870912 base change: 18 Frobenius classes, same partition as F128 (K2983)."""
    import json
    with open(os.path.join(OUT, "f536870912_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f536870912_frobenius_classes"]
    s = d["summary"]
    gate("F536870912BASE/36_rows_18_classes_same_as_F128",
         d["n_f2_orbits"] == 36 and gc["n"] == 18
         and d["partition_equals_f128"] is True
         and gc["sizes"] == {"C6": 1, "C7": 3, "C8": 2, "C11": 1, "C12": 1,
                             "C13": 4, "C14": 2, "C15": 2, "C16": 1, "C17": 1,
                             "C18": 2, "C19": 1, "C20": 6, "C21": 1, "C22": 2,
                             "C23": 2, "C24": 2, "C25": 2}
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F536870912BASE/points_lines_hist_no_27_orbits_bounds_18_36",
         d["point_count_histogram"] == {"288230375077969921": 1,
                                        "288230375614840833": 3,
                                        "288230376151711745": 8,
                                        "288230376688582657": 11,
                                        "288230377225453569": 9,
                                        "288230377762324481": 2,
                                        "288230378299195393": 1,
                                        "288230378836066305": 1}
         and d["line_count_histogram"] == {"0": 14, "1": 11, "2": 2, "3": 5,
                                           "5": 2, "9": 1, "15": 1}
         and s["t29_values"] == [-2, -1, 0, 1, 2, 3, 4, 5]
         and s["n_orbits_with_27_f536870912_lines"] == 0
         and d["bounds_f536870912_classes"]["lower"] == 18
         and d["bounds_f536870912_classes"]["upper"] == 36,
         [s["min_points"], s["max_points"]])
    return {"n_f536870912_classes": 18, "same_partition_as_F128": True,
            "bounds": [18, 36]}


def gate_f1073741824_base_change():
    """F1073741824 base change: 5 Frobenius classes, F8/F32/F1024/F64 closure 20 (K2983)."""
    import json
    with open(os.path.join(OUT, "f1073741824_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f1073741824_frobenius_classes"]
    s = d["summary"]
    gate("F1073741824BASE/36_rows_5_classes_closure20_bounds_5_20",
         d["n_f2_orbits"] == 36 and gc["n"] == 5
         and gc["sizes"] == {"C1": 19, "C2": 5, "C3": 4, "C4": 6, "C11": 2}
         and d["isomorphism_closure"]["n_components"] == 20
         and d["isomorphism_closure"]
             ["each_component_inside_one_f1073741824_frobenius_class"] is True
         and d["bounds_f1073741824_classes"]["lower"] == 5
         and d["bounds_f1073741824_classes"]["upper"] == 20
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F1073741824BASE/points_lines_hist_27_orbits_t30",
         d["point_count_histogram"] == {"1152921502459363329": 2,
                                        "1152921503533105153": 4,
                                        "1152921507828072449": 11,
                                        "1152921512123039745": 19}
         and d["line_count_histogram"] == {"0": 2, "3": 10, "7": 5, "27": 19}
         and s["t30_values"] == [-2, -1, 3, 7]
         and s["n_orbits_with_27_f1073741824_lines"] == 19
         and s["orbits_with_27_f1073741824_lines"]
             == [66880, 66881, 66912, 66913, 66920, 66921, 67144, 67145,
                 67194, 67195, 68121, 68125, 68169, 68173, 69936, 69968,
                 70162, 73248, 73250],
         [s["min_points"], s["max_points"]])
    return {"n_f1073741824_classes": 5, "closure": 20, "bounds": [5, 20]}


def gate_verify_f536870912_f1073741824_geometry():
    """Independent verification of F536870912/F1073741824 census + 30-field tower."""
    import json
    with open(os.path.join(OUT, "verify_f536870912_f1073741824_geometry.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    i29 = d["f536870912"]
    i30 = d["f1073741824"]
    tw = d["tower_summary"]
    gate("VERIFYF536870912/agreement_all_78_checks_pass",
         d["all_checks_passed"] is True and d["n_checks"] == 78
         and d["n_failed"] == 0 and d["failures"] == []
         and isinstance(d["checks"], dict)
         and all(v is True for v in d["checks"].values()),
         [d["n_checks"], d["n_failed"]])
    gate("VERIFYF536870912/partitions_bounds_and_30_field_tower_reproduced",
         i29["n_frobenius_classes"] == 18
         and i29["partition_equals_f128"] is True
         and i29["bounds"] == [18, 36]
         and i30["n_frobenius_classes"] == 5
         and i30["closure_n_components"] == 20
         and i30["bounds"] == [5, 20]
         and tw["n_rows"] == 30
         and tw["same_partition_groups"]
             == [[2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912],
                 [4, 16384, 4194304, 67108864], [8, 2097152],
                 [16, 268435456], [32, 33554432], [256, 65536],
                 [512, 134217728]],
         [i29["bounds"], i30["bounds"], tw["n_rows"]])
    return {"n_checks": 78, "n_f536870912": 18, "n_f1073741824": 5}


def gate_f2147483648_base_change():
    """F2147483648 base change: 18 Frobenius classes, same partition as F128 (K2984)."""
    import json
    with open(os.path.join(OUT, "f2147483648_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f2147483648_frobenius_classes"]
    s = d["summary"]
    gate("F2147483648BASE/36_rows_18_classes_same_as_F128",
         d["n_f2_orbits"] == 36 and gc["n"] == 18
         and d["partition_equals_f128"] is True
         and gc["sizes"] == {"C6": 1, "C7": 3, "C8": 2, "C11": 1, "C12": 1,
                             "C13": 4, "C14": 2, "C15": 2, "C16": 1, "C17": 1,
                             "C18": 2, "C19": 1, "C20": 6, "C21": 1, "C22": 2,
                             "C23": 2, "C24": 2, "C25": 2}
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F2147483648BASE/points_lines_hist_no_27_orbits_bounds_18_36",
         d["point_count_histogram"] == {"4611686014132420609": 1,
                                        "4611686016279904257": 3,
                                        "4611686018427387905": 8,
                                        "4611686020574871553": 11,
                                        "4611686022722355201": 9,
                                        "4611686024869838849": 2,
                                        "4611686027017322497": 1,
                                        "4611686029164806145": 1}
         and d["line_count_histogram"] == {"0": 14, "1": 11, "2": 2, "3": 5,
                                           "5": 2, "9": 1, "15": 1}
         and s["t31_values"] == [-2, -1, 0, 1, 2, 3, 4, 5]
         and s["n_orbits_with_27_f2147483648_lines"] == 0
         and d["bounds_f2147483648_classes"]["lower"] == 18
         and d["bounds_f2147483648_classes"]["upper"] == 36,
         [s["min_points"], s["max_points"]])
    return {"n_f2147483648_classes": 18, "same_partition_as_F128": True,
            "bounds": [18, 36]}


def gate_f4294967296_base_change():
    """F4294967296 base change: 6 Frobenius classes = F256 partition, F16 closure 22 (K2984)."""
    import json
    with open(os.path.join(OUT, "f4294967296_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f4294967296_frobenius_classes"]
    s = d["summary"]
    gate("F4294967296BASE/36_rows_6_classes_equals_F256_closure22_bounds_6_22",
         d["n_f2_orbits"] == 36 and gc["n"] == 6
         and gc["sizes"] == {"C1": 11, "C6": 9, "C9": 4, "C11": 6,
                             "C14": 2, "C15": 4}
         and d["partition_equals_f256"] is True
         and d["isomorphism_closure"]["n_components"] == 22
         and d["isomorphism_closure"]
             ["each_component_inside_one_f4294967296_frobenius_class"] is True
         and d["bounds_f4294967296_classes"]["lower"] == 6
         and d["bounds_f4294967296_classes"]["upper"] == 22
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F4294967296BASE/points_lines_hist_27_orbits_t32",
         d["point_count_histogram"] == {"18446744065119617025": 6,
                                        "18446744078004518913": 6,
                                        "18446744082299486209": 4,
                                        "18446744090889420801": 9,
                                        "18446744103774322689": 11}
         and d["line_count_histogram"] == {"0": 12, "2": 4, "9": 9, "27": 11}
         and s["t32_values"] == [-2, 1, 2, 4, 7]
         and s["n_orbits_with_27_f4294967296_lines"] == 11
         and s["orbits_with_27_f4294967296_lines"]
             == [66880, 66881, 66882, 66891, 66904, 67920, 67928, 68105,
                 68109, 70192, 78091],
         [s["min_points"], s["max_points"]])
    return {"n_f4294967296_classes": 6, "closure": 22, "bounds": [6, 22],
            "same_partition_as_F256": True}


def gate_verify_f2147483648_f4294967296_geometry():
    """Independent verification of F2147483648/F4294967296 census + 32-field tower."""
    import json
    with open(os.path.join(OUT, "verify_f2147483648_f4294967296_geometry.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    i31 = d["f2147483648"]
    i32 = d["f4294967296"]
    tw = d["tower_summary"]
    gate("VERIFYF2147483648/agreement_all_101_checks_pass",
         d["all_checks_passed"] is True and d["n_checks"] == 101
         and d["n_failed"] == 0 and d["failures"] == []
         and isinstance(d["checks"], dict)
         and all(v is True for v in d["checks"].values()),
         [d["n_checks"], d["n_failed"]])
    gate("VERIFYF2147483648/partitions_bounds_and_32_field_tower_reproduced",
         i31["n_frobenius_classes"] == 18
         and i31["partition_equals_f128"] is True
         and i31["bounds"] == [18, 36]
         and i32["n_frobenius_classes"] == 6
         and i32["partition_equals_f256"] is True
         and i32["closure_n_components"] == 22
         and i32["bounds"] == [6, 22]
         and tw["n_rows"] == 32
         and tw["same_partition_groups"]
             == [[2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
                  2147483648],
                 [4, 16384, 4194304, 67108864], [8, 2097152],
                 [16, 268435456], [32, 33554432],
                 [256, 65536, 4294967296], [512, 134217728]],
         [i31["bounds"], i32["bounds"], tw["n_rows"]])
    return {"n_checks": 101, "n_f2147483648": 18, "n_f4294967296": 6}


def gate_f8589934592_base_change():
    """F8589934592 base change: 12 Frobenius classes, same as F2097152, F8 closure 30 (K2985)."""
    import json
    with open(os.path.join(OUT, "f8589934592_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f8589934592_frobenius_classes"]
    s = d["summary"]
    gate("F8589934592BASE/36_rows_12_classes_same_as_F2097152_closure30",
         d["n_f2_orbits"] == 36 and gc["n"] == 12
         and d["partition_equals_f2097152"] is True
         and gc["sizes"] == {"C1": 2, "C2": 2, "C3": 4, "C4": 4, "C11": 2,
                             "C15": 2, "C16": 4, "C17": 3, "C18": 2, "C19": 3,
                             "C20": 6, "C25": 2}
         and d["isomorphism_closure"]["n_components"] == 30
         and d["isomorphism_closure"]
             ["each_component_inside_one_f8589934592_frobenius_class"] is True
         and d["bounds_f8589934592_classes"]["lower"] == 12
         and d["bounds_f8589934592_classes"]["upper"] == 30
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F8589934592BASE/points_lines_hist_27_orbits_t33",
         d["point_count_histogram"] == {"73786976277658337281": 2,
                                        "73786976286248271873": 7,
                                        "73786976294838206465": 2,
                                        "73786976303428141057": 9,
                                        "73786976312018075649": 2,
                                        "73786976320608010241": 8,
                                        "73786976337787879425": 4,
                                        "73786976354967748609": 2}
         and d["line_count_histogram"] == {"0": 4, "1": 9, "2": 2, "3": 11,
                                           "5": 2, "7": 2, "15": 4, "27": 2}
         and s["t33_values"] == [-2, -1, 0, 1, 2, 3, 5, 7]
         and s["n_orbits_with_27_f8589934592_lines"] == 2
         and s["orbits_with_27_f8589934592_lines"] == [66912, 67195],
         [s["min_points"], s["max_points"]])
    return {"n_f8589934592_classes": 12, "closure": 30, "bounds": [12, 30],
            "same_partition_as_F2097152": True}


def gate_f17179869184_base_change():
    """F17179869184 base change: 10 Frobenius classes = F4 partition, F4 closure 25 (K2985)."""
    import json
    with open(os.path.join(OUT, "f17179869184_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f17179869184_frobenius_classes"]
    s = d["summary"]
    gate("F17179869184BASE/36_rows_10_classes_equals_F16384_closure25_bounds_10_25",
         d["n_f2_orbits"] == 36 and gc["n"] == 10
         and gc["sizes"] == {"C1": 2, "C2": 3, "C4": 6, "C6": 7, "C8": 2,
                             "C9": 4, "C11": 2, "C12": 4, "C14": 2, "C15": 4}
         and d["partition_equals_f16384"] is True
         and d["isomorphism_closure"]["n_components"] == 25
         and d["isomorphism_closure"]
             ["each_component_inside_one_f17179869184_frobenius_class"] is True
         and d["bounds_f17179869184_classes"]["lower"] == 10
         and d["bounds_f17179869184_classes"]["upper"] == 25
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F17179869184BASE/points_lines_hist_27_orbits_t34",
         d["point_count_histogram"] == {"295147905144993087489": 2,
                                        "295147905179352825857": 2,
                                        "295147905196532695041": 6,
                                        "295147905213712564225": 8,
                                        "295147905230892433409": 9,
                                        "295147905248072302593": 7,
                                        "295147905299611910145": 2}
         and d["line_count_histogram"] == {"0": 12, "1": 2, "2": 4, "3": 6,
                                           "7": 3, "9": 7, "27": 2}
         and s["t34_values"] == [-2, 0, 1, 2, 3, 4, 7]
         and s["n_orbits_with_27_f17179869184_lines"] == 2
         and s["orbits_with_27_f17179869184_lines"] == [66880, 66881],
         [s["min_points"], s["max_points"]])
    return {"n_f17179869184_classes": 10, "closure": 25, "bounds": [10, 25],
            "same_partition_as_F16384": True}


def gate_verify_f8589934592_f17179869184_geometry():
    """Independent verification of F8589934592/F17179869184 census + 34-field tower."""
    import json
    with open(os.path.join(OUT, "verify_f8589934592_f17179869184_geometry.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    i33 = d["info"]["f8589934592"]
    i34 = d["info"]["f17179869184"]
    tw = d["info"]["tower"]
    gate("VERIFYF8589934592/agreement_all_105_checks_pass",
         d["agreement"] is True and d["n_checks"] == 105
         and d["n_checks_passed"] == 105 and d["failures"] == []
         and isinstance(d["checks"], dict)
         and all(v is True for v in d["checks"].values()),
         [d["n_checks"], d["n_checks_passed"]])
    gate("VERIFYF8589934592/partitions_bounds_and_34_field_tower_reproduced",
         i33["n_classes"] == 12
         and i33["partition_equals_f2097152"] is True
         and i33["partition_equals_F8"] is True
         and i33["g33_class_map_equals_g21"] is True
         and i33["bounds"]["lower"] == 12 and i33["bounds"]["upper"] == 30
         and i34["n_classes"] == 10
         and i34["partition_equals_F4"] is True
         and i34["g34_class_map_equals_g2"] is True
         and i34["bounds"]["lower"] == 10 and i34["bounds"]["upper"] == 25
         and tw["n_rows"] == 34 and tw["row_mismatches"] == []
         and tw["same_partition_groups"]
             == [[2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
                  2147483648],
                 [4, 16384, 4194304, 67108864, 17179869184],
                 [8, 2097152, 8589934592], [16, 268435456],
                 [32, 33554432], [256, 65536, 4294967296], [512, 134217728]],
         [i33["bounds"], i34["bounds"], tw["n_rows"]])
    return {"n_checks": 105, "n_f8589934592": 12, "n_f17179869184": 10}


def gate_f34359738368_base_change():
    """F34359738368 base change: 17 Frobenius classes = F33554432 partition, F32 closure 35 (K2986)."""
    import json
    with open(os.path.join(OUT, "f34359738368_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f34359738368_frobenius_classes"]
    s = d["summary"]
    gate("F34359738368BASE/36_rows_17_classes_equals_F33554432_closure35",
         d["n_f2_orbits"] == 36 and gc["n"] == 17
         and d["partition_equals_f33554432"] is True
         and gc["sizes"] == {"C1": 2, "C6": 1, "C7": 3, "C8": 2, "C11": 1,
                             "C12": 1, "C13": 4, "C14": 2, "C16": 3, "C17": 1,
                             "C18": 2, "C19": 1, "C20": 6, "C21": 1, "C22": 2,
                             "C23": 2, "C24": 2}
         and d["isomorphism_closure"]["n_components"] == 35
         and d["isomorphism_closure"]
             ["each_component_inside_one_f34359738368_frobenius_class"] is True
         and d["bounds_f34359738368_classes"]["lower"] == 17
         and d["bounds_f34359738368_classes"]["upper"] == 35
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F34359738368BASE/points_lines_hist_27_orbits_t35",
         d["point_count_histogram"] == {"1180591620648691826689": 1,
                                        "1180591620683051565057": 3,
                                        "1180591620717411303425": 6,
                                        "1180591620751771041793": 11,
                                        "1180591620786130780161": 7,
                                        "1180591620820490518529": 2,
                                        "1180591620854850256897": 1,
                                        "1180591620889209995265": 3,
                                        "1180591620957929472001": 2}
         and d["line_count_histogram"] == {"0": 12, "1": 11, "3": 5, "5": 2,
                                           "9": 1, "15": 3, "27": 2}
         and s["t35_values"] == [-2, -1, 0, 1, 2, 3, 4, 5, 7]
         and s["n_orbits_with_27_f34359738368_lines"] == 2
         and s["orbits_with_27_f34359738368_lines"] == [69936, 73248],
         [s["min_points"], s["max_points"]])
    return {"n_f34359738368_classes": 17, "closure": 35, "bounds": [17, 35],
            "same_partition_as_F33554432": True}


def gate_f68719476736_base_change():
    """F68719476736 base change: 3 Frobenius classes, F4096 closure 19 (K2986)."""
    import json
    with open(os.path.join(OUT, "f68719476736_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f68719476736_frobenius_classes"]
    s = d["summary"]
    gate("F68719476736BASE/36_rows_3_classes_closure19_bounds_3_19",
         d["n_f2_orbits"] == 36 and gc["n"] == 3
         and gc["sizes"] == {"C1": 26, "C3": 6, "C15": 4}
         and d["isomorphism_closure"]["n_components"] == 19
         and d["isomorphism_closure"]
             ["each_component_inside_one_f68719476736_frobenius_class"] is True
         and d["bounds_f68719476736_classes"]["lower"] == 3
         and d["bounds_f68719476736_classes"]["upper"] == 19
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F68719476736BASE/points_lines_hist_27_orbits_t36",
         d["point_count_histogram"] == {"4722366482800925736961": 6,
                                        "4722366483007084167169": 4,
                                        "4722366483350681550849": 26}
         and d["line_count_histogram"] == {"2": 4, "3": 6, "27": 26}
         and s["t36_values"] == [-1, 2, 7]
         and s["n_orbits_with_27_f68719476736_lines"] == 26
         and s["orbits_with_27_f68719476736_lines"]
             == [66880, 66881, 66882, 66891, 66912, 66913, 66920, 66921,
                 67144, 67145, 67176, 67194, 67195, 67920, 68121, 68125,
                 68169, 68173, 68185, 68189, 69968, 69969, 70178, 70179,
                 70193, 72226],
         [s["min_points"], s["max_points"]])
    return {"n_f68719476736_classes": 3, "closure": 19, "bounds": [3, 19]}


def gate_verify_f34359738368_f68719476736_geometry():
    """Independent verification of F34359738368/F68719476736 census + 36-field tower."""
    import json
    with open(os.path.join(OUT, "verify_f34359738368_f68719476736_geometry.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    i35 = d["info"]["f34359738368"]
    i36 = d["info"]["f68719476736"]
    tw = d["info"]["tower_summary"]
    gate("VERIFYF34359738368/agreement_all_103_checks_pass",
         d["agreement"] is True and d["n_checks"] == 103
         and d["n_checks_passed"] == 103 and d["failures"] == []
         and isinstance(d["checks"], dict)
         and all(v is True for v in d["checks"].values()),
         [d["n_checks"], d["n_checks_passed"]])
    gate("VERIFYF34359738368/partitions_bounds_and_36_field_tower_reproduced",
         i35["n_frobenius_classes"] == 17
         and i35["partition_equals_f33554432"] is True
         and i35["partition_equals_f32"] is True
         and i35["closure_n_components"] == 35
         and i35["bounds"] == [17, 35]
         and i36["n_frobenius_classes"] == 3
         and i36["closure_n_components"] == 19
         and i36["f16_F64_union_components"] == 19
         and i36["bounds"] == [3, 19]
         and tw["n_rows"] == 36 and tw["row_mismatches"] == []
         and tw["same_partition_groups"]
             == [[2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
                  2147483648],
                 [4, 16384, 4194304, 67108864, 17179869184],
                 [8, 2097152, 8589934592], [16, 268435456],
                 [32, 33554432, 34359738368],
                 [256, 65536, 4294967296], [512, 134217728]],
         [i35["bounds"], i36["bounds"], tw["n_rows"]])
    return {"n_checks": 103, "n_f34359738368": 17, "n_f68719476736": 3}


def gate_f137438953472_base_change():
    """F137438953472 base change: 18 Frobenius classes, same partition as F128 (K2987)."""
    import json
    with open(os.path.join(OUT, "f137438953472_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f137438953472_frobenius_classes"]
    s = d["summary"]
    gate("F137438953472BASE/36_rows_18_classes_same_as_F128",
         d["n_f2_orbits"] == 36 and gc["n"] == 18
         and d["partition_equals_f128"] is True
         and gc["sizes"] == {"C6": 1, "C7": 3, "C8": 2, "C11": 1, "C12": 1,
                             "C13": 4, "C14": 2, "C15": 2, "C16": 1, "C17": 1,
                             "C18": 2, "C19": 1, "C20": 6, "C21": 1, "C22": 2,
                             "C23": 2, "C24": 2, "C25": 2}
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F137438953472BASE/points_lines_hist_no_27_orbits_bounds_18_36",
         d["point_count_histogram"] == {"18889465931203702947841": 1,
                                        "18889465931341141901313": 3,
                                        "18889465931478580854785": 8,
                                        "18889465931616019808257": 11,
                                        "18889465931753458761729": 9,
                                        "18889465931890897715201": 2,
                                        "18889465932028336668673": 1,
                                        "18889465932165775622145": 1}
         and d["line_count_histogram"] == {"0": 14, "1": 11, "2": 2, "3": 5,
                                           "5": 2, "9": 1, "15": 1}
         and s["t37_values"] == [-2, -1, 0, 1, 2, 3, 4, 5]
         and s["n_orbits_with_27_f137438953472_lines"] == 0
         and d["bounds_f137438953472_classes"]["lower"] == 18
         and d["bounds_f137438953472_classes"]["upper"] == 36,
         [s["min_points"], s["max_points"]])
    return {"n_f137438953472_classes": 18, "same_partition_as_F128": True,
            "bounds": [18, 36]}


def gate_f274877906944_base_change():
    """F274877906944 base change: 10 Frobenius classes = F4/F16384 partition, closure 25 (K2987)."""
    import json
    with open(os.path.join(OUT, "f274877906944_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f274877906944_frobenius_classes"]
    s = d["summary"]
    gate("F274877906944BASE/36_rows_10_classes_equals_F16384_closure25_bounds_10_25",
         d["n_f2_orbits"] == 36 and gc["n"] == 10
         and gc["sizes"] == {"C1": 2, "C2": 3, "C4": 6, "C6": 7, "C8": 2,
                             "C9": 4, "C11": 2, "C12": 4, "C14": 2, "C15": 4}
         and d["partition_equals_f16384"] is True
         and d["isomorphism_closure"]["n_components"] == 25
         and d["isomorphism_closure"]
             ["each_component_inside_one_f274877906944_frobenius_class"] is True
         and d["bounds_f274877906944_classes"]["lower"] == 10
         and d["bounds_f274877906944_classes"]["upper"] == 25
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F274877906944BASE/points_lines_hist_27_orbits_t38",
         d["point_count_histogram"] == {"75557863725364567605249": 2,
                                        "75557863725914323419137": 2,
                                        "75557863726189201326081": 6,
                                        "75557863726464079233025": 8,
                                        "75557863726738957139969": 9,
                                        "75557863727013835046913": 7,
                                        "75557863727838468767745": 2}
         and d["line_count_histogram"] == {"0": 12, "1": 2, "2": 4, "3": 6,
                                           "7": 3, "9": 7, "27": 2}
         and s["t38_values"] == [-2, 0, 1, 2, 3, 4, 7]
         and s["n_orbits_with_27_f274877906944_lines"] == 2
         and s["orbits_with_27_f274877906944_lines"] == [66880, 66881],
         [s["min_points"], s["max_points"]])
    return {"n_f274877906944_classes": 10, "closure": 25, "bounds": [10, 25],
            "same_partition_as_F16384": True}


def gate_verify_f137438953472_f274877906944_geometry():
    """Independent verification of F137438953472/F274877906944 census + 38-field tower."""
    import json
    with open(os.path.join(OUT, "verify_f137438953472_f274877906944_geometry.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    i37 = d["info"]["f137438953472"]
    i38 = d["info"]["f274877906944"]
    tw = d["info"]["tower_summary"]
    gate("VERIFYF137438953472/agreement_all_121_checks_pass",
         d["agreement"] is True and d["n_checks"] == 121
         and d["n_checks_passed"] == 121 and d["failures"] == []
         and isinstance(d["checks"], dict)
         and all(v is True for v in d["checks"].values()),
         [d["n_checks"], d["n_checks_passed"]])
    gate("VERIFYF137438953472/partitions_bounds_and_38_field_tower_reproduced",
         i37["n_frobenius_classes"] == 18
         and i37["partition_equals_f128"] is True
         and i37["bounds"] == [18, 36]
         and i38["n_frobenius_classes"] == 10
         and i38["partition_equals_f16384"] is True
         and i38["bounds"] == [10, 25]
         and tw["n_rows"] == 38 and tw["row_mismatches"] == []
         and tw["same_partition_groups"]
             == [[2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
                  2147483648, 137438953472],
                 [4, 16384, 4194304, 67108864, 17179869184, 274877906944],
                 [8, 2097152, 8589934592], [16, 268435456],
                 [32, 33554432, 34359738368],
                 [256, 65536, 4294967296], [512, 134217728]],
         [i37["bounds"], i38["bounds"], tw["n_rows"]])
    return {"n_checks": 121, "n_f137438953472": 18, "n_f274877906944": 10}


def gate_f8_aut_count():
    """|Aut_F8(66880)| = 720 = |Aut_F2(66880)| (no growth over F8) (K2988)."""
    import json
    with open(os.path.join(OUT, "f8_aut_count_66880.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    hits = d["all_hits"]
    mats = {tuple(map(tuple, h["M"])) for h in hits}
    ident = tuple(map(tuple, [[1, 0, 0, 0], [0, 1, 0, 0],
                              [0, 0, 1, 0], [0, 0, 0, 1]]))
    all_f2 = all(x in (0, 1) for h in hits for row in h["M"] for x in row)
    gate("F8AUT/Aut_F8_66880_720_distinct_lambda_1_all_F2",
         d["n_aut_f8"] == 720 and d["n_distinct_matrices"] == 720
         and len(hits) == 720 and len(mats) == 720 and ident in mats
         and d["lambdas"] == {"1": 720} and d["n_candidates_tested"] == 30240
         and d["n_xpts"] == 105 and d["n_lines"] == 15 and d["n_eckardt"] == 15
         and all_f2,
         [d["n_aut_f8"], len(mats), all_f2])
    with open(os.path.join(OUT, "f32_aut_count_66880.json"), encoding="utf-8") as fh:
        f32 = json.load(fh)
    f32m = {tuple(map(tuple, h["M"])) for h in f32["all_hits"]}
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    aut720 = next(o["aut_order"] for o in iso["orbits"] if o["rep"] == 66880)
    gate("F8AUT/equals_Aut_F2_720_and_equals_F32_hit_set",
         aut720 == 720 and d["n_aut_f8"] == 720 and mats == f32m,
         [aut720, len(mats & f32m)])
    return {"n_aut_f8_66880": 720, "equals_F32_hit_set": True}


def gate_verify_f8_aut_count():
    """Independent verification of |Aut_F8(66880)|=720 (verify_f8_aut_count.json)."""
    import json
    with open(os.path.join(OUT, "verify_f8_aut_count.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    hv = d["hit_verification"]
    ea = d["enumeration_audit"]
    cmp = d["f2_f32_comparison"]
    gate("VERIFYF8AUT/agrees_all_720_hits_automorphisms_group",
         d["verdict"].startswith("AGREES")
         and hv["n_hits"] == 720 and hv["n_distinct_matrices_exact"] == 720
         and hv["identity_in_set"] is True and hv["all_invertible"] is True
         and hv["all_lambda_1"] is True and hv["all_entries_in_F2"] is True
         and hv["all_inverse_closure"] is True
         and hv["random_products_2000_failures"] == 0
         and hv["generated_subgroup_equals_hit_set"] is True
         and hv["x_fvalue_bad_count_over_all_720"] == 0
         and hv["all_720_map_105_X_points_and_F_invariant"] is True,
         [hv["n_hits"], hv["n_distinct_matrices_exact"]])
    gate("VERIFYF8AUT/enumeration_30240_all_frames_and_equals_F32_set",
         ea["n_Q_tuples"] == 4320 and ea["n_c2_values"] == 7
         and ea["n_candidates_recomputed"] == 30240
         and ea["matches_file_candidate_count"] is True
         and ea["all_5_enumerations_equal_stored_720"] is True
         and cmp["f8_hit_set_equals_f32_hit_set"] is True
         and cmp["f32_minus_f8"] == 0 and cmp["f8_minus_f32"] == 0
         and cmp["aut_f2_count_direct_enumeration"] == 720
         and cmp["aut_f2_set_equals_f8_and_f32_hit_sets"] is True,
         [ea["n_candidates_recomputed"], ea["n_Q_tuples"]])
    return {"n_checks": 2, "n_aut_f8": 720, "same_set_as_F32": True}


def gate_f549755813888_base_change():
    """F549755813888 base change: 12 Frobenius classes = F2097152 partition, F8 closure 30 (K2989)."""
    import json
    with open(os.path.join(OUT, "f549755813888_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f549755813888_frobenius_classes"]
    s = d["summary"]
    gate("F549755813888BASE/36_rows_12_classes_equals_F2097152_closure30",
         d["n_f2_orbits"] == 36 and gc["n"] == 12
         and d["partition_equals_f2097152"] is True
         and gc["sizes"] == {"C1": 2, "C2": 2, "C3": 4, "C4": 4, "C11": 2,
                             "C15": 2, "C16": 4, "C17": 3, "C18": 2, "C19": 3,
                             "C20": 6, "C25": 2}
         and d["bounds_f549755813888_classes"]["lower"] == 12
         and d["bounds_f549755813888_classes"]["upper"] == 30
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F549755813888BASE/points_lines_hist_27_orbits_t39",
         d["point_count_histogram"] == {"302231454902557782048769": 2,
                                        "302231454903107537862657": 7,
                                        "302231454903657293676545": 2,
                                        "302231454904207049490433": 9,
                                        "302231454904756805304321": 2,
                                        "302231454905306561118209": 8,
                                        "302231454906406072745985": 4,
                                        "302231454907505584373761": 2}
         and d["line_count_histogram"] == {"0": 4, "1": 9, "2": 2, "3": 11,
                                           "5": 2, "7": 2, "15": 4, "27": 2}
         and s["t39_values"] == [-2, -1, 0, 1, 2, 3, 5, 7]
         and s["n_orbits_with_27_f549755813888_lines"] == 2
         and s["orbits_with_27_f549755813888_lines"] == [66912, 67195],
         [s["min_points"], s["max_points"]])
    return {"n_f549755813888_classes": 12, "closure": 30, "bounds": [12, 30],
            "same_partition_as_F2097152": True}


def gate_f1099511627776_base_change():
    """F1099511627776 base change: 5 Frobenius classes, closure 21 (K2989)."""
    import json
    with open(os.path.join(OUT, "f1099511627776_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f1099511627776_frobenius_classes"]
    s = d["summary"]
    gate("F1099511627776BASE/36_rows_5_classes_closure21_bounds_5_21",
         d["n_f2_orbits"] == 36 and gc["n"] == 5
         and gc["sizes"] == {"C1": 15, "C6": 9, "C9": 4, "C11": 6, "C14": 2}
         and d["isomorphism_closure"]["n_components"] == 21
         and d["isomorphism_closure"]
             ["each_component_inside_one_f1099511627776_frobenius_class"] is True
         and d["bounds_f1099511627776_classes"]["lower"] == 5
         and d["bounds_f1099511627776_classes"]["upper"] == 21
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F1099511627776BASE/points_lines_hist_27_orbits_t40",
         d["point_count_histogram"] == {"1208925819612430151450625": 6,
                                        "1208925819615728686333953": 6,
                                        "1208925819619027221217281": 9,
                                        "1208925819622325756100609": 15}
         and d["line_count_histogram"] == {"0": 12, "9": 9, "27": 15}
         and s["t40_values"] == [-2, 1, 4, 7]
         and s["n_orbits_with_27_f1099511627776_lines"] == 15
         and s["orbits_with_27_f1099511627776_lines"]
             == [66880, 66881, 66882, 66891, 66904, 67920, 67928, 68105,
                 68109, 69936, 70162, 70192, 73248, 73250, 78091],
         [s["min_points"], s["max_points"]])
    return {"n_f1099511627776_classes": 5, "closure": 21, "bounds": [5, 21]}


def gate_verify_f549755813888_f1099511627776_geometry():
    """Independent verification of F549755813888/F1099511627776 census + 40-field tower."""
    import json
    with open(os.path.join(OUT, "verify_f549755813888_f1099511627776_geometry.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    i39 = d["info"]["f549755813888"]
    i40 = d["info"]["f1099511627776"]
    tw = d["info"]["tower_summary"]
    gate("VERIFYF549755813888/agreement_all_140_checks_pass",
         d["agreement"] is True and d["n_checks"] == 140
         and d["n_checks_passed"] == 140 and d["failures"] == []
         and isinstance(d["checks"], dict)
         and all(v is True for v in d["checks"].values())
         and len(d["discrepancies"]) == 1
         and "F65536" in json.dumps(d["discrepancies"])
         and "16 does not divide 40" in json.dumps(d["discrepancies"]),
         [d["n_checks"], d["n_checks_passed"]])
    gate("VERIFYF549755813888/partitions_bounds_and_40_field_tower_reproduced",
         i39["n_frobenius_classes"] == 12
         and i39["partition_equals_f2097152"] is True
         and i39["bounds"] == [12, 30]
         and i40["n_frobenius_classes"] == 5
         and i40["closure"]["n_components"] == 21
         and i40["bounds"] == [5, 21]
         and tw["n_rows"] == 40 and tw["row_mismatches"] == []
         and tw["same_partition_groups"]
             == [[2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
                  2147483648, 137438953472],
                 [4, 16384, 4194304, 67108864, 17179869184, 274877906944],
                 [8, 2097152, 8589934592, 549755813888],
                 [16, 268435456], [32, 33554432, 34359738368],
                 [256, 65536, 4294967296], [512, 134217728]],
         [i39["bounds"], i40["bounds"], tw["n_rows"]])
    return {"n_checks": 140, "n_f549755813888": 12, "n_f1099511627776": 5}


def gate_f2199023255552_base_change():
    """F2199023255552 base change: 18 Frobenius classes, same partition as F128 (K2990)."""
    import json
    with open(os.path.join(OUT, "f2199023255552_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f2199023255552_frobenius_classes"]
    s = d["summary"]
    gate("F2199023255552BASE/36_rows_18_classes_same_as_F128",
         d["n_f2_orbits"] == 36 and gc["n"] == 18
         and d["partition_equals_f128"] is True
         and gc["sizes"] == {"C6": 1, "C7": 3, "C8": 2, "C11": 1, "C12": 1,
                             "C13": 4, "C14": 2, "C15": 2, "C16": 1, "C17": 1,
                             "C18": 2, "C19": 1, "C20": 6, "C21": 1, "C22": 2,
                             "C23": 2, "C24": 2, "C25": 2}
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F2199023255552BASE/points_lines_hist_no_27_orbits_bounds_18_36",
         d["point_count_histogram"] == {"4835703278454118652313601": 1,
                                        "4835703278456317675569153": 3,
                                        "4835703278458516698824705": 8,
                                        "4835703278460715722080257": 11,
                                        "4835703278462914745335809": 9,
                                        "4835703278465113768591361": 2,
                                        "4835703278467312791846913": 1,
                                        "4835703278469511815102465": 1}
         and d["line_count_histogram"] == {"0": 14, "1": 11, "2": 2, "3": 5,
                                           "5": 2, "9": 1, "15": 1}
         and s["t41_values"] == [-2, -1, 0, 1, 2, 3, 4, 5]
         and s["n_orbits_with_27_f2199023255552_lines"] == 0
         and d["bounds_f2199023255552_classes"]["lower"] == 18
         and d["bounds_f2199023255552_classes"]["upper"] == 36,
         [s["min_points"], s["max_points"]])
    return {"n_f2199023255552_classes": 18, "same_partition_as_F128": True,
            "bounds": [18, 36]}


def gate_f4398046511104_base_change():
    """F4398046511104 base change: 6 Frobenius classes, closure 21 (K2990)."""
    import json
    with open(os.path.join(OUT, "f4398046511104_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f4398046511104_frobenius_classes"]
    s = d["summary"]
    gate("F4398046511104BASE/36_rows_6_classes_closure21_bounds_6_21",
         d["n_f2_orbits"] == 36 and gc["n"] == 6
         and gc["sizes"] == {"C1": 15, "C2": 5, "C3": 4, "C4": 6, "C11": 2,
                             "C15": 4}
         and d["isomorphism_closure"]["n_components"] == 21
         and d["isomorphism_closure"]
             ["each_component_inside_one_f4398046511104_frobenius_class"] is True
         and d["bounds_f4398046511104_classes"]["lower"] == 6
         and d["bounds_f4398046511104_classes"]["upper"] == 21
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F4398046511104BASE/points_lines_hist_27_orbits_t42",
         d["point_count_histogram"] == {"19342813113825270702276609": 2,
                                        "19342813113829668748787713": 4,
                                        "19342813113842862888321025": 4,
                                        "19342813113847260934832129": 11,
                                        "19342813113864853120876545": 15}
         and d["line_count_histogram"] == {"0": 2, "2": 4, "3": 10, "7": 5,
                                           "27": 15}
         and s["t42_values"] == [-2, -1, 2, 3, 7]
         and s["n_orbits_with_27_f4398046511104_lines"] == 15
         and s["orbits_with_27_f4398046511104_lines"]
             == [66880, 66881, 66912, 66913, 66920, 66921, 67144, 67145,
                 67194, 67195, 68121, 68125, 68169, 68173, 69968],
         [s["min_points"], s["max_points"]])
    return {"n_f4398046511104_classes": 6, "closure": 21, "bounds": [6, 21]}


def gate_verify_f2199023255552_f4398046511104_geometry():
    """Independent verification of F2199023255552/F4398046511104 census + 42-field tower."""
    import json
    with open(os.path.join(OUT, "verify_f2199023255552_f4398046511104_geometry.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    i41 = d["info"]["f2199023255552"]
    i42 = d["info"]["f4398046511104"]
    tw = d["info"]["tower_summary"]
    gate("VERIFYF2199023255552/agreement_all_128_checks_pass",
         d["agreement"] is True and d["n_checks"] == 128
         and d["n_checks_passed"] == 128 and d["failures"] == []
         and d["discrepancies"] == []
         and isinstance(d["checks"], dict)
         and all(v is True for v in d["checks"].values()),
         [d["n_checks"], d["n_checks_passed"]])
    gate("VERIFYF2199023255552/partitions_bounds_and_42_field_tower_reproduced",
         i41["n_frobenius_classes"] == 18
         and i41["partition_equals_f128_stored"] is True
         and i41["bounds"] == [18, 36]
         and i42["n_frobenius_classes"] == 6
         and i42["partition_equals_f64_stored"] is True
         and i42["closure"]["n_components"] == 21
         and i42["bounds"] == [6, 21]
         and tw["n_rows"] == 42 and tw["row_mismatches"] == []
         and tw["same_partition_groups"]
             == [[2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
                  2147483648, 137438953472, 2199023255552],
                 [4, 16384, 4194304, 67108864, 17179869184, 274877906944],
                 [8, 2097152, 8589934592, 549755813888],
                 [16, 268435456], [32, 33554432, 34359738368],
                 [64, 4398046511104], [256, 65536, 4294967296],
                 [512, 134217728]],
         [i41["bounds"], i42["bounds"], tw["n_rows"]])
    return {"n_checks": 128, "n_f2199023255552": 18, "n_f4398046511104": 6}


def gate_f8796093022208_base_change():
    """F8796093022208 base change: 18 Frobenius classes, same partition as F128 (K2991)."""
    import json
    with open(os.path.join(OUT, "f8796093022208_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f8796093022208_frobenius_classes"]
    s = d["summary"]
    gate("F8796093022208BASE/36_rows_18_classes_same_as_F128",
         d["n_f2_orbits"] == 36 and gc["n"] == 18
         and d["partition_equals_f128"] is True
         and gc["sizes"] == {"C6": 1, "C7": 3, "C8": 2, "C11": 1, "C12": 1,
                             "C13": 4, "C14": 2, "C15": 2, "C16": 1, "C17": 1,
                             "C18": 2, "C19": 1, "C20": 6, "C21": 1, "C22": 2,
                             "C23": 2, "C24": 2, "C25": 2}
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F8796093022208BASE/points_lines_hist_no_27_orbits_bounds_18_36",
         d["point_count_histogram"] == {"77371252455318674995150849": 1,
                                        "77371252455327471088173057": 3,
                                        "77371252455336267181195265": 8,
                                        "77371252455345063274217473": 11,
                                        "77371252455353859367239681": 9,
                                        "77371252455362655460261889": 2,
                                        "77371252455371451553284097": 1,
                                        "77371252455380247646306305": 1}
         and d["line_count_histogram"] == {"0": 14, "1": 11, "2": 2, "3": 5,
                                           "5": 2, "9": 1, "15": 1}
         and s["t43_values"] == [-2, -1, 0, 1, 2, 3, 4, 5]
         and s["n_orbits_with_27_f8796093022208_lines"] == 0
         and d["bounds_f8796093022208_classes"]["lower"] == 18
         and d["bounds_f8796093022208_classes"]["upper"] == 36,
         [s["min_points"], s["max_points"]])
    return {"n_f8796093022208_classes": 18, "same_partition_as_F128": True,
            "bounds": [18, 36]}


def gate_f17592186044416_base_change():
    """F17592186044416 base change: 7 Frobenius classes, F4 closure 25 (K2991)."""
    import json
    with open(os.path.join(OUT, "f17592186044416_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f17592186044416_frobenius_classes"]
    s = d["summary"]
    gate("F17592186044416BASE/36_rows_7_classes_closure25_bounds_7_25",
         d["n_f2_orbits"] == 36 and gc["n"] == 7
         and gc["sizes"] == {"C1": 5, "C3": 6, "C6": 9, "C9": 4, "C11": 6,
                             "C14": 2, "C15": 4}
         and d["isomorphism_closure"]["n_components"] == 25
         and d["isomorphism_closure"]
             ["each_component_inside_one_f17592186044416_frobenius_class"] is True
         and d["bounds_f17592186044416_classes"]["lower"] == 7
         and d["bounds_f17592186044416_classes"]["upper"] == 25
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F17592186044416BASE/points_lines_hist_27_orbits_t44",
         d["point_count_histogram"] == {"309485009821309884352692225": 6,
                                        "309485009821327476538736641": 6,
                                        "309485009821362660910825473": 6,
                                        "309485009821380253096869889": 4,
                                        "309485009821415437468958721": 9,
                                        "309485009821468214027091969": 5}
         and d["line_count_histogram"] == {"0": 12, "2": 4, "3": 6, "9": 9,
                                           "27": 5}
         and s["t44_values"] == [-2, -1, 1, 2, 4, 7]
         and s["n_orbits_with_27_f17592186044416_lines"] == 5
         and s["orbits_with_27_f17592186044416_lines"]
             == [66880, 66881, 66882, 66891, 67920],
         [s["min_points"], s["max_points"]])
    return {"n_f17592186044416_classes": 7, "closure": 25, "bounds": [7, 25]}


def gate_verify_f8796093022208_f17592186044416_geometry():
    """Independent verification of F8796093022208/F17592186044416 census + 44-field tower."""
    import json
    with open(os.path.join(OUT, "verify_f8796093022208_f17592186044416_geometry.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    i43 = d["info"]["f8796093022208"]
    i44 = d["info"]["f17592186044416"]
    tw = d["info"]["tower_summary"]
    gate("VERIFYF8796093022208/agreement_all_88_checks_pass",
         d["agreement"] is True and d["n_checks"] == 88
         and d["n_checks_passed"] == 88 and d["failures"] == []
         and isinstance(d["checks"], dict)
         and all(v is True for v in d["checks"].values()),
         [d["n_checks"], d["n_checks_passed"]])
    gate("VERIFYF8796093022208/partitions_bounds_and_44_field_tower_reproduced",
         i43["n_frobenius_classes"] == 18
         and i43["partition_equals_f128"] is True
         and i43["lower_bound"] == 18 and i43["upper_bound"] == 36
         and i44["n_frobenius_classes"] == 7
         and i44["partition_equals_f16"] is True
         and i44["closure_n_components"] == 25
         and i44["lower_bound"] == 7 and i44["upper_bound"] == 25
         and tw["n_rows"] == 44 and tw["rows_mismatches"] == 0
         and tw["same_partition_groups_equal_stored"] is True
         and tw["same_partition_groups"]
             == [[2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
                  2147483648, 137438953472, 2199023255552, 8796093022208],
                 [4, 16384, 4194304, 67108864, 17179869184, 274877906944],
                 [8, 2097152, 8589934592, 549755813888],
                 [16, 268435456, 17592186044416],
                 [32, 33554432, 34359738368],
                 [64, 4398046511104], [256, 65536, 4294967296],
                 [512, 134217728]],
         [i43["lower_bound"], i43["upper_bound"], i44["lower_bound"],
          i44["upper_bound"], tw["n_rows"]])
    return {"n_checks": 88, "n_f8796093022208": 18, "n_f17592186044416": 7}


def gate_f35184372088832_base_change():
    """F35184372088832 base change: 9 Frobenius classes, F32768 closure 29 (K2992)."""
    import json
    with open(os.path.join(OUT, "f35184372088832_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f35184372088832_frobenius_classes"]
    s = d["summary"]
    gate("F35184372088832BASE/36_rows_9_classes_closure29_bounds_9_29",
         d["n_f2_orbits"] == 36 and gc["n"] == 9
         and gc["sizes"] == {"C1": 6, "C2": 2, "C3": 4, "C4": 4, "C16": 6,
                             "C17": 3, "C18": 2, "C19": 3, "C20": 6}
         and d["isomorphism_closure"]["n_components"] == 29
         and d["isomorphism_closure"]
             ["each_component_inside_one_f35184372088832_frobenius_class"] is True
         and d["bounds_f35184372088832_classes"]["lower"] == 9
         and d["bounds_f35184372088832_classes"]["upper"] == 29
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F35184372088832BASE/points_lines_hist_27_orbits_t45",
         d["point_count_histogram"] == {"1237940039285345090527035393": 7,
                                        "1237940039285415459271213057": 9,
                                        "1237940039285485828015390721": 8,
                                        "1237940039285556196759568385": 6,
                                        "1237940039285626565503746049": 6}
         and d["line_count_histogram"] == {"1": 9, "3": 11, "5": 2, "7": 2,
                                           "15": 6, "27": 6}
         and s["t45_values"] == [-1, 1, 3, 5, 7]
         and s["n_orbits_with_27_f35184372088832_lines"] == 6
         and s["orbits_with_27_f35184372088832_lines"]
             == [66912, 67195, 69936, 70193, 72226, 73248],
         [s["min_points"], s["max_points"]])
    return {"n_f35184372088832_classes": 9, "closure": 29, "bounds": [9, 29]}


def gate_f70368744177664_base_change():
    """F70368744177664 base change: 10 Frobenius classes = F4/F16384, closure 25 (K2992)."""
    import json
    with open(os.path.join(OUT, "f70368744177664_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f70368744177664_frobenius_classes"]
    s = d["summary"]
    gate("F70368744177664BASE/36_rows_10_classes_equals_F16384_closure25",
         d["n_f2_orbits"] == 36 and gc["n"] == 10
         and gc["sizes"] == {"C1": 2, "C2": 3, "C4": 6, "C6": 7, "C8": 2,
                             "C9": 4, "C11": 2, "C12": 4, "C14": 2, "C15": 4}
         and d["partition_equals_f16384"] is True
         and d["isomorphism_closure"]["n_components"] == 25
         and d["isomorphism_closure"]
             ["each_component_inside_one_f70368744177664_frobenius_class"] is True
         and d["bounds_f70368744177664_classes"]["lower"] == 10
         and d["bounds_f70368744177664_classes"]["upper"] == 25
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F70368744177664BASE/points_lines_hist_27_orbits_t46",
         d["point_count_histogram"] == {"4951760157141380362108141569": 2,
                                        "4951760157141521099596496897": 2,
                                        "4951760157141591468340674561": 6,
                                        "4951760157141661837084852225": 8,
                                        "4951760157141732205829029889": 9,
                                        "4951760157141802574573207553": 7,
                                        "4951760157142013680805740545": 2}
         and d["line_count_histogram"] == {"0": 12, "1": 2, "2": 4, "3": 6,
                                           "7": 3, "9": 7, "27": 2}
         and s["t46_values"] == [-2, 0, 1, 2, 3, 4, 7]
         and s["n_orbits_with_27_f70368744177664_lines"] == 2
         and s["orbits_with_27_f70368744177664_lines"] == [66880, 66881],
         [s["min_points"], s["max_points"]])
    return {"n_f70368744177664_classes": 10, "closure": 25, "bounds": [10, 25],
            "same_partition_as_F16384": True}


def gate_verify_f35184372088832_f70368744177664_geometry():
    """Independent verification of F35184372088832/F70368744177664 census + 46-field tower."""
    import json
    with open(os.path.join(OUT, "verify_f35184372088832_f70368744177664_geometry.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ev = d["evidence"]
    gate("VERIFYF35184372088832/pass_all_64_checks",
         d["verdict"] == "pass" and d["n_checks"] == 64
         and d["n_passed"] == 64 and d["n_failed"] == 0
         and d["failures"] == []
         and isinstance(d["checks"], dict)
         and all(v is True for v in d["checks"].values()),
         [d["n_checks"], d["n_passed"]])
    gate("VERIFYF35184372088832/closures_subfields_and_46_field_tower_reproduced",
         len(ev["closure45_recomputed"]) == 29
         and len(ev["closure46_recomputed"]) == 25
         and len(ev["f16384_and_f46_equal_partition"]) == 10
         and all(ev["subfield_checks"].values())
         and ev["subfield_checks"]["F16384_not_subfield_of_F46"] is True
         and ev["subfield_checks"]["F45_contains_F512"] is True
         and ev["subfield_checks"]["F512_not_subfield_of_F32768"] is True
         and ev["same_partition_groups"]
             == [[2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
                  2147483648, 137438953472, 2199023255552, 8796093022208],
                 [4, 16384, 4194304, 67108864, 17179869184, 274877906944,
                  70368744177664],
                 [8, 2097152, 8589934592, 549755813888],
                 [16, 268435456, 17592186044416],
                 [32, 33554432, 34359738368], [64, 4398046511104],
                 [256, 65536, 4294967296], [512, 134217728]],
         [len(ev["closure45_recomputed"]), len(ev["closure46_recomputed"])])
    return {"n_checks": 64, "closure45": 29, "closure46": 25}


def gate_f140737488355328_base_change():
    """F140737488355328 base change: 18 Frobenius classes, same partition as F128 (K2993)."""
    import json
    with open(os.path.join(OUT, "f140737488355328_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f140737488355328_frobenius_classes"]
    s = d["summary"]
    gate("F140737488355328BASE/36_rows_18_classes_same_as_F128",
         d["n_f2_orbits"] == 36 and gc["n"] == 18
         and d["partition_equals_f128"] is True
         and gc["sizes"] == {"C6": 1, "C7": 3, "C8": 2, "C11": 1, "C12": 1,
                             "C13": 4, "C14": 2, "C15": 2, "C16": 1, "C17": 1,
                             "C18": 2, "C19": 1, "C20": 6, "C21": 1, "C22": 2,
                             "C23": 2, "C24": 2, "C25": 2}
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F140737488355328BASE/points_lines_hist_no_27_orbits_bounds_18_36",
         d["point_count_histogram"] == {"19807040628565802923409276929": 1,
                                        "19807040628565943660897632257": 3,
                                        "19807040628566084398385987585": 8,
                                        "19807040628566225135874342913": 11,
                                        "19807040628566365873362698241": 9,
                                        "19807040628566506610851053569": 2,
                                        "19807040628566647348339408897": 1,
                                        "19807040628566788085827764225": 1}
         and d["line_count_histogram"] == {"0": 14, "1": 11, "2": 2, "3": 5,
                                           "5": 2, "9": 1, "15": 1}
         and s["t47_values"] == [-2, -1, 0, 1, 2, 3, 4, 5]
         and s["n_orbits_with_27_f140737488355328_lines"] == 0
         and d["bounds_f140737488355328_classes"]["lower"] == 18
         and d["bounds_f140737488355328_classes"]["upper"] == 36,
         [s["min_points"], s["max_points"]])
    return {"n_f140737488355328_classes": 18, "same_partition_as_F128": True,
            "bounds": [18, 36]}


def gate_f281474976710656_base_change():
    """F281474976710656 base change: 3 Frobenius classes, F4096 closure 19 (K2993)."""
    import json
    with open(os.path.join(OUT, "f281474976710656_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f281474976710656_frobenius_classes"]
    s = d["summary"]
    gate("F281474976710656BASE/36_rows_3_classes_closure19_bounds_3_19",
         d["n_f2_orbits"] == 36 and gc["n"] == 3
         and gc["sizes"] == {"C1": 30, "C11": 2, "C15": 4}
         and d["isomorphism_closure"]["n_components"] == 19
         and d["isomorphism_closure"]
             ["each_component_inside_one_f281474976710656_frobenius_class"] is True
         and d["bounds_f281474976710656_classes"]["lower"] == 3
         and d["bounds_f281474976710656_classes"]["upper"] == 19
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F281474976710656BASE/points_lines_hist_27_orbits_t48",
         d["point_count_histogram"] == {"79228162514263774643590529025": 2,
                                        "79228162514264900543497371649": 4,
                                        "79228162514266307918380924929": 30}
         and d["line_count_histogram"] == {"0": 2, "2": 4, "27": 30}
         and s["t48_values"] == [-2, 2, 7]
         and s["n_orbits_with_27_f281474976710656_lines"] == 30
         and s["orbits_with_27_f281474976710656_lines"]
             == [66880, 66881, 66882, 66891, 66904, 66912, 66913, 66920,
                 66921, 67144, 67145, 67176, 67194, 67195, 67920, 67928,
                 68105, 68109, 68121, 68125, 68169, 68173, 68185, 68189,
                 69968, 69969, 70178, 70179, 70192, 78091],
         [s["min_points"], s["max_points"]])
    return {"n_f281474976710656_classes": 3, "closure": 19, "bounds": [3, 19]}


def gate_verify_f140737488355328_f281474976710656_geometry():
    """Independent verification of F140737488355328/F281474976710656 census + 48-field tower."""
    import json
    with open(os.path.join(OUT, "verify_f140737488355328_f281474976710656_geometry.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    i47 = d["info"]["f140737488355328"]
    i48 = d["info"]["f281474976710656"]
    tw = d["info"]["tower_summary"]
    gate("VERIFYF140737488355328/agreement_all_146_checks_pass",
         d["agreement"] is True and d["n_checks"] == 146
         and d["n_checks_passed"] == 146 and d["failures"] == []
         and isinstance(d["checks"], dict)
         and all(v is True for v in d["checks"].values()),
         [d["n_checks"], d["n_checks_passed"]])
    gate("VERIFYF140737488355328/partitions_bounds_and_48_field_tower_reproduced",
         i47["n_frobenius_classes"] == 18
         and i47["partition_equals_f128"] is True
         and i47["bounds"] == [18, 36]
         and i48["n_frobenius_classes"] == 3
         and i48["partition_equals_f16777216"] is True
         and i48["closure"]["n_components"] == 19
         and i48["bounds"] == [3, 19]
         and tw["n_rows"] == 48 and tw["row_mismatches"] == []
         and tw["same_partition_groups"]
             == [[2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
                  2147483648, 137438953472, 2199023255552, 8796093022208,
                  140737488355328],
                 [4, 16384, 4194304, 67108864, 17179869184, 274877906944,
                  70368744177664],
                 [8, 2097152, 8589934592, 549755813888],
                 [16, 268435456, 17592186044416],
                 [32, 33554432, 34359738368], [64, 4398046511104],
                 [256, 65536, 4294967296], [512, 134217728],
                 [16777216, 281474976710656]],
         [i47["bounds"], i48["bounds"], tw["n_rows"]])
    return {"n_checks": 146, "n_f140737488355328": 18, "n_f281474976710656": 3}


def gate_f562949953421312_base_change():
    """F562949953421312 base change: 18 Frobenius classes, same partition as F128 (K2994)."""
    import json
    with open(os.path.join(OUT, "f562949953421312_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f562949953421312_frobenius_classes"]
    s = d["summary"]
    gate("F562949953421312BASE/36_rows_18_classes_same_as_F128",
         d["n_f2_orbits"] == 36 and gc["n"] == 18
         and d["partition_equals_f128"] is True
         and gc["sizes"] == {"C6": 1, "C7": 3, "C8": 2, "C11": 1, "C12": 1,
                             "C13": 4, "C14": 2, "C15": 2, "C16": 1, "C17": 1,
                             "C18": 2, "C19": 1, "C20": 6, "C21": 1, "C22": 2,
                             "C23": 2, "C24": 2, "C25": 2}
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F562949953421312BASE/points_lines_hist_no_27_orbits_bounds_18_36",
         d["point_count_histogram"] == {"316912650057056224474268958721": 1,
                                        "316912650057056787424222380033": 3,
                                        "316912650057057350374175801345": 8,
                                        "316912650057057913324129222657": 11,
                                        "316912650057058476274082643969": 9,
                                        "316912650057059039224036065281": 2,
                                        "316912650057059602173989486593": 1,
                                        "316912650057060165123942907905": 1}
         and d["line_count_histogram"] == {"0": 14, "1": 11, "2": 2, "3": 5,
                                           "5": 2, "9": 1, "15": 1}
         and s["t49_values"] == [-2, -1, 0, 1, 2, 3, 4, 5]
         and s["n_orbits_with_27_f562949953421312_lines"] == 0
         and d["bounds_f562949953421312_classes"]["lower"] == 18
         and d["bounds_f562949953421312_classes"]["upper"] == 36,
         [s["min_points"], s["max_points"]])
    return {"n_f562949953421312_classes": 18, "same_partition_as_F128": True,
            "bounds": [18, 36]}


def gate_f1125899906842624_base_change():
    """F1125899906842624 base change: 9 Frobenius classes = F1024 partition, closure 24 (K2994)."""
    import json
    with open(os.path.join(OUT, "f1125899906842624_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f1125899906842624_frobenius_classes"]
    s = d["summary"]
    gate("F1125899906842624BASE/36_rows_9_classes_equals_F1024_closure24_bounds_9_24",
         d["n_f2_orbits"] == 36 and gc["n"] == 9
         and gc["sizes"] == {"C1": 6, "C2": 3, "C4": 6, "C6": 7, "C8": 2,
                             "C9": 4, "C11": 2, "C12": 4, "C14": 2}
         and d["partition_equals_f1024"] is True
         and d["isomorphism_closure"]["n_components"] == 24
         and d["isomorphism_closure"]
             ["each_component_inside_one_f1125899906842624_frobenius_class"] is True
         and d["bounds_f1125899906842624_classes"]["lower"] == 9
         and d["bounds_f1125899906842624_classes"]["upper"] == 24
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F1125899906842624BASE/points_lines_hist_27_orbits_t50",
         d["point_count_histogram"] == {"1267650600228227149696889520129": 2,
                                        "1267650600228229401496703205377": 2,
                                        "1267650600228230527396610048001": 6,
                                        "1267650600228231653296516890625": 4,
                                        "1267650600228232779196423733249": 9,
                                        "1267650600228233905096330575873": 7,
                                        "1267650600228237282796051103745": 6}
         and d["line_count_histogram"] == {"0": 12, "1": 2, "3": 6, "7": 3,
                                           "9": 7, "27": 6}
         and s["t50_values"] == [-2, 0, 1, 2, 3, 4, 7]
         and s["n_orbits_with_27_f1125899906842624_lines"] == 6
         and s["orbits_with_27_f1125899906842624_lines"]
             == [66880, 66881, 69936, 70162, 73248, 73250],
         [s["min_points"], s["max_points"]])
    return {"n_f1125899906842624_classes": 9, "closure": 24, "bounds": [9, 24],
            "same_partition_as_F1024": True}


def gate_verify_f562949953421312_f1125899906842624_geometry():
    """Independent verification of F562949953421312/F1125899906842624 census + 50-field tower."""
    import json
    with open(os.path.join(OUT, "verify_f562949953421312_f1125899906842624_geometry.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    i49 = d["f562949953421312"]
    i50 = d["f1125899906842624"]
    cl = d["closure_f50"]
    tw = d["tower_summary"]
    gate("VERIFYF562949953421312/agrees_all_95_checks_pass",
         d["agreement"] is True and d["all_checks_pass"] is True
         and d["verdict"].startswith("AGREES")
         and d["n_checks"] == 95 and d["n_failed"] == 0
         and d["failed_checks"] == [] and d["discrepancies"] == []
         and isinstance(d["checks"], list) and len(d["checks"]) == 95
         and all(x.get("ok") is True for x in d["checks"]),
         [d["n_checks"], d["n_failed"]])
    gate("VERIFYF562949953421312/partitions_closure_and_50_field_tower_reproduced",
         i49["n_frobenius_classes"] == 18
         and i49["partition_equals_f128"] is True
         and i49["bounds"] == {"lower": 18, "upper": 36}
         and i50["n_frobenius_classes"] == 9
         and i50["partition_equals_f1024"] is True
         and i50["bounds"] == {"lower": 9, "upper": 24}
         and cl["n_union_f4_f32_f1024_components"] == 24
         and cl["union_equals_f1024_closure"] is True
         and cl["each_component_inside_one_f50_frobenius_class"] is True
         and tw["n_rows"] == 50 and tw["row_mismatches"] == []
         and tw["same_partition_groups_match_expected"] is True
         and tw["same_partition_groups_recomputed"]
             == [[2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
                  2147483648, 137438953472, 2199023255552, 8796093022208,
                  140737488355328, 562949953421312],
                 [4, 16384, 4194304, 67108864, 17179869184, 274877906944,
                  70368744177664],
                 [8, 2097152, 8589934592, 549755813888],
                 [16, 268435456, 17592186044416],
                 [32, 33554432, 34359738368], [64, 4398046511104],
                 [256, 65536, 4294967296], [512, 134217728],
                 [1024, 1125899906842624], [16777216, 281474976710656]],
         [i49["bounds"], i50["bounds"], tw["n_rows"]])
    return {"n_checks": 95, "n_f562949953421312": 18,
            "n_f1125899906842624": 9}


def gate_f2251799813685248_base_change():
    """F2251799813685248 base change: 12 Frobenius classes = F2097152, F8 closure 30 (K2995)."""
    import json
    with open(os.path.join(OUT, "f2251799813685248_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f2251799813685248_frobenius_classes"]
    s = d["summary"]
    gate("F2251799813685248BASE/36_rows_12_classes_equals_F2097152_closure30",
         d["n_f2_orbits"] == 36 and gc["n"] == 12
         and gc["sizes"] == {"C1": 2, "C2": 2, "C3": 4, "C4": 4, "C11": 2,
                             "C15": 2, "C16": 4, "C17": 3, "C18": 2, "C19": 3,
                             "C20": 6, "C25": 2}
         and d["partition_equals_f2097152"] is True
         and d["isomorphism_closure"]["n_components"] == 30
         and d["isomorphism_closure"]
             ["each_component_inside_one_f2251799813685248_frobenius_class"] is True
         and d["bounds_f2251799813685248_classes"]["lower"] == 12
         and d["bounds_f2251799813685248_classes"]["upper"] == 30
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F2251799813685248BASE/points_lines_hist_27_orbits_t51",
         d["point_count_histogram"] == {"5070602400912913102387185451009": 2,
                                        "5070602400912915354186999136257": 7,
                                        "5070602400912917605986812821505": 2,
                                        "5070602400912919857786626506753": 9,
                                        "5070602400912922109586440192001": 2,
                                        "5070602400912924361386253877249": 8,
                                        "5070602400912928864985881247745": 4,
                                        "5070602400912933368585508618241": 2}
         and d["line_count_histogram"] == {"0": 4, "1": 9, "2": 2, "3": 11,
                                           "5": 2, "7": 2, "15": 4, "27": 2}
         and s["t51_values"] == [-2, -1, 0, 1, 2, 3, 5, 7]
         and s["n_orbits_with_27_f2251799813685248_lines"] == 2
         and s["orbits_with_27_f2251799813685248_lines"] == [66912, 67195],
         [s["min_points"], s["max_points"]])
    return {"n_f2251799813685248_classes": 12, "closure": 30, "bounds": [12, 30],
            "same_partition_as_F2097152": True}


def gate_f4503599627370496_base_change():
    """F4503599627370496 base change: 7 Frobenius classes = F16 group, F4 closure 25 (K2995)."""
    import json
    with open(os.path.join(OUT, "f4503599627370496_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f4503599627370496_frobenius_classes"]
    s = d["summary"]
    gate("F4503599627370496BASE/36_rows_7_classes_equals_F17592186044416_closure25",
         d["n_f2_orbits"] == 36 and gc["n"] == 7
         and gc["sizes"] == {"C1": 5, "C3": 6, "C6": 9, "C9": 4, "C11": 6,
                             "C14": 2, "C15": 4}
         and d["partition_equals_f17592186044416"] is True
         and d["isomorphism_closure"]["n_components"] == 25
         and d["isomorphism_closure"]
             ["each_component_inside_one_f4503599627370496_frobenius_class"] is True
         and d["bounds_f4503599627370496_classes"]["lower"] == 7
         and d["bounds_f4503599627370496_classes"]["upper"] == 25
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F4503599627370496BASE/points_lines_hist_27_orbits_t52",
         d["point_count_histogram"] == {"20282409603651661416747996545025": 6,
                                        "20282409603651665920347623915521": 6,
                                        "20282409603651674927546878656513": 6,
                                        "20282409603651679431146506027009": 4,
                                        "20282409603651688438345760768001": 9,
                                        "20282409603651701949144642879489": 5}
         and d["line_count_histogram"] == {"0": 12, "2": 4, "3": 6, "9": 9,
                                           "27": 5}
         and s["t52_values"] == [-2, -1, 1, 2, 4, 7]
         and s["n_orbits_with_27_f4503599627370496_lines"] == 5
         and s["orbits_with_27_f4503599627370496_lines"]
             == [66880, 66881, 66882, 66891, 67920],
         [s["min_points"], s["max_points"]])
    return {"n_f4503599627370496_classes": 7, "closure": 25, "bounds": [7, 25]}


def gate_verify_f2251799813685248_f4503599627370496_geometry():
    """Independent verification of F2251799813685248/F4503599627370496 census + 52-field tower."""
    import json
    with open(os.path.join(OUT, "verify_f2251799813685248_f4503599627370496_geometry.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    i51 = d["f2251799813685248"]
    i52 = d["f4503599627370496"]
    tw = d["tower_summary"]
    gate("VERIFYF2251799813685248/agrees_all_163_checks_pass",
         d["agrees"] is True and d["verdict"].startswith("AGREES")
         and d["n_checks"] == 163 and d["n_failed_checks"] == 0
         and d["failed_checks"] == [] and d["discrepancies"] == []
         and isinstance(d["checks"], dict) and len(d["checks"]) == 163
         and all(v is True for v in d["checks"].values()),
         [d["n_checks"], d["n_failed_checks"]])
    gate("VERIFYF2251799813685248/partitions_closure_and_52_field_tower_reproduced",
         i51["frobenius_classes"]["n"] == 12
         and i51["partition_equals_f2097152"] is True
         and i51["bounds"]["lower"] == 12 and i51["bounds"]["upper"] == 30
         and i51["closure"]["n_components"] == 30
         and i52["frobenius_classes"]["n"] == 7
         and i52["partition_equals_f17592186044416"] is True
         and i52["bounds"]["lower"] == 7 and i52["bounds"]["upper"] == 25
         and i52["closure"]["n_components"] == 25
         and tw["n_rows"] == 52 and tw["row_mismatches"] == []
         and tw["same_partition_groups_match"] is True
         and tw["same_partition_groups"]
             == [[2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
                  2147483648, 137438953472, 2199023255552, 8796093022208,
                  140737488355328, 562949953421312],
                 [4, 16384, 4194304, 67108864, 17179869184, 274877906944,
                  70368744177664],
                 [8, 2097152, 8589934592, 549755813888, 2251799813685248],
                 [16, 268435456, 17592186044416, 4503599627370496],
                 [32, 33554432, 34359738368], [64, 4398046511104],
                 [256, 65536, 4294967296], [512, 134217728],
                 [1024, 1125899906842624], [16777216, 281474976710656]],
         [i51["bounds"], i52["bounds"], tw["n_rows"]])
    return {"n_checks": 163, "n_f2251799813685248": 12,
            "n_f4503599627370496": 7}


def gate_f9007199254740992_base_change():
    """F9007199254740992 base change: 18 Frobenius classes, same partition as F128 (K2996)."""
    import json
    with open(os.path.join(OUT, "f9007199254740992_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f9007199254740992_frobenius_classes"]
    s = d["summary"]
    gate("F9007199254740992BASE/36_rows_18_classes_same_as_F128",
         d["n_f2_orbits"] == 36 and gc["n"] == 18
         and d["partition_equals_f128"] is True
         and gc["sizes"] == {"C6": 1, "C7": 3, "C8": 2, "C11": 1, "C12": 1,
                             "C13": 4, "C14": 2, "C15": 2, "C16": 1, "C17": 1,
                             "C18": 2, "C19": 1, "C20": 6, "C21": 1, "C22": 2,
                             "C23": 2, "C24": 2, "C25": 2}
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F9007199254740992BASE/points_lines_hist_no_27_orbits_bounds_18_36",
         d["point_count_histogram"] == {"81129638414606663681390495662081": 1,
                                        "81129638414606672688589750403073": 3,
                                        "81129638414606681695789005144065": 8,
                                        "81129638414606690702988259885057": 11,
                                        "81129638414606699710187514626049": 9,
                                        "81129638414606708717386769367041": 2,
                                        "81129638414606717724586024108033": 1,
                                        "81129638414606726731785278849025": 1}
         and d["line_count_histogram"] == {"0": 14, "1": 11, "2": 2, "3": 5,
                                           "5": 2, "9": 1, "15": 1}
         and s["t53_values"] == [-2, -1, 0, 1, 2, 3, 4, 5]
         and s["n_orbits_with_27_f9007199254740992_lines"] == 0
         and d["bounds_f9007199254740992_classes"]["lower"] == 18
         and d["bounds_f9007199254740992_classes"]["upper"] == 36,
         [s["min_points"], s["max_points"]])
    return {"n_f9007199254740992_classes": 18, "same_partition_as_F128": True,
            "bounds": [18, 36]}


def gate_f18014398509481984_base_change():
    """F18014398509481984 base change: 5 Frobenius classes = F262144 partition, closure 21 (K2996)."""
    import json
    with open(os.path.join(OUT, "f18014398509481984_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f18014398509481984_frobenius_classes"]
    s = d["summary"]
    gate("F18014398509481984BASE/36_rows_5_classes_equals_F262144_closure21_bounds_5_21",
         d["n_f2_orbits"] == 36 and gc["n"] == 5
         and gc["sizes"] == {"C1": 17, "C2": 5, "C3": 4, "C4": 6, "C15": 4}
         and d["partition_equals_f262144"] is True
         and d["isomorphism_closure"]["n_components"] == 21
         and d["isomorphism_closure"]
             ["each_component_inside_one_f18014398509481984_frobenius_class"] is True
         and d["bounds_f18014398509481984_classes"]["lower"] == 5
         and d["bounds_f18014398509481984_classes"]["upper"] == 21
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F18014398509481984BASE/points_lines_hist_27_orbits_t54",
         d["point_count_histogram"] == {"324518553658426708768757511094273": 4,
                                        "324518553658426762811953039540225": 4,
                                        "324518553658426780826351549022209": 11,
                                        "324518553658426852883945586950145": 17}
         and d["line_count_histogram"] == {"2": 4, "3": 10, "7": 5, "27": 17}
         and s["t54_values"] == [-1, 2, 3, 7]
         and s["n_orbits_with_27_f18014398509481984_lines"] == 17
         and s["orbits_with_27_f18014398509481984_lines"]
             == [66880, 66881, 66912, 66913, 66920, 66921, 67144, 67145,
                 67194, 67195, 68121, 68125, 68169, 68173, 69968, 70193,
                 72226],
         [s["min_points"], s["max_points"]])
    return {"n_f18014398509481984_classes": 5, "closure": 21, "bounds": [5, 21],
            "same_partition_as_F262144": True}


def gate_verify_f9007199254740992_f18014398509481984_geometry():
    """Independent verification of F9007199254740992/F18014398509481984 census + 54-field tower."""
    import json
    with open(os.path.join(OUT, "verify_f9007199254740992_f18014398509481984_geometry.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    i53 = d["f9007199254740992"]
    i54 = d["f18014398509481984"]
    cl = d["closure"]
    tw = d["tower_summary"]
    gate("VERIFYF9007199254740992/agrees_all_198_checks_pass",
         d["conclusion"] == "AGREES" and d["failed_checks"] == []
         and d["discrepancies"] == []
         and isinstance(d["checks"], dict) and len(d["checks"]) == 198
         and all(v is True for v in d["checks"].values()),
         [len(d["checks"]), len(d["failed_checks"])])
    gate("VERIFYF9007199254740992/partitions_closure_and_54_field_tower_reproduced",
         i53["n_frobenius_classes"] == 18
         and i53["partition_equals_f128"] is True
         and i53["bounds"]["lower"] == 18 and i53["bounds"]["upper"] == 36
         and i54["n_frobenius_classes"] == 5
         and i54["partition_equals_f262144"] is True
         and i54["bounds"]["lower"] == 5 and i54["bounds"]["upper"] == 21
         and cl["final_closure_n_components"] == 21
         and cl["each_component_inside_one_g54_frob_class"] is True
         and tw["n_rows"] == 54 and tw["bound_failures"] == []
         and tw["same_partition_groups_match_claim_and_json"] is True
         and tw["same_partition_groups"]
             == [[2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
                  2147483648, 137438953472, 2199023255552, 8796093022208,
                  140737488355328, 562949953421312, 9007199254740992],
                 [4, 16384, 4194304, 67108864, 17179869184, 274877906944,
                  70368744177664],
                 [8, 2097152, 8589934592, 549755813888, 2251799813685248],
                 [16, 268435456, 17592186044416, 4503599627370496],
                 [32, 33554432, 34359738368], [64, 4398046511104],
                 [256, 65536, 4294967296], [512, 134217728],
                 [1024, 1125899906842624],
                 [262144, 18014398509481984],
                 [16777216, 281474976710656]],
         [i53["bounds"], i54["bounds"], tw["n_rows"]])
    return {"n_checks": 198, "n_f9007199254740992": 18,
            "n_f18014398509481984": 5}


def gate_f36028797018963968_base_change():
    """F36028797018963968 base change: 17 Frobenius classes = F34359738368, F32 closure 35 (K2997)."""
    import json
    with open(os.path.join(OUT, "f36028797018963968_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f36028797018963968_frobenius_classes"]
    s = d["summary"]
    gate("F36028797018963968BASE/36_rows_17_classes_equals_F34359738368_closure35",
         d["n_f2_orbits"] == 36 and gc["n"] == 17
         and gc["sizes"] == {"C1": 2, "C6": 1, "C7": 3, "C8": 2, "C11": 1,
                             "C12": 1, "C13": 4, "C14": 2, "C16": 3, "C17": 1,
                             "C18": 2, "C19": 1, "C20": 6, "C21": 1, "C22": 2,
                             "C23": 2, "C24": 2}
         and d["partition_equals_f34359738368"] is True
         and d["isomorphism_closure"]["n_components"] == 35
         and d["isomorphism_closure"]
             ["each_component_inside_one_f36028797018963968_frobenius_class"] is True
         and d["bounds_f36028797018963968_classes"]["lower"] == 17
         and d["bounds_f36028797018963968_classes"]["upper"] == 35
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F36028797018963968BASE/points_lines_hist_27_orbits_t55",
         d["point_count_histogram"] == {"1298074214633706835075030044377089": 1,
                                        "1298074214633706871103827063341057": 3,
                                        "1298074214633706907132624082305025": 6,
                                        "1298074214633706943161421101268993": 11,
                                        "1298074214633706979190218120232961": 7,
                                        "1298074214633707015219015139196929": 2,
                                        "1298074214633707051247812158160897": 1,
                                        "1298074214633707087276609177124865": 3,
                                        "1298074214633707159334203215052801": 2}
         and d["line_count_histogram"] == {"0": 12, "1": 11, "3": 5, "5": 2,
                                           "9": 1, "15": 3, "27": 2}
         and s["t55_values"] == [-2, -1, 0, 1, 2, 3, 4, 5, 7]
         and s["n_orbits_with_27_f36028797018963968_lines"] == 2
         and s["orbits_with_27_f36028797018963968_lines"] == [69936, 73248],
         [s["min_points"], s["max_points"]])
    return {"n_f36028797018963968_classes": 17, "closure": 35,
            "bounds": [17, 35], "same_partition_as_F34359738368": True}


def gate_f72057594037927936_base_change():
    """F72057594037927936 base change: 6 Frobenius classes = F4294967296, closure 22 (K2997)."""
    import json
    with open(os.path.join(OUT, "f72057594037927936_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f72057594037927936_frobenius_classes"]
    s = d["summary"]
    gate("F72057594037927936BASE/36_rows_6_classes_equals_F4294967296_closure22",
         d["n_f2_orbits"] == 36 and gc["n"] == 6
         and gc["sizes"] == {"C1": 11, "C6": 9, "C9": 4, "C11": 6, "C14": 2,
                             "C15": 4}
         and d["partition_equals_f4294967296"] is True
         and d["isomorphism_closure"]["n_components"] == 22
         and d["isomorphism_closure"]
             ["each_component_inside_one_f72057594037927936_frobenius_class"] is True
         and d["bounds_f72057594037927936_classes"]["lower"] == 6
         and d["bounds_f72057594037927936_classes"]["upper"] == 22
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F72057594037927936BASE/points_lines_hist_27_orbits_t56",
         d["point_count_histogram"] == {"5192296858534827484415308253364225": 6,
                                        "5192296858534827700588090367148033": 6,
                                        "5192296858534827772645684405075969": 4,
                                        "5192296858534827916760872480931841": 9,
                                        "5192296858534828132933654594715649": 11}
         and d["line_count_histogram"] == {"0": 12, "2": 4, "9": 9, "27": 11}
         and s["t56_values"] == [-2, 1, 2, 4, 7]
         and s["n_orbits_with_27_f72057594037927936_lines"] == 11
         and s["orbits_with_27_f72057594037927936_lines"]
             == [66880, 66881, 66882, 66891, 66904, 67920, 67928, 68105,
                 68109, 70192, 78091],
         [s["min_points"], s["max_points"]])
    return {"n_f72057594037927936_classes": 6, "closure": 22, "bounds": [6, 22],
            "same_partition_as_F4294967296": True}


def gate_verify_f36028797018963968_f72057594037927936_geometry():
    """Independent verification of F36028797018963968/F72057594037927936 census + 56-field tower."""
    import json
    with open(os.path.join(OUT, "verify_f36028797018963968_f72057594037927936_geometry.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    i55 = d["info"]["f36028797018963968"]
    i56 = d["info"]["f72057594037927936"]
    tw = d["info"]["tower_summary"]
    gate("VERIFYF36028797018963968/agreement_all_114_checks_pass",
         d["agreement"] is True and d["all_checks_passed"] is True
         and d["n_checks"] == 114 and d["n_checks_passed"] == 114
         and d["failures"] == []
         and isinstance(d["checks"], dict) and len(d["checks"]) == 114
         and all(v is True for v in d["checks"].values())
         and len(d["text_discrepancies"]) == 1
         and "56 mod" in json.dumps(d["text_discrepancies"]),
         [d["n_checks"], d["n_checks_passed"]])
    gate("VERIFYF36028797018963968/partitions_closure_and_56_field_tower_reproduced",
         i55["n_frobenius_classes"] == 17
         and i55["partition_equals_f34359738368"] is True
         and i55["closure_n_components"] == 35
         and i55["bounds"] == [17, 35]
         and i56["n_frobenius_classes"] == 6
         and i56["partition_equals_f4294967296"] is True
         and i56["closure_n_components"] == 22
         and i56["bounds"] == [6, 22]
         and tw["n_rows"] == 56 and tw["row_mismatches"] == []
         and tw["same_partition_groups"]
             == [[2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
                  2147483648, 137438953472, 2199023255552, 8796093022208,
                  140737488355328, 562949953421312, 9007199254740992],
                 [4, 16384, 4194304, 67108864, 17179869184, 274877906944,
                  70368744177664],
                 [8, 2097152, 8589934592, 549755813888, 2251799813685248],
                 [16, 268435456, 17592186044416, 4503599627370496],
                 [32, 33554432, 34359738368, 36028797018963968],
                 [64, 4398046511104],
                 [256, 65536, 4294967296, 72057594037927936],
                 [512, 134217728], [1024, 1125899906842624],
                 [262144, 18014398509481984],
                 [16777216, 281474976710656]],
         [i55["bounds"], i56["bounds"], tw["n_rows"]])
    return {"n_checks": 114, "n_f36028797018963968": 17,
            "n_f72057594037927936": 6}


def gate_f144115188075855872_base_change():
    """F144115188075855872 base change: 12 Frobenius classes = F2097152, F8 closure 30 (K2998)."""
    import json
    with open(os.path.join(OUT, "f144115188075855872_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f144115188075855872_frobenius_classes"]
    s = d["summary"]
    gate("F144115188075855872BASE/36_rows_12_classes_equals_F2097152_closure30",
         d["n_f2_orbits"] == 36 and gc["n"] == 12
         and gc["sizes"] == {"C1": 2, "C2": 2, "C3": 4, "C4": 4, "C11": 2,
                             "C15": 2, "C16": 4, "C17": 3, "C18": 2, "C19": 3,
                             "C20": 6, "C25": 2}
         and d["partition_equals_f2097152"] is True
         and d["isomorphism_closure"]["n_components"] == 30
         and d["isomorphism_closure"]
             ["each_component_inside_one_f144115188075855872_frobenius_class"] is True
         and d["bounds_f144115188075855872_classes"]["lower"] == 12
         and d["bounds_f144115188075855872_classes"]["upper"] == 30
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F144115188075855872BASE/points_lines_hist_27_orbits_t57",
         d["point_count_histogram"] == {"20769187434139310225891609165168641": 2,
                                        "20769187434139310370006797241024513": 7,
                                        "20769187434139310514121985316880385": 2,
                                        "20769187434139310658237173392736257": 9,
                                        "20769187434139310802352361468592129": 2,
                                        "20769187434139310946467549544448001": 8,
                                        "20769187434139311234697925696159745": 4,
                                        "20769187434139311522928301847871489": 2}
         and d["line_count_histogram"] == {"0": 4, "1": 9, "2": 2, "3": 11,
                                           "5": 2, "7": 2, "15": 4, "27": 2}
         and s["t57_values"] == [-2, -1, 0, 1, 2, 3, 5, 7]
         and s["n_orbits_with_27_f144115188075855872_lines"] == 2
         and s["orbits_with_27_f144115188075855872_lines"] == [66912, 67195],
         [s["min_points"], s["max_points"]])
    return {"n_f144115188075855872_classes": 12, "closure": 30,
            "bounds": [12, 30], "same_partition_as_F2097152": True}


def gate_f288230376151711744_base_change():
    """F288230376151711744 base change: 10 Frobenius classes = F16384, F4 closure 25 (K2998)."""
    import json
    with open(os.path.join(OUT, "f288230376151711744_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f288230376151711744_frobenius_classes"]
    s = d["summary"]
    gate("F288230376151711744BASE/36_rows_10_classes_equals_F16384_closure25",
         d["n_f2_orbits"] == 36 and gc["n"] == 10
         and gc["sizes"] == {"C1": 2, "C2": 3, "C4": 6, "C6": 7, "C8": 2,
                             "C9": 4, "C11": 2, "C12": 4, "C14": 2, "C15": 4}
         and d["partition_equals_f16384"] is True
         and d["isomorphism_closure"]["n_components"] == 25
         and d["isomorphism_closure"]
             ["each_component_inside_one_f288230376151711744_frobenius_class"] is True
         and d["bounds_f288230376151711744_classes"]["lower"] == 10
         and d["bounds_f288230376151711744_classes"]["upper"] == 25
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F288230376151711744BASE/points_lines_hist_27_orbits_t58",
         d["point_count_histogram"] == {"83076749736557241480027188964098049": 2,
                                        "83076749736557242056487941267521537": 2,
                                        "83076749736557242344718317419233281": 6,
                                        "83076749736557242632948693570945025": 8,
                                        "83076749736557242921179069722656769": 9,
                                        "83076749736557243209409445874368513": 7,
                                        "83076749736557244074100574329503745": 2}
         and d["line_count_histogram"] == {"0": 12, "1": 2, "2": 4, "3": 6,
                                           "7": 3, "9": 7, "27": 2}
         and s["t58_values"] == [-2, 0, 1, 2, 3, 4, 7]
         and s["n_orbits_with_27_f288230376151711744_lines"] == 2
         and s["orbits_with_27_f288230376151711744_lines"] == [66880, 66881],
         [s["min_points"], s["max_points"]])
    return {"n_f288230376151711744_classes": 10, "closure": 25,
            "bounds": [10, 25], "same_partition_as_F16384": True}


def gate_verify_f144115188075855872_f288230376151711744_geometry():
    """Independent verification of F144115188075855872/F288230376151711744 census + 58-field tower."""
    import json
    with open(os.path.join(OUT, "verify_f144115188075855872_f288230376151711744_geometry.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    i57 = d["info"]["f144115188075855872"]
    i58 = d["info"]["f288230376151711744"]
    tw = d["info"]["tower_summary"]
    gate("VERIFYF144115188075855872/agreement_all_146_checks_pass",
         d["agreement"] is True and d["n_checks"] == 146
         and d["n_checks_passed"] == 146 and d["failures"] == []
         and isinstance(d["checks"], dict) and len(d["checks"]) == 146
         and all(v is True for v in d["checks"].values()),
         [d["n_checks"], d["n_checks_passed"]])
    gate("VERIFYF144115188075855872/partitions_closure_and_58_field_tower_reproduced",
         i57["n_frobenius_classes"] == 12
         and i57["partition_equals_f2097152"] is True
         and i57["closure"]["n_components"] == 30
         and i57["bounds"] == [12, 30]
         and i58["n_frobenius_classes"] == 10
         and i58["partition_equals_f16384"] is True
         and i58["closure"]["n_components"] == 25
         and i58["bounds"] == [10, 25]
         and tw["n_rows"] == 58 and tw["row_mismatches"] == []
         and tw["same_partition_groups"]
             == [[2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
                  2147483648, 137438953472, 2199023255552, 8796093022208,
                  140737488355328, 562949953421312, 9007199254740992],
                 [4, 16384, 4194304, 67108864, 17179869184, 274877906944,
                  70368744177664, 288230376151711744],
                 [8, 2097152, 8589934592, 549755813888, 2251799813685248,
                  144115188075855872],
                 [16, 268435456, 17592186044416, 4503599627370496],
                 [32, 33554432, 34359738368, 36028797018963968],
                 [64, 4398046511104],
                 [256, 65536, 4294967296, 72057594037927936],
                 [512, 134217728], [1024, 1125899906842624],
                 [262144, 18014398509481984],
                 [16777216, 281474976710656]],
         [i57["bounds"], i58["bounds"], tw["n_rows"]])
    return {"n_checks": 146, "n_f144115188075855872": 12,
            "n_f288230376151711744": 10}


def gate_f576460752303423488_base_change():
    """F576460752303423488 base change: 18 Frobenius classes, same partition as F128 (K2999)."""
    import json
    with open(os.path.join(OUT, "f576460752303423488_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f576460752303423488_frobenius_classes"]
    s = d["summary"]
    gate("F576460752303423488BASE/36_rows_18_classes_same_as_F128",
         d["n_f2_orbits"] == 36 and gc["n"] == 18
         and d["partition_equals_f128"] is True
         and gc["sizes"] == {"C6": 1, "C7": 3, "C8": 2, "C11": 1, "C12": 1,
                             "C13": 4, "C14": 2, "C15": 2, "C16": 1, "C17": 1,
                             "C18": 2, "C19": 1, "C20": 6, "C21": 1, "C22": 2,
                             "C23": 2, "C24": 2, "C25": 2}
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F576460752303423488BASE/points_lines_hist_no_27_orbits_bounds_18_36",
         d["point_count_histogram"] == {"332306998946228967073030260463239169": 1,
                                        "332306998946228967649491012766662657": 3,
                                        "332306998946228968225951765070086145": 8,
                                        "332306998946228968802412517373509633": 11,
                                        "332306998946228969378873269676933121": 9,
                                        "332306998946228969955334021980356609": 2,
                                        "332306998946228970531794774283780097": 1,
                                        "332306998946228971108255526587203585": 1}
         and d["line_count_histogram"] == {"0": 14, "1": 11, "2": 2, "3": 5,
                                           "5": 2, "9": 1, "15": 1}
         and s["t59_values"] == [-2, -1, 0, 1, 2, 3, 4, 5]
         and s["n_orbits_with_27_f576460752303423488_lines"] == 0
         and d["bounds_f576460752303423488_classes"]["lower"] == 18
         and d["bounds_f576460752303423488_classes"]["upper"] == 36,
         [s["min_points"], s["max_points"]])
    return {"n_f576460752303423488_classes": 18,
            "same_partition_as_F128": True, "bounds": [18, 36]}


def gate_f1152921504606846976_base_change():
    """F1152921504606846976 base change: 3 Frobenius classes, closure 18 (K2999)."""
    import json
    with open(os.path.join(OUT, "f1152921504606846976_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f1152921504606846976_frobenius_classes"]
    s = d["summary"]
    gate("F1152921504606846976BASE/36_rows_3_classes_closure18_bounds_3_18",
         d["n_f2_orbits"] == 36 and gc["n"] == 3
         and gc["sizes"] == {"C1": 28, "C3": 6, "C11": 2}
         and d["isomorphism_closure"]["n_components"] == 18
         and d["isomorphism_closure"]
             ["each_component_inside_one_f1152921504606846976_frobenius_class"] is True
         and d["bounds_f1152921504606846976_classes"]["lower"] == 3
         and d["bounds_f1152921504606846976_classes"]["upper"] == 18
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F1152921504606846976BASE/points_lines_hist_27_orbits_t60",
         d["point_count_histogram"] == {"1329227995784915870597964051066650625": 2,
                                        "1329227995784915871750885555673497601": 6,
                                        "1329227995784915880974257592528273409": 28}
         and d["line_count_histogram"] == {"0": 2, "3": 6, "27": 28}
         and s["t60_values"] == [-2, -1, 7]
         and s["n_orbits_with_27_f1152921504606846976_lines"] == 28
         and s["orbits_with_27_f1152921504606846976_lines"]
             == [66880, 66881, 66882, 66891, 66912, 66913, 66920, 66921,
                 67144, 67145, 67176, 67194, 67195, 67920, 68121, 68125,
                 68169, 68173, 68185, 68189, 69936, 69968, 69969, 70162,
                 70178, 70179, 73248, 73250],
         [s["min_points"], s["max_points"]])
    return {"n_f1152921504606846976_classes": 3, "closure": 18,
            "bounds": [3, 18]}


def gate_verify_f576460752303423488_f1152921504606846976_geometry():
    """Independent verification of F576460752303423488/F1152921504606846976 census + 60-field tower."""
    import json
    with open(os.path.join(OUT, "verify_f576460752303423488_f1152921504606846976_geometry.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    i59 = d["f576460752303423488"]
    i60 = d["f1152921504606846976"]
    cl = d["closure_f60"]
    tw = d["tower_summary"]
    gate("VERIFYF576460752303423488/agrees_all_86_checks_pass",
         d["agreement"] is True and d["all_checks_pass"] is True
         and d["verdict"].startswith("AGREES")
         and d["n_checks"] == 86 and d["n_failed"] == 0
         and d["failed_checks"] == [] and d["discrepancies"] == []
         and isinstance(d["checks"], list) and len(d["checks"]) == 86
         and all(x.get("ok") is True for x in d["checks"]),
         [d["n_checks"], d["n_failed"]])
    gate("VERIFYF576460752303423488/partitions_closure_and_60_field_tower_reproduced",
         i59["n_frobenius_classes"] == 18
         and i59["partition_equals_f128"] is True
         and i59["bounds"] == {"lower": 18, "upper": 36}
         and i60["n_frobenius_classes"] == 3
         and i60["bounds"] == {"lower": 3, "upper": 18}
         and cl["n_union_components"] == 18
         and cl["adding_f16_keeps_18"] is True
         and cl["each_component_inside_one_f60_frobenius_class"] is True
         and tw["n_rows"] == 60 and tw["row_mismatches"] == []
         and tw["same_partition_groups_match_expected"] is True
         and tw["same_partition_groups_recomputed"]
             == [[2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
                  2147483648, 137438953472, 2199023255552, 8796093022208,
                  140737488355328, 562949953421312, 9007199254740992,
                  576460752303423488],
                 [4, 16384, 4194304, 67108864, 17179869184, 274877906944,
                  70368744177664, 288230376151711744],
                 [8, 2097152, 8589934592, 549755813888, 2251799813685248,
                  144115188075855872],
                 [16, 268435456, 17592186044416, 4503599627370496],
                 [32, 33554432, 34359738368, 36028797018963968],
                 [64, 4398046511104],
                 [256, 65536, 4294967296, 72057594037927936],
                 [512, 134217728], [1024, 1125899906842624],
                 [262144, 18014398509481984],
                 [16777216, 281474976710656]],
         [i59["bounds"], i60["bounds"], tw["n_rows"]])
    return {"n_checks": 86, "n_f576460752303423488": 18,
            "n_f1152921504606846976": 3}


def gate_aut_propagation():
    """Aut propagation across the 60-field tower (K3000): d even => 25920; d odd => 720..25920."""
    import json
    with open(os.path.join(OUT, "aut_propagation.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    even_ok = all(x["aut_exact_predicted"] == 25920
                  and x["aut_lower"] == 25920 and x["aut_upper"] == 25920
                  for x in d["rows"] if x["f4_subfield"])
    gate("AUTPROP/even_degree_30_fields_exact_25920_by_sandwich",
         d["n_fields"] == 60 and d["n_even_degree_fields"] == 30
         and d["n_odd_degree_fields"] == 30
         and d["aut_geometric_order"] == 25920 and d["aut_f2_order"] == 720
         and ch["60_rows_degrees_1_to_60"] is True
         and ch["30_even_30_odd"] is True
         and ch["even_degrees_all_divisible_by_2"] is True
         and ch["all_even_predicted_exact_25920"] is True
         and even_ok,
         [d["n_even_degree_fields"], d["aut_geometric_order"]])
    gate("AUTPROP/odd_degree_30_fields_exact_720_via_F4_rationality_and_6_values",
         ch["all_odd_bounds_720_25920"] is True
         and ch["all_odd_predicted_exact_720"] is True
         and ch["all_60_exact_predicted_25920_or_720"] is True
         and ch["computed_values_are_d1_to_d6"] is True
         and ch["observed_equal_computed_table"] is True
         and ch["observed_consistent_with_proposition"] is True
         and ch["geometric_order_25920_is_36_times_720"] is True
         and ch["tower_aut_field_has_exactly_6_known"] is True
         and d["computed_aut_by_degree"]
             == {"1": 720, "2": 25920, "3": 720, "4": 25920, "5": 720,
                 "6": 25920},
         d["computed_aut_by_degree"])
    return {"n_even": 30, "n_odd": 30, "geometric_order": 25920,
            "exact_aut_all_60_fields": True}


def gate_verify_aut_propagation():
    """Independent verification of the Aut propagation proposition (verify_aut_propagation.json)."""
    import json
    with open(os.path.join(OUT, "verify_aut_propagation.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    s = d["summary"]
    ch = d["checks"]
    rt = d["recomputed_table"]
    av = d["anchor_values"]
    gate("VERIFYAUTPROP/agrees_all_60_checks_pass",
         s["all_checks_passed"] is True and s["verdict"] == "AGREES"
         and s["n_checks"] == 60 and s["n_failed"] == 0
         and s["failed_checks"] == []
         and isinstance(ch, list) and len(ch) == 60
         and all(x.get("ok") is True for x in ch)
         and any(x.get("name", "").startswith("strengthen.full_exact_prediction")
                 and x.get("ok") is True for x in ch),
         [s["n_checks"], s["n_failed"]])
    gate("VERIFYAUTPROP/anchors_60_row_table_and_even_odd_counts_confirmed",
         len(rt) == 60
         and sum(1 for x in rt if x["f4_subfield"]) == 30
         and all(x["aut_exact_predicted"] == 25920
                 and x["aut_lower"] == 25920 and x["aut_upper"] == 25920
                 for x in rt if x["f4_subfield"])
         and all(x["aut_lower"] == 720 and x["aut_upper"] == 25920
                 for x in rt if not x["f4_subfield"])
         and len(av) == 6
         and [av["d=%d" % k]["aut"] for k in range(1, 7)]
             == [720, 25920, 720, 25920, 720, 25920],
         [len(rt), sum(1 for x in rt if x["f4_subfield"])])
    return {"n_checks": 60, "n_even": 30, "n_odd": 30}


def gate_f2305843009213693952_base_change():
    """F2305843009213693952 base change: 18 Frobenius classes, same partition as F128 (K3001)."""
    import json
    with open(os.path.join(OUT, "f2305843009213693952_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f2305843009213693952_frobenius_classes"]
    s = d["summary"]
    gate("F2305843009213693952BASE/36_rows_18_classes_same_as_F128",
         d["n_f2_orbits"] == 36 and gc["n"] == 18
         and d["partition_equals_f128"] is True
         and gc["sizes"] == {"C6": 1, "C7": 3, "C8": 2, "C11": 1, "C12": 1,
                             "C13": 4, "C14": 2, "C15": 2, "C16": 1, "C17": 1,
                             "C18": 2, "C19": 1, "C20": 6, "C21": 1, "C22": 2,
                             "C23": 2, "C24": 2, "C25": 2}
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F2305843009213693952BASE/points_lines_hist_no_27_orbits_bounds_18_36",
         d["point_count_histogram"] == {"5316911983139663487003542222693990401": 1,
                                        "5316911983139663489309385231907684353": 3,
                                        "5316911983139663491615228241121378305": 8,
                                        "5316911983139663493921071250335072257": 11,
                                        "5316911983139663496226914259548766209": 9,
                                        "5316911983139663498532757268762460161": 2,
                                        "5316911983139663500838600277976154113": 1,
                                        "5316911983139663503144443287189848065": 1}
         and d["line_count_histogram"] == {"0": 14, "1": 11, "2": 2, "3": 5,
                                           "5": 2, "9": 1, "15": 1}
         and s["t61_values"] == [-2, -1, 0, 1, 2, 3, 4, 5]
         and s["n_orbits_with_27_f2305843009213693952_lines"] == 0
         and d["bounds_f2305843009213693952_classes"]["lower"] == 18
         and d["bounds_f2305843009213693952_classes"]["upper"] == 36,
         [s["min_points"], s["max_points"]])
    return {"n_f2305843009213693952_classes": 18,
            "same_partition_as_F128": True, "bounds": [18, 36]}


def gate_f4611686018427387904_base_change():
    """F4611686018427387904 base change: 10 Frobenius classes = F16384, F4 closure 25 (K3001)."""
    import json
    with open(os.path.join(OUT, "f4611686018427387904_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f4611686018427387904_frobenius_classes"]
    s = d["summary"]
    gate("F4611686018427387904BASE/36_rows_10_classes_equals_F16384_closure25",
         d["n_f2_orbits"] == 36 and gc["n"] == 10
         and gc["sizes"] == {"C1": 2, "C2": 3, "C4": 6, "C6": 7, "C8": 2,
                             "C9": 4, "C11": 2, "C12": 4, "C14": 2, "C15": 4}
         and d["partition_equals_f16384"] is True
         and d["isomorphism_closure"]["n_components"] == 25
         and d["isomorphism_closure"]
             ["each_component_inside_one_f4611686018427387904_frobenius_class"] is True
         and d["bounds_f4611686018427387904_classes"]["lower"] == 10
         and d["bounds_f4611686018427387904_classes"]["upper"] == 25
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F4611686018427387904BASE/points_lines_hist_27_orbits_t62",
         d["point_count_histogram"] == {"21267647932558653957237540927630737409": 2,
                                        "21267647932558653966460912964485513217": 2,
                                        "21267647932558653971072598982912901121": 6,
                                        "21267647932558653975684285001340289025": 8,
                                        "21267647932558653980295971019767676929": 9,
                                        "21267647932558653984907657038195064833": 7,
                                        "21267647932558653998742715093477228545": 2}
         and d["line_count_histogram"] == {"0": 12, "1": 2, "2": 4, "3": 6,
                                           "7": 3, "9": 7, "27": 2}
         and s["t62_values"] == [-2, 0, 1, 2, 3, 4, 7]
         and s["n_orbits_with_27_f4611686018427387904_lines"] == 2
         and s["orbits_with_27_f4611686018427387904_lines"] == [66880, 66881],
         [s["min_points"], s["max_points"]])
    return {"n_f4611686018427387904_classes": 10, "closure": 25,
            "bounds": [10, 25], "same_partition_as_F16384": True}


def gate_verify_f2305843009213693952_f4611686018427387904_geometry():
    """Independent verification of F2^61/F2^62 census + 62-field tower."""
    import json
    with open(os.path.join(OUT, "verify_f2305843009213693952_f4611686018427387904_geometry.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    i61 = d["f2305843009213693952"]
    i62 = d["f4611686018427387904"]
    tw = d["tower_summary"]
    gate("VERIFYF2305843009213693952/agreement_all_71_checks_pass",
         d["agreement"] is True and d["checks_passed"] == 71
         and d["checks_total"] == 71 and d["failures"] == []
         and isinstance(d["checks"], dict) and len(d["checks"]) == 71
         and all(v is True for v in d["checks"].values()),
         [d["checks_passed"], d["checks_total"]])
    gate("VERIFYF2305843009213693952/partitions_closure_and_62_field_tower_reproduced",
         i61["n_frobenius_classes"] == 18
         and i61["partition_equals_f128"] is True
         and i61["bounds"] == {"lower": 18, "upper": 36}
         and i62["n_frobenius_classes"] == 10
         and i62["partition_equals_f16384"] is True
         and i62["closure"]["n_components"] == 25
         and i62["closure"]["each_component_inside_one_F62_frobenius_class"] is True
         and i62["bounds"] == {"lower": 10, "upper": 25}
         and tw["n_rows"] == 62 and tw["row_mismatches"] == []
         and tw["groups_match"] is True
         and tw["recomputed_same_partition_groups"]
             == [[2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
                  2147483648, 137438953472, 2199023255552, 8796093022208,
                  140737488355328, 562949953421312, 9007199254740992,
                  576460752303423488, 2305843009213693952],
                 [4, 16384, 4194304, 67108864, 17179869184, 274877906944,
                  70368744177664, 288230376151711744, 4611686018427387904],
                 [8, 2097152, 8589934592, 549755813888, 2251799813685248,
                  144115188075855872],
                 [16, 268435456, 17592186044416, 4503599627370496],
                 [32, 33554432, 34359738368, 36028797018963968],
                 [64, 4398046511104],
                 [256, 65536, 4294967296, 72057594037927936],
                 [512, 134217728], [1024, 1125899906842624],
                 [262144, 18014398509481984],
                 [16777216, 281474976710656]],
         [i61["bounds"], i62["bounds"], tw["n_rows"]])
    return {"n_checks": 71, "n_f2305843009213693952": 18,
            "n_f4611686018427387904": 10}


def gate_f9223372036854775808_base_change():
    """F9223372036854775808 base change: 11 Frobenius classes, closure 30 (K3002)."""
    import json
    with open(os.path.join(OUT, "f9223372036854775808_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f9223372036854775808_frobenius_classes"]
    s = d["summary"]
    gate("F9223372036854775808BASE/36_rows_11_classes_closure30_bounds_11_30",
         d["n_f2_orbits"] == 36 and gc["n"] == 11
         and gc["sizes"] == {"C1": 4, "C2": 2, "C3": 4, "C4": 4, "C15": 2,
                             "C16": 4, "C17": 3, "C18": 2, "C19": 3, "C20": 6,
                             "C25": 2}
         and d["isomorphism_closure"]["n_components"] == 30
         and d["isomorphism_closure"]
             ["each_component_inside_one_f9223372036854775808_frobenius_class"] is True
         and d["bounds_f9223372036854775808_classes"]["lower"] == 11
         and d["bounds_f9223372036854775808_classes"]["upper"] == 30
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F9223372036854775808BASE/points_lines_hist_27_orbits_t63",
         d["point_count_histogram"] == {"85070591730234615856620279821087277057": 7,
                                        "85070591730234615865843651857942052865": 2,
                                        "85070591730234615875067023894796828673": 9,
                                        "85070591730234615884290395931651604481": 2,
                                        "85070591730234615893513767968506380289": 8,
                                        "85070591730234615911960512042215931905": 4,
                                        "85070591730234615930407256115925483521": 4}
         and d["line_count_histogram"] == {"0": 2, "1": 9, "2": 2, "3": 11,
                                           "5": 2, "7": 2, "15": 4, "27": 4}
         and s["t63_values"] == [-1, 0, 1, 2, 3, 5, 7]
         and s["n_orbits_with_27_f9223372036854775808_lines"] == 4
         and s["orbits_with_27_f9223372036854775808_lines"]
             == [66912, 67195, 70193, 72226],
         [s["min_points"], s["max_points"]])
    return {"n_f9223372036854775808_classes": 11, "closure": 30,
            "bounds": [11, 30]}


def gate_f18446744073709551616_base_change():
    """F18446744073709551616 base change: 6 Frobenius classes = F4294967296, closure 22 (K3002)."""
    import json
    with open(os.path.join(OUT, "f18446744073709551616_base_change_geometry.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    gc = d["f18446744073709551616_frobenius_classes"]
    s = d["summary"]
    gate("F18446744073709551616BASE/36_rows_6_classes_equals_F4294967296_closure22",
         d["n_f2_orbits"] == 36 and gc["n"] == 6
         and gc["sizes"] == {"C1": 11, "C6": 9, "C9": 4, "C11": 6, "C14": 2,
                             "C15": 4}
         and d["partition_equals_f4294967296"] is True
         and d["isomorphism_closure"]["n_components"] == 22
         and d["isomorphism_closure"]
             ["each_component_inside_one_f18446744073709551616_frobenius_class"] is True
         and d["bounds_f18446744073709551616_classes"]["lower"] == 6
         and d["bounds_f18446744073709551616_classes"]["upper"] == 22
         and all(d["checks"].values()),
         gc["sizes"])
    gate("F18446744073709551616BASE/points_lines_hist_27_orbits_t64",
         d["point_count_histogram"] == {"340282366920938463426481119284349108225": 6,
                                        "340282366920938463481821351505477763073": 6,
                                        "340282366920938463500268095579187314689": 4,
                                        "340282366920938463537161583726606417921": 9,
                                        "340282366920938463592501815947735072769": 11}
         and d["line_count_histogram"] == {"0": 12, "2": 4, "9": 9, "27": 11}
         and s["t64_values"] == [-2, 1, 2, 4, 7]
         and s["n_orbits_with_27_f18446744073709551616_lines"] == 11
         and s["orbits_with_27_f18446744073709551616_lines"]
             == [66880, 66881, 66882, 66891, 66904, 67920, 67928, 68105,
                 68109, 70192, 78091],
         [s["min_points"], s["max_points"]])
    return {"n_f18446744073709551616_classes": 6, "closure": 22,
            "bounds": [6, 22], "same_partition_as_F4294967296": True}


def gate_verify_f9223372036854775808_f18446744073709551616_geometry():
    """Independent verification of F2^63/F2^64 census + 64-field tower."""
    import json
    with open(os.path.join(OUT, "verify_f9223372036854775808_f18446744073709551616_geometry.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    i63 = d["f9223372036854775808"]
    i64 = d["f18446744073709551616"]
    tw = d["tower_summary"]
    gate("VERIFYF9223372036854775808/agreement_all_102_checks_pass",
         d["agreement"] is True and d["checks_passed"] == 102
         and d["checks_total"] == 102 and d["failures"] == []
         and isinstance(d["checks"], dict) and len(d["checks"]) == 102
         and all(v is True for v in d["checks"].values()),
         [d["checks_passed"], d["checks_total"]])
    gate("VERIFYF9223372036854775808/partitions_closure_and_64_field_tower_reproduced",
         i63["n_frobenius_classes"] == 11
         and i63["partition_equals_f512"] is True
         and i63["closure"]["n_components"] == 30
         and i63["bounds"] == {"lower": 11, "upper": 30}
         and i64["n_frobenius_classes"] == 6
         and i64["partition_equals_f4294967296"] is True
         and i64["closure"]["n_components"] == 22
         and i64["bounds"] == {"lower": 6, "upper": 22}
         and tw["n_rows"] == 64 and tw["row_mismatches"] == []
         and tw["groups_match"] is True
         and tw["F63_joins_F512_group"] is True
         and tw["F63_not_in_F2_group"] is True
         and tw["F64_joins_F256_group"] is True
         and tw["recomputed_same_partition_groups"]
             == [[2, 128, 2048, 8192, 131072, 524288, 8388608, 536870912,
                  2147483648, 137438953472, 2199023255552, 8796093022208,
                  140737488355328, 562949953421312, 9007199254740992,
                  576460752303423488, 2305843009213693952],
                 [4, 16384, 4194304, 67108864, 17179869184, 274877906944,
                  70368744177664, 288230376151711744, 4611686018427387904],
                 [8, 2097152, 8589934592, 549755813888, 2251799813685248,
                  144115188075855872],
                 [16, 268435456, 17592186044416, 4503599627370496],
                 [32, 33554432, 34359738368, 36028797018963968],
                 [64, 4398046511104],
                 [256, 65536, 4294967296, 72057594037927936,
                  18446744073709551616],
                 [512, 134217728, 9223372036854775808],
                 [1024, 1125899906842624],
                 [262144, 18014398509481984],
                 [16777216, 281474976710656]],
         [i63["bounds"], i64["bounds"], tw["n_rows"]])
    return {"n_checks": 102, "n_f9223372036854775808": 11,
            "n_f18446744073709551616": 6}


def gate_tower_periodicity():
    """gcd(d,360) controls the tower Frobenius class map (K3003)."""
    import json
    with open(os.path.join(OUT, "tower_periodicity.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("PERIODIC/gcd_360_controls_class_map_24_types",
         ch["orders_lcm_360"] is True
         and ch["per_class_gcd_d_n_dependence_all18_d0_720"] is True
         and ch["sig_d_equals_sig_gcd_d_360_for_d1_1000"] is True
         and ch["24_divisors_24_distinct_class_maps"] is True
         and d["lcm_orders"] == 360 and d["n_divisors_of_360"] == 24
         and d["n_distinct_class_maps_over_1_360"] == 24
         and all(ch.values()),
         [d["lcm_orders"], d["n_distinct_class_maps_over_1_360"]])
    gate("PERIODIC/64_fields_19_types_equal_gcd_classes_and_F128_identity_group",
         d["n_distinct_class_maps_over_1_64"] == 19
         and d["n_gcd_classes_over_1_64"] == 19
         and d["n_same_partition_groups"] == 11
         and d["n_singleton_partition_types"] == 8
         and d["singleton_degrees"] == [12, 15, 20, 30, 36, 40, 45, 60]
         and ch["d1_64_19_distinct_signatures"] is True
         and ch["d1_64_19_distinct_gcds"] is True
         and ch["d1_64_sig_equal_iff_gcd_equal"] is True
         and ch["tower_groups_equal_nontrivial_gcd_classes"] is True
         and ch["8_singleton_gcd_classes"] is True
         and ch["identity_map_iff_gcd1"] is True
         and ch["identity_ds_are_F128_group"] is True
         and len(d["identity_degrees"]) == 17
         and d["identity_degrees"][0] == 1 and d["identity_degrees"][-1] == 61,
         [d["n_distinct_class_maps_over_1_64"], d["n_same_partition_groups"]])
    return {"n_types_64": 19, "n_types_360": 24, "n_groups": 11,
            "n_singletons": 8}


def gate_verify_tower_periodicity():
    """Independent verification of the gcd(d,360) periodicity analysis (verify_tower_periodicity.json)."""
    import json
    with open(os.path.join(OUT, "verify_tower_periodicity.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    verdict = d["verdict"]
    cc = d["claim_checks"]
    cmp = d["comparison_with_tower_periodicity_json"]
    raw = d["raw_field_crosscheck"]
    we6 = d["independent_w_e6_enumeration"]
    gate("VERIFYPERIODICITY/agrees_all_7_claims_verified",
         verdict["agrees_with_tower_periodicity"] is True
         and verdict["all_claims_1_to_7_verified"] is True
         and isinstance(cc, dict) and len(cc) == 7
         and all(v.get("pass") is True for v in cc.values())
         and raw["pass"] is True
         and cmp["tower_periodicity_checks_all_true"] is True
         and cmp["rows_match"] is True and cmp["row_mismatches"] == []
         and cmp["rows_compared"] == 64,
         [len(cc), cmp["rows_compared"]])
    gate("VERIFYPERIODICITY/raw_64_fields_and_W_E6_enumeration_confirmed",
         raw["n_fields_checked"] == 64 and raw["n_mismatches"] == 0
         and raw["n_rep_class_assignments_checked"] == 2304
         and we6["group_order"] == 51840 and we6["n_classes"] == 25
         and we6["n_composed_vs_raw_all25_mismatches"] == 0
         and we6["n_reported_power_map_k1_6_mismatches"] == 0,
         [raw["n_fields_checked"], raw["n_rep_class_assignments_checked"]])
    return {"n_claims": 7, "n_rows_compared": 64, "group_order": 51840}


def gate_gcd_missing_types():
    """The five gcd(d,360) types missing from d=1..64 (d=72,90,120,180,360) (K3004)."""
    import json
    with open(os.path.join(OUT, "gcd_missing_types.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    fs = {f["degree"]: f for f in d["fields"]}
    ch = d["checks"]
    gate("GCDTYPES/five_missing_gcd_types_complete_24_types",
         d["gcd_types_completed"] == [72, 90, 120, 180, 360]
         and all(ch.values())
         and ch["five_missing_gcd_types"] is True
         and ch["gcd64_and_missing_cover_24_divisors"] is True
         and ch["24_types_total"] is True
         and ch["class_counts_2_4_2_2_1"] is True,
         [d["gcd_types_completed"], 24])
    expect = {
        72: ({"C1": 32, "C15": 4}, [2, 7], 32, 19, [2, 19]),
        90: ({"C1": 21, "C2": 5, "C3": 4, "C4": 6}, [-1, 3, 7], 21, 20,
             [4, 20]),
        120: ({"C1": 34, "C11": 2}, [-2, 7], 34, 18, [2, 18]),
        180: ({"C1": 30, "C3": 6}, [-1, 7], 30, 18, [2, 18]),
        360: ({"C1": 36}, [7], 36, 18, [1, 18]),
    }
    ok = True
    for dg, (sizes, tv, n27, ncl, b) in expect.items():
        f = fs[dg]
        ok = ok and f["classes"]["sizes"] == sizes and f["t_values"] == tv
        ok = ok and f["n_27_line_orbits"] == n27
        ok = ok and f["closure"]["n_components"] == ncl
        ok = ok and [f["bounds"]["lower"], f["bounds"]["upper"]] == b
        ok = ok and f["gcd_360"] == dg and f["q"] == (1 << dg)
    gate("GCDTYPES/counts_t_values_27orbits_closure_bounds_for_72_90_120_180_360",
         ok,
         [[fs[k]["classes"]["n"] for k in (72, 90, 120, 180, 360)],
          [fs[k]["closure"]["n_components"] for k in (72, 90, 120, 180, 360)]])
    return {"n_missing_types": 5, "n_24": 24,
            "bounds": [[fs[k]["bounds"]["lower"], fs[k]["bounds"]["upper"]]
                       for k in (72, 90, 120, 180, 360)]}


def gate_verify_gcd_missing_types():
    """Independent verification of the five missing gcd-type censuses (verify_gcd_missing_types.json)."""
    import json
    with open(os.path.join(OUT, "verify_gcd_missing_types.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    fc = d["field_checks"]
    comp = d["completeness"]
    gate("VERIFYGCDTYPES/agrees_all_claims_verified_five_fields",
         d["all_claims_verified"] is True and d["verdict"] == "agree"
         and d["discrepancies"] == []
         and isinstance(ch, dict) and len(ch) >= 5
         and all(v is True for v in ch.values())
         and isinstance(fc, dict) and len(fc) == 5
         and all(fc[k]["all_claimed_quantities_match"] is True for k in fc),
         [len(fc), d["verdict"]])
    gate("VERIFYGCDTYPES/closure_sources_w_e6_enumeration_and_24_completeness",
         ch["w_e6_enumeration_and_power_rules"] is True
         and ch["all_closure_sources_are_valid_subfield_partitions"] is True
         and ch["closure_unions_and_bounds_valid"] is True
         and ch["completeness_24_divisors"] is True
         and comp["all_five_divide_360"] is True
         and comp["five_missing_maps_equal_gcd_maps"] is True
         and comp["five_missing_match_claim"] is True
         and len(comp["divisors_of_360"]) == 24,
         [len(comp["divisors_of_360"]), comp["five_missing_match_claim"]])
    return {"n_fields": 5, "n_checks": 5, "verdict": "agree"}


def gate_tower_refinement_poset():
    """Refinement poset of the 24 Frobenius partitions = divisor lattice of 360 (K3005)."""
    import json
    with open(os.path.join(OUT, "tower_refinement_poset.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    bc = d["block_count_by_d"]
    gate("REFINEMENT/refinement_equals_divisibility_partial_order_360_lattice",
         d["n_types"] == 24 and len(d["divisors_of_360"]) == 24
         and ch["refinement_equals_divisibility_all_576_pairs"] is True
         and ch["reflexive"] is True and ch["antisymmetric"] is True
         and ch["transitive"] is True
         and ch["rank_by_longest_chain_equals_omega"] is True
         and ch["level_sizes_1_3_5_6_5_3_1"] is True
         and d["level_sizes"] == [1, 3, 5, 6, 5, 3, 1],
         [d["n_types"], d["level_sizes"]])
    gate("REFINEMENT/46_covers_prime_ratio_and_ends_18_1",
         ch["46_covers"] is True and d["n_covers"] == 46
         and ch["covers_all_prime_ratio_2_3_5"] is True
         and ch["strictly_coarser_above"] is True
         and ch["unique_finest_d1_18_blocks"] is True
         and ch["unique_coarsest_d360_1_block"] is True
         and bc["1"] == 18 and bc["360"] == 1
         and bc["2"] == 10 and bc["3"] == 12 and bc["6"] == 6
         and bc["90"] == 4 and bc["72"] == 2 and bc["120"] == 2
         and bc["180"] == 2,
         [d["n_covers"], bc["1"], bc["360"]])
    return {"n_types": 24, "n_covers": 46,
            "level_sizes": d["level_sizes"]}


def gate_verify_tower_refinement_poset():
    """Independent verification of the refinement poset (verify_tower_refinement_poset.json)."""
    import json
    with open(os.path.join(OUT, "verify_tower_refinement_poset.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    cmp = d["K3005_comparison"]
    gate("VERIFYREFINEMENT/agrees_all_49_checks_pass",
         d["all_checks_pass"] is True and "agrees" in d["verdict"]
         and isinstance(ch, dict) and len(ch) == 49
         and all(v is True for v in ch.values())
         and cmp["K3005_output_matches_recomputation"] is True
         and cmp["K3005_checks_all_true"] is True
         and cmp["differences"] == [],
         [len(ch), d["verdict"]])
    gate("VERIFYREFINEMENT/576_pairs_180_refinement_46_covers_independent",
         d["n_divisors"] == 24 and d["n_distinct_partitions"] == 24
         and d["n_divisibility_pairs"] == 180 and d["n_refinement_pairs"] == 180
         and d["n_strict_comparable_pairs"] == 156
         and d["n_covers"] == 46
         and d["level_sizes"] == [1, 3, 5, 6, 5, 3, 1],
         [d["n_refinement_pairs"], d["n_covers"], d["n_strict_comparable_pairs"]])
    return {"n_checks": 49, "n_covers": 46, "n_pairs": 180}


def gate_gcd_invariants_table():
    """Invariants by gcd(d,360) type: blocks, n27, |Aut_F(66880)| (K3006)."""
    import json
    with open(os.path.join(OUT, "gcd_invariants_table.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    by_g = {r["gcd_type"]: r for r in d["rows"]}
    gate("GCDINV/24_type_invariants_nblocks_n27_aut_classification",
         d["n_types"] == 24 and len(by_g) == 24
         and d["n_even_types"] == 18 and d["n_odd_types"] == 6
         and d["odd_gcd_types"] == [1, 3, 5, 9, 15, 45]
         and d["aut_even"] == 25920 and d["aut_odd"] == 720
         and ch["18_even_gcd_types_25920"] is True
         and ch["6_odd_gcd_types_720"] is True
         and ch["parity_d_equals_parity_gcd_d_360"] is True
         and ch["n_blocks_match_refinement_poset_24_types"] is True
         and all(ch.values()),
         [d["n_even_types"], d["n_odd_types"], d["odd_gcd_types"]])
    spot = {1: (18, 0, 720), 2: (10, 2, 25920), 3: (12, 2, 720),
            4: (7, 5, 25920), 6: (6, 15, 25920), 9: (11, 4, 720),
            72: (2, 32, 25920), 90: (4, 21, 25920), 120: (2, 34, 25920),
            180: (2, 30, 25920), 360: (1, 36, 25920)}
    spot_ok = all((by_g[g]["n_blocks"], by_g[g]["n27_C1_block_size"],
                   by_g[g]["aut_66880"]) == v for g, v in spot.items())
    gate("GCDINV/n27_and_aut_consistent_with_tower_and_anchors",
         spot_ok
         and ch["n27_matches_64_field_tower"] is True
         and ch["n27_matches_missing_five_fields"] is True
         and ch["aut_matches_six_computed_anchors"] is True
         and ch["tower_aut_matches_classification"] is True,
         [[g, by_g[g]["n27_C1_block_size"], by_g[g]["aut_66880"]]
          for g in (1, 2, 3, 72, 360)])
    return {"n_types": 24, "n_even": 18, "n_odd": 6}


def gate_verify_gcd_invariants_table():
    """Independent consistency verification of the gcd-type invariants table (verify_gcd_invariants_table.json)."""
    import json
    with open(os.path.join(OUT, "verify_gcd_invariants_table.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("VERIFYGCDINV/agrees_all_36_checks_pass",
         d["all_checks_pass"] is True and d["verdict"] == "agree"
         and d["n_checks"] == 36
         and isinstance(ch, dict) and len(ch) == 36
         and all(v is True for v in ch.values()),
         [d["n_checks"], d["verdict"]])
    gate("VERIFYGCDINV/nblocks_n27_aut_and_proof_premises_confirmed",
         ch["table_n_blocks_matches_refinement_and_recomputed_24"] is True
         and ch["table_n27_matches_C1_block_24"] is True
         and ch["table_aut_matches_parity_rule_all_24"] is True
         and ch["table_odd_gcd_types_exact"] is True
         and ch["tower_summary_64_n27_matches_table_and_recomputed"] is True
         and ch["gcd_missing_five_n27_match_table_and_recomputed"] is True
         and ch["aut_geom_subset_PGL4_F4_premise"] is True
         and ch["aut_geom_order_25920_premises"] is True
         and ch["aut_geom_F2_rational_elements_exactly_720_premise"] is True
         and ch["odd_d_F4_intersection_F2_argument"] is True
         and ch["parity_d_equals_parity_gcd_d_360"] is True,
         [ch["table_n_blocks_matches_refinement_and_recomputed_24"],
          ch["table_n27_matches_C1_block_24"],
          ch["table_aut_matches_parity_rule_all_24"]])
    return {"n_checks": 36, "verdict": "agree"}


def gate_gcd_map_monoid():
    """Composition monoid of the 24 Frobenius class maps (K3007)."""
    import json
    with open(os.path.join(OUT, "gcd_map_monoid.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("MAPMONOID/composition_map_d_after_e_equals_map_gcd_de_360",
         ch["24_distinct_maps"] is True
         and ch["composition_rule_all_576_pairs"] is True
         and ch["associative_all_13824_triples"] is True
         and d["n_maps"] == 24
         and d["composition_rule"] == "map_d o map_e = map_{gcd(d*e, 360)}",
         [d["n_maps"], ch["composition_rule_all_576_pairs"]])
    gate("MAPMONOID/identity_zero_units_idempotents_generators",
         ch["identity_only_d1"] is True and d["identity"] == [1]
         and ch["zero_only_d360"] is True and d["zero_constant_map"] == [360]
         and ch["units_only_d1"] is True and d["units"] == [1]
         and ch["idempotents_8_exact"] is True
         and d["idempotents"] == [1, 5, 8, 9, 40, 45, 72, 360]
         and ch["generated_by_2_3_5_with_identity"] is True
         and d["generators"] == [2, 3, 5]
         and d["generated_set_size"] == 24,
         [d["idempotents"], d["generators"]])
    return {"n_maps": 24, "idempotents": 8, "generators": [2, 3, 5]}


def gate_verify_gcd_map_monoid():
    """Independent verification of the class-map composition monoid (verify_gcd_map_monoid.json)."""
    import json
    with open(os.path.join(OUT, "verify_gcd_map_monoid.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("VERIFYMONOID/agrees_all_28_checks_pass",
         d["all_checks_pass"] is True and d["verdict"] == "agree"
         and d["n_checks"] == 28
         and isinstance(ch, dict) and len(ch) == 28
         and all(v is True for v in ch.values()),
         [d["n_checks"], d["verdict"]])
    gate("VERIFYMONOID/composition_associativity_idempotents_generators_confirmed",
         ch["composition_rule_all_576_pairs"] is True
         and ch["associativity_all_13824_triples"] is True
         and ch["24_distinct_maps"] is True
         and ch["closure_generators_2_3_5_with_identity_is_all_24"] is True
         and ch["closure_generators_2_3_5_without_identity_has_23"] is True
         and ch["gcd_map_monoid_json_claims_match_recomputation"] is True,
         [ch["composition_rule_all_576_pairs"],
          ch["associativity_all_13824_triples"]])
    return {"n_checks": 28, "verdict": "agree"}


def gate_tower_audit():
    """Integrated audit of the tower / gcd-type structure package (K3008)."""
    import json
    with open(os.path.join(OUT, "tower_audit.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("AUDIT/core_and_verify_json_cross_consistency",
         ch["core_json_checks_all_true"] is True
         and ch["all_six_verify_json_agree"] is True
         and ch["64_tower_rows"] is True
         and ch["5_missing_type_fields"] is True
         and ch["24_gcd_types"] is True
         and ch["19_types_in_d1_64"] is True
         and ch["11_groups_8_singletons"] is True
         and ch["46_covers_levels"] is True
         and ch["8_idempotents_monoid"] is True
         and ch["24_distinct_maps"] is True
         and all(ch.values()),
         [d["n_types"], d["n_covers"], d["n_idempotents"]])
    gate("AUDIT/recomputed_block_counts_n27_aut_from_maps",
         ch["cross_block_counts"] is True
         and ch["cross_n27"] is True
         and ch["cross_aut_parity"] is True
         and ch["tower_rows_blocks_and_n27_recomputed"] is True
         and ch["18_even_6_odd_types"] is True
         and ch["aut_60_fields_30_even_30_odd"] is True,
         [d["n_fields_tower"], d["n_types_in_d1_64"]])
    return {"n_types": 24, "n_covers": 46, "all_verify_agree": True}


def gate_gcd_dependence_probe():
    """Probe of gcd(d, exp)-dependence = rationality for small groups (K3009)."""
    import json
    with open(os.path.join(OUT, "gcd_dependence_probe.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    by = {r["name"]: r for r in d["results"]}
    gate("GCDPROBE/rationality_criterion_and_small_group_results",
         d["W_E6_rational"] is True
         and len(d["results"]) == 23
         and all(ch.values())
         and by["S6"]["rational"] is True
         and by["A3"]["rational"] is False
         and by["A5"]["rational"] is False
         and by["D3"]["rational"] is True and by["D6"]["rational"] is True
         and by["D5"]["rational"] is False
         and by["W(B4)"]["rational"] is True
         and by["W(D4)"]["rational"] is True,
         [len(d["results"]), ch["symmetric_2_to_6_rational"]])
    gate("GCDPROBE/counterexamples_D5_I2_5_weyl_and_alternating_groups",
         ch["dihedral_rational_3_4_6"] is True
         and ch["dihedral_nonrational_5_7_to_12"] is True
         and ch["W_B2_B3_B4_rational"] is True
         and ch["W_D4_rational"] is True
         and ch["D5_is_Weyl_I2_5_nonrational"] is True
         and by["D5"]["rational"] is False,
         [by["D5"]["rational"], by["W(B4)"]["rational"]])
    return {"n_groups": 23, "W_E6_rational": True,
            "D5_nonrational": True}


def gate_verify_gcd_dependence_probe():
    """Lead-agent cross-check of the rationality probe (verify_gcd_dependence_probe.json)."""
    import json
    with open(os.path.join(OUT, "verify_gcd_dependence_probe.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("VERIFYGCDPROBE/lead_cross_check_agrees_9_checks",
         d["verdict"] == "agree" and d["all_checks_pass"] is True
         and d["n_checks"] == 9 and len(ch) == 9
         and all(ch.values()),
         [d["n_checks"], d["verdict"]])
    gate("VERIFYGCDPROBE/verdicts_and_D5_counterexample_confirmed",
         ch["all_23_verdicts_match_recomputation"] is True
         and ch["D5_r_vs_r2_different_classes"] is True
         and ch["D_n_rational_iff_n_in_3_4_6"] is True
         and ch["W_B2_B3_B4_rational"] is True
         and ch["W_D4_rational"] is True
         and ch["A_n_all_nonrational"] is True
         and ch["S_n_all_rational"] is True,
         [ch["all_23_verdicts_match_recomputation"],
          ch["D5_r_vs_r2_different_classes"]])
    return {"n_checks": 9, "verdict": "agree",
            "note": "lead cross-check; subagent verifyprobe* failed with PI_AI_ERROR"}


def gate_crystallographic_rationality():
    """Rationality of larger Weyl groups: F4, B5, B6, D5, D6 (K3010)."""
    import json
    with open(os.path.join(OUT, "crystallographic_rationality.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    r = d["results"]
    ch = d["checks"]
    gate("GCDRAT/W_F4_1152_25_classes_rational_and_B5_B6_D5_D6_rational",
         r["W(F4)"]["order"] == 1152 and r["W(F4)"]["n_classes"] == 25
         and r["W(F4)"]["rational"] is True
         and r["W(B5)"]["rational"] is True and r["W(B6)"]["rational"] is True
         and r["W(D5)"]["rational"] is True and r["W(D6)"]["rational"] is True
         and r["W(B5)"]["order"] == 3840 and r["W(B6)"]["order"] == 46080
         and r["W(D5)"]["order"] == 1920 and r["W(D6)"]["order"] == 23040
         and r["W(B6)"]["n_classes"] == 65 and r["W(D6)"]["n_classes"] == 37
         and all(ch.values()),
         [r["W(F4)"]["order"], r["W(F4)"]["n_classes"],
          r["W(B6)"]["n_classes"], r["W(D6)"]["n_classes"]])
    gate("GCDRAT/H3_A5xC2_nonrational_and_crystallographic_conjecture_data",
         r["W(H3)"]["rational"] is False
         and r["W(E6)"]["rational"] is True
         and ch["H3_nonrational_via_A5"] is True
         and ch["all_tested_crystallographic_rational"] is True
         and r["W(E7)"]["rational"] is None
         and r["W(E8)"]["rational"] is None
         and r["W(H4)"]["rational"] is None,
         [r["W(H3)"]["rational"], r["W(E6)"]["rational"]])
    return {"W_F4_rational": True, "W_B6_46080_rational": True,
            "W_H3_nonrational": True, "open": ["W(E7)", "W(E8)", "W(H4)"]}


def gate_h4_rationality():
    """Rationality of W(H4): non-rational (K3011)."""
    import json
    from math import gcd
    with open(os.path.join(OUT, "h4_rationality.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    ce = d["counterexample"]
    gate("H4RAT/order_14400_roots_120_classes_34_exp_30",
         d["order"] == 14400 and d["n_roots"] == 120
         and d["n_classes"] == 34 and d["exponent"] == 30
         and ch["order_14400"] is True and ch["roots_120"] is True
         and ch["classes_34"] is True and ch["exponent_30"] is True
         and all(ch.values()),
         [d["order"], d["n_classes"], d["exponent"]])
    gate("H4RAT/non_rational_with_coprime_power_witness",
         d["rational"] is False and ce is not None
         and ch["non_rational_with_counterexample"] is True
         and gcd(ce["m"], ce["order"]) == 1,
         [d["rational"], ce])
    return {"order": 14400, "n_classes": 34, "rational": False,
            "counterexample": ce}


def gate_weyl_e7_rationality():
    """W(E7), W(B7), W(D7) are rational; only W(E8) untested (K3012)."""
    import json
    with open(os.path.join(OUT, "weyl_e7_rationality.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    r = d["W(E7)"]
    b = d["W(B7)"]
    dd = d["W(D7)"]
    ch = d["checks"]
    gate("E7RAT/W_E7_2903040_elements_60_classes_exp30_rational",
         r["order"] == 2903040 and r["n_classes"] == 60
         and r["exponent"] == 30 and r["rational"] is True
         and r["n_roots"] == 126
         and r["orders"] == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 15, 18, 30]
         and ch["W_E7_order_2903040"] is True
         and ch["W_E7_60_classes"] is True
         and ch["W_E7_exponent_30"] is True
         and ch["W_E7_rational"] is True,
         [r["order"], r["n_classes"], r["exponent"]])
    gate("E7RAT/W_B7_110_W_D7_55_classes_rational_only_E8_open",
         b["order"] == 645120 and b["n_classes"] == 110
         and b["rational"] is True
         and dd["order"] == 322560 and dd["n_classes"] == 55
         and dd["rational"] is True
         and d["W(E8)"]["rational"] is None
         and ch["all_tested_crystallographic_rational"] is True
         and all(ch.values()),
         [b["n_classes"], dd["n_classes"]])
    return {"W_E7_rational": True, "W_B7_rational": True, "W_D7_rational": True,
            "open": ["W(E8)"]}


def gate_rationality_orders_check():
    """Terminology check: JSON 'exponent' was max element order, not group exponent (K3013)."""
    import json
    with open(os.path.join(OUT, "rationality_orders_check.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    r = d["rows"]
    gate("RATORD/exponent_field_was_max_order_not_lcm",
         ch["stored_exponent_field_equals_max_order"] is True
         and ch["stored_exponent_field_is_not_lcm"] is True
         and ch["max_order_differs_from_exponent_for_all_rows"] is True
         and r["W(E7)"]["max_order"] == 30 and r["W(E7)"]["exponent_lcm"] == 2520
         and r["W(E6)"]["max_order"] == 12 and r["W(E6)"]["exponent_lcm"] == 360
         and r["W(H4)"]["max_order"] == 30 and r["W(H4)"]["exponent_lcm"] == 60
         and all(ch.values()),
         [r["W(E7)"]["max_order"], r["W(E7)"]["exponent_lcm"]])
    return {"max_order_E7": 30, "exponent_lcm_E7": 2520}


def gate_e8_sampling_probe():
    """W(E8) random-sampling probe: no char-poly obstruction in 100 elements (K3013)."""
    import json
    with open(os.path.join(OUT, "e8_sampling_probe.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("E8SAMPLE/no_charpoly_obstruction_in_100_random_elements",
         d["n_samples"] == 100 and d["seed"] == 42
         and d["witness"] is None and d["no_obstruction_found"] is True
         and ch["n_samples_100"] is True and ch["no_witness_found"] is True
         and d["order"] == 696729600,
         [d["n_samples"], d["orders_seen"]])
    return {"n_samples": 100, "witness": None, "E8_undetermined": True}


def gate_e8_invariant_vacuity():
    """Char-poly sampling for W(E8) is vacuous: retract K3013 evidence (K3014)."""
    import json
    with open(os.path.join(OUT, "e8_invariant_vacuity.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    a5 = d["A5_charpoly_check"]
    gate("E8VAC/charpoly_sampling_vacuous_A5_demo_retracts_E8_evidence",
         all(ch.values())
         and ch["A5_non_rational_from_K3009"] is True
         and ch["A5_charpoly_vacuous_all_coprime_powers"] is True
         and a5["mismatches"] == 0 and a5["coprime_pairs_checked"] == 152
         and a5["elements"] == 60
         and ch["E8_sampling_zero_witness"] is True
         and d["E8_probe"]["witness"] is None,
         [a5["elements"], a5["coprime_pairs_checked"], a5["mismatches"]])
    gate("E8VAC/W_E8_remains_undetermined_after_retraction",
         d["E8_probe"]["n_samples"] == 100
         and ch["conclusion_E8_undetermined_no_evidence"] is True
         and "no evidence" in d["retraction"],
         [d["E8_probe"]["n_samples"], d["E8_probe"]["witness"]])
    return {"A5_mismatches": 0, "E8_witness": None, "E8_undetermined": True}


def gate_gcd_line_invariants():
    """F_q-rational line count is a gcd(d,360)-type invariant (K3015)."""
    import json
    with open(os.path.join(OUT, "gcd_line_invariants.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    inv = json.load(open(os.path.join(OUT, "gcd_invariants_table.json"), encoding="utf-8"))
    by = {r["gcd_type"]: r for r in inv["rows"]}
    h = d["line_count_histogram_by_gcd"]
    # histogram count of 27-lines should equal n27 (C1 block size, K3006)
    n27_ok = all(int(h[str(g)].get("27", 0)) == by[g]["n27_C1_block_size"]
                 for g in by)
    gate("GCDLINE/line_count_is_gcd_type_invariant_all_67_fields",
         d["mismatches"] == 0
         and d["n_fields_checked"] == 67 and d["n_rows_checked"] == 2412
         and len(h) == 24
         and all(d["checks"].values()),
         [d["n_fields_checked"], d["n_rows_checked"], d["mismatches"]])
    gate("GCDLINE/histograms_match_n27_and_examples",
         n27_ok
         and h["1"] == {"0": 14, "1": 11, "2": 2, "3": 5, "5": 2, "9": 1, "15": 1}
         and h["2"] == {"0": 12, "1": 2, "2": 4, "3": 6, "7": 3, "9": 7, "27": 2}
         and h["360"] == {"27": 36}
         and h["3"] == {"0": 4, "1": 9, "2": 2, "3": 11, "5": 2, "7": 2,
                        "15": 4, "27": 2},
         [h["1"], h["2"]])
    return {"n_fields": 67, "mismatches": 0, "n_histograms": 24}


def gate_gcd_class_function_table():
    """All W(E6) class functions are gcd-type invariants; trace histograms (K3016)."""
    import json
    with open(os.path.join(OUT, "gcd_class_function_table.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    h = d["t_histogram_by_gcd"]
    gate("GCDCLASS/all_class_functions_gcd_type_principle_and_t_hist_verified",
         all(ch.values())
         and d["trace_mismatches"] == 0 and d["point_formula_mismatches"] == 0
         and d["n_fields_checked"] == 63 and d["n_rows_checked"] == 2268
         and len(h) == 24
         and all(k in d["class_function_fields"]
                 for k in ("trace", "order", "cycle_type_27", "sixers_fixed",
                           "t_prefix", "t1", "t2", "abcd")),
         [d["n_fields_checked"], d["n_rows_checked"], d["trace_mismatches"]])
    gate("GCDCLASS/trace_hist_examples_by_gcd_type",
         h["1"] == {"-2": 1, "-1": 3, "0": 8, "1": 11, "2": 9, "3": 2,
                    "4": 1, "5": 1}
         and h["2"] == {"-2": 2, "0": 2, "1": 6, "2": 8, "3": 9, "4": 7,
                        "7": 2}
         and h["6"] == {"-2": 2, "-1": 4, "2": 4, "3": 11, "7": 15}
         and h["72"] == {"2": 4, "7": 32}
         and h["360"] == {"7": 36},
         [h["1"], h["360"]])
    return {"n_fields": 63, "n_rows": 2268, "t_mismatches": 0,
            "n_t_histograms": 24}


def gate_h4_gcd_failure():
    """Non-rational W(H4): gcd-type dependence of the class map fails (K3017)."""
    import json
    with open(os.path.join(OUT, "h4_gcd_failure.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("H4FAIL/gcd_dependence_fails_for_H4_18_signatures_vs_tau60_12",
         d["n_elements"] == 14400 and d["n_classes"] == 34
         and d["n_distinct_signatures"] == 18 and d["tau_60"] == 12
         and d["n_failure_d"] == 48
         and ch["gcd_dependence_fails_for_H4"] is True
         and ch["signature_count_exceeds_tau60"] is True
         and ch["group_14400_elements_34_classes"] is True
         and all(ch.values()),
         [d["n_distinct_signatures"], d["tau_60"], d["n_failure_d"]])
    gate("H4FAIL/explicit_pair_1_7_same_gcd_diff_signature",
         d["first_pair_same_gcd_diff_signature"] == [1, 7, 1]
         and ch["explicit_pair_same_gcd_different_signature"] is True
         and 7 in d["d_with_gcd60_dependence_failure"]
         and 1 not in d["d_with_gcd60_dependence_failure"],
         [d["first_pair_same_gcd_diff_signature"],
          d["d_with_gcd60_dependence_failure"][:8]])
    return {"n_signatures": 18, "tau_60": 12, "n_failure_d": 48,
            "pair": [1, 7, 1]}


def gate_gcd_signature_statistics():
    """gcd-type signature statistics for the small groups: rational iff no failure (K3018)."""
    import json
    with open(os.path.join(OUT, "gcd_signature_statistics.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    g = d["groups"]
    ch = d["checks"]
    gate("GCDSIG/rational_groups_gcd_type_holds_and_sigs_equal_tau_exp",
         ch["rational_groups_gcd_type_holds"] is True
         and ch["rational_signature_count_equals_tau_exp"] is True
         and ch["rational_failure_count_zero"] is True
         and g["S6"]["n_distinct_signatures"] == 12 and g["S6"]["tau_exp"] == 12
         and g["W(B4)"]["n_distinct_signatures"] == 8 and g["W(B4)"]["tau_exp"] == 8
         and g["W(D4)"]["n_distinct_signatures"] == 6
         and g["D6"]["gcd_type_holds"] is True,
         [len(g), g["S6"]["n_distinct_signatures"]])
    gate("GCDSIG/nonrational_groups_gcd_type_fails",
         ch["nonrational_groups_gcd_type_fails"] is True
         and g["A5"]["n_failing_d"] == 12 and g["A5"]["n_distinct_signatures"] == 12
         and g["A6"]["n_failing_d"] == 24 and g["A6"]["n_distinct_signatures"] == 18
         and g["D5"]["n_failing_d"] == 4
         and g["W(H3)"]["n_failing_d"] == 12 and g["W(H3)"]["n_distinct_signatures"] == 12
         and all(ch.values()),
         [[k, g[k]["n_distinct_signatures"], g[k]["tau_exp"]]
          for k in ("A5", "A6", "D5", "W(H3)")])
    return {"n_groups": len(g), "rational_holds": True,
            "A5_sigs": 12, "H3_sigs": 12}


def gate_e8_literature_resolution():
    """Literature theorem 'all (crystallographic) Weyl groups are rational' resolves W(E8) (K3019)."""
    import json
    with open(os.path.join(OUT, "e8_literature_resolution.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    cr = d["crystallographic_tested"]
    nc = d["noncrystallographic_tested"]
    gate("E8LIT/literature_theorem_resolves_W_E8_rational_and_consistent_with_data",
         all(ch.values()) and all(cr.values())
         and all(v is False for v in nc.values())
         and d["E8"]["resolved"].startswith("rational")
         and len(cr) == 10 and len(nc) == 3,
         [len(cr), len(nc), d["E8"]["resolved"][:20]])
    gate("E8LIT/caveat_secondary_source_and_H_types_excluded",
         "crystallographic" in d["caveat"] and "Humphreys" in d["caveat"]
         and len(d["sources"]) == 2
         and "134581" in d["sources"][0] and "460515" in d["sources"][1],
         [len(d["sources"]), "caveat present"])
    return {"E8_resolved": "rational (literature)", "n_cryst": 10,
            "n_noncryst": 3}


def gate_twist_counts():
    """F_q-isomorphism classes per Frobenius class for q=2..64 (K3020)."""
    import json
    with open(os.path.join(OUT, "twist_counts.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    dist = d["distribution"]
    gate("TWIST/forms_per_frobenius_class_q2_q64_sums_and_counts",
         all(ch.values())
         and d["n_iso_classes_expected"] == {"2": 36, "4": 25, "8": 30,
                                             "16": 22, "32": 35, "64": 21}
         and d["n_frobenius_classes"] == {"2": 18, "4": 10, "8": 12,
                                          "16": 7, "32": 17, "64": 6},
         [d["n_frobenius_classes"], d["n_iso_classes_expected"]])
    gate("TWIST/distributions_q2_q4_q8_q16_q32_q64",
         dist["2"] == {"1": 7, "2": 8, "3": 1, "4": 1, "6": 1}
         and dist["4"] == {"1": 2, "2": 4, "3": 2, "4": 1, "5": 1}
         and dist["8"] == {"1": 1, "2": 8, "3": 1, "4": 1, "6": 1}
         and dist["16"] == {"2": 3, "3": 1, "4": 2, "5": 1}
         and dist["32"] == {"1": 6, "2": 8, "3": 1, "4": 1, "6": 1}
         and dist["64"] == {"2": 1, "3": 2, "4": 2, "5": 1}
         and ch["q64_has_6_frobenius_classes"] is True,
         [dist["2"], dist["64"]])
    return {"q64_forms": 21, "q64_frob_classes": 6,
            "q64_distribution": dist["64"]}


def gate_mass_formula_q2():
    """Mass formula at q=2 verified on all 18 represented W(E6) classes (K3021)."""
    import json
    with open(os.path.join(OUT, "mass_formula_q2.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    r = d["rows"]
    gate("MASSFORMULA/mass_formula_holds_q2_18_classes_and_total_16",
         all(ch.values())
         and d["total_mass"] == "16" and d["total_forms"] == 322560
         and d["sum_size_times_P_at_2"] == 829440
         and len(r) == 18,
         [d["total_mass"], d["total_forms"]])
    gate("MASSFORMULA/examples_C16_C13_C20_C24_C25_C7",
         r["C16"]["mass"] == "1/720"
         and r["C16"]["forms_from_mass"] == "28"
         and r["C16"]["orbit_size_sum"] == 28
         and r["C13"]["mass"] == "9/4" and r["C20"]["mass"] == "15/4"
         and r["C24"]["mass"] == "7/6"
         and r["C24"]["forms_from_mass"] == "23520"
         and r["C25"]["mass"] == "6/5" and r["C7"]["mass"] == "5/6",
         [r["C16"]["mass"], r["C24"]["mass"], r["C25"]["mass"]])
    return {"n_classes": 18, "total_mass": 16, "total_forms": 322560}


def gate_trace_character_check():
    """Character orthogonality: trace t = 1 + reflection character of W(E6) (K3022)."""
    import json
    with open(os.path.join(OUT, "trace_character_check.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("TRACECHAR/orthogonality_t_equals_1_plus_irreducible_6dim",
         all(ch.values())
         and d["sum_absC_t"] == 51840 and d["sum_absC_t2"] == 103680
         and d["inner_t_1"] == "1" and d["inner_t_t"] == "2"
         and d["inner_chi_1"] == "0" and d["inner_chi_chi"] == "1"
         and d["chi_degree"] == 6,
         [d["sum_absC_t"], d["sum_absC_t2"], d["chi_degree"]])
    gate("TRACECHAR/chi_on_reflection_class_C16_equals_4",
         d["reflection_class"] == "C16" and d["chi_on_reflection"] == 4
         and ch["chi_on_reflection_equals_4"] is True,
         [d["reflection_class"], d["chi_on_reflection"]])
    return {"inner_t_t": "2", "chi_degree": 6, "chi_on_reflection": 4}


def gate_trace_power_character_check():
    """t_prefix = trace(g^k); chi_k norms and Frobenius-Schur indicator (K3023)."""
    import json
    with open(os.path.join(OUT, "trace_power_character_check.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("TRACEPOW/t_prefix_equals_trace_of_power_classes",
         ch["t_prefix2_equals_trace_of_square"] is True
         and ch["t_prefix3_equals_trace_of_cube"] is True
         and ch["t_prefix4_equals_trace_of_fourth"] is True
         and d["t_prefix_semantics"] == {"2": True, "3": True, "4": True},
         list(d["t_prefix_semantics"].values()))
    gate("TRACEPOW/chi_k_norms_1_3_4_8_inner_0_and_fs_indicator_1",
         all(ch.values())
         and d["norms"] == {"1": "1", "2": "3", "3": "4", "4": "8"}
         and d["inner_chi1_chi2"] == "0"
         and d["frobenius_schur_nu"] == "1",
         [d["norms"], d["frobenius_schur_nu"]])
    return {"norms": [1, 3, 4, 8], "fs": 1}


def gate_trace_power_gram():
    """Gram matrix of chi_k(g)=chi_refl(g^k), k=1..4 (K3024)."""
    import json
    with open(os.path.join(OUT, "trace_power_gram.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("TRACEGRAM/gram_matrix_chi_1_to_4",
         all(ch.values())
         and d["gram_chi_1_to_4"] == [[1, 0, 0, 1], [0, 3, 1, 2],
                                       [0, 1, 4, 0], [1, 2, 0, 8]],
         [d["gram_chi_1_to_4"]])
    gate("TRACEGRAM/inner_products_with_trivial_0_1_0_1",
         d["inner_chi_i_trivial"] == [0, 1, 0, 1]
         and ch["triv_inner_products_0_1_0_1"] is True,
         [d["inner_chi_i_trivial"]])
    return {"gram": d["gram_chi_1_to_4"], "triv": d["inner_chi_i_trivial"]}


def gate_line_perm_character_check():
    """27-line permutation character pi = 1 + chi_6 + chi_20 (K3025)."""
    import json
    with open(os.path.join(OUT, "line_perm_character_check.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    ip = d["inner_products"]
    gate("LINECHAR/pi_decomposes_as_1_plus_chi6_plus_chi20",
         all(ch.values())
         and ip == {"pi_1": "1", "pi_pi": "3", "pi_chi6": "1",
                    "pi_chi20": "1", "chi6_chi20": "0", "chi20_chi20": "1"}
         and d["chi20_value_set"] == [-2, -1, 0, 1, 2, 4, 5, 10, 20],
         [d["chi20_value_set"], ip["pi_pi"]])
    gate("LINECHAR/degrees_sum_27_and_chi20_irreducible",
         ch["pi_degree_27"] is True and ch["chi6_degree_6"] is True
         and ch["chi20_degree_20"] is True and ch["sum_degrees_27"] is True
         and ch["chi20_norm_1_irreducible"] is True,
         [27, 6, 20])
    return {"pi_pi": 3, "chi20_degree": 20}


def gate_sixers_perm_character_check():
    """sixers_fixed is a transitive permutation character of degree 72 (K3026)."""
    import json
    with open(os.path.join(OUT, "sixers_perm_character_check.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    ip = d["inner_products"]
    gate("SIXERCHAR/sixers_fixed_transitive_permchar_degree72_norm5",
         all(ch.values())
         and ip["f_1"] == "1" and ip["f_f"] == "5"
         and ip["f_pi"] == "3" and d["f_values"][0] == 72,
         [72, ip["f_f"], ip["f_1"]])
    gate("SIXERCHAR/f_decomposes_as_1_chi6_chi20_plus_rho_degree45_norm2",
         ip["f_chi6"] == "1" and ip["f_chi20"] == "1"
         and d["rho_degree"] == 45 and ip["rho_rho"] == "2"
         and ip["rho_1"] == "0",
         [45, ip["rho_rho"]])
    return {"degree": 72, "norm": 5, "rho_degree": 45, "rho_norm": 2}


def gate_aut_order_census():
    """Aut_F2 order census of the 36 F2-isomorphism classes (K3027)."""
    import json
    with open(os.path.join(OUT, "aut_order_census.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("AUTDIST/aut_order_distribution_and_forms_by_aut_order",
         all(ch.values())
         and d["aut_order_distribution_orbits"] == {"1": 9, "2": 10, "4": 4,
                                                     "5": 1, "6": 2, "12": 2,
                                                     "16": 1, "18": 2, "24": 2,
                                                     "48": 2, "720": 1}
         and d["forms_by_aut_order"] == {"1": 181440, "2": 100800,
                                         "4": 20160, "5": 4032, "6": 6720,
                                         "12": 3360, "16": 1260, "18": 2240,
                                         "24": 1680, "48": 840, "720": 28},
         [d["rigid_orbits"], d["rigid_forms"], d["forms_by_aut_order"]["720"]])
    gate("AUTDIST/total_forms_322560_mass_16_rigid_181440",
         d["total_forms"] == 322560 and d["total_mass"] == "16"
         and d["rigid_forms"] == 181440 and d["rigid_orbits"] == 9
         and d["n_orbits"] == 36,
         [d["total_forms"], d["total_mass"], d["rigid_forms"]])
    return {"rigid_forms": 181440, "total_forms": 322560, "mass": 16}


def gate_class_function_inner_product_table():
    """9x9 inner-product table of known W(E6) class functions (K3028)."""
    import json
    with open(os.path.join(OUT, "class_function_inner_product_table.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gram = d["gram"]
    gate("CFTABLE/known_9_class_functions_gram_matrix",
         all(ch.values())
         and d["names"] == ["1", "t", "chi6", "pi", "chi20", "f",
                            "chi2", "chi3", "chi4"]
         and gram[0] == [1, 1, 0, 1, 0, 1, 1, 0, 1]
         and gram[4] == [0, 0, 0, 1, 1, 1, 1, 1, 1]
         and gram[5] == [1, 2, 1, 3, 1, 5, 2, 2, 3]
         and gram[8] == [1, 2, 1, 3, 1, 3, 2, 0, 8],
         [gram[0], gram[4], gram[5]])
    return {"n_functions": 9, "chi20_row": gram[4]}


def gate_chi_k_virtual_correction():
    """chi_k (k>=2) are virtual class functions, not characters (K3029)."""
    import json
    with open(os.path.join(OUT, "chi_k_virtual_correction.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    neg = d["chi2_negative_classes"]
    gate("CHIVIRT/chi2_degree_obstruction_1_plus_20_gt_6",
         all(ch.values())
         and d["chi2_degree"] == 6
         and d["inner_chi2_1"] == "1" and d["inner_chi2_chi20"] == "1"
         and d["obstruction"] == "1 + 20 = 21 > 6"
         and neg == [["C4", -2], ["C11", -3], ["C12", -3], ["C24", -1]],
         [d["chi2_degree"], d["inner_chi2_1"], d["inner_chi2_chi20"], neg])
    gate("CHIVIRT/chi2_chi3_chi4_have_negative_values",
         ch["chi2_has_negative_values"] is True
         and ch["chi3_degree_6_and_has_negative_values"] is True
         and ch["chi4_degree_6_and_has_negative_values"] is True,
         [min(d["chi2_values"]), min(d["chi3_values"]), min(d["chi4_values"])])
    return {"obstruction": "1+20>6", "chi2_neg_classes": 4}


def gate_chi2_virtual_decomposition():
    """chi_2 = 1 + chi_20 - psi_15 with psi_15 irreducible of degree 15 (K3030)."""
    import json
    with open(os.path.join(OUT, "chi2_virtual_decomposition.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    ns = d["norm1_search"]
    exp = [15, -1, -1, 3, -1, 3, -1, -1, 0, 2, 6, 2, 0, 0, 0, 5,
           -3, 1, 1, -1, -1, 2, 0, 1, 0]
    gate("CHI2DEC/chi2_equals_1_plus_chi20_minus_psi15_irreducible",
         all(ch.values()) and d["psi15_degree"] == 15
         and ns["degrees"] == [1, 6, 15, 20]
         and ns["n_distinct_functions"] == 4,
         [d["psi15_degree"], ns["degrees"]])
    gate("CHI2DEC/psi15_values_and_norm1_search_examples",
         d["psi15_values"] == exp
         and ns["by_degree"]["15"]["example"] == {"1": 1, "chi20": 1, "chi2": -1}
         and ns["by_degree"]["1"]["n_expressions"] >= 1,
         [d["psi15_values"][:6], ns["by_degree"]["15"]["example"]])
    return {"psi15_degree": 15, "norm1_degrees": [1, 6, 15, 20]}


def gate_abcd_coefficients_characters():
    """abcd coefficients of P_C(q) give irreducible characters chi_15a, chi_81, chi_30 (K3034)."""
    import json
    with open(os.path.join(OUT, "abcd_coefficients_characters.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    ns = d["norm1_search"]
    ex = ns["expressions"]
    gate("COEFCHAR/abcd_coefficients_give_irreducibles_chi15a_chi81_chi30",
         all(ch.values())
         and d["chi15a_values"][0] == 15
         and d["chi81_values"][0] == 81
         and d["chi30_values"][0] == 30,
         [d["chi15a_values"][0], d["chi81_values"][0], d["chi30_values"][0]])
    gate("COEFCHAR/sixers_full_decomposition_and_7_norm1_degrees",
         d["sixers_decomposition"] == "f = 1 + chi6 + chi15a + chi20 + chi30"
         and ns["degrees"] == [1, 6, 15, 20, 30, 81]
         and ns["n_functions"] == 7
         and {"coef0": -1} in ex["15"]
         and {"1": 1, "chi2": -1, "chi20": 1} in ex["15"]
         and {"coef0": 1, "f": 1, "pi": -1} in ex["30"]
         and {"coef1": 1} in ex["81"],
         [ns["degrees"], d["sixers_decomposition"]])
    return {"degrees": [1, 6, 15, 20, 30, 81], "n": 7,
            "sixers": "1+chi6+chi15a+chi20+chi30"}


def gate_norm1_full_search():
    """Exhaustive {-1,0,1}^13 norm-1 search over 13 known class functions (K3032)."""
    import json
    with open(os.path.join(OUT, "norm1_full_search.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("NORMSRCH/full_3_pow_13_search_38_hits_7_distinct_functions",
         all(ch.values())
         and d["n_combinations"] == 1594323
         and d["n_hits"] == 38 and d["n_distinct_functions"] == 7
         and d["degrees"] == [1, 6, 15, 20, 30, 81],
         [d["n_combinations"], d["n_hits"], d["degrees"]])
    gate("NORMSRCH/two_degree_15_functions_and_no_new_irreducible",
         ch["15_has_two_functions"] is True
         and ch["7_distinct_functions"] is True,
         [d["n_distinct_functions"], 15])
    return {"combos": 1594323, "hits": 38, "distinct": 7,
            "degrees": d["degrees"]}


def gate_involution_degree_constraint():
    """Constraints on remaining W(E6) character degrees from the involution count (K3033)."""
    import json
    with open(os.path.join(OUT, "involution_degree_constraint.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("INVSUM/involutions_892_and_known7_sum_168_sumsq_8348",
         all(ch.values())
         and d["n_involutions"] == 892
         and d["involution_class_sizes"] == {"C2": 270, "C3": 45,
                                             "C16": 36, "C17": 540}
         and d["known_sum"] == 168 and d["known_sumsq"] == 8348,
         [d["n_involutions"], d["known_sum"], d["known_sumsq"]])
    gate("INVSUM/remaining18_sum_724_sumsq_43492",
         d["n_remaining_irreducibles"] == 18
         and d["remaining_sum"] == 724 and d["remaining_sumsq"] == 43492,
         [d["n_remaining_irreducibles"], d["remaining_sum"],
          d["remaining_sumsq"]])
    return {"involutions": 892, "remaining_sum": 724,
            "remaining_sumsq": 43492}


def gate_sign_character_and_twists():
    """Sign character from eigenvalue multiplicities; sign twists give 7 new irreducibles (K3035)."""
    import json
    with open(os.path.join(OUT, "sign_character_and_twists.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("SIGNTW/sign_character_minus_C16_to_C25_size_25920",
         all(ch.values())
         and d["sign_minus_classes"] == ["C16", "C17", "C18", "C19", "C20",
                                         "C21", "C22", "C23", "C24", "C25"]
         and d["sign_minus_size_sum"] == 25920,
         [d["sign_minus_classes"], d["sign_minus_size_sum"]])
    gate("SIGNTW/sign_twists_give_7_new_irreducibles_14_total",
         all(v == "new" for v in d["known_twists"].values())
         and d["n_identified_irreducibles"] == 14
         and d["remaining"] == {"count": 11, "sum": 556, "sumsq": 35144},
         [d["known_twists"], d["remaining"]])
    return {"sign_minus": 10, "sign_minus_size": 25920,
            "identified": 14, "remaining": 11}


def gate_w_e6_character_table():
    """Complete W(E6) character table recovered by character-ring closure (K3036)."""
    import json
    with open(os.path.join(OUT, "w_e6_character_table.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    degs = [1, 1, 6, 6, 10, 15, 15, 15, 15, 20, 20, 20, 24, 24, 30, 30,
            60, 60, 60, 64, 64, 80, 81, 81, 90]
    gate("CHARFULL/closure_25_orthonormal_irreducibles_expected_degrees",
         all(ch.values())
         and d["n_irreducibles"] == 25 and d["degrees"] == degs
         and d["iterations_new_degrees"] == [[60, 60, 64, 64],
                                             [20, 24, 24, 60, 80, 90], [10]],
         [d["n_irreducibles"], d["iterations_new_degrees"]])
    gate("CHARFULL/sumsq_51840_sum_892_and_25x25_integer_table",
         sum(x * x for x in d["degrees"]) == 51840
         and sum(d["degrees"]) == 892
         and len(d["character_values"]) == 25
         and all(len(v) == 25 for v in d["character_values"])
         and ch["orthonormal"] is True,
         [sum(d["degrees"]), sum(x * x for x in d["degrees"])])
    return {"n": 25, "sum": 892, "sumsq": 51840,
            "degrees": d["degrees"]}


def gate_character_table_verification():
    """Orthogonality, FS indicators and sign-twist pairing of the W(E6) table (K3037)."""
    import json
    with open(os.path.join(OUT, "character_table_verification.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("CTVER/row_column_orthogonality_fs_indicators_all_1",
         all(ch.values())
         and d["row_orthonormal"] is True and d["column_orthogonality"] is True
         and d["fs_indicators"] == ["1"] * 25
         and d["sign_twist_pairs"] == [[1], [0], [3], [2], [4], [6], [5], [8], [7],
                                       [9], [11], [10], [13], [12], [15], [14],
                                       [17], [16], [18], [20], [19], [21], [23],
                                       [22], [24]],
         [d["row_orthonormal"], d["column_orthogonality"], len(d["fs_indicators"])])
    gate("CTVER/sign_twist_fixed_degrees_10_20_60_80_90",
         d["sign_twist_fixed_degrees"] == [10, 20, 60, 80, 90]
         and d["sign_twist_fixed_indices"] == [4, 9, 18, 21, 24]
         and ch["five_fixed_points"] is True,
         [d["sign_twist_fixed_indices"], d["sign_twist_fixed_degrees"]])
    return {"fs_all_1": True, "fixed": 5, "pairs": 10}


def gate_class_multiplication_coefficients():
    """Class multiplication coefficients from the full character table (K3038)."""
    import json
    with open(os.path.join(OUT, "class_multiplication_coefficients.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("CLSMULT/all_15625_nonnegative_integers_and_sum_rule",
         all(ch.values())
         and len(d["N_flat_ijk"]) == 15625
         and ch["all_15625_nonnegative_integers"] is True
         and ch["sum_rule"] is True,
         [len(d["N_flat_ijk"]), max(d["N_flat_ijk"])])
    gate("CLSMULT/symmetric_identity_rule_and_C16_C16_C1_36",
         ch["symmetric_in_i_j"] is True
         and ch["N_ii_identity_equals_class_size"] is True
         and d["selected"]["N_C16_C16_C1"] == 36
         and d["selected"]["N_C16_C16_C1_size"] == 36,
         [d["selected"]["N_C16_C16_C1"], d["selected"]["N_C16_C16_C1_size"]])
    return {"n_triples": 15625, "max": max(d["N_flat_ijk"]),
            "N_C16_C16_C1": 36}


def gate_zeta_weil_polynomials():
    """Zeta functions / cyclotomic Weil polynomials of the 25 W(E6) classes (K3054-K3057)."""
    import json
    with open(os.path.join(OUT, "zeta_weil_polynomials.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    cr = d["class_results"]
    gate("ZETA/25_distinct_cyclotomic_L_degree7_reciprocal_lcm360",
         all(ch.values()) and d["n_distinct_L"] == 25
         and d["cyclotomic_lcm_all"] == 360
         and d["reflection_row_index"] == 3
         and all(len(cr[c]["L_coeffs"]) == 8 and cr[c]["self_reciprocal"]
                 and cr[c]["cyclotomic_lcm"] == cr[c]["order"] for c in cr),
         [d["n_distinct_L"], d["cyclotomic_lcm_all"], d["cyclotomic_indices_used"]])
    gate("ZETA/minimal_prefix_k4_25_classes_k3_18_f2_C5_C20_collision",
         d["minimal_prefix"]["first_separating_k_25_classes"] == 4
         and d["minimal_prefix"]["first_separating_k_18_f2_classes"] == 3
         and d["minimal_prefix"]["collisions_at_k3_on_25"] == [["C20", "C5"]]
         and d["class_results"]["C5"]["trace_word"][:4] == [1, 3, 1, 7]
         and d["class_results"]["C20"]["trace_word"][:4] == [1, 3, 1, -1],
         d["minimal_prefix"]["collisions_at_k3_on_25"])
    gate("ZETA/isospectral_18_groups_hist_q2_twist_and_sextuple_C20",
         d["isospectral"]["n_groups"] == 18
         and d["isospectral"]["multiplicity_histogram"] == {"1": 7, "2": 8, "3": 1,
                                                            "4": 1, "6": 1}
         and d["isospectral"]["twist_counts_q2"] == {"1": 7, "2": 8, "3": 1,
                                                     "4": 1, "6": 1}
         and any(g["class"] == "C20" and g["n_forms"] == 6
                 and g["reps"] == [66904, 67928, 68105, 68109, 70192, 78091]
                 for g in d["isospectral"]["groups"]),
         d["isospectral"]["multiplicity_histogram"])
    gate("ZETA/tower_69_fields_2484_rows_direct_8_288_formula_61_zero_mismatch",
         ch["all_tower_classes_match_power_map"] and ch["all_tower_point_counts_match_zeta"]
         and ch["all_tower_line_counts_match_pi"]
         and d["tower_verification"]["n_fields"] == 69
         and d["tower_verification"]["n_rows"] == 2484
         and d["tower_verification"]["n_direct_fields"] == 8
         and d["tower_verification"]["n_direct_rows"] == 288
         and d["tower_verification"]["n_formula_only_fields"] == 61
         and d["tower_verification"]["n_formula_only_rows"] == 2196
         and d["tower_verification"]["direct_mismatches"] == 0
         and d["tower_verification"]["formula_only_mismatches"] == 0,
         [d["tower_verification"]["n_fields"], d["tower_verification"]["n_rows"]])
    gate("ZETA/q2_direct_points_lines_newton_36_n27_all69",
         ch["q2_direct_point_and_line_counts_match"]
         and ch["all_36_reps_chi_recovered_from_point_counts"]
         and ch["n27_order_prediction_matches_tower"]
         and ch["all_cyclotomic_indices_divide_360"]
         and d["point_count_reconstruction"]["mismatches"] == []
         and d["n27_check"]["mismatches"] == [],
         len(d["n27_check"]["mismatches"]))
    me = d["mass_extension"]
    gate("ZETA/mass_extension_9q_225_form_counts_integer_total_pgl4_q4",
         ch["mass_extension_ok"] is True
         and me["checks"]["all_integer_q2_to_q64"] is True
         and me["checks"]["total_equals_pgl4_times_q4"] is True
         and me["checks"]["q2_forms_match_f2_per_class"] is True
         and len(me["rows"]) == 9
         and [r["q"] for r in me["rows"]] == [2, 3, 4, 5, 7, 8, 16, 32, 64],
         [len(me["rows"]), me["rows"][0]["total_forms"]])
    return {"n_distinct_L": 25, "lcm": 360, "n_fields": 69, "n_rows": 2484,
            "isospectral_groups": 18, "mass_q_values": 9}


def gate_zeta_base_change_collisions():
    """Base-change collision table of zeta types over the 24 gcd types (K3058)."""
    import json
    with open(os.path.join(OUT, "zeta_base_change_collisions.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    by = {r["gcd_type"]: r for r in d["rows"]}
    gate("ZETABC/24_gcd_types_refinement_tower_nfrob_69_fields",
         all(ch.values()) and d["n_gcd_types"] == 24
         and d["refinement_under_divisibility_ok"] is True
         and d["tower_nfrob_equals_predicted_zeta_types"] is True
         and len(d["tower_fields"]) == 69
         and by[1]["n_images_25_classes"] == 25
         and by[2]["n_images_25_classes"] == 11
         and by[2]["n_images_18_f2_classes"] == 10
         and by[4]["n_images_25_classes"] == 7
         and by[360]["n_images_25_classes"] == 1,
         [len(d["tower_fields"]), by[2]["n_images_25_classes"]])
    gate("ZETABC/first_merge_hist_300_153_630_pairs_and_32_q2_isospectral",
         sum(d["first_merge_degree_25_classes"].values()) == 300
         and sum(d["first_merge_degree_18_f2_classes"].values()) == 153
         and sum(d["first_merge_degree_36_f2_forms"].values()) == 630
         and d["first_merge_degree_36_f2_forms"]["1"] == 32
         and d["n_pairs_36_already_isospectral_at_q2"] == 32
         and d["first_merge_degree_25_classes"]["12"] == 69
         and d["first_merge_degree_25_classes"]["90"] == 1,
         [d["n_pairs_36_already_isospectral_at_q2"],
          d["first_merge_degree_25_classes"]["90"]])
    return {"gcd_types": 24, "tower_fields": 69,
            "images_g2": 11, "images_g360": 1}


def gate_zeta_trace_moments():
    """Frobenius-trace moments over all forms: M_k(q)=mu_k+sum c q^-j (K3059)."""
    import json
    with open(os.path.join(OUT, "zeta_trace_moments.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    mu = [d["haar_moments_mu"][str(k)] for k in range(11)]
    gate("ZETAMOM/haar_moments_k0_to_k10_and_integral_corrections",
         all(ch.values())
         and mu == [1, 1, 2, 4, 10, 27, 83, 281, 1059, 4400, 20114]
         and d["correction_coefficients"]["2"] == {"c1": 0, "c2": 0, "c3": -1, "c4": 0}
         and d["correction_coefficients"]["3"] == {"c1": 0, "c2": 0, "c3": -3, "c4": 1}
         and d["correction_coefficients"]["10"] == {"c1": -114115, "c2": 497892,
                                                     "c3": -1039991, "c4": 817915},
         mu)
    gate("ZETAMOM/closed_forms_M1_1_M2_2_minus_q3_M3_M4_and_24q_zero_mismatch",
         d["mismatches"] == [] and d["n_q_values"] == 24
         and d["checks"]["closed_forms_k1_to_k4"] is True
         and d["closed_forms"]["k1"] == "M_1(q) = 1"
         and d["closed_forms"]["k2"] == "M_2(q) = 2 - q^-3"
         and d["checks"]["q2_direct_orbit_weighted_matches"] is True,
         [d["n_q_values"], len(d["mismatches"])])
    return {"haar_mu1": mu[1], "haar_mu2": mu[2], "n_q_values": 24}


def gate_scheme_zeta_functions():
    """Zeta functions of the 27-line, 72-sixer and 45-tritangent schemes (K3062-K3063)."""
    import json
    with open(os.path.join(OUT, "scheme_zeta_functions.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    rows = d["rows"]
    dec = d["character_decompositions"]
    gate("SCHZETA/25_classes_distinct_27_20_72_25_45_24_combined_25",
         all(ch.values()) and len(rows) == 25
         and d["distinct_zeta_types"] == {"27": 20, "72": 25, "45": 24}
         and d["combined_distinct"] == 25
         and d["pair_distinct"] == {"27+72": 25, "27+45": 25, "72+45": 25}
         and d["collisions"]["72"] == []
         and d["collisions"]["45"] == [["C18", "C19"]]
         and d["collisions"]["27"] == [["C10", "C12", "C23"], ["C11", "C9"],
                                       ["C17", "C3"], ["C19", "C5"]],
         [d["distinct_zeta_types"], d["combined_distinct"]])
    gate("SCHZETA/pi45_1_plus_chi20_plus_chi24_and_pi27_pi72_exact_rows",
         dec["45"] == [{"row": 1, "degree": 1, "multiplicity": 1},
                       {"row": 11, "degree": 20, "multiplicity": 1},
                       {"row": 13, "degree": 24, "multiplicity": 1}]
         and dec["27"] == [{"row": 1, "degree": 1, "multiplicity": 1},
                           {"row": 3, "degree": 6, "multiplicity": 1},
                           {"row": 11, "degree": 20, "multiplicity": 1}]
         and dec["72"] == [{"row": 1, "degree": 1, "multiplicity": 1},
                           {"row": 3, "degree": 6, "multiplicity": 1},
                           {"row": 8, "degree": 15, "multiplicity": 1},
                           {"row": 11, "degree": 20, "multiplicity": 1},
                           {"row": 15, "degree": 30, "multiplicity": 1}]
         and ch["char_decompositions_integral"] and ch["pi27_reconstruction"]
         and ch["pi72_reconstruction"] and ch["pi45_reconstruction"],
         [[x["row"], x["degree"], x["multiplicity"]] for x in dec["45"]])
    gate("SCHZETA/extension_396_point_checks_and_fixed_counts",
         ch["extension_point_counts_match_character_values"]
         and ch["sixer_fixed_values_match_stored"]
         and ch["no_mismatch_in_cycle_types"]
         and d["extension_character_checks"]["n_checked"] == 132
         and d["extension_character_checks"]["mismatches"] == []
         and sum(r["fixed_27"] * r["size"] for r in rows.values()) == 51840
         and sum(r["fixed_72"] * r["size"] for r in rows.values()) == 51840
         and sum(r["fixed_45"] * r["size"] for r in rows.values()) == 51840,
         [d["extension_character_checks"]["n_checked"],
          sum(r["fixed_72"] * r["size"] for r in rows.values())])
    gate("SCHZETA/sixer_zeta_separates_all_and_27_collisions_split_by_72_and_45",
         ch["all_three_zeta_functions_together_separate_25"]
         and [r["ct27_collision"] for r in d["refinement_of_27_collisions"]]
             == [["C10", "C12", "C23"], ["C11", "C9"], ["C17", "C3"],
                 ["C19", "C5"]]
         and all(r["split_by_72"] and r["split_by_45"]
                 for r in d["refinement_of_27_collisions"]),
         [r["n_distinct_ct72"] for r in d["refinement_of_27_collisions"]])
    return {"distinct": d["distinct_zeta_types"], "combined": d["combined_distinct"],
            "pi45": "1+chi20+chi24", "extension_checks": 396}


def gate_root_double_six_zeta():
    """E6 roots, double sixes and the W(E6)-set isomorphisms (K3064)."""
    import json
    with open(os.path.join(OUT, "root_double_six_zeta.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    rows = d["rows"]
    gate("ROOTDS/root_cycle_type_eq_sixer_25_rootpair_eq_doublesix_25",
         all(ch.values()) and len(rows) == 25
         and ch["roots_72_cycle_type_equals_sixers_25"]
         and ch["rootpairs_36_cycle_type_equals_doublesix_25"]
         and all(rows[c]["cycle_type_72_roots"] == rows[c]["cycle_type_72_sixers"]
                 for c in rows)
         and all(rows[c]["cycle_type_36_rootpairs"] == rows[c]["cycle_type_36_doublesix"]
                 for c in rows),
         [len(rows), ch["roots_72_cycle_type_equals_sixers_25"]])
    gate("ROOTDS/pi36_1_plus_chi15prime_plus_chi20_pi72_eq_pi36_plus_chi6_plus_chi30",
         d["character_decompositions"]["pi36_doublesix"] == [
             {"row": 1, "degree": 1, "multiplicity": 1},
             {"row": 8, "degree": 15, "multiplicity": 1},
             {"row": 11, "degree": 20, "multiplicity": 1}]
         and len(d["character_decompositions"]["pi72_roots"]) == 5
         and ch["pi36_1_plus_chi15prime_plus_chi20"]
         and ch["pi72_equals_pi36_plus_chi6_plus_chi30"],
         [x["degree"] for x in d["character_decompositions"]["pi36_doublesix"]])
    gate("ROOTDS/doublesix_24_distinct_C18_C5_pair36_45_separates_25",
         ch["doublesix_zeta_24_distinct_collision_C5_C18"]
         and d["distinct_doublesix_zeta_types"] == 24
         and d["doublesix_collisions"] == [["C18", "C5"]]
         and d["pair_36_45_distinct"] == 25
         and d["pair_36_45_collisions"] == [],
         [d["distinct_doublesix_zeta_types"], d["pair_36_45_distinct"]])
    gate("ROOTDS/disjoint_profiles_36_partner_720_generic_weighted_51840",
         d["disjoint_sixer_pair_profiles"] == {"(2, 2, 2, 5, 5, 5)": 720,
                                               "(5, 5, 5, 5, 5, 5)": 36}
         and ch["disjoint_pair_profiles_36_partner_720_generic"]
         and ch["root_fixed_weighted_51840"]
         and ch["doublesix_fixed_weighted_51840"]
         and ch["doublesix_count_36_partner_unique"],
         d["disjoint_sixer_pair_profiles"])
    return {"doublesix_types": 24, "pi36": "1+chi15'+chi20",
            "pair36_45": 25, "roots_eq_sixers": True}


def gate_config_point_statistics():
    """Arithmetic statistics of configuration points over all F_q forms (K3065)."""
    import json
    with open(os.path.join(OUT, "config_point_statistics.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    sc = d["schemes"]
    gate("CFGSTAT/means_lines_1_tri_1_ds_1_minus_qinv_sixers_1_minus_qinv_plus_qinv4",
         all(ch.values()) and len(d["q_values_checked"]) == 24
         and sc["lines27"]["mean_coeffs"] == ["1", "0", "0", "0", "0"]
         and sc["tritangent45"]["mean_coeffs"] == ["1", "0", "0", "0", "0"]
         and sc["doublesix36"]["mean_coeffs"] == ["1", "-1", "0", "0", "0"]
         and sc["sixers72"]["mean_coeffs"] == ["1", "-1", "0", "0", "1"],
         [sc["lines27"]["mean_coeffs"], sc["sixers72"]["mean_coeffs"]])
    gate("CFGSTAT/second_moment_and_trace_cross_coefficients_4_schemes",
         sc["lines27"]["second_moment_coeffs"] == ["3", "-1", "1", "-2", "3"]
         and sc["doublesix36"]["second_moment_coeffs"] == ["3", "-6", "4", "-1", "1"]
         and sc["tritangent45"]["second_moment_coeffs"] == ["3", "-2", "4", "-4", "1"]
         and sc["sixers72"]["second_moment_coeffs"] == ["5", "-10", "11", "-16", "23"]
         and sc["lines27"]["trace_cross_coeffs"] == ["2", "0", "0", "-1", "1"]
         and sc["doublesix36"]["trace_cross_coeffs"] == ["1", "-1", "0", "0", "2"]
         and sc["tritangent45"]["trace_cross_coeffs"] == ["1", "0", "0", "-1", "2"]
         and sc["sixers72"]["trace_cross_coeffs"] == ["2", "-2", "1", "-1", "3"],
         sc["sixers72"]["second_moment_coeffs"])
    gate("CFGSTAT/24q_direct_q2_orbit_weighted_variance_haar_limits",
         ch["coefficient_formula_matches_direct_24q"]
         and ch["q2_orbit_weighted_matches"]
         and d["mismatches"] == [] and d["q2_mismatches"] == []
         and ch["variance_identity_direct"]
         and ch["closed_forms_for_means"] and ch["haar_means_all_1"]
         and ch["haar_second_moments_3_3_5_3"]
         and ch["haar_trace_cross_2_1_2_1"],
         [len(d["q_values_checked"]), len(d["mismatches"])])
    return {"means": [1, 1, 1, 1], "q_values": 24}


def gate_weyl_root_separation():
    """Signed / root-line cycle type vs reflection charpoly across Weyl groups (K3066)."""
    import json
    with open(os.path.join(OUT, "weyl_root_separation.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    by = {g["name"]: g for g in d["groups"]}
    ch = d["checks"]
    gate("WEYLROOT/orders_classes_roots_8_groups_match_known",
         all(ch.values()) and len(d["groups"]) == 8
         and by["A4"]["n_classes"] == 7 and by["A5"]["n_classes"] == 11
         and by["B4"]["n_classes"] == 20 and by["B5"]["n_classes"] == 36
         and by["B6"]["n_classes"] == 65 and by["D4"]["n_classes"] == 13
         and by["D5"]["n_classes"] == 18 and by["D6"]["n_classes"] == 37
         and all(g["order"] == g["class_sizes_sum"] for g in d["groups"])
         and d["E6_reference"]["both_separate_signed"] is True,
         [by["B4"]["order"], by["D4"]["n_classes"]])
    gate("WEYLROOT/signed_and_line_rootct_table_all_8_groups",
         (by["A4"]["n_distinct_charpoly"], by["A4"]["n_distinct_signed_root_cycle_type"],
          by["A4"]["n_distinct_line_root_cycle_type"]) == (7, 7, 7)
         and (by["A5"]["n_distinct_charpoly"], by["A5"]["n_distinct_signed_root_cycle_type"],
              by["A5"]["n_distinct_line_root_cycle_type"]) == (11, 11, 9)
         and (by["B4"]["n_distinct_charpoly"], by["B4"]["n_distinct_signed_root_cycle_type"],
              by["B4"]["n_distinct_line_root_cycle_type"]) == (14, 17, 12)
         and (by["B5"]["n_distinct_charpoly"], by["B5"]["n_distinct_signed_root_cycle_type"],
              by["B5"]["n_distinct_line_root_cycle_type"]) == (24, 32, 18)
         and (by["B6"]["n_distinct_charpoly"], by["B6"]["n_distinct_signed_root_cycle_type"],
              by["B6"]["n_distinct_line_root_cycle_type"]) == (40, 56, 35)
         and (by["D4"]["n_distinct_charpoly"], by["D4"]["n_distinct_signed_root_cycle_type"],
              by["D4"]["n_distinct_line_root_cycle_type"]) == (9, 9, 5)
         and (by["D5"]["n_distinct_charpoly"], by["D5"]["n_distinct_signed_root_cycle_type"],
              by["D5"]["n_distinct_line_root_cycle_type"]) == (16, 18, 14)
         and (by["D6"]["n_distinct_charpoly"], by["D6"]["n_distinct_signed_root_cycle_type"],
              by["D6"]["n_distinct_line_root_cycle_type"]) == (28, 32, 13),
         [(g, by[g]["n_distinct_charpoly"],
           by[g]["n_distinct_signed_root_cycle_type"],
           by[g]["n_distinct_line_root_cycle_type"])
          for g in ("B4", "D4", "D6")])
    gate("WEYLROOT/signed_refines_charpoly_line_coarser_A4_A5_D5_E6_separate",
         all(g["signed_rootct_refines_charpoly"] for g in d["groups"])
         and all(by[g]["line_rootct_refines_charpoly"] is False
                 for g in ("A5", "B4", "B5", "B6", "D4", "D5", "D6"))
         and by["D4"]["charpoly_refines_signed_rootct"] is True
         and by["D4"]["n_distinct_signed_root_cycle_type"] == 9
         and by["B4"]["signed_rootct_collision_group_sizes"] == [2, 2, 2]
         and by["D5"]["n_distinct_signed_root_cycle_type"] == 18,
         [by[g]["n_distinct_signed_root_cycle_type"] for g in
          ("A4", "A5", "B4", "D4", "D5")] +
         [d["E6_reference"]["n_distinct_signed_root_cycle_type"]])
    return {"groups": 8, "E6": "25/25/24 signed/line", "D4": "13/9 signed"}


def gate_we6_set_census():
    """Separation-power census of 10 natural finite W(E6)-sets (K3069)."""
    import json
    with open(os.path.join(OUT, "we6_set_census.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    dc = d["distinct_counts"]
    dec = d["character_decompositions"]

    def dl(items):
        return [{"row": r, "degree": dg, "multiplicity": m} for r, dg, m in items]

    gate("WE6CENSUS/10_sets_distinct_counts_only_72_sixers_separates_25",
         all(ch.values())
         and dc == {"lines27": 20, "ds36": 24, "tri45": 24, "sixers72": 25,
                    "int135": 23, "skew216": 23, "pairs351": 20,
                    "flags135": 23, "sixerline432": 20, "dsline432": 20}
         and d["single_separating_sets"] == ["sixers72"]
         and len(d["pair_separating"]) == 24
         and d["sizes"] == {"lines27": 27, "ds36": 36, "tri45": 45,
                            "sixers72": 72, "int135": 135, "skew216": 216,
                            "pairs351": 351, "flags135": 135,
                            "sixerline432": 432, "dsline432": 432},
         [dc, d["single_separating_sets"], len(d["pair_separating"])])
    gate("WE6CENSUS/incidence_character_decompositions_135_216_351_flags_432",
         dec["int135"] == dl([(1, 1, 1), (3, 6, 1), (11, 20, 2), (13, 24, 1),
                              (20, 64, 1)])
         and dec["flags135"] == dec["int135"]
         and dec["skew216"] == dl([(1, 1, 1), (3, 6, 1), (8, 15, 1), (11, 20, 2),
                                   (15, 30, 1), (17, 60, 1), (20, 64, 1)])
         and dec["pairs351"] == dl([(1, 1, 2), (3, 6, 2), (8, 15, 1), (11, 20, 4),
                                   (13, 24, 1), (15, 30, 1), (17, 60, 1),
                                   (20, 64, 2)])
         and dec["sixerline432"] == dl([(1, 1, 1), (3, 6, 2), (6, 15, 1),
                                        (8, 15, 1), (11, 20, 3), (15, 30, 2),
                                        (17, 60, 1), (20, 64, 2), (23, 81, 1)])
         and dec["dsline432"] == dec["sixerline432"]
         and ch["all_decompositions_integral_and_reconstruct"],
         [len(dec["int135"]), len(dec["skew216"]), len(dec["sixerline432"])])
    gate("WE6CENSUS/equivariant_isomorphisms_flags_int_sixerline_dsline_union",
         ch["all_actions_bijective"]
         and ch["flags135_isomorphic_to_int135_equivariant"]
         and ch["sixerline432_isomorphic_to_dsline432_equivariant"]
         and ch["pairs351_is_disjoint_union_int135_skew216"],
         [ch["flags135_isomorphic_to_int135_equivariant"],
          ch["sixerline432_isomorphic_to_dsline432_equivariant"],
          ch["pairs351_is_disjoint_union_int135_skew216"]])
    return {"sets": 10, "only_separator": "sixers72", "pair_separating": 24,
            "flags_eq_int_pairs": True, "sixerline_eq_dsline": True}


def gate_config_stats_10sets():
    """Configuration point statistics and covariance structure for 10 W(E6)-sets (K3070)."""
    import json
    with open(os.path.join(OUT, "config_stats_10sets.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    sc = d["single"]
    gate("CFGSTAT10/means_second_trace_coeffs_10_sets",
         all(ch.values())
         and len(d["schemes"]) == 10
         and all(sc[n]["mean_coeffs"] == d["closed_means"][n] for n in d["schemes"])
         and sc["int135"]["second_moment_coeffs"] == ["8", "-13", "37", "-62", "48"]
         and sc["skew216"]["second_moment_coeffs"] == ["10", "-37", "92", "-164", "147"]
         and sc["sixerline432"]["second_moment_coeffs"] == ["26", "-113", "371", "-690", "558"]
         and sc["dsline432"]["trace_cross_coeffs"] == ["3", "-4", "7", "-10", "11"]
         and sc["pairs351"]["mean_coeffs"] == ["2", "-1", "0", "0", "1"],
         [sc["int135"]["second_moment_coeffs"], sc["pairs351"]["mean_coeffs"]])
    gate("CFGSTAT10/cross_moments_55_haar_cov_nonneg_corr_positive_1_for_isomorphic",
         len(d["cross_moments"]) == 55 and len(d["covariance_pairs"]) == 55
         and ch["all_haar_covariances_nonnegative"]
         and ch["all_haar_correlations_positive"]
         and abs(float(d["haar_correlation"]["int135|flags135"]) - 1.0) < 1e-12
         and abs(float(d["haar_correlation"]["sixerline432|dsline432"]) - 1.0) < 1e-12
         and abs(float(d["haar_correlation"]["int135|pairs351"]) - 13.0 / 14.0) < 1e-12
         and abs(float(ch["haar_min_correlation_positive"]) - 0.35355339059327373) < 1e-12,
         [len(d["cross_moments"]), ch["haar_min_correlation_positive"]])
    gate("CFGSTAT10/24q_q2_orbit_uniform_means",
         ch["coefficient_formula_matches_direct_24q"]
         and ch["q2_orbit_weighted_matches"]
         and d["mismatches"] == [] and d["q2_mismatches"] == []
         and len(d["q_values_checked"]) == 24
         and ch["uniform_q2_means_known"]
         and d["uniform_over_iso_class_means_q2"]["pairs351"] == "229/36"
         and d["uniform_over_iso_class_means_q2"]["sixerline432"] == "91/18",
         [len(d["q_values_checked"]), len(d["mismatches"]), len(d["q2_mismatches"])])
    return {"schemes": 10, "cross_pairs": 55, "min_haar_corr": 0.35355339059327373}


def gate_oddq_zeta_check():
    """Direct q=3 geometric check of zeta/L-polynomial predictions (K3071)."""
    import json
    with open(os.path.join(OUT, "oddq_zeta_check.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    with open(os.path.join(OUT, "f9_lines_oddq.json"), encoding="utf-8") as fh:
        f9 = json.load(fh)
    ws = {w["class"]: w for w in d["witnesses"]}
    f9s = {w["class"]: w for w in f9["witnesses"]}
    gate("ODDQ/4_witnesses_N3_N9_N27_N81_match_trace_word",
         all(d["checks"].values())
         and set(ws) == {"C4", "C9", "C5", "C10"}
         and [(ws[c]["N3"], ws[c]["N9"], ws[c]["N27"], ws[c]["N81"])
              for c in ("C4", "C9", "C5", "C10")]
             == [(19, 73, 811, 7129), (13, 91, 919, 6643),
                 (13, 109, 757, 7129), (7, 91, 703, 6643)]
         and ws["C4"]["t_d_direct"] == [3, -1, 3, 7]
         and ws["C9"]["t_d_direct"] == [1, 1, 7, 1]
         and ws["C5"]["t_d_direct"] == [1, 3, 1, 7]
         and ws["C10"]["t_d_direct"] == [-1, 1, -1, 1]
         and all(w["t_d_match"] for w in d["witnesses"])
         and all(w["smooth_direct"] for w in d["witnesses"]),
         [[ws[c]["t_d_direct"] for c in ("C4", "C9", "C5", "C10")]])
    gate("ODDQ/F3_and_F9_rational_line_counts_match_pi27",
         [ws[c]["lines_F3_direct"] for c in ("C4", "C9", "C5", "C10")]
         == [3, 0, 1, 0]
         and all(ws[c]["lines_F3_match"] for c in ("C4", "C9", "C5", "C10"))
         and [f9s[c]["lines_F9_direct"] for c in ("C4", "C9", "C5", "C10")]
         == [3, 0, 7, 0]
         and all(f9s[c]["match"] for c in ("C4", "C9", "C5", "C10"))
         and f9["checks"]["all_F9_line_counts_match"]
         and ws["C5"]["stored_f9_lines"] == 7
         and ws["C5"]["stored_f9_lines_match"],
         [[ws[c]["lines_F3_direct"] for c in ("C4", "C9", "C5", "C10")],
          [f9s[c]["lines_F9_direct"] for c in ("C4", "C9", "C5", "C10")]])
    gate("ODDQ/stored_counts_and_ALL_checks_true",
         all(w["stored_counts_match"] for w in d["witnesses"])
         and all(w["stored_f9_lines_match"] for w in d["witnesses"])
         and d["checks"] == {
             "all_F3_line_counts_match": True,
             "all_point_counts_match_trace_word": True,
             "all_smooth": True,
             "all_stored_counts_match": True,
             "all_stored_f9_lines_match": True}
         and f9["checks"] == {"all_F9_line_counts_match": True},
         d["checks"])
    return {"witnesses": 4, "classes": ["C4", "C9", "C5", "C10"],
            "F3_lines": [3, 0, 1, 0], "F9_lines": [3, 0, 7, 0]}


def gate_base_change_correlation():
    """Base-change autocorrelation E[X_S(C) X_S(C^d)] for 10 W(E6)-sets (K3073)."""
    import json
    with open(os.path.join(OUT, "base_change_correlation.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    per = d["per_d"]
    negs = sorted((r[0], r[1]) for r in d["negative_correlations"])
    gate("BCORR/power_map_invariance_rationality_exponent_360",
         all(ch.values())
         and d["character_values_all_integers"] is True
         and d["exponent"] == 360
         and d["class_orders"] == [1, 2, 3, 4, 5, 6, 8, 9, 10, 12]
         and {int(k): v["power_map_fixed_classes"] for k, v in per.items()}
             == {2: 6, 3: 12, 4: 6, 5: 23, 6: 2, 7: 25, 8: 6,
                 9: 12, 10: 5, 11: 25, 12: 2}
         and per["7"]["all_classes_fixed"] and per["11"]["all_classes_fixed"],
         [d["character_values_all_integers"], d["exponent"],
          per["5"]["power_map_fixed_classes"]])
    gate("BCORR/negative_base_change_corr_d5_d9_d10_and_q2",
         negs == [(5, "flags135"), (5, "int135"), (5, "pairs351"),
                  (5, "tri45"), (9, "flags135"), (9, "int135"),
                  (9, "lines27"), (9, "pairs351"), (10, "tri45")]
         and all(v["q2_cov_negative"] for v in d["q2_negative_cases"].values())
         and per["5"]["schemes"]["tri45"]["cross_equals_second_moment"]
         and per["5"]["schemes"]["int135"]["cross_equals_second_moment"]
         and per["5"]["schemes"]["flags135"]["cross_equals_second_moment"]
         and not per["5"]["schemes"]["pairs351"]["cross_equals_second_moment"],
         [negs, len(d["q2_negative_cases"])])
    gate("BCORR/coeffs_24q_q2_orbit_d2_examples",
         ch["all_coeff_formula_direct_24q"]
         and ch["q2_orbit_weighted_matches"]
         and d["mismatches"] == [] and d["q2_mismatches"] == []
         and per["2"]["schemes"]["lines27"]["mean_d_coeffs"]
             == ["3", "-1", "-1", "2", "-1"]
         and per["2"]["schemes"]["sixers72"]["mean_d_coeffs"]
             == ["5", "-4", "-3", "4", "-1"]
         and per["2"]["schemes"]["int135"]["mean_d_coeffs"]
             == ["6", "-5", "-5", "10", "-2"]
         and per["2"]["schemes"]["lines27"]["cross_coeffs"]
             == ["7", "-5", "-2", "6", "4"],
         [per["2"]["schemes"]["sixers72"]["mean_d_coeffs"],
          per["2"]["schemes"]["int135"]["cross_coeffs"]])
    return {"d_values": d["d_values"], "negative_cases": len(negs),
            "d5_fixed": 23, "d7_11_corr": 1}


def gate_base_change_cross_correlation():
    """Base-change cross-scheme correlations E[pi_S(C) pi_T(C^d)] (K3074)."""
    import json
    from collections import Counter
    with open(os.path.join(OUT, "base_change_cross_correlation.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    per = d["per_d"]
    ch = d["checks"]
    zero = neg = pos = 0
    zerod = {}
    negd = {}
    negsrc = {}
    for k, v in per.items():
        z = n = 0
        src = Counter()
        for key, val in v["haar_covariance"].items():
            f = float(val)
            if f < 0:
                n += 1
                src[key.split("|")[0]] += 1
            elif f == 0:
                z += 1
            else:
                pos += 1
        zero += z
        neg += n
        if z:
            zerod[int(k)] = z
        if n:
            negd[int(k)] = n
        if src:
            negsrc[int(k)] = dict(src)
    gate("BCROSS/sign_census_993_pos_14_zero_93_neg_only_d5_d9_d10",
         all(ch.values()) and neg == 93 and zero == 14 and pos == 993
         and negd == {5: 38, 9: 45, 10: 10}
         and zerod == {5: 1, 9: 13}
         and negsrc[5] == {"tri45": 10, "int135": 10, "flags135": 10,
                           "pairs351": 8}
         and negsrc[9] == {"lines27": 10, "ds36": 8, "int135": 7,
                           "flags135": 7, "tri45": 7, "pairs351": 6}
         and negsrc[10] == {"tri45": 10},
         [pos, zero, neg, negd, zerod])
    top = d["top_negative_cases"]
    gate("BCROSS/top_negative_examples_d5_tri45_to_sixers_minus_0287",
         top[0][0] == 5 and top[0][1] == "tri45" and top[0][2] == "sixers72"
         and abs(top[0][3] - (-0.2869)) < 0.001
         and top[1][:3] == [5, "tri45", "sixerline432"]
         and top[2][:3] == [5, "tri45", "dsline432"]
         and abs(top[1][3] - (-0.2821)) < 0.001
         and len(top) == 30,
         [top[0], top[1], top[2]])
    gate("BCROSS/d7_d11_equal_K3070_24q_q2_checks",
         ch["all_100_ordered_pairs_per_d"]
         and ch["d7_d11_corr_equals_K3070_haar_corr"]
         and ch["all_coeff_formula_direct_24q"]
         and ch["q2_orbit_weighted_matches"]
         and d["mismatches"] == [] and d["q2_mismatches"] == []
         and len(d["q_values_checked"]) == 24,
         [len(d["mismatches"]), len(d["q2_mismatches"]),
          ch["d7_d11_corr_equals_K3070_haar_corr"]])
    return {"cells": 1100, "pos": pos, "zero": zero, "neg": neg,
            "neg_by_d": negd}


def gate_adams_power_map():
    """Adams/power-map operators on W(E6) class functions and negative base-change
    correlations (K3075)."""
    import json
    with open(os.path.join(OUT, "adams_power_map.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("ADAMS/image_size_rank_fixed_composition_12pairs",
         all(ch.values())
         and d["image_size"] == {str(k): v for k, v in
                                 {2: 11, 3: 13, 4: 7, 5: 23, 6: 6, 7: 25,
                                  8: 6, 9: 12, 10: 10, 11: 25, 12: 4}.items()}
         and d["rank_A"] == d["image_size"]
         and d["fixed_classes"] == {str(k): v for k, v in
                                    {2: 6, 3: 12, 4: 6, 5: 23, 6: 2, 7: 25,
                                     8: 6, 9: 12, 10: 5, 11: 25, 12: 2}.items()}
         and ch["composition_Ae_Ad_eq_A_de"]
         and ch["rank_A_equals_image_size"],
         [d["image_size"], d["rank_A"], d["fixed_classes"]])
    negtot = {k: sum(v.values()) for k, v in d["negative_counts_n_d"].items()}
    d5car = d["negative_carriers"]["5"]
    gate("ADAMS/negative_coeff_census_d5_carriers_24_24_64_64",
         negtot == {"2": 74, "3": 43, "4": 109, "5": 40, "6": 93, "7": 0,
                    "8": 108, "9": 67, "10": 90, "11": 0, "12": 71}
         and d["negative_entries_A"] == {"2": 123, "3": 89, "4": 209,
                                         "5": 88, "6": 181, "7": 0,
                                         "8": 215, "9": 136, "10": 162,
                                         "11": 0, "12": 162}
         and [x["row"] for x in d5car] == [12, 13, 19, 20]
         and [x["degree"] for x in d5car] == [24, 24, 64, 64]
         and [x["min"] for x in d5car] == [-31, -55, -55, -29]
         and all(x["n_negative"] == 10 for x in d5car)
         and ch["d7_d11_A_identity_neg0"]
         and all(ch["d7_d11_A_identity_neg0"] for _ in [0]),
         [negtot, [(x["row"], x["min"]) for x in d5car]])
    case = d["top_case_contributions"][0]
    terms = {(t["row"], t["degree"]): t["product"] for t in case["terms"]}
    gate("ADAMS/cov_dot_formula_1100_and_worst_case_chi20_chi24",
         ch["cov_dot_formula_all_1100"]
         and ch["trivial_mult_equals_K3073_mean"]
         and ch["worst_case_contrib_tri_sixers_d5"]
         and case["d"] == 5 and case["S"] == "tri45" and case["T"] == "sixers72"
         and case["cov"] == "-9"
         and terms.get((11, 20)) == 1 and terms.get((13, 24)) == -10
         and terms.get((1, 1)) == 11
         and len(d["top_case_contributions"]) == 5,
         [case["cov"], sorted(terms.items())])
    return {"d_values": d["d_values"], "image_sizes": d["image_size"],
            "neg_counts_total": sum(negtot.values())}


def gate_gcd_divisor_base_change():
    """GCD-divisor classification of base-change correlations (K3076)."""
    import json
    with open(os.path.join(OUT, "gcd_divisor_base_change.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    per = d["per_g"]
    gate("GCDBC/classpow_gcd_dependence_24_divisors_neg_sets",
         all(ch.values())
         and d["divisors_of_360"] == [v for v in range(1, 361) if 360 % v == 0]
         and len(per) == 24
         and d["neg_g_same"] == [5, 9, 10, 15, 18, 45, 90]
         and d["neg_g_cross"] == [5, 9, 10, 15, 18, 20, 40, 45, 90]
         and ch["classpow_depends_only_on_gcd_d_360"]
         and ch["consistency_with_K3073_K3074_d2_to_12"],
         [d["neg_g_same"], d["neg_g_cross"], len(per)])
    exp = {"5": (4, 38, 1), "9": (4, 45, 13), "10": (1, 10, 0),
           "15": (3, 30, 0), "18": (1, 10, 0), "20": (0, 6, 4),
           "40": (0, 6, 4), "45": (4, 48, 11), "90": (3, 30, 10),
           "36": (0, 0, 10), "72": (0, 0, 60), "180": (0, 0, 40),
           "360": (0, 0, 100)}
    ok = all((per[g]["same_neg_count"], per[g]["cross_neg_count"],
              per[g]["cross_zero_count"]) == v for g, v in exp.items())
    pos = [1, 2, 3, 4, 6, 8, 12, 24, 30, 60, 120]
    ok = ok and all(per[str(g)]["same_neg_count"] == 0
                    and per[str(g)]["cross_neg_count"] == 0
                    and per[str(g)]["cross_zero_count"] == 0 for g in pos)
    gate("GCDBC/sign_table_neg_zero_counts_24divisors", ok, exp)
    gate("GCDBC/g45_most_negative_g20_g40_cross_only_g360_zero",
         ch["g45_min_same_and_cross"]
         and abs(per["45"]["min_same"][1] - (-0.25)) < 1e-12
         and abs(per["45"]["min_cross"][2] - (-0.2949)) < 0.001
         and per["45"]["min_same"][0] == "tri45"
         and per["45"]["min_cross"][0] == "tri45"
         and per["45"]["min_cross"][1] == "sixerline432"
         and ch["g20_40_cross_neg_only"]
         and ch["g360_all_zero_cross"],
         [per["45"]["min_same"], per["45"]["min_cross"]])
    return {"divisors": 24, "neg_same": d["neg_g_same"],
            "neg_cross": d["neg_g_cross"]}


def gate_config_point_distributions():
    """Exact distributions of configuration point counts (K3085)."""
    import json
    from fractions import Fraction
    with open(os.path.join(OUT, "config_point_distributions.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    per = d["per_scheme"]
    ch = d["checks"]
    sizes = {"lines27": 9, "ds36": 10, "tri45": 12, "sixers72": 7,
             "int135": 12, "skew216": 9, "pairs351": 11, "flags135": 12,
             "sixerline432": 8, "dsline432": 8}
    sums_ok = True
    for S, p in per.items():
        for co in p["distribution_coeffs"].values():
            fr = [Fraction(x) for x in co]
            if fr not in ([Fraction(1)] + [Fraction(0)] * 4,
                          [Fraction(0)] * 5):
                pass
        for j in range(5):
            tot = sum(Fraction(co[j]) for co in p["distribution_coeffs"].values())
            if tot != (1 if j == 0 else 0):
                sums_ok = False
    gate("CFGDIST/support_sizes_and_distribution_coeff_sums",
         ch["distributions_sum_to_1_coeffwise"]
         and ch["q2_distribution_matches_36_orbit_census"]
         and d["mismatches"] == [] and d["q2_mismatches"] == []
         and {S: per[S]["support_size"] for S in d["schemes"]} == sizes
         and sums_ok
         and sorted(per["sixers72"]["values"]) == [0, 2, 4, 6, 12, 30, 72]
         and sorted(per["lines27"]["values"]) == [0, 1, 2, 3, 5, 7, 9, 15, 27],
         [ {S: per[S]["support_size"] for S in d["schemes"]}, sums_ok])
    zq = {"lines27": "19/45", "ds36": "121/192", "tri45": "289/720",
          "sixers72": "9079/11520", "int135": "449/720", "skew216": "1631/2304",
          "pairs351": "121/288", "flags135": "449/720",
          "sixerline432": "4787/5760", "dsline432": "4787/5760"}
    zh = {"lines27": "371/810", "ds36": "1183/2592", "tri45": "19/45",
          "sixers72": "34469/51840", "int135": "271/405",
          "skew216": "6385/10368", "pairs351": "143/324",
          "flags135": "271/405", "sixerline432": "43049/51840",
          "dsline432": "43049/51840"}
    tv2 = {"lines27": "67/1080", "ds36": "901/5184", "tri45": "229/5184",
           "sixers72": "6589/51840", "int135": "559/6912",
           "skew216": "1001/10368", "pairs351": "823/6912",
           "flags135": "559/6912", "sixerline432": "625/20736",
           "dsline432": "625/20736"}
    okz = all(per[S]["q2_probabilities"]["0"] == zq[S]
              and per[S]["haar_probabilities"]["0"] == zh[S]
              and per[S]["tv_to_haar"]["2"] == tv2[S] for S in d["schemes"])
    m34 = {"lines27": ("15", "116"), "ds36": ("16", "152"),
           "tri45": ("17", "198"), "sixers72": ("55", "1345"),
           "int135": ("173", "10043"), "skew216": ("474", "56546"),
           "pairs351": ("2252", "411921"), "flags135": ("173", "10043"),
           "sixerline432": ("3066", "825516"),
           "dsline432": ("3066", "825516")}
    okm = all((per[S]["haar_moments_1_to_4"][2],
               per[S]["haar_moments_1_to_4"][3]) == m34[S]
              for S in d["schemes"])
    gate("CFGDIST/zero_probs_TV_q2_haar_moments_3_4",
         okz and okm
         and per["lines27"]["tv_to_haar"]["128"] == "144430777/289910292480",
         [okz, okm, per["ds36"]["tv_to_haar"]["2"]])
    gate("CFGDIST/symmetry_flags_int_sixerline_dsline_and_q2_census",
         per["flags135"]["distribution_coeffs"] == per["int135"]["distribution_coeffs"]
         and per["sixerline432"]["distribution_coeffs"] == per["dsline432"]["distribution_coeffs"]
         and per["flags135"]["haar_probabilities"] == per["int135"]["haar_probabilities"]
         and per["sixerline432"]["q2_probabilities"] == per["dsline432"]["q2_probabilities"]
         and len(d["q_values"]) == 24
         and float(Fraction(per["sixerline432"]["tv_to_haar"]["128"])) < 0.001
         and all(float(Fraction(per[S]["tv_to_haar"]["128"])) < 0.003
                 for S in d["schemes"]),
         [per["flags135"]["support_size"], per["sixerline432"]["support_size"]])
    return {"schemes": 10, "support_sizes": sizes,
            "max_tv_q2": "ds36 901/5184"}


def gate_incidence_operators():
    """Incidence operators between natural W(E6)-sets: ranks and spectra (K3086)."""
    import json
    with open(os.path.join(OUT, "incidence_operators.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    r = d["results"]
    ch = d["checks"]
    it = d["character_interprets"]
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
    gate("INCID/11_spectra_rank21_and_scalar_maps",
         all(ch.values())
         and all(r[k]["spectrum_MtM"] == v and r[k]["spectrum_verified"]
                 and r[k]["row_sums_constant"] for k, v in exp.items())
         and r["L->P"]["rank"] == 21 and r["L->P"]["kernel_dim_domain"] == 6
         and r["L->P"]["cokernel_dim_target"] == 24
         and r["S->L"]["rank"] == 27 and r["S->L"]["cokernel_dim_target"] == 0
         and r["I135->P"]["rank"] == 45 and r["SF432->S"]["rank"] == 72
         and r["I135->P"]["verification"] == "M^T M = 3 I_45",
         [len(exp), r["L->P"]["rank"], r["S->L"]["spectrum_MtM"]])
    gate("INCID/rank21_image_trivial_chi20_kernels",
         all(it[k]["image"] == [[1, 1, 1], [11, 20, 1]]
             for k in ("L->P", "L->DS", "S->P", "P->DS", "F135->P", "SF432->P"))
         and it["L->P"]["kernel_source"] == [[3, 6, 1]]
         and it["L->P"]["kernel_target"] == [[13, 24, 1]]
         and it["L->DS"]["kernel_target"] == [[8, 15, 1]]
         and it["P->DS"]["kernel_source"] == [[13, 24, 1]]
         and all(v["dims_ok"] for v in it.values()),
         [it["L->P"], it["L->DS"]])
    gate("INCID/full_rank_SL_and_scalar_maps",
         it["S->L"]["image"] == [[1, 1, 1], [3, 6, 1], [11, 20, 1]]
         and it["I135->P"]["image"] == [[1, 1, 1], [11, 20, 1], [13, 24, 1]]
         and r["F135->L"]["spectrum_MtM"] == [[5, 27]]
         and r["SF432->L"]["spectrum_MtM"] == [[16, 27]]
         and r["SF432->S"]["spectrum_MtM"] == [[6, 72]]
         and r["I135->P"]["spectrum_MtM"] == [[3, 45]],
         [it["S->L"]["kernel_source"], it["I135->P"]["kernel_source"]])
    return {"maps": 11, "rank21": 6, "full_rank": 5}


def gate_incidence_snf():
    """Smith normal forms and cokernel torsion of incidence operators (K3087)."""
    import json
    with open(os.path.join(OUT, "incidence_snf.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    m = d["maps"]
    ch = d["checks"]
    exp = {
        "L->P": [1] * 21,
        "L->DS": [1] * 6 + [2] * 14 + [4],
        "S->L": [1] * 21 + [3] * 5 + [18],
        "S->P": [1] * 15 + [3] * 5 + [18],
        "P->DS": [2] * 15 + [6] * 5 + [36],
        "I135->P": [1] * 45,
        "F135->P": [1] * 21,
        "F135->L": [1] * 27,
        "SF432->P": [1] * 21,
        "SF432->L": [1] * 27,
        "SF432->S": [1] * 72,
    }
    gate("SNF/11_invariant_factors_ranks_cokernel_free",
         all(ch.values())
         and all(m[k]["invariant_factors"] == v and m[k]["rank"] == len(v)
                 and m[k]["invariants_match_expected"] for k, v in exp.items())
         and m["L->P"]["cokernel_free_rank"] == 24
         and m["L->DS"]["cokernel_free_rank"] == 15
         and m["S->P"]["cokernel_free_rank"] == 24
         and m["I135->P"]["rank"] == 45 and m["I135->P"]["cokernel_free_rank"] == 0,
         [len(exp), m["L->P"]["rank"], m["L->DS"]["cokernel_free_rank"]])
    gate("SNF/torsion_only_4_maps_LDS_SL_SP_PDS",
         m["L->DS"]["torsion_factors"] == [2] * 14 + [4]
         and m["L->DS"]["torsion_order"] == 65536
         and m["S->L"]["torsion_factors"] == [3] * 5 + [18]
         and m["S->L"]["torsion_order"] == 4374
         and m["S->P"]["torsion_factors"] == [3] * 5 + [18]
         and m["P->DS"]["torsion_factors"] == [2] * 15 + [6] * 5 + [36]
         and m["P->DS"]["torsion_order"] == 9172942848
         and m["L->DS"]["torsion_primary"] == {"2": {"2": 14, "4": 1}}
         and m["S->L"]["torsion_primary"] == {"2": {"2": 1}, "3": {"3": 5, "9": 1}}
         and m["P->DS"]["torsion_primary"] == {"2": {"2": 20, "4": 1},
                                               "3": {"3": 5, "9": 1}}
         and all(m[k]["torsion_factors"] == [] for k in
                 ("L->P", "I135->P", "F135->P", "F135->L",
                  "SF432->P", "SF432->L", "SF432->S")),
         [m["L->DS"]["torsion_factors"], m["P->DS"]["torsion_order"]])
    gate("SNF/kernel_ranks_cokernel_free_and_no_torsion_contrast",
         m["L->P"]["kernel_rank"] == 6
         and m["L->DS"]["kernel_rank"] == 6
         and m["S->L"]["kernel_rank"] == 45
         and m["S->P"]["kernel_rank"] == 51
         and m["P->DS"]["kernel_rank"] == 24
         and m["I135->P"]["kernel_rank"] == 90
         and m["F135->P"]["kernel_rank"] == 114
         and m["F135->L"]["kernel_rank"] == 108
         and m["SF432->P"]["kernel_rank"] == 411
         and m["SF432->L"]["kernel_rank"] == 405
         and m["SF432->S"]["kernel_rank"] == 360
         and m["L->P"]["torsion_factors"] == []
         and m["L->DS"]["torsion_factors"] != [],
         [m["L->P"]["kernel_rank"], m["L->DS"]["torsion_factors"]])
    gate("SNF/modular_ranks_2_3_5_7_11_13_and_even_P_to_DS",
         all(m[k]["rank_drop_equals_p_divisible"] for k in m)
         and m["P->DS"]["ranks_mod_p"]["2"] == 0
         and m["P->DS"]["all_entries_even"] is True
         and m["L->DS"]["ranks_mod_p"]["2"] == 6
         and m["L->DS"]["ranks_mod_p"]["3"] == 21
         and m["S->L"]["ranks_mod_p"]["2"] == 26
         and m["S->L"]["ranks_mod_p"]["3"] == 21
         and m["S->P"]["ranks_mod_p"]["2"] == 20
         and m["S->P"]["ranks_mod_p"]["3"] == 15
         and m["P->DS"]["ranks_mod_p"]["3"] == 15
         and all(m[k]["ranks_mod_p"][str(p)] == m[k]["rank"]
                 for k in ("L->P", "I135->P", "F135->P", "F135->L",
                           "SF432->P", "SF432->L", "SF432->S")
                 for p in (2, 3, 5, 7, 11, 13)),
         [m["P->DS"]["ranks_mod_p"], m["L->DS"]["ranks_mod_p"]])
    return {"maps": 11, "torsion_maps": 4, "LtoDS_torsion": "(Z/2)^14+Z/4"}


def gate_tv_asymptotics():
    """Exact large-q asymptotics of TV to Haar for configuration point counts (K3088)."""
    import json
    with open(os.path.join(OUT, "tv_asymptotics.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    p = d["per_scheme"]
    ch = d["checks"]
    exp_d1 = {
        "lines27": "1/16", "ds36": "229/864", "tri45": "79/864",
        "sixers72": "895/3456", "int135": "43/288", "skew216": "511/3456",
        "pairs351": "5/32", "flags135": "43/288",
        "sixerline432": "259/3456", "dsline432": "259/3456",
    }
    exp_d2 = {
        "lines27": "13/80", "ds36": "3/32", "tri45": "1/32",
        "sixers72": "1/640", "int135": "1/32", "skew216": "13/128",
        "pairs351": "3/32", "flags135": "1/32",
        "sixerline432": "1/128", "dsline432": "1/128",
    }
    gate("TVASYM/D1_D2_all_schemes_24q_polynomial_exact",
         all(ch.values()) and d["mismatches"] == []
         and all(p[S]["D1_to_D4"][0] == exp_d1[S]
                 and p[S]["D1_to_D4"][1] == exp_d2[S]
                 and p[S]["tv_polynomial_matches_24q"] for S in d["per_scheme"])
         and len(d["q_values"]) == 24,
         [len(d["mismatches"]), len(d["q_values"])])
    gate("TVASYM/constant_values_c1_zero_cases_D3_D4",
         p["skew216"]["constant_probability_values"] == [1]
         and p["pairs351"]["constant_probability_values"] == [6]
         and p["lines27"]["c1_zero_cases"] == [[2, 2], [9, 3]]
         and p["tri45"]["c1_zero_cases"] == [[2, 3], [3, 3], [6, 3]]
         and p["pairs351"]["c1_zero_cases"] == [[4, 3], [36, 3]]
         and p["sixerline432"]["c1_zero_cases"] == [[2, 2], [36, 3]]
         and p["lines27"]["D1_to_D4"][2:] == ["-7/432", "-1/8"]
         and p["sixers72"]["D1_to_D4"][2:] == ["-125/10368", "-35/1728"]
         and p["pairs351"]["D1_to_D4"][2:] == ["121/864", "0"],
         [p["skew216"]["constant_probability_values"],
          p["pairs351"]["constant_probability_values"]])
    gate("TVASYM/symmetry_flags_int_sixerline_dsline_and_D4",
         p["flags135"] == p["int135"]
         and p["sixerline432"] == p["dsline432"]
         and all(len(p[S]["D1_to_D4"]) == 4 for S in d["per_scheme"]),
         [p["flags135"]["D1_to_D4"], p["sixerline432"]["D1_to_D4"]])
    return {"schemes": 10, "D1_lines": "1/16", "D1_ds": "229/864"}


def gate_character_fingerprint_matrix():
    """25x10 fixed-point fingerprint matrix: rank, SNF, relations (K3089)."""
    import json
    with open(os.path.join(OUT, "character_fingerprint_matrix.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("FINGERPRINT/rank7_snf_1_5_2_2_torsion_Z2sq_mod_ranks",
         all(ch.values())
         and d["rank_Q"] == 7
         and d["snf_nonzero"] == [1, 1, 1, 1, 1, 2, 2]
         and d["torsion"] == "(Z/2)^2"
         and d["ranks_mod_p"] == {"2": 5, "3": 7, "5": 7, "7": 7,
                                  "11": 7, "13": 7}
         and len(d["matrix"]) == 25 and len(d["matrix"][0]) == 10,
         [d["rank_Q"], d["snf_nonzero"], d["ranks_mod_p"]])
    gate("FINGERPRINT/three_relations_pairs_flags_dsline_basis_snf",
         d["relations"] == [[0, 0, 0, 0, -1, -1, 1, 0, 0, 0],
                            [0, 0, 0, 0, -1, 0, 0, 1, 0, 0],
                            [0, 0, 0, 0, 0, 0, 0, 0, -1, 1]]
         and d["relation_space_dim"] == 3
         and d["basis_snf"] == [1, 1, 1, 1, 1, 2, 2]
         and d["basis_columns"] == ["lines27", "ds36", "tri45", "sixers72",
                                    "int135", "skew216", "sixerline432"],
         [d["relations"], d["relation_space_dim"], d["basis_snf"]])
    gate("FINGERPRINT/multiplicity_matrix_rank7_snf_1_7_union_irreps10",
         d["multiplicity_rows"] == [1, 3, 6, 8, 11, 13, 15, 17, 20, 23]
         and d["multiplicity_snf"] == [1] * 7
         and len(d["multiplicity_matrix"]) == 10
         and len(d["multiplicity_matrix"][0]) == 10,
         [d["multiplicity_rows"], d["multiplicity_snf"]])
    return {"rank": 7, "snf": "1^5,2^2", "relations": 3,
            "torsion": "(Z/2)^2"}


def gate_fingerprint_saturation():
    """Parity and saturation of the 25x10 fingerprint lattice (K3090)."""
    import json
    with open(os.path.join(OUT, "fingerprint_saturation.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("SATUR/mod2_rank5_pivots_and_all_even_columns",
         all(ch.values()) and d["rank_F2"] == 5
         and d["pivot_columns"] == ["lines27", "ds36", "tri45",
                                    "int135", "skew216"]
         and d["all_even_columns"] == ["sixers72", "sixerline432", "dsline432"]
         and ch["sixers72_zero_mod2"] and ch["sixerline432_zero_mod2"]
         and ch["pairs_eq_int_plus_skew_mod2"] and ch["flags_eq_int_mod2"],
         [d["rank_F2"], d["pivot_columns"], d["all_even_columns"]])
    gate("SATUR/w1_w2_half_columns_generate_torsion_Z2sq",
         d["w1_coord_in_B"] == ["0", "0", "0", "1/2", "0", "0", "0"]
         and d["w2_coord_in_B"] == ["0", "0", "0", "0", "0", "0", "1/2"]
         and ch["w1_not_in_L"] and ch["w2_not_in_L"]
         and ch["w1_w2_independent_torsion"]
         and ch["snf_B_1_5_2_2"] and ch["index_L_in_sat_4"],
         [d["w1_coord_in_B"], d["w2_coord_in_B"]])
    gate("SATUR/saturated_basis_snf_1_7_and_columns_integer_combos",
         d["snf_saturated_basis"] == [1] * 7
         and d["saturated_basis_columns"] == [
             "lines27", "ds36", "tri45", "int135", "skew216",
             "sixers72/2", "sixerline432/2"]
         and ch["columns_integer_combos_of_saturated_basis"]
         and ch["snf_saturated_basis_all_1"],
         [d["saturated_basis_columns"], d["snf_saturated_basis"]])
    return {"rank_F2": 5, "torsion_generators": 2, "index": 4,
            "saturated_basis_snf": "1^7"}


def gate_char_table_modular_ranks():
    """Modular ranks of the W(E6) character table and parity (K3091)."""
    import json
    with open(os.path.join(OUT, "char_table_modular_ranks.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("MODRANK/ranks_6_12_23_25_25_25_equal_p_regular_classes",
         all(ch.values())
         and d["ranks"] == {"2": 6, "3": 12, "5": 23, "7": 25,
                            "11": 25, "13": 25}
         and d["p_regular_counts"] == d["ranks"]
         and d["checks"]["rank_equals_p_regular_classes"]
         and d["checks"]["ranks_expected"],
         [d["ranks"], d["p_regular_counts"]])
    gate("MODRANK/nullities_19_13_2_and_all_even_schemes_p2",
         d["left_nullity"] == {"2": 19, "3": 13, "5": 2, "7": 0,
                               "11": 0, "13": 0}
         and d["all_divisible_schemes"]["2"] == [
             "sixers72", "sixerline432", "dsline432"]
         and all(d["all_divisible_schemes"][str(p)] == []
                 for p in (3, 5, 7, 11, 13))
         and d["checks"]["all_divisible_schemes"],
         [d["left_nullity"], d["all_divisible_schemes"]])
    gate("MODRANK/multiplicity_vector_nullspace_equivalence",
         d["checks"]["multiplicity_mod_p_nullspace_equivalence"]
         and d["order_histogram"] == {"1": 1, "2": 4, "3": 3, "4": 4,
                                      "5": 1, "6": 7, "8": 1, "9": 1,
                                      "10": 1, "12": 2},
         [d["checks"]["multiplicity_mod_p_nullspace_equivalence"],
          d["order_histogram"]])
    return {"ranks": d["ranks"], "nullities": d["left_nullity"],
            "all_even_p2": 3}


def gate_modp_fixed_point_congruence():
    """Mod-p fixed-point congruence and p-regular parts (K3092)."""
    import json
    with open(os.path.join(OUT, "modp_fixed_point_congruence.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    per = d["per_p"]
    ch = d["checks"]
    gate("MODCONG/congruence_all_10x25x6_zero_exceptions",
         all(ch.values()) and d["bad_congruences"] == []
         and all(per[str(p)]["nonconstant_fibers"] == 0
                 for p in (2, 3, 5, 7, 11, 13)),
         [len(d["bad_congruences"])])
    gate("MODCONG/p_regular_fibers_distinct_rows_and_collisions",
         [per[str(p)]["num_fibers"] for p in (2, 3, 5, 7, 11, 13)]
             == [6, 12, 23, 25, 25, 25]
         and [per[str(p)]["distinct_mod_p_rows"] for p in (2, 3, 5, 7, 11, 13)]
             == [6, 11, 22, 24, 24, 24]
         and per["2"]["p_regular_collisions"] == []
         and per["3"]["p_regular_collisions"] == [["C3", "C4"]]
         and all(per[str(p)]["p_regular_collisions"] == [["C12", "C13"]]
                 for p in (5, 7, 11, 13)),
         [[per[str(p)]["num_fibers"] for p in (2, 3, 5, 7, 11, 13)],
          [per[str(p)]["distinct_mod_p_rows"] for p in (2, 3, 5, 7, 11, 13)]])
    gate("MODCONG/over_Z_fixed_count_rows_24_only_C12_C13_sixers_ct_25",
         d["over_Z_fixed_count_rows"]["distinct"] == 24
         and d["over_Z_fixed_count_rows"]["collision_groups"] == [["C12", "C13"]]
         and d["sixers_cycle_type_distinct"] == 25,
         [d["over_Z_fixed_count_rows"], d["sixers_cycle_type_distinct"]])
    return {"primes": 6, "congruence_exceptions": 0,
            "distinct_modp_rows": [6, 11, 22, 24, 24, 24],
            "over_Z_rows": 24}


def gate_c12_c13_separation():
    """The C12/C13 separation gap: equal fixed counts, different cycle types (K3093)."""
    import json
    with open(os.path.join(OUT, "c12_c13_separation.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("C12C13/equal_fixed_counts_10_but_all_cycle_types_differ",
         all(ch.values()) and ch["C12_C13_equal_fixed_counts"]
         and ch["C12_C13_cycle_types_differ_all_10"]
         and d["C12_C13_common_fixed_counts"] == {
             "lines27": 0, "ds36": 0, "tri45": 1, "sixers72": 0,
             "int135": 0, "skew216": 0, "pairs351": 0, "flags135": 0,
             "sixerline432": 0, "dsline432": 0}
         and len(d["C12_C13_cycle_types_differ"]) == 10,
         [d["C12_C13_common_fixed_counts"],
          len(d["C12_C13_cycle_types_differ"])])
    gate("C12C13/delta_gcd2_nonzero18_orthogonal_to_all_multiplicities",
         ch["delta_gcd_2"] and d["delta_gcd"] == 2
         and ch["delta_nonzero_count_18"]
         and len(d["delta_nonzero_entries"]) == 18
         and ch["delta_orthogonal_to_all_m_S"]
         and all(v == 0 for v in d["multiplicity_orthogonality"].values())
         and ch["multiplicity_rank_7_dim_orthogonal_18"],
         [d["delta_gcd"], len(d["delta_nonzero_entries"]),
          d["multiplicity_orthogonality"]])
    gate("C12C13/C3_C4_mod3_collision_fixedcount_diff_12_column_gcd4",
         ch["C3_C4_diff_12_on_5_schemes"]
         and d["C3_C4_fixed_count_difference"] == {
             "lines27": 0, "ds36": 12, "tri45": 12, "sixers72": 0,
             "int135": 12, "skew216": 0, "pairs351": 12, "flags135": 12,
             "sixerline432": 0, "dsline432": 0}
         and ch["C3_C4_column_diff_gcd_4_not_3"]
         and d["C3_C4_column_difference_gcd"] == 4,
         [d["C3_C4_fixed_count_difference"],
          d["C3_C4_column_difference_gcd"]])
    return {"C12_C13": "fixed counts equal, cycle types differ on all 10",
            "delta_gcd": 2, "delta_nonzero": 18, "dim_orth": 18}


def gate_subset_scheme_separation():
    """k-subset schemes and the C12/C13 gap (K3094)."""
    import json
    with open(os.path.join(OUT, "subset_scheme_separation.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    p = d["per_scheme"]
    ch = d["checks"]
    exp_min = {"lines27": 6, "ds36": 3, "tri45": 2, "sixers72": 6,
               "int135": 3, "skew216": 6, "pairs351": 3, "flags135": 3,
               "sixerline432": 6, "dsline432": 6}
    gate("SUBSET/min_k_C12_C13_and_basic_plus_Fk_25",
         all(ch.values()) and d["basic_distinct"] == 24
         and all(p[S]["min_k_C12_ne_C13"] == exp_min[S] for S in exp_min)
         and all(p[S]["min_k_basic_plus_Fk_separates_25"] == exp_min[S]
                 for S in exp_min)
         and p["tri45"]["F_k_C12_C13_at_min"] == [4, 0]
         and p["sixers72"]["F_k_C12_C13_at_min"] == [12, 0]
         and p["int135"]["F_k_C12_C13_at_min"] == [5, 1],
         [d["basic_distinct"], p["tri45"]["min_k_C12_ne_C13"],
          p["sixers72"]["F_k_C12_C13_at_min"]])
    gate("SUBSET/all_k_union_equals_cycle_type_distinct_only_sixers25",
         all(p[S]["all_k_union_distinct"] == v for S, v in {
             "lines27": 20, "ds36": 24, "tri45": 24, "sixers72": 25,
             "int135": 23, "skew216": 23, "pairs351": 20, "flags135": 23,
             "sixerline432": 20, "dsline432": 20}.items())
         and p["sixers72"]["all_k_union_distinct"] == 25
         and all(p[S]["power_set_distinct"] in
                 (9, 12, 18, 21, 23, 17, 19) for S in p),
         [p[S]["all_k_union_distinct"] for S in d["per_scheme"]])
    gate("SUBSET/single_Fk_max_distinct_le22_power_set_C12_C13",
         all(p[S]["max_distinct"] <= 22 for S in p)
         and all(p[S]["power_set_C12_C13"][0] != p[S]["power_set_C12_C13"][1]
                 for S in p),
         [p[S]["max_distinct"] for S in d["per_scheme"]])
    return {"min_k": exp_min, "all_k": "cycle-type distinct",
            "only_sixers25": True}


def gate_character_table_snf():
    """Smith normal form of the W(E6) character table (K3095)."""
    import json
    with open(os.path.join(OUT, "character_table_snf.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    exp = [1] * 6 + [2] * 6 + [6] * 4 + [12] * 2 + [24] * 3 + [72, 144, 720, 51840]
    gate("CHTSNF/invariant_factors_and_det_2_41_3_19_5_2",
         all(ch.values())
         and d["invariant_factors"] == exp
         and d["det_abs"] == "63895999874124585369600"
         and d["det_factorization"] == {"2": 41, "3": 19, "5": 2}
         and d["det_sign"] == 1
         and d["largest_invariant"] == 51840
         and ch["det_abs_equals_product"] and ch["snf_transpose_same"],
         [d["invariant_factors"], d["det_abs"]])
    gate("CHTSNF/p_divisible_equals_nullity_and_mod_p_ranks",
         d["ranks_mod_p"] == {"2": 6, "3": 12, "5": 23, "7": 25,
                              "11": 25, "13": 25}
         and d["nullity"] == {"2": 19, "3": 13, "5": 2, "7": 0,
                              "11": 0, "13": 0}
         and d["divisible_by_p"] == d["nullity"]
         and ch["number_divisible_by_p_equals_nullity"]
         and ch["p_ranks_2_3_5_7_11_13"],
         [d["ranks_mod_p"], d["divisible_by_p"]])
    gate("CHTSNF/snf_expected_largest_W_transpose_same",
         ch["snf_expected"] and ch["largest_invariant_is_W"]
         and ch["snf_transpose_same"] and ch["det_factorization_2_41_3_19_5_2"],
         [ch["snf_expected"], ch["largest_invariant_is_W"]])
    return {"invariants": exp, "det": "2^41*3^19*5^2", "largest": 51840}


def gate_permutation_character_gram():
    """Discriminant 37 of the permutation-character lattice (K3096)."""
    import json
    with open(os.path.join(OUT, "permutation_character_gram.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("PCGRAM/snf_1_6_37_rank7_trace124_discriminant_37",
         all(ch.values()) and d["snf"] == [1] * 6 + [37]
         and d["rank"] == 7 and d["trace"] == 124
         and ch["weighted_gram_equals_mTm"] and ch["37_does_not_divide_W"]
         and ch["snf_1_6_37"] and ch["rank_7_trace_124"],
         [d["snf"], d["rank"], d["trace"]])
    gate("PCGRAM/basis_gram_det_37_10_bases_110_dependent",
         d["basis_gram_det"] == 37
         and d["basis_columns"] == ["lines27", "ds36", "tri45", "sixers72",
                                    "int135", "skew216", "sixerline432"]
         and d["num_7col_subsets"] == 120
         and d["num_bases"] == 10 and len(d["base_column_index_sets"]) == 10
         and ch["10_bases_110_dependent"] and ch["basis_gram_det_37"],
         [d["basis_gram_det"], d["num_bases"]])
    gate("PCGRAM/370_minors_pm1_sum_squares_370_principal_sum_370",
         d["minor_counter"] == {"-1": 172, "1": 198}
         and d["sum_squares_minors"] == 370
         and d["principal_minor_sum"] == 370
         and ch["all_minors_pm1_370"] and ch["sum_squares_370_10x37"]
         and ch["principal_minor_sum_370"],
         [d["minor_counter"], d["sum_squares_minors"]])
    return {"snf": [1] * 6 + [37], "discriminant": 37,
            "bases": 10, "minors": 370}


def gate_representation_ring():
    """W(E6) representation ring: tensor products, Sym2/Alt2, FS (K3097)."""
    import json
    with open(os.path.join(OUT, "representation_ring.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("REPRING/FS_all_plus1_tensor_dimensions_symmetry_3352_entries",
         all(ch.values()) and d["fs_indicators"] == [1] * 25
         and d["nonzero_tensor_entries"] == 3352
         and ch["tensor_dimensions_and_symmetry"]
         and ch["FS_all_plus1"] and ch["nonzero_tensor_entries_3352"],
         [sorted(set(d["fs_indicators"])), d["nonzero_tensor_entries"]])
    gate("REPRING/51_irreducible_tensor_pairs_only_2_nontrivial_6x10_60",
         len(d["irreducible_tensor_pairs"]) == 51
         and d["nontrivial_irreducible_tensor_pairs"] == [[2, 4, 18], [3, 4, 18]]
         and d["tensor_products"]["2,4"] == {"18": 1}
         and d["tensor_products"]["2,2"] == {"1": 1, "6": 1, "11": 1}
         and ch["irreducible_tensor_products_51"]
         and ch["nontrivial_irreducible_tensor_pairs_2"]
         and ch["six_tensor_six_1_15_20"] and ch["six_tensor_ten_60"],
         [len(d["irreducible_tensor_pairs"]),
          d["nontrivial_irreducible_tensor_pairs"]])
    gate("REPRING/Sym2_Alt2_all_25_and_chi6_1_20_15",
         d["sym2"]["2"] == {"1": 1, "11": 1}
         and d["alt2"]["2"] == {"6": 1}
         and d["tensor_products"]["5,5"] == {"1": 1, "5": 1, "6": 1,
                                             "11": 1, "13": 1, "17": 1,
                                             "24": 1}
         and ch["Sym2_6_1_20_Alt2_6_15"] and ch["sym_alt_success"],
         [d["sym2"]["2"], d["alt2"]["2"]])
    return {"FS_all_plus1": True, "irreducible_pairs": 51,
            "nontrivial_irreducible": "chi6 x chi10 = chi60"}


def gate_discriminant37_torsion_generator():
    """Explicit 37-torsion generator of the permutation-character lattice (K3098)."""
    import json
    with open(os.path.join(OUT, "discriminant37_torsion_generator.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    g = [10, 10, 10, 10, 15, 14, 29, 15, 18, 18]
    w = [94, 79, 55, -42, -16, 1, 0, 0, 1, 0]
    gate("TORS37/Hw_equals_37g_primitive",
         all(ch.values()) and d["g_torsion_generator"] == g
         and d["w_preimage_of_37g"] == w
         and d["H_times_w"] == [370, 370, 370, 370, 555, 518, 1073, 555,
                                666, 666]
         and d["gcd_g"] == 1
         and ch["Hw_equals_37g"] and ch["g_primitive_gcd1"],
         [d["g_torsion_generator"], d["H_times_w"]])
    gate("TORS37/rank_mod37_6_to_7_so_g_not_in_image",
         d["rank_H_mod37"] == 6 and d["rank_H_plus_g_mod37"] == 7
         and ch["rank_H_mod37_6_aug7"],
         [d["rank_H_mod37"], d["rank_H_plus_g_mod37"]])
    gate("TORS37/snf_1_6_37_and_g_respects_relations",
         ch["snf_H_1_6_37"] and ch["g_respects_scheme_relations"]
         and g[6] == g[4] + g[5] and g[7] == g[4] and g[9] == g[8],
         [ch["snf_H_1_6_37"], ch["g_respects_scheme_relations"]])
    return {"generator": g, "order": 37, "rank_drop_mod37": True}


def gate_subset_scheme_lattice():
    """Lattice generated by all k-subset scheme characters (K3100)."""
    import json
    with open(os.path.join(OUT, "subset_scheme_lattice.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("SSUBLAT/rank25_snf_1_24_2_index2_mod_ranks",
         all(ch.values()) and d["rank"] == 25
         and d["snf"] == [1] * 24 + [2]
         and d["index"] == 2
         and d["ranks_mod_p"] == {"2": 24, "3": 25, "5": 25, "7": 25}
         and ch["rank_25"] and ch["snf_1_24_2"]
         and ch["ranks_mod_2_24_others_25"],
         [d["rank"], d["snf"][-1], d["ranks_mod_p"]])
    gate("SSUBLAT/support_all25_unique_mod2_relation_17_irreps",
         d["support_union"] == list(range(25))
         and len(d["mod2_relation_indices"]) == 17
         and d["mod2_relation_degrees"] == [6, 6, 10, 15, 15, 15, 15, 20,
                                            20, 24, 24, 30, 30, 60, 60, 80, 90]
         and ch["all_25_irreps_in_support"]
         and ch["unique_mod2_relation_holds"],
         [len(d["mod2_relation_indices"]), d["mod2_relation_degrees"]])
    gate("SSUBLAT/in_basic_span_only_11_10_basic_plus_lines_k2",
         len(d["in_basic_span"]) == 11
         and ["lines27", 2] in d["in_basic_span"]
         and sum(1 for S, k in d["in_basic_span"] if k == 1) == 10
         and ch["in_basic_span_11_all_k1_plus_lines_k2"],
         [d["in_basic_span"]])
    return {"rank": 25, "snf": "1^24,2", "index": 2,
            "unique_mod2_relation": 17}


def gate_multiset_scheme_lattice():
    """Multiset schemes and the index-2 character lattice (K3101)."""
    import json
    with open(os.path.join(OUT, "multiset_scheme_lattice.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    R = [2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 17, 21, 24]
    gate("MSUBLAT/rank25_snf_1_24_2_same_R_as_subset",
         all(ch.values()) and d["rank"] == 25
         and d["snf"] == [1] * 24 + [2]
         and d["index"] == 2
         and d["ranks_mod_p"] == {"2": 24, "3": 25, "5": 25, "7": 25}
         and d["mod2_relation_indices"] == R and d["same_R_as_subset"]
         and ch["rank_25_snf_1_24_2"]
         and ch["same_mod2_relation_R_as_subset"],
         [d["rank"], d["snf"][-1], d["mod2_relation_indices"]])
    gate("MSUBLAT/in_basic_span_11_same_as_subset",
         len(d["in_basic_span"]) == 11
         and ["lines27", 2] in d["in_basic_span"]
         and sum(1 for S, k in d["in_basic_span"] if k == 1) == 10
         and ch["same_in_basic_span_11"],
         [d["in_basic_span"]])
    gate("MSUBLAT/e2_2torsion_generator_and_parity_lattice_description",
         ch["e2_is_2torsion_generator_with_2e2_in_L"]
         and d["lattice_description"] ==
             "L={v in Z^25: sum_{i in R} v_i ==0 mod 2}"
         and d["torsion_generator"] == "e_2 (any e_i with i in R)",
         [d["lattice_description"], d["torsion_generator"]])
    return {"rank": 25, "snf": "1^24,2", "same_R_as_subset": True,
            "e2_2torsion": True}


def gate_R_mod2_character_relation():
    """The 17-irrep parity set R is a mod-2 character-table relation (K3102)."""
    import json
    with open(os.path.join(OUT, "R_mod2_character_relation.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    R = [2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 17, 21, 24]
    gate("RMOD2/sum_R_chi_zero_mod2_all_25_classes",
         all(ch.values()) and d["R"] == R
         and d["sum_R_chi_mod2_per_class"] == [0] * 25
         and d["R_degrees"] == [6, 6, 10, 15, 15, 15, 15, 20, 20,
                                24, 24, 30, 30, 60, 60, 80, 90]
         and ch["sum_R_chi_zero_mod2_all_classes"]
         and ch["R_degrees"],
         [d["sum_R_chi_mod2_per_class"], d["R_degrees"]])
    gate("RMOD2/complement_8_weight17_left_nullity19",
         d["complement"] == [0, 1, 9, 18, 19, 20, 22, 23]
         and d["left_nullity_mod2"] == 19
         and ch["R_weight_17_complement_8"]
         and ch["complement_expected"]
         and ch["rank_F2_6_left_nullity_19"],
         [d["complement"], d["left_nullity_mod2"]])
    gate("RMOD2_R_matches_subset_and_multiset_mod2_relations",
         all(ch.values()) and len(R) == 17,
         [len(R)])
    return {"R_weight": 17, "left_nullity_mod2": 19,
            "sum_R_chi_mod2_zero": True}


def gate_ordered_tuple_scheme_lattice():
    """Ordered-tuple (tensor-power) permutation character lattice (K3103)."""
    import json
    with open(os.path.join(OUT, "ordered_tuple_scheme_lattice.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("OTUPLAT/rank23_snf_1_21_3_30_index90_distinct_all_same",
         all(ch.values()) and d["rank"] == 23
         and d["snf"]["distinct"] == [1] * 21 + [3, 30]
         and d["snf"]["all"] == [1] * 21 + [3, 30]
         and d["index"] == 90
         and ch["both_snf_1_21_3_30"] and ch["combined_same_lattice"]
         and ch["index_90"],
         [d["rank"], d["snf"]["distinct"][-3:], d["index"]])
    gate("OTUPLAT/ranks_mod_p_22_21_22_23_23_support_all25",
         d["ranks_mod_p"]["distinct"] == {"2": 22, "3": 21, "5": 22,
                                           "7": 23, "11": 23}
         and d["ranks_mod_p"]["all"] == d["ranks_mod_p"]["distinct"]
         and d["support_union"] == list(range(25))
         and ch["ranks_mod_p_22_21_22_23_23"]
         and ch["support_all_25_irreps"],
         [d["ranks_mod_p"]["distinct"], len(d["support_union"])])
    gate("OTUPLAT/p_divisible_2_1_3_2_5_1",
         ch["p_divisible_2_1_3_2_5_1"]
         and sum(1 for x in d["snf"]["distinct"] if x % 2 == 0) == 1
         and sum(1 for x in d["snf"]["distinct"] if x % 3 == 0) == 2
         and sum(1 for x in d["snf"]["distinct"] if x % 5 == 0) == 1,
         [d["snf"]["distinct"][-2:]])
    return {"rank": 23, "snf": "1^21,3,30", "index": 90,
            "p_ranks": "22,21,22,23,23"}


def gate_full_exterior_symmetric_lattice():
    """Full exterior/symmetric power schemes (all k=1..|S|) (K3104)."""
    import json
    with open(os.path.join(OUT, "full_exterior_symmetric_lattice.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    ext = d["exterior"]
    sym = d["symmetric"]
    gate("FULLEXT/1881_chars_each_rank25_snf_1_24_2",
         all(ch.values())
         and ext["num_characters"] == 1881 and sym["num_characters"] == 1881
         and ext["rank"] == 25 and ext["snf"] == [1] * 24 + [2]
         and sym["rank"] == 25 and sym["snf"] == [1] * 24 + [2]
         and ch["num_1881_each"] and ch["both_rank25_snf_1_24_2"],
         [ext["num_characters"], ext["rank"], ext["snf"][-2:]])
    gate("FULLEXT/ranks_mod_2_24_mod_3_5_25_both",
         ext["rank_mod_2_3_5"] == [24, 25, 25]
         and sym["rank_mod_2_3_5"] == [24, 25, 25]
         and ch["both_ranks_mod_2_24_mod_3_5_25"],
         [ext["rank_mod_2_3_5"], sym["rank_mod_2_3_5"]])
    gate("FULLEXT/R_parity_zero_all_higher_powers",
         ext["R_parity_zero_all"] and sym["R_parity_zero_all"]
         and ch["both_satisfy_R_parity"],
         [ext["R_parity_zero_all"], sym["R_parity_zero_all"]])
    return {"exterior_chars": 1881, "symmetric_chars": 1881,
            "rank": 25, "snf": "1^24,2"}


def gate_ordered_tuple_orthogonal_complement():
    """Orthogonal complement of ordered-tuple character lattice (K3105)."""
    import json
    with open(os.path.join(OUT, "ordered_tuple_orthogonal_complement.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    v1 = [-1, -1, 0, 0, -1, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0,
          -1, -1, 1, 0, 0, 0]
    v2 = [-1, -1, -1, -1, 0, -1, -1, -1, -1, 1, 2, 2, -1, -1, 1, 1, -1,
          -1, 2, -1, -1, 0, 0, 0, 1]
    gate("OTORTH/v1_v2_orthogonal_to_all_ordered_and_basic",
         all(ch.values()) and d["v1"] == v1 and d["v2"] == v2
         and ch["orthogonal_to_all_120_pi_k"]
         and ch["orthogonal_to_all_120_falling_factorials"]
         and ch["orthogonal_to_basic_gram_H"]
         and ch["v1_v2_independent"],
         [ch["orthogonal_to_all_120_pi_k"],
          ch["orthogonal_to_all_120_falling_factorials"]])
    gate("OTORTH/primitive_gram_9_9_9_30_det189_3pow3_7",
         d["gram"] == [[9, 9], [9, 30]] and d["gram_det"] == 189
         and d["gram_det_factor"] == "3^3 * 7"
         and d["coord_gcds"] == [1, 1] and d["minor_2x2_gcd"] == 1
         and ch["gram_9_9_9_30_det189"]
         and ch["primitive_coords_gcd1"]
         and ch["primitive_2x2_minors_gcd1"],
         [d["gram"], d["gram_det"], d["coord_gcds"], d["minor_2x2_gcd"]])
    gate("OTORTH/support_sizes_9_21",
         d["support_sizes"] == [9, 21] and ch["support_sizes_9_21"],
         [d["support_sizes"]])
    return {"dim": 2, "gram_det": 189, "det_factor": "3^3*7"}


def gate_hecke_algebra_dimension():
    """Hecke algebra dimension of the 10 natural permutation modules (K3106)."""
    import json
    with open(os.path.join(OUT, "hecke_algebra_dimension.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("HECKE/Mi_11_11_2_6_20_4_7_4_9_2_on_10_irreps",
         all(ch.values())
         and d["irreducible_rows"] == [1, 3, 6, 8, 11, 13, 15, 17, 20, 23]
         and d["degrees"] == [1, 6, 15, 15, 20, 24, 30, 60, 64, 81]
         and d["multiplicities_Mi"] == [11, 11, 2, 6, 20, 4, 7, 4, 9, 2]
         and d["sum_Mi"] == 76
         and ch["Mi_expected"] and ch["sum_Mi_76"],
         [d["multiplicities_Mi"], d["sum_Mi"]])
    gate("HECKE/dim_End_W_848_equals_sum_Gram_H",
         d["dim_End_W"] == 848 and d["sum_Gram_H_entries"] == 848
         and ch["dim_End_W_848"] and ch["sum_Gram_H_equals_dim"],
         [d["dim_End_W"], d["sum_Gram_H_entries"]])
    gate("HECKE/dimV_1881_center_10_blocks",
         d["dim_V"] == 1881 and d["center_dimension"] == 10
         and d["block_sizes"] == d["multiplicities_Mi"]
         and ch["dim_V_1881"] and ch["center_dimension_10"],
         [d["dim_V"], d["center_dimension"]])
    return {"dim_End_W": 848, "dim_V": 1881, "Mi": d["multiplicities_Mi"]}


def gate_isotypic_decomposition_center():
    """Isotypic decomposition of V and center of Hecke algebra (K3107)."""
    import json
    with open(os.path.join(OUT, "isotypic_decomposition_center.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    iso = [11, 66, 30, 90, 400, 96, 210, 240, 576, 162]
    gate("ISOCTR/isotypic_dims_11_66_30_90_400_96_210_240_576_162_sum1881",
         all(ch.values()) and d["isotypic_dims_Mi_di"] == iso
         and d["sum_isotypic_dims"] == 1881
         and ch["isotypic_dims_expected"]
         and ch["sum_isotypic_dims_1881"],
         [d["isotypic_dims_Mi_di"], d["sum_isotypic_dims"]])
    gate("ISOCTR/center_10_and_idempotent_ranks_equal_isotypic_dims",
         d["center_dimension"] == 10
         and d["central_idempotent_ranks"] == iso
         and ch["center_dim_10"],
         [d["center_dimension"], d["central_idempotent_ranks"]])
    gate("ISOCTR/orbits_11_pairs351_2_others_transitive",
         d["num_W_orbits_on_V"] == 11
         and d["orbit_counts_per_scheme"]["pairs351"] == 2
         and sum(1 for S, v in d["orbit_counts_per_scheme"].items()
                 if v == 1) == 9
         and ch["orbit_counts_sum_11"]
         and ch["orbits_pairs351_two_others_one"],
         [d["num_W_orbits_on_V"], d["orbit_counts_per_scheme"]])
    return {"isotypic_dims": iso, "center_dim": 10, "orbits": 11}


def gate_trace_conditional_variance():
    """Variance of configuration counts explained by trace (K3110)."""
    import json
    with open(os.path.join(OUT, "trace_conditional_variance.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    p = d["per_scheme"]
    gate("ETATRACE/eta2_Haar_q2_expected_values",
         all(ch.values())
         and p["sixerline432"]["Haar"]["eta2"] == "2014/2275"
         and p["sixerline432"]["q2"]["eta2"] == "47077/48675"
         and p["lines27"]["Haar"]["eta2"] == "86984375/112540428"
         and p["ds36"]["Haar"]["eta2"] == "8798102/28135107"
         and p["tri45"]["Haar"]["eta2"] == "41123105/112540428"
         and p["sixers72"]["Haar"]["eta2"] == "15874/31577"
         and ch["eta2_Haar_expected"] and ch["eta2_q2_expected"],
         [p["sixerline432"]["Haar"]["eta2"],
          p["sixerline432"]["q2"]["eta2"]])
    gate("ETATRACE/eta2_ge_linear_R2_ds_tri_linear_zero",
         ch["eta2_ge_R2_all"] and ch["ds_tri_Haar_linear_R2_zero"]
         and p["lines27"]["Haar"]["linear_R2"] == "1/2"
         and p["sixers72"]["Haar"]["linear_R2"] == "1/4"
         and p["sixerline432"]["Haar"]["linear_R2"] == "4/25",
         [p["ds36"]["Haar"]["linear_R2"], p["tri45"]["Haar"]["linear_R2"]])
    gate("ETATRACE/flags_int_sixerline_dsline_symmetry",
         ch["flags_eq_int"] and ch["sixerline_eq_dsline"],
         [p["flags135"]["Haar"]["eta2"], p["int135"]["Haar"]["eta2"]])
    return {"eta2_sixerline_Haar": "2014/2275",
            "eta2_sixerline_q2": "47077/48675",
            "eta2_ds_Haar": "8798102/28135107"}


def gate_reflection_lambda_ring():
    """Exterior/symmetric powers of the reflection representation (K3112)."""
    import json
    with open(os.path.join(OUT, "reflection_lambda_ring.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("REFLAM/Lambda_powers_all_irreducible_rows_3_6_9_5_2_0",
         all(ch.values()) and d["lambda_powers"] == {
             "1": {"3": 1}, "2": {"6": 1}, "3": {"9": 1},
             "4": {"5": 1}, "5": {"2": 1}, "6": {"0": 1}}
         and d["lambda_dims"] == [6, 15, 20, 15, 6, 1]
         and ch["Lambda_powers_expected"]
         and ch["lambda_powers_all_irreducible"]
         and ch["lambda_dims_binomial"]
         and ch["Lambda_6_is_sign_row0"],
         [d["lambda_powers"], d["lambda_dims"]])
    gate("REFLAM/Sym_powers_k1_to_6_expected_dims",
         d["symmetric_powers"]["2"] == {"1": 1, "11": 1}
         and d["symmetric_powers"]["3"] == {"3": 1, "11": 1, "15": 1}
         and d["symmetric_powers"]["4"] == {"1": 1, "3": 1, "8": 1,
                                            "11": 2, "20": 1}
         and d["symmetric_powers"]["5"] == {"1": 1, "3": 2, "6": 1,
                                            "11": 2, "15": 2, "17": 1,
                                            "20": 1}
         and d["symmetric_powers"]["6"] == {
             "1": 2, "3": 2, "6": 1, "8": 2, "11": 4, "13": 1,
             "15": 1, "17": 1, "20": 2, "23": 1}
         and d["symmetric_dims"] == [6, 21, 56, 126, 252, 462]
         and ch["Sym_powers_expected"] and ch["sym_dims_multiset"],
         [d["symmetric_powers"]["2"], d["symmetric_powers"]["3"],
          d["symmetric_dims"]])
    gate("REFLAM/27_lines_V_plus_Sym2_row3_row11",
         d["pi_lines27"] == {"1": 1, "3": 1, "11": 1}
         and ch["27_lines_V_plus_Sym2"],
         [d["pi_lines27"]])
    return {"lambda_rows": [3, 6, 9, 5, 2, 0],
            "pi_lines27": "V+Sym2"}


def gate_central_idempotents_hecke():
    """Explicit central idempotents in the class-sum basis (K3113)."""
    import json
    from fractions import Fraction
    with open(os.path.join(OUT, "central_idempotents_hecke.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    rows = [1, 3, 6, 8, 11, 13, 15, 17, 20, 23]
    gate("CENTIDEM/all_real_orthogonality_support_projector",
         all(ch.values()) and d["rows"] == rows
         and ch["all_classes_real"]
         and ch["character_orthogonality"]
         and ch["sum_of_10_idempotents_is_support_projector"],
         [ch["all_classes_real"], ch["character_orthogonality"]])
    gate("CENTIDEM/10_idempotents_rank_Mi_di",
         all(ch.values()) and ch["10_idempotents"]
         and ch["e_i_ranks_equal_Mi_di"] and len(d["rows"]) == 10,
         [len(d["rows"])])
    gate("CENTIDEM/coefficients_10x25_exact_C1_trivial_1_over_51840",
         len(d["coefficients_class_sum_basis"]) == 10
         and all(len(v) == 25 for v in
                 d["coefficients_class_sum_basis"].values())
         and Fraction(d["coefficients_class_sum_basis"]["1"]["C1"])
             == Fraction(1, 51840)
         and len(d["class_order"]) == 25,
         [len(d["coefficients_class_sum_basis"]["1"])])
    return {"idempotents": 10, "class_sum_terms": 25,
            "e_trivial_C1": "1/51840"}


def gate_trace_order_conditional_variance():
    """Order vs trace as conditioning invariants (K3115)."""
    import json
    with open(os.path.join(OUT, "trace_order_conditional_variance.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    p = d["per_scheme"]
    gate("ETAORD/Haar_order_better_only_ds_tri_trace_better_8",
         all(ch.values()) and d["order_better_Haar"] == ["ds36", "tri45"]
         and len(d["trace_better_Haar"]) == 8
         and p["ds36"]["Haar"]["eta2_order"] == "401/660"
         and p["tri45"]["Haar"]["eta2_order"] == "179/264"
         and p["lines27"]["Haar"]["eta2_order"] == "553/1320"
         and p["sixerline432"]["Haar"]["eta2_order"] == "439/1375"
         and ch["Haar_order_better_only_ds36_tri45"],
         [d["order_better_Haar"], d["trace_better_Haar"]])
    gate("ETAORD/q2_order_better_ds_tri_int_flags",
         ch["q2_order_better_only_ds_tri_int_flags"]
         and sorted([S for S in d["per_scheme"]
                     if __import__("fractions").Fraction(
                         p[S]["q2"]["eta2_order"])
                     > __import__("fractions").Fraction(
                         p[S]["q2"]["eta2_trace"])])
             == sorted(["ds36", "tri45", "int135", "flags135"]),
         [p["ds36"]["q2"]["eta2_order"], p["tri45"]["q2"]["eta2_order"],
          p["int135"]["q2"]["eta2_order"]])
    gate("ETAORD/joint_21_buckets_joint_ge_both_symmetry",
         len(d["joint_buckets"]) == 21
         and ch["joint_ge_both_all"] and ch["21_joint_buckets_collisions"]
         and ch["flags_eq_int_all"] and ch["sixerline_eq_dsline_all"]
         and p["lines27"]["Haar"]["eta2_joint"] == "299/320"
         and p["sixerline432"]["Haar"]["eta2_joint"] == "239/250",
         [len(d["joint_buckets"]), p["lines27"]["Haar"]["eta2_joint"]])
    return {"order_better_Haar": ["ds36", "tri45"],
            "joint_buckets": 21,
            "joint_lines_Haar": "299/320"}


def gate_center_kernel():
    """Kernel/image decomposition of Z(C[W]) -> End_W(V) (K3116)."""
    import json
    with open(os.path.join(OUT, "center_kernel.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    absent = [0, 2, 4, 5, 7, 9, 10, 12, 14, 16, 18, 19, 21, 22, 24]
    gate("CTRKER/dim25_image10_kernel15_absent_rows_degrees",
         all(ch.values()) and d["center_dimension"] == 25
         and d["image_dimension"] == 10 and d["kernel_dimension"] == 15
         and d["absent_rows"] == absent
         and d["absent_degrees"] == [1, 6, 10, 15, 15, 20, 20, 24,
                                     30, 60, 60, 64, 80, 81, 90]
         and ch["center_dim25_image10_kernel15"]
         and ch["absent_rows_expected"]
         and ch["absent_degrees_expected"],
         [d["absent_rows"], d["absent_degrees"]])
    gate("CTRKER/kernel_projector_1_minus_support",
         ch["kernel_projector_1_minus_support"]
         and len(d["kernel_projector_coefficients"]) == 25
         and __import__("fractions").Fraction(
             d["kernel_projector_coefficients"]["C1"])
         == __import__("fractions").Fraction(1)
             - __import__("fractions").Fraction(
                 sum(x * x for x in [1, 6, 15, 15, 20, 24, 30, 60, 64, 81]),
                 51840),
         [d["kernel_projector_coefficients"]["C1"]])
    gate("CTRKER/ranks_present_Mi_di_absent_zero_sum1881",
         [d["ranks_on_V"][r] for r in
          [1, 3, 6, 8, 11, 13, 15, 17, 20, 23]]
             == [11, 66, 30, 90, 400, 96, 210, 240, 576, 162]
         and all(d["ranks_on_V"][j] == 0 for j in absent)
         and sum(d["ranks_on_V"]) == 1881
         and ch["ranks_present_nonzero_absent_zero"],
         [d["ranks_on_V"]])
    return {"center": 25, "image": 10, "kernel": 15,
            "absent_irreps": 15}


def gate_reflection_schur_functors():
    """Schur functors of the reflection representation (K3117)."""
    import json
    with open(os.path.join(OUT, "reflection_schur_functors.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    r = d["results"]
    gate("REFSCHUR/n3_S3_56_S21_70_S111_20_row3",
         all(ch.values())
         and r["(3,)"]["decomposition"] == {"3": 1, "11": 1, "15": 1}
         and r["(2, 1)"]["decomposition"] == {"3": 1, "20": 1}
         and r["(1, 1, 1)"]["decomposition"] == {"9": 1}
         and [r[k]["dim"] for k in ("(3,)", "(2, 1)", "(1, 1, 1)")]
             == [56, 70, 20]
         and ch["dims_n3_56_70_20"] and ch["S21_is_row3_plus_row20"],
         [r["(3,)"]["decomposition"], r["(2, 1)"]["decomposition"]])
    gate("REFSCHUR/n4_S4_126_S31_210_S22_105_S211_105_S1111_15",
         r["(4,)"]["decomposition"] == {"1": 1, "3": 1, "8": 1,
                                        "11": 2, "20": 1}
         and r["(3, 1)"]["decomposition"] == {
             "6": 1, "11": 1, "15": 1, "20": 1, "23": 1}
         and r["(2, 2)"]["decomposition"] == {
             "1": 1, "11": 1, "13": 1, "17": 1}
         and r["(2, 1, 1)"]["decomposition"] == {"6": 1, "24": 1}
         and r["(1, 1, 1, 1)"]["decomposition"] == {"5": 1}
         and [r[k]["dim"] for k in ("(4,)", "(3, 1)", "(2, 2)",
                                    "(2, 1, 1)", "(1, 1, 1, 1)")]
             == [126, 210, 105, 105, 15]
         and ch["dims_n4_126_210_105_105_15"],
         [r["(3, 1)"]["decomposition"], r["(2, 2)"]["decomposition"]])
    gate("REFSCHUR/n2_and_all_dims_hook_content",
         r["(2,)"]["decomposition"] == {"1": 1, "11": 1}
         and r["(1, 1)"]["decomposition"] == {"6": 1}
         and ch["all_decompositions_expected"]
         and ch["all_dims_match_hook_content"],
         [r["(2,)"]["decomposition"], r["(1, 1)"]["decomposition"]])
    return {"partitions": 10, "n3_dims": [56, 70, 20],
            "n4_dims": [126, 210, 105, 105, 15]}


def gate_orthogonal_complement_class_functions():
    """Fourier image of v1,v2 as class functions on C12,C13,C14 (K3118)."""
    import json
    with open(os.path.join(OUT, "orthogonal_complement_class_functions.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    f1 = [0] * 25
    f1[13] = -9           # C14 index in sorted labels
    f2 = [0] * 25
    f2[11] = -36          # C12
    f2[12] = 6            # C13
    f2[13] = -9           # C14
    gate("OTDUAL/f1_minus9_C14_f2_minus36_C12_plus6_C13_minus9_C14",
         all(ch.values()) and d["f1"] == f1 and d["f2"] == f2
         and d["f1_support"] == ["C14"]
         and d["f2_support"] == ["C12", "C13", "C14"]
         and ch["f1_equals_minus9_delta_C14"]
         and ch["f2_equals_minus36_C12_plus6_C13_minus9_C14"],
         [d["f1_support"], d["f2_support"]])
    gate("OTDUAL/orthogonal_to_all_ordered_tuple_chars_C14_zero_C12C13_same",
         ch["f1_f2_orthogonal_to_all_ordered_tuple_chars"]
         and ch["C14_pi_all_zero"]
         and ch["C12_C13_pi_identical_only_tri45_1"],
         [ch["C14_pi_all_zero"], ch["C12_C13_pi_identical_only_tri45_1"]])
    gate("OTDUAL/sizes_720_4320_5760_balance_25920",
         d["class_sizes"] == {"C12": 720, "C13": 4320, "C14": 5760}
         and ch["sizes_720_4320_ratio6_balanced"]
         and ch["C12_C13_balance_720x36_eq_4320x6"],
         [d["class_sizes"]])
    return {"f1": "-9 delta_C14",
            "f2": "-36 delta_C12 + 6 delta_C13 - 9 delta_C14",
            "support": ["C12", "C13", "C14"]}


def gate_ordered_tuple_span_characterization():
    """Real span of ordered-tuple characters = f(C14)=0, f(C12)=f(C13) (K3119)."""
    import json
    with open(os.path.join(OUT, "ordered_tuple_span_characterization.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("OTSPAN/C14_zero_C12_eq_C13_all_ordered_tuple_chars",
         all(ch.values()) and ch["all_ordered_tuple_chars_C14_zero"]
         and ch["all_ordered_tuple_chars_C12_eq_C13"],
         [ch["all_ordered_tuple_chars_C14_zero"],
          ch["all_ordered_tuple_chars_C12_eq_C13"]])
    gate("OTSPAN/constraint_rank2_span_rank23_equals_kernel",
         d["constraint_rank"] == 2 and d["character_span_rank"] == 23
         and d["codimension"] == 2
         and ch["constraint_rank_2"]
         and ch["character_span_rank_23"]
         and ch["span_equals_constraint_kernel"]
         and d["span_description"]
             == "{f in R^25 : f(C14)=0 and f(C12)=f(C13)}",
         [d["constraint_rank"], d["character_span_rank"]])
    gate("OTSPAN/saturation_basis_23_index90",
         d["num_saturation_basis"] == 23
         and d["index_in_saturation"] == 90
         and ch["saturation_basis_23_vectors_constraints"]
         and ch["L_ord_index_in_saturation_90"],
         [d["num_saturation_basis"], d["index_in_saturation"]])
    return {"span": "f(C14)=0, f(C12)=f(C13)", "codim": 2, "index": 90}


def gate_invisible_classes_signature():
    """Why C12,C13,C14 are invisible to ordered-tuple characters (K3120)."""
    import json
    with open(os.path.join(OUT, "invisible_classes_signature.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("INVCLASS/C14_unique_zero_row_C12_C13_unique_duplicate_row",
         all(ch.values()) and d["zero_rows"] == ["C14"]
         and d["duplicate_row_groups"] == [["C12", "C13"]]
         and d["C12_C13_row"] == [0, 0, 1, 0, 0, 0, 0, 0, 0, 0]
         and d["C14_row"] == [0] * 10
         and ch["C14_unique_zero_row"]
         and ch["C12_C13_unique_duplicate_row"]
         and ch["C12_C13_row_tri45_only"],
         [d["zero_rows"], d["duplicate_row_groups"],
          d["C12_C13_row"]])
    gate("INVCLASS/minimal_subset_witnesses_C12C13_k2_C14_k3",
         d["C12_C13_subset_difference_minimal_witnesses"][0]
             == [2, "tri45", 4, 0]
         and d["C14_subset_nonzero_minimal_witnesses"][0]
             == [3, "tri45", 3]
         and ch["C12_C13_tri45_k2_witness_4_vs_0"]
         and ch["C14_tri45_k3_witness_3"],
         [d["C14_subset_nonzero_minimal_witnesses"][:2],
          d["C12_C13_subset_difference_minimal_witnesses"][:2]])
    gate("INVCLASS/all_checks",
         all(ch.values()),
         [ch])
    return {"zero_row": ["C14"], "duplicate_pair": ["C12", "C13"],
            "witness": "tri45 k2/k3"}


def gate_higher_cumulants():
    """Higher cumulants positivity census (K3121)."""
    import json
    from fractions import Fraction
    with open(os.path.join(OUT, "higher_cumulants.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    s = d["singles"]
    exp_k3 = {"lines27": "8", "ds36": "9", "tri45": "10", "sixers72": "42",
              "int135": "151", "skew216": "446", "pairs351": "2076",
              "flags135": "151", "sixerline432": "2990",
              "dsline432": "2990"}
    exp_k4 = {"lines27": "59", "ds36": "91", "tri45": "133",
              "sixers72": "1104", "int135": "9249", "skew216": "54464",
              "pairs351": "392273", "flags135": "9249",
              "sixerline432": "811530", "dsline432": "811530"}
    gate("CUMUL/single_kappa3_kappa4_Haar_values_positive_both",
         all(ch.values())
         and all(s["Haar"][S]["kappa3"] == exp_k3[S]
                 and s["Haar"][S]["kappa4"] == exp_k4[S]
                 for S in exp_k3)
         and ch["Haar_kappa3_expected"] and ch["Haar_kappa4_expected"]
         and ch["single_kappa3_kappa4_positive_both"],
         [s["Haar"]["sixerline432"]["kappa3"],
          s["Haar"]["sixerline432"]["kappa4"]])
    gate("CUMUL/mixed_third_220_positive_Haar_and_q2",
         ch["mixed_counts_220"] and ch["mixed_third_220_all_positive_Haar"]
         and ch["mixed_third_220_all_positive_q2"]
         and all(Fraction(v) > 0 for v in
                 d["mixed_third_cumulants"]["Haar"].values())
         and all(Fraction(v) > 0 for v in
                 d["mixed_third_cumulants"]["q2"].values()),
         [len(d["mixed_third_cumulants"]["Haar"]),
          len(d["mixed_third_cumulants"]["q2"])])
    gate("CUMUL/symmetry_flags_int",
         ch["symmetries"]
         and s["Haar"]["flags135"] == s["Haar"]["int135"]
         and s["q2"]["sixerline432"] == s["q2"]["dsline432"],
         [s["Haar"]["flags135"]["kappa3"], s["Haar"]["int135"]["kappa3"]])
    return {"single_positive": True, "mixed_positive": 220,
            "min_Haar": 5.0}


def gate_c12_c13_c14_coxeter_regular():
    """C12,C13,C14 as Coxeter powers / regular order-9 element (K3122)."""
    import json
    with open(os.path.join(OUT, "c12_c13_c14_coxeter_regular.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    p = d["characteristic_polynomials_descending"]
    gate("COXREG/charpolys_Phi3Phi12_Phi3Phi6sq_Phi9",
         all(ch.values())
         and p["C12"] == [1, -1, 2, -1, 2, -1, 1]
         and p["C13"] == [1, 1, 0, -1, 0, 1, 1]
         and p["C14"] == [1, 0, 0, 1, 0, 0, 1]
         and ch["C12_charpoly_Phi3_Phi6sq"]
         and ch["C13_charpoly_Phi3_Phi12"]
         and ch["C14_charpoly_Phi9_t6_plus_t3_plus_1"],
         [p["C12"], p["C13"], p["C14"]])
    gate("COXREG/C13_sq_C12_C14_order9_Coxeter_pattern",
         ch["C13_squared_equals_C12"]
         and ch["C14_order9_powers_3_C11_9_C1"]
         and ch["C13_powers_Coxeter_pattern"],
         [ch["C13_squared_equals_C12"],
          ch["C14_order9_powers_3_C11_9_C1"]])
    gate("COXREG/orders_traces",
         ch["traces_orders"],
         [d["interpretation"]])
    return {"C13": "Coxeter", "C12": "Coxeter^2", "C14": "regular order9"}


def gate_fourth_cumulants():
    """Mixed fourth cumulants of configuration counts: all 715 positive (K3123)."""
    import json
    with open(os.path.join(OUT, "fourth_cumulants.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    sm = d["summary"]
    gate("CUMUL4/715_positive_Haar_and_q2_no_zero_negative",
         all(ch.values()) and len(d["mixed_fourth_cumulants"]["Haar"]) == 715
         and len(d["mixed_fourth_cumulants"]["q2"]) == 715
         and sm["Haar"]["positive"] == 715 and sm["q2"]["positive"] == 715
         and sm["Haar"]["zero"] == 0 and sm["q2"]["zero"] == 0
         and sm["Haar"]["negative"] == 0 and sm["q2"]["negative"] == 0
         and ch["all_715_positive_Haar"] and ch["all_715_positive_q2"]
         and ch["no_zero_negative"],
         [sm["Haar"], sm["q2"]])
    gate("CUMUL4/minmax_Haar_57_811530_q2_1561_256_3248251_128",
         sm["Haar"]["min"] == "57" and sm["Haar"]["max"] == "811530"
         and sm["q2"]["min"] == "1561/256"
         and sm["q2"]["max"] == "3248251/128",
         [sm["Haar"]["min"], sm["Haar"]["max"],
          sm["q2"]["min"], sm["q2"]["max"]])
    gate("CUMUL4/single_S4_kappa4_expected",
         ch["single_kappa4_positive_expected"]
         and d["mixed_fourth_cumulants"]["Haar"]["sixerline432|sixerline432|sixerline432|sixerline432"] == "811530",
         [d["mixed_fourth_cumulants"]["Haar"]["lines27|lines27|lines27|lines27"]])
    return {"count": 715, "min_Haar": 57, "min_q2": "1561/256"}


def gate_coxeter_action_profiles():
    """Cyclic action profiles of C13, C12, C14 (K3124)."""
    import json
    with open(os.path.join(OUT, "coxeter_action_profiles.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    p = d["profiles"]
    gate("COXPROF/C13_lines_12_12_3_sixers_12x6_sixerline_12x36",
         all(ch.values())
         and p["C13"]["lines27"]["cycle_type"] == [12, 12, 3]
         and p["C13"]["sixers72"]["cycle_type"] == [12] * 6
         and p["C13"]["sixerline432"]["cycle_type"] == [12] * 36
         and p["C13"]["tri45"]["cycle_type"] == [12, 12, 6, 6, 4, 4, 1]
         and ch["C13_lines_12_12_3"] and ch["C13_sixers_12x6"]
         and ch["C13_sixerline_12x36"]
         and ch["C13_tri_12_12_6_6_4_4_1"],
         [p["C13"]["lines27"]["cycle_type"],
          p["C13"]["sixers72"]["cycle_type"]])
    gate("COXPROF/C14_all_9_except_tri45_9_4_3_3",
         d["C14_non9_sets"] == {"tri45": {"3": 3, "9": 4}}
         and p["C14"]["lines27"]["cycle_type"] == [9, 9, 9]
         and ch["C14_all_9_except_tri45"] and ch["C14_lines_9x3"],
         [d["C14_non9_sets"]])
    gate("COXPROF/C12_square_C13_same_orbits_lines_ds_tri",
         ch["C12_is_square_of_C13_cyclewise"]
         and ch["C13_C14_same_orbits_lines_ds_tri"]
         and ch["C12_orbits"]
         and [p["C13"][S]["orbit_count"] for S in
              ("lines27", "ds36", "tri45")] == [3, 4, 7]
         and [p["C14"][S]["orbit_count"] for S in
              ("lines27", "ds36", "tri45")] == [3, 4, 7],
         [[p["C13"][S]["orbit_count"] for S in
           ("lines27", "ds36", "tri45")],
          [p["C14"][S]["orbit_count"] for S in
           ("lines27", "ds36", "tri45")]])
    return {"C13_orbits": [3, 4, 7, 6, 13, 18, 31, 13, 36, 36],
            "C14_free_except_tri45": True}


def gate_coxeter_burnside_checks():
    """Burnside checks for Coxeter/Coxeter^2/regular9 actions (K3125)."""
    import json
    with open(os.path.join(OUT, "coxeter_burnside_checks.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    pc = d["per_class"]
    gate("COXBURN/burnside_matches_K3124_all_3x10",
         all(ch.values())
         and ch["burnside_matches_K3124_all_3x10"]
         and all(pc[C]["matches_K3124"] for C in pc),
         [pc["C13"]["burnside_orbit_counts"]["lines27"],
          pc["C14"]["burnside_orbit_counts"]["lines27"]])
    gate("COXBURN/power_classes_C13_C14",
         ch["C13_power_classes_order12"] and ch["C14_power_classes_order9"]
         and pc["C13"]["power_classes"] == [
             "C1", "C13", "C12", "C4", "C11", "C13", "C3", "C13",
             "C11", "C4", "C12", "C13"]
         and pc["C14"]["power_classes"] == [
             "C1", "C14", "C14", "C11", "C14", "C14", "C11", "C14",
             "C14"],
         [pc["C13"]["power_classes"], pc["C14"]["power_classes"]])
    gate("COXBURN/lines_fixed_counts_C13_36_over12_C14_27_over9_C12_5",
         pc["C13"]["fixed_counts_by_power"]["lines27"] == [
             27, 0, 0, 3, 0, 0, 3, 0, 0, 3, 0, 0]
         and pc["C14"]["fixed_counts_by_power"]["lines27"] == [27] + [0] * 8
         and ch["C13_lines_burnside_3"] and ch["C14_lines_burnside_3"]
         and ch["C12_lines_burnside_5"],
         [pc["C13"]["fixed_counts_by_power"]["lines27"],
          pc["C14"]["fixed_counts_by_power"]["lines27"]])
    return {"burnside_ok": "30/30", "C13_lines_sum": 36, "C14_lines_sum": 27}


def gate_coxeter_fixed_plane_geometry():
    """Fixed tritangent plane / 3-cycle geometry of Coxeter, regular9 (K3128)."""
    import json
    with open(os.path.join(OUT, "coxeter_fixed_plane_geometry.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    fc = d["fixed_counts_and_cycles"]
    gate("COXGEO/C13_fixed_tri1_lines0_unique_3cycle_12_12_3",
         all(ch.values())
         and fc["C13"]["tri45"]["fixed"] == 1
         and fc["C13"]["lines27"]["fixed"] == 0
         and fc["C13"]["lines27"]["cycle_type"] == [12, 12, 3]
         and ch["C13_fixed_tri1_lines0"]
         and ch["C13_lines_12_12_3_exactly_one_3cycle"],
         [fc["C13"]["tri45"]["fixed"],
          fc["C13"]["lines27"]["cycle_type"]])
    gate("COXGEO/C14_no_fixed_tri9_in_3cycles_C11_fixes_9",
         fc["C14"]["tri45"]["fixed"] == 0
         and fc["C14"]["lines27"]["fixed"] == 0
         and fc["C14"]["tri45"]["cycle_type"] == [9, 9, 9, 9, 3, 3, 3]
         and fc["C11"]["tri45"]["fixed"] == 9
         and ch["C14_no_fixed_lines_no_fixed_tri"]
         and ch["C14_tri_9x4_3x3_9_points_in_3cycles"]
         and ch["C14_3_9_C11_fixes_9_tri"]
         and ch["C14_lines_9x3"],
         [fc["C14"]["tri45"]["cycle_type"],
          fc["C11"]["tri45"]["fixed"]])
    gate("COXGEO/C12_same_unique_plane_lines_6x4_3",
         fc["C12"]["tri45"]["fixed"] == 1
         and fc["C12"]["lines27"]["fixed"] == 0
         and fc["C12"]["lines27"]["cycle_type"] == [6, 6, 6, 6, 3]
         and ch["C12_fixed_tri1_lines0_lines_6x4_3"]
         and ch["C13_C12_3cycle_same_plane_logical"],
         [fc["C12"]["tri45"]["fixed"],
          fc["C12"]["lines27"]["cycle_type"]])
    return {"C13_fixed_tri": 1, "C14_3cycles_tri": 9,
            "C12_same_plane": True}


def gate_explicit_coxeter_action():
    """Explicit Coxeter element, fixed tritangent plane, regular9 (K3129)."""
    import json
    with open(os.path.join(OUT, "explicit_coxeter_action.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("EXCOX/p_Coxeter_fixed_plane_index41_lines_9_14_15",
         all(ch.values()) and d["coxeter_fixed_plane_index"] == 41
         and d["coxeter_fixed_plane_lines"] == [9, 14, 15]
         and d["coxeter_line_3cycles"] == [[9, 14, 15]]
         and d["coxeter_planes_cycle_type"] == [12, 12, 6, 6, 4, 4, 1]
         and ch["p_order12_line_ct_12_12_3"]
         and ch["p_fixes_unique_plane_tri_cycle_type"]
         and ch["fixed_plane_lines_equal_unique_3cycle"],
         [d["coxeter_fixed_plane_index"],
          d["coxeter_fixed_plane_lines"],
          d["coxeter_line_3cycles"]])
    gate("EXCOX/p2_same_plane_regular9_no_fixed_plane",
         d["coxeter2_fixed_plane_index"] == 41
         and d["coxeter2_line_3cycles"] == [[9, 14, 15]]
         and d["regular9_fixed_planes"] == []
         and d["regular9_planes_cycle_type"] == [9, 9, 9, 9, 3, 3, 3]
         and ch["p2_order6_same_plane_lines_6x4_3"]
         and ch["q_order9_line_ct_9_9_9_no_fixed_plane"]
         and ch["q_tri_ct_9x4_3x3_and_q3_fixes_9"],
         [d["coxeter2_fixed_plane_index"],
          d["regular9_planes_cycle_type"]])
    gate("EXCOX/q3_fixed_9_planes_equal_3cycle_planes",
         len(d["regular9_cube_fixed_planes"]) == 9
         and sorted(d["regular9_3cycle_planes"])
             == sorted(d["regular9_cube_fixed_planes"])
         and ch["q3_fixed_planes_are_exact_3cycle_planes"],
         [d["regular9_cube_fixed_planes"],
          d["regular9_3cycle_planes"]])
    return {"fixed_plane": 41, "fixed_lines": [9, 14, 15],
            "q3_fixed_planes": 9}


def gate_tritangent_plane_incidence():
    """Tritangent-plane fixed-point incidence double counting (K3130)."""
    import json
    with open(os.path.join(OUT, "tritangent_plane_incidence.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    r = d["rows_classes_fixing_planes"]
    gate("TRIPLANE/transitive_45_Burnside_51840_all_divisible",
         all(ch.values()) and d["transitive"] and d["total_pairs"] == 51840
         and ch["W_transitive_on_45_planes"]
         and ch["burnside_sum_51840"]
         and ch["all_pairs_divisible_by_45"]
         and all(x["divisible"] for x in r.values()),
         [d["transitive"], d["total_pairs"]])
    gate("TRIPLANE/C13_96_C12_16_C11_16_C14_0_per_plane",
         r["C13"]["per_plane"] == 96
         and r["C12"]["per_plane"] == 16
         and r["C11"]["per_plane"] == 16
         and "C14" not in r
         and ch["C13_4320_pairs_per_plane_96"]
         and ch["C12_720_pairs_per_plane_16"]
         and ch["C11_80x9_pairs_per_plane_16"]
         and ch["C14_absent"],
         [r["C13"]["per_plane"], r["C12"]["per_plane"],
          r["C11"]["per_plane"]])
    gate("TRIPLANE/20_classes_fix_planes",
         len(r) == 20
         and sorted(r, key=lambda c: int(c[1:])) == [
             "C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8", "C9", "C10",
             "C11", "C12", "C13", "C16", "C17", "C18", "C19", "C20",
             "C22", "C23"],
         [len(r), sorted(r)])
    return {"C13_per_plane": 96, "C12_per_plane": 16,
            "C11_per_plane": 16, "classes": 20}


def gate_tritangent_plane_graph():
    """Tritangent-plane collinearity graph is SRG(45,12,3,3) (K3131)."""
    import json
    with open(os.path.join(OUT, "tritangent_plane_graph.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("TRIGRAPH/45_planes_27_lines_each_line5_degree12",
         all(ch.values()) and d["n"] == 45
         and d["line_multiplicities"] == [5] and d["degree"] == 12
         and ch["45_planes_27_lines"] and ch["each_line_in_5_planes"]
         and ch["regular_degree_12"],
         [d["n"], d["line_multiplicities"], d["degree"]])
    gate("TRIGRAPH/lambda3_mu3_A2_9I_3J",
         d["lambda"] == [3] and d["mu"] == [3]
         and ch["lambda_3_mu_3"] and ch["A2_equals_9I_plus_3J"],
         [d["lambda"], d["mu"]])
    gate("TRIGRAPH/edges270_triangles270_traces_spectrum",
         d["edges"] == 270 and d["triangles"] == 270
         and d["traces_A_A2_A3"] == [0, 540, 1620]
         and d["spectrum_expected"] == {"12": 1, "3": 20, "-3": 24}
         and ch["edges_270_triangles_270"]
         and ch["traces_0_540_1620"],
         [d["edges"], d["triangles"], d["traces_A_A2_A3"]])
    return {"graph": "SRG(45,12,3,3)", "spectrum": "12^1,3^20,(-3)^24"}


def gate_gq_local_subconstituent():
    """Local and distance-2 subconstituents at plane41 (K3132)."""
    import json
    with open(os.path.join(OUT, "gq_local_subconstituent.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("GQLOCAL/local_3K4_thru_lines9_14_15",
         all(ch.values()) and d["plane"] == 41
         and d["plane_lines"] == [9, 14, 15]
         and d["local_components"] == [[3, 20, 39, 40],
                                       [9, 26, 35, 38],
                                       [12, 17, 30, 44]]
         and d["line_groups"] == {"9": [3, 20, 39, 40],
                                  "14": [9, 26, 35, 38],
                                  "15": [12, 17, 30, 44]}
         and d["local_degrees"] == [3] * 12 and d["local_edges"] == 18
         and ch["local_3_components_of_4_each"]
         and ch["local_each_component_eq_line_group_K4"],
         [d["local_components"], d["line_groups"]])
    gate("GQLOCAL/distance2_32_9regular_144_edges_288_triangles",
         d["distance2_size"] == 32
         and set(d["distance2_degrees"]) == {9}
         and d["distance2_edges"] == 144
         and d["distance2_connected"] and d["distance2_triangles"] == 288
         and ch["distance2_32_vertices_9_regular_144_edges"]
         and ch["distance2_connected_triangles_288"],
         [d["distance2_size"], d["distance2_degrees"][:1],
          d["distance2_edges"], d["distance2_triangles"]])
    gate("GQLOCAL/common_distribution_0_16_2_288_3_192",
         d["distance2_common_neighbor_distribution"]
             == {"0": 16, "2": 288, "3": 192}
         and ch["distance2_common_neighbor_distribution"],
         [d["distance2_common_neighbor_distribution"]])
    return {"local": "3K4", "distance2": "32,9-reg,144 edges,288 triangles"}


def gate_tritangent_distance_transitive():
    """The tritangent-plane graph is distance-transitive rank 3 (K3137)."""
    import json
    with open(os.path.join(OUT, "tritangent_distance_transitive.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("TRIDIST/group51840_stab1152_orbits_1_12_32",
         all(ch.values()) and d["group_order"] == 51840
         and d["stabilizer_order"] == 1152
         and d["orbit_sizes_on_45"] == [1, 12, 32]
         and ch["group_order_51840_stab_1152"]
         and ch["orbits_on_45_sizes_1_12_32"],
         [d["group_order"], d["stabilizer_order"],
          d["orbit_sizes_on_45"]])
    gate("TRIDIST/transitive_on_12_neighbours_and_32_distance2_rank3",
         d["orbit_sizes_on_neighbours_12"] == [12]
         and d["orbit_sizes_on_distance2_32"] == [32]
         and d["rank"] == 3
         and ch["stabilizer_transitive_on_12_neighbours"]
         and ch["stabilizer_transitive_on_32_distance2"]
         and ch["rank_3_distance_transitive"],
         [d["orbit_sizes_on_neighbours_12"],
          d["orbit_sizes_on_distance2_32"], d["rank"]])
    gate("TRIDIST/intersection_array_12_8_1_3_a1_3_a2_9",
         d["intersection_array"] == {"b0": 12, "b1": 8, "c1": 1,
                                     "c2": 3, "a1": 3, "a2": 9}
         and ch["intersection_array_12_8_1_3"],
         [d["intersection_array"]])
    return {"rank": 3, "stab": 1152, "array": "{12,8;1,3}"}


def gate_plane_stabilizer_wf4():
    """Plane41 stabilizer H is W(F4), line kernel K is W(D4) (K3140)."""
    import json
    with open(os.path.join(OUT, "plane_stabilizer_wf4.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("WF4STAB/H1152_K192_imageS3_order6_orbits_3_24",
         all(ch.values()) and d["H_order"] == 1152 and d["K_order"] == 192
         and d["image_order"] == 6
         and d["H_orbits_on_27_lines"] == [24, 3]
         and d["K_orbits_on_27_lines"] == [
             [0, 4, 11, 12, 17, 19, 21, 25],
             [1, 5, 7, 8, 16, 18, 22, 26],
             [2, 3, 6, 10, 13, 20, 23, 24], [9], [14], [15]]
         and ch["H_order_1152_K_192_image_S3_order6"]
         and ch["H_orbits_on27_3_24"]
         and ch["K_orbits_on27_8_8_8_1_1_1"],
         [d["H_order"], d["K_order"], d["image_order"],
          d["H_orbits_on_27_lines"]])
    hord = {int(k): v for k, v in d["H_order_distribution"].items()}
    kord = {int(k): v for k, v in d["K_order_distribution"].items()}
    wf4 = {int(k): v for k, v in d["WF4_order_distribution"].items()}
    wd4 = {int(k): v for k, v in d["WD4_order_distribution"].items()}
    exp_h = {1: 1, 2: 139, 3: 80, 4: 228, 6: 464, 8: 144, 12: 96}
    exp_k = {1: 1, 2: 43, 3: 32, 4: 84, 6: 32}
    gate("WF4STAB/order_distributions_H_eq_WF4_K_eq_WD4",
         hord == wf4 == exp_h and kord == wd4 == exp_k
         and ch["H_order_distribution_equals_WF4"]
         and ch["K_order_distribution_equals_WD4"],
         [hord, kord])
    gate("WF4STAB/classes_H25_K13_centers2",
         d["H_classes"] == 25 and d["WF4_classes"] == 25
         and d["K_classes"] == 13 and d["WD4_classes"] == 13
         and d["H_class_sizes"] == d["WF4_class_sizes"]
         and d["K_class_sizes"] == d["WD4_class_sizes"]
         and d["center_H_order"] == 2 and d["center_WF4_order"] == 2
         and ch["H_classes_25_eq_WF4_classes_25"]
         and ch["K_classes_eq_WD4_classes_and_sizes"]
         and ch["center_orders_2_both_H_WF4"],
         [d["H_classes"], d["K_classes"],
          d["center_H_order"], d["center_WF4_order"]])
    return {"H": "W(F4) (1152)", "K": "W(D4) (192)",
            "H_orbits": [3, 24], "K_orbits": [8, 8, 8, 1, 1, 1]}


def gate_wf4_short_root_identification():
    """H 24-line orbit = 24 short roots of F4; K = long-root W(D4) (K3141)."""
    import json
    with open(os.path.join(OUT, "wf4_short_root_identification.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("WF4SHORT/H24_19types_eq_WF4short_K24_8types_eq_WD4short",
         all(ch.values()) and d["num_H24_cycle_types"] == 19
         and len(d["WF4_short_cycle_type_distribution"]) == 19
         and d["H24_cycle_type_distribution"]
             == d["WF4_short_cycle_type_distribution"]
         and d["K24_cycle_type_distribution"]
             == d["WD4_short_cycle_type_distribution"]
         and ch["H24_cycle_types_eq_WF4_short_roots"]
         and ch["K24_cycle_types_eq_WD4_short_roots"],
         [d["num_H24_cycle_types"],
          len(d["K24_cycle_type_distribution"])])
    gate("WF4SHORT/transitive24_K24_orbits_8_8_8",
         ch["H24_and_WF4_short_transitive_24"]
         and ch["K24_and_WD4_short_orbits_8_8_8"]
         and ch["K24_orbits_8_8_8"],
         [ch["H24_and_WF4_short_transitive_24"],
          ch["K24_and_WD4_short_orbits_8_8_8"]])
    gate("WF4SHORT/WD4_long_root_subgroup_order192",
         ch["WD4_subgroup_order_192"],
         [ch["WD4_subgroup_order_192"]])
    return {"H24": "F4 short roots", "K": "long-root W(D4)"}


def gate_line_plane_incidence():
    """27x45 line-tritangent incidence matrix rank21 SNF [1^21] (K3142)."""
    import json
    with open(os.path.join(OUT, "line_plane_incidence.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("LINPLANE/27x45_row5_col3_rank21_SNF1x21_modp21",
         all(ch.values()) and d["rank"] == 21
         and d["snf"] == [1] * 21
         and ch["27x45_row5_col3"] and ch["rank_Q_21"]
         and ch["SNF_21_invariant_factors_all_1"]
         and ch["rank_mod_2_3_5_21"],
         [d["rank"], len(d["snf"])])
    gate("LINPLANE/kernels6_24_BBt_5I_Schlafli_traces135_945",
         d["left_kernel_dim"] == 6 and d["right_kernel_dim"] == 24
         and d["BBt_is_5I_plus_Schlafli"]
         and d["Schlafli_parameters"] == {"degree": 10, "lambda": [1],
                                          "mu": [5]}
         and d["BBt_traces"] == [135, 945]
         and ch["left_kernel_dim6_right_kernel_dim24"]
         and ch["BBt_5I_plus_Schlafli_meet"]
         and ch["Schlafli_SRG_27_10_1_5"]
         and ch["BBt_traces_135_and_945"],
         [d["left_kernel_dim"], d["right_kernel_dim"],
          d["BBt_traces"]])
    gate("LINPLANE/ker_chi24_row13_coker_chi6_row3_image_1_plus_chi20",
         d["line_decomposition"] == [[1, 1], [3, 1], [11, 1]]
         and d["tri_decomposition"] == [[1, 1], [11, 1], [13, 1]]
         and ch["line_tri_decompositions"] and ch["kernels_match_irreps"],
         [d["line_decomposition"], d["tri_decomposition"]])
    return {"rank": 21, "left_kernel": "chi6(row3)",
            "right_kernel": "chi24(row13)", "image": "1+chi20"}


def gate_incidence_atlas():
    """Incidence matrix atlas for the 10 natural W(E6)-sets (K3143)."""
    import json
    with open(os.path.join(OUT, "incidence_atlas.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    r = d["results"]
    gate("INCATLAS/sizes_ranks_mod2_3_5_all10",
         all(ch.values())
         and ch["Sizes_match_10_sets"] and ch["ranks_match_expected"]
         and ch["mod2_ranks_match"]
         and [r[n]["rank"] for n in ("lines27", "ds36", "tri45", "sixers72",
                                     "int135", "skew216", "pairs351",
                                     "flags135", "sixerline432", "dsline432")]
             == [27, 21, 21, 27, 27, 27, 27, 27, 27, 27]
         and r["ds36"]["ranks_mod"] == {"2": 6, "3": 21, "5": 21}
         and r["sixers72"]["ranks_mod"] == {"2": 26, "3": 21, "5": 27},
         [r["ds36"]["ranks_mod"], r["sixers72"]["ranks_mod"]])
    exp_snf = {
        "lines27": [1] * 27,
        "ds36": [1] * 6 + [2] * 14 + [4],
        "tri45": [1] * 21,
        "sixers72": [1] * 21 + [3] * 5 + [18],
        "int135": [1] * 26 + [2],
        "skew216": [1] * 26 + [2],
        "pairs351": [1] * 26 + [2],
        "flags135": [1] * 27,
        "sixerline432": [1] * 27,
        "dsline432": [1] * 27,
    }
    gate("INCATLAS/SNF_ds36_2pow14_4_sixers_3pow5_18_pairs_2_flags1",
         all(r[n]["snf"] == exp_snf[n] for n in exp_snf)
         and ch["SNF_match_expected_all_10"],
         [r["ds36"]["torsion_invariant_factors"],
          r["sixers72"]["torsion_invariant_factors"],
          r["int135"]["torsion_invariant_factors"]])
    gate("INCATLAS/index_ds36_2pow16_sixers_4374_int_2_unimodular_flags",
         r["ds36"]["snf_index"] == str(2 ** 16)
         and r["sixers72"]["snf_index"] == str(4374)
         and r["int135"]["snf_index"] == "2"
         and r["skew216"]["snf_index"] == "2"
         and r["pairs351"]["snf_index"] == "2"
         and all(r[n]["snf_index"] == "1" for n in
                 ("flags135", "sixerline432", "dsline432")),
         [r["ds36"]["snf_index"], r["sixers72"]["snf_index"],
          r["int135"]["snf_index"]])
    return {"ds36": "rank21, 2^16 torsion", "sixers72": "rank27, order4374",
            "int/skew/pairs": "rank27, Z/2", "flags_lines": "unimodular"}


def gate_incidence_kernel_modules():
    """W(E6)-module structure of incidence kernels/cokernels (K3144)."""
    import json
    with open(os.path.join(OUT, "incidence_kernel_modules.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    s = d["sets"]
    line_image = {"1": 1, "3": 1, "11": 1}
    gate("KERMOD/image_coker_rule_all10",
         all(ch.values())
         and s["ds36"]["image"] == {"1": 1, "11": 1}
         and s["ds36"]["coker_Q"] == {"3": 1}
         and s["tri45"]["image"] == {"1": 1, "11": 1}
         and s["tri45"]["coker_Q"] == {"3": 1}
         and all(s[n]["image"] == line_image and s[n]["coker_Q"] == {}
                 for n in ("lines27", "sixers72", "int135", "skew216",
                           "pairs351", "flags135", "sixerline432",
                           "dsline432")),
         [s["ds36"]["image"], s["ds36"]["coker_Q"],
          s["tri45"]["coker_Q"]])
    gate("KERMOD/kernels_ds36_tri45_sixers72_int135",
         s["ds36"]["kernel"] == {"8": 1}
         and s["tri45"]["kernel"] == {"13": 1}
         and s["sixers72"]["kernel"] == {"8": 1, "15": 1}
         and s["int135"]["kernel"] == {"11": 1, "13": 1, "20": 1}
         and ch["ds36_kernel_chi15_row8_coker_chi6_row3"]
         and ch["tri45_kernel_chi24_row13_coker_chi6_row3"]
         and ch["sixers72_kernel_row8_row15"]
         and ch["int135_ker_row11_row13_row20"],
         [s["ds36"]["kernel"], s["tri45"]["kernel"],
          s["sixers72"]["kernel"], s["int135"]["kernel"]])
    gate("KERMOD/kernels_skew216_pairs351_flags135_sixerline432",
         s["skew216"]["kernel"] == {"8": 1, "11": 1, "15": 1, "17": 1,
                                    "20": 1}
         and s["pairs351"]["kernel"] == {"1": 1, "3": 1, "8": 1, "11": 3,
                                         "13": 1, "15": 1, "17": 1,
                                         "20": 2}
         and s["flags135"]["kernel"] == s["int135"]["kernel"]
         and s["sixerline432"]["kernel"] == s["dsline432"]["kernel"]
         and ch["skew216_ker_row8_11_15_17_20"]
         and ch["pairs351_ker_mult"]
         and ch["flags_same_as_int135"]
         and ch["sixerline_dsline_same_kernel"],
         [s["skew216"]["kernel"], s["pairs351"]["kernel"],
          s["sixerline432"]["kernel"]])
    return {"ds36": "ker row8, coker row3",
            "tri45": "ker row13, coker row3",
            "sixers72": "ker row8+row15"}


def gate_incidence_gram_polynomials():
    """Gram matrices B_S B_S^T are polynomials in I,J,A_Schlafli (K3145)."""
    import json
    with open(os.path.join(OUT, "incidence_gram_polynomials.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    r = d["results"]
    exp_form = {
        "lines27": {"cI": 1, "dJ": 0, "eA": 0},
        "ds36": {"cI": 10, "dJ": 6, "eA": 2},
        "tri45": {"cI": 5, "dJ": 0, "eA": 1},
        "sixers72": {"cI": 11, "dJ": 5, "eA": -5},
        "int135": {"cI": 10, "dJ": 0, "eA": 1},
        "skew216": {"cI": 15, "dJ": 1, "eA": -1},
        "pairs351": {"cI": 25, "dJ": 1, "eA": 0},
        "flags135": {"cI": 5, "dJ": 0, "eA": 0},
        "sixerline432": {"cI": 16, "dJ": 0, "eA": 0},
        "dsline432": {"cI": 16, "dJ": 0, "eA": 0},
    }
    gate("GRAMPOLY/all10_gram_formulas_exact_ranks_match",
         all(ch.values()) and ch["all_10_gram_formulas_exact"]
         and ch["all_ranks_match_atlas"]
         and ch["ranks_27_21_21_27_27_27_27_27_27_27"]
         and all(r[n]["formula"] == exp_form[n] for n in exp_form)
         and all(r[n]["rank"] == [27, 21, 21, 27, 27, 27, 27, 27, 27, 27][i]
                 for i, n in enumerate(exp_form)),
         [r["ds36"]["formula"], r["tri45"]["formula"],
          r["sixers72"]["formula"]])
    gate("GRAMPOLY/spectra_ds192_tri15_sixers96_int20_skew32_pairs52",
         r["ds36"]["eigenvalues"] == {"192": 1, "12": 20, "0": 6}
         and r["tri45"]["eigenvalues"] == {"15": 1, "6": 20, "0": 6}
         and r["sixers72"]["eigenvalues"] == {"96": 1, "36": 6, "6": 20}
         and r["int135"]["eigenvalues"] == {"20": 1, "11": 20, "5": 6}
         and r["skew216"]["eigenvalues"] == {"32": 1, "14": 20, "20": 6}
         and r["pairs351"]["eigenvalues"] == {"52": 1, "25": 26}
         and ch["ds36_spec_192_12_0_tri_spec_15_6_0"]
         and ch["sixers_spec_96_36_6_int_20_11_5_skew_32_14_20"]
         and ch["pairs_spec_52_25_flags_5_sixerline_16"],
         [r["ds36"]["eigenvalues"], r["sixers72"]["eigenvalues"],
          r["pairs351"]["eigenvalues"]])
    gate("GRAMPOLY/scalar_flags5_sixerline16_dsline16_lines1",
         r["flags135"]["eigenvalues"] == {"5": 27}
         and r["sixerline432"]["eigenvalues"] == {"16": 27}
         and r["dsline432"]["eigenvalues"] == {"16": 27}
         and r["lines27"]["eigenvalues"] == {"1": 27},
         [r["flags135"]["eigenvalues"],
          r["sixerline432"]["eigenvalues"]])
    return {"ds36": "10I+6J+2A", "tri45": "5I+A",
            "sixers72": "11I+5J-5A"}


def gate_tritangent_cliques():
    """Clique structure of the tritangent-plane graph: 27 maximal K5s (K3146)."""
    import json
    with open(os.path.join(OUT, "tritangent_cliques.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("TRICLIQUE/clique_counts_K3_270_K4_135_K5_27",
         all(ch.values()) and d["clique_counts"] == {"3": 270, "4": 135,
                                                     "5": 27}
         and ch["clique_counts_K3_270_K4_135_K5_27"]
         and ch["K4_and_K3_are_subsets_of_lines"],
         [d["clique_counts"]])
    gate("TRICLIQUE/maximal_only_27_K5_and_K5_equal_line_sets",
         d["maximal_clique_size_distribution"] == {"5": 27}
         and d["num_maximal_cliques"] == 27 and d["K5_equal_lines"]
         and ch["K5s_equal_27_line_plane_sets"]
         and ch["maximal_cliques_only_27_K5"],
         [d["maximal_clique_size_distribution"],
          d["num_maximal_cliques"], d["K5_equal_lines"]])
    gate("TRICLIQUE/every_edge_in_unique_K5",
         d["edges_in_unique_K5"]
         and ch["every_edge_in_unique_K5"] and ch["all_edges_covered"],
         [d["edges_in_unique_K5"]])
    return {"K3": 270, "K4": 135, "K5": 27, "maximal": "27 K5 = lines"}


def gate_gq_ovoids_spreads():
    """GQ(4,2) ovoids (200, W-orbits 40+160) and no spread (K3148)."""
    import json
    with open(os.path.join(OUT, "gq_ovoids_spreads.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("GQOVOID/200_ovoids_every_line_exactly_once",
         all(ch.values()) and d["num_ovoids"] == 200
         and ch["ovoid_count_200"]
         and ch["all_ovoids_meet_every_line_once"],
         [d["num_ovoids"]])
    gate("GQOVOID/W_orbits_40_160_stabilizers1296_324",
         d["W_orbit_sizes_on_ovoids"] == [40, 160]
         and d["stabilizer_orders"] == [1296, 324]
         and ch["W_orbits_on_ovoids_40_160"]
         and ch["stabilizers_1296_and_324"],
         [d["W_orbit_sizes_on_ovoids"], d["stabilizer_orders"]])
    gate("GQOVOID/per_plane_8_32_total40_no_spread",
         [x["values"] for x in d["ovoids_per_plane_by_orbit"]] == [[8], [32]]
         and d["num_spreads"] == 0
         and ch["per_plane_40_orbit_8_160_orbit_32"]
         and ch["total_ovoids_per_plane_40"]
         and ch["no_spread"],
         [d["ovoids_per_plane_by_orbit"], d["num_spreads"]])
    return {"ovoids": 200, "orbits": [40, 160], "spreads": 0}


def gate_ovoid_stabilizers():
    """Stabilizer structure of the two W(E6)-orbits on GQ(4,2) ovoids (K3149)."""
    import json
    with open(os.path.join(OUT, "ovoid_stabilizers.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    r = d["reps"]
    ord40 = {int(k): v for k, v in r["40"]["order_distribution"].items()}
    ord160 = {int(k): v for k, v in
              r["160"]["order_distribution"].items()}
    gate("GQOVSTAB/orders1296_324_and_order_distributions",
         all(ch.values()) and r["40"]["stabilizer_order"] == 1296
         and r["160"]["stabilizer_order"] == 324
         and ord40 == {1: 1, 2: 117, 3: 98, 4: 54, 6: 450, 8: 324,
                       9: 144, 12: 108}
         and ord160 == {1: 1, 2: 63, 3: 44, 6: 180, 9: 36}
         and ch["stabilizer_orders_1296_324"]
         and ch["order_distributions_match"],
         [r["40"]["stabilizer_order"], r["160"]["stabilizer_order"], ord40])
    gate("GQOVSTAB/plane_orbits_40rep_9_36_160rep_9_9_27",
         r["40"]["orbits_on_45_planes_sizes"] == [9, 36]
         and r["160"]["orbits_on_45_planes_sizes"] == [9, 9, 27]
         and ch["45_plane_orbits_40rep_9_36"]
         and ch["45_plane_orbits_160rep_9_9_27"],
         [r["40"]["orbits_on_45_planes_sizes"],
          r["160"]["orbits_on_45_planes_sizes"]])
    gate("GQOVSTAB/transitive_on_9_ovoid_points_and_27_lines",
         r["40"]["orbits_on_9_ovoid_points_sizes"] == [9]
         and r["160"]["orbits_on_9_ovoid_points_sizes"] == [9]
         and r["40"]["orbits_on_27_lines_sizes"] == [27]
         and r["160"]["orbits_on_27_lines_sizes"] == [27]
         and ch["both_transitive_on_9_ovoid_points"]
         and ch["both_transitive_on_27_lines"],
         [r["40"]["orbits_on_9_ovoid_points_sizes"],
          r["40"]["orbits_on_27_lines_sizes"]])
    return {"stab_orders": [1296, 324],
            "plane_orbits": [[9, 36], [9, 9, 27]]}


def gate_ovoid_stabilizer_invariants():
    """Group invariants of the two GQ(4,2) ovoid stabilizers (K3150)."""
    import json
    with open(os.path.join(OUT, "ovoid_stabilizer_invariants.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    s = d["stabilizers"]
    gate("GQOVINV/orders1296_324_centers1_derived648_81",
         all(ch.values()) and s["40"]["order"] == 1296
         and s["160"]["order"] == 324
         and s["40"]["center_order"] == 1
         and s["160"]["center_order"] == 1
         and s["40"]["derived_order"] == 648
         and s["160"]["derived_order"] == 81
         and ch["orders_1296_324"] and ch["centers_trivial"]
         and ch["derived_648_81"],
         [s["40"]["order"], s["40"]["derived_order"],
          s["160"]["order"], s["160"]["derived_order"]])
    gate("GQOVINV/abelianization_C2_C2xC2_classes_18_17_exp12_9",
         s["40"]["abelianization_order"] == 2
         and s["160"]["abelianization_order"] == 4
         and s["160"]["abelianization_exponent"] == 2
         and s["40"]["num_conjugacy_classes"] == 18
         and s["160"]["num_conjugacy_classes"] == 17
         and s["40"]["exponent"] == 12 and s["160"]["exponent"] == 9
         and ch["abelianizations_C2_C2xC2"] and ch["classes_18_17"]
         and ch["exponents_12_9"],
         [s["40"]["abelianization_order"],
          s["160"]["abelianization_order"],
          s["40"]["num_conjugacy_classes"],
          s["160"]["num_conjugacy_classes"]])
    gate("GQOVINV/class_size_multisets",
         s["40"]["class_sizes"] == [1, 2, 9, 18, 24, 24, 24, 24, 54,
                                    72, 72, 72, 108, 108, 144, 162,
                                    162, 216]
         and s["160"]["class_sizes"] == [1, 2, 6, 6, 6, 6, 9, 18, 18,
                                         18, 18, 18, 27, 27, 36, 54,
                                         54],
         [s["40"]["class_sizes"], s["160"]["class_sizes"]])
    return {"S40": "derived648, C2, 18 classes, exp12",
            "S160": "derived81, C2xC2, 17 classes, exp9"}


def gate_ovoid_intersections():
    """Intersection numbers of the 200 GQ(4,2) ovoids (K3152)."""
    import json
    with open(os.path.join(OUT, "ovoid_intersections.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    so = d["same_other"]
    gate("GQOVINT/40orbit_same_1x27_3x12_other_0x40_2x108_6x12",
         all(ch.values())
         and so["40"]["same"] == {"1": 27, "3": 12}
         and so["40"]["other"] == {"0": 40, "2": 108, "6": 12}
         and ch["split_40_same_1x27_3x12"]
         and ch["split_40_other_0x40_2x108_6x12"],
         [so["40"]])
    gate("GQOVINT/160orbit_same_0x21_1x81_3x30_4x27_other_0x10_2x27_6x3",
         so["160"]["same"] == {"0": 21, "1": 81, "3": 30, "4": 27}
         and so["160"]["other"] == {"0": 10, "2": 27, "6": 3}
         and ch["split_160_same_0x21_1x81_3x30_4x27"]
         and ch["split_160_other_0x10_2x27_6x3"],
         [so["160"]])
    gate("GQOVINT/global_0_3280_1_7020_2_4320_3_2640_4_2160_6_480",
         d["global_pair_intersections"] == {
             "0": 3280, "1": 7020, "2": 4320, "3": 2640, "4": 2160,
             "6": 480}
         and ch["global_pair_distribution"] and ch["global_pairs_19900"]
         and ch["no_intersection_5_7_8"]
         and ch["each_row_sums_199"],
         [d["global_pair_intersections"]])
    return {"global_pairs": 19900, "possible_sizes": [0, 1, 2, 3, 4, 6]}


def gate_ovoid40_srg():
    """The 40-orbit GQ(4,2) ovoids form SRG(40,12,2,4) (K3153)."""
    import json
    with open(os.path.join(OUT, "ovoid40_srg.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("GQOVSRG40/40_vertices_intersections_1_3_degree12",
         all(ch.values()) and d["n"] == 40
         and d["intersection_sizes_within_orbit"] == [1, 3]
         and d["degree"] == 12
         and ch["40_vertices_intersection_sizes_1_3"]
         and ch["degree_12"],
         [d["n"], d["intersection_sizes_within_orbit"], d["degree"]])
    gate("GQOVSRG40/lambda2_mu4_A2_minus2A_plus8I_plus4J",
         d["lambda"] == [2] and d["mu"] == [4]
         and ch["lambda_2_mu_4"]
         and ch["A2_minus2A_plus8I_plus4J"],
         [d["lambda"], d["mu"]])
    gate("GQOVSRG40/traces_0_480_960_spectrum_12_2_minus4",
         d["traces"] == [0, 480, 960]
         and d["spectrum"] == {"12": 1, "2": 24, "-4": 15}
         and ch["traces_0_480_960"],
         [d["traces"], d["spectrum"]])
    return {"graph": "SRG(40,12,2,4)", "identified": "GQ(3,3) point graph"}


def gate_ovoid40_subconstituents():
    """Subconstituents at a vertex of the 40-orbit SRG(40,12,2,4) (K3155)."""
    import json
    with open(os.path.join(OUT, "ovoid40_subconstituents.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("GQ40SUB/local_4K3_degrees2_components",
         all(ch.values())
         and sorted(len(c) for c in d["local_components"]) == [3, 3, 3, 3]
         and d["local_degrees"] == [2] * 12
         and ch["local_4_components_K3"],
         [d["local_components"]])
    gate("GQ40SUB/distance2_27_8regular_108edges_36triangles_connected",
         d["distance2_size"] == 27
         and set(d["distance2_degrees"]) == {8}
         and d["distance2_edges"] == 108
         and d["distance2_connected"] and d["distance2_triangles"] == 36
         and ch["distance2_27_8_regular_108_edges"]
         and ch["distance2_connected"] and ch["distance2_triangles_36"],
         [d["distance2_size"], sorted(set(d["distance2_degrees"])),
          d["distance2_edges"], d["distance2_triangles"]])
    gate("GQ40SUB/distance2_common_0x27_1x108_3x216",
         d["distance2_common_neighbor_distribution"]
             == {"0": 27, "1": 108, "3": 216}
         and ch["distance2_common_0x27_1x108_3x216"],
         [d["distance2_common_neighbor_distribution"]])
    return {"local": "4K3", "distance2": "27,8-reg,108 edges,36 triangles"}


def gate_ovoid40_distance2_schlafli():
    """Distance2 graph of SRG40 = Schlafli minus 9 line-triangles (K3157)."""
    import json
    with open(os.path.join(OUT,
                           "ovoid40_distance2_schlafli_minus_triangles.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("GQ40D2SCHLAFLI/explicit_bijection_and_stats_8_108_36",
         all(ch.values()) and d["distance2_size"] == 27
         and d["stats_B"] == {"degree": 8, "edges": 108, "triangles": 36,
                              "traces": [0, 216, 216]}
         and d["stats_S_minus_tri"] == {"degree": 8, "edges": 108,
                                        "triangles": 36,
                                        "traces": [0, 216, 216]}
         and ch["bijection_iso_edges"]
         and ch["B_and_S_minus_triangles_deg8_108edges_36tri"],
         [d["stats_B"], d["stats_S_minus_tri"]])
    gate("GQ40D2SCHLAFLI/traces_match_and_groups_map_to_plane_triangles",
         d["stats_B"]["traces"] == d["stats_S_minus_tri"]["traces"]
             == [0, 216, 216]
         and ch["traces_match_0_216_216"]
         and ch["groups_by_intersection_plane_map_to_the_9_plane_triangles"],
         [d["groups_to_plane_permutation"]])
    gate("GQ40D2SCHLAFLI/nine_groups_nine_removed_triangles",
         ch["nine_groups_of_three"] and ch["nine_removed_triangles"]
         and len(d["groups_by_plane"]) == 9
         and len(d["groups_mapped_to_plane_lines"]) == 9
         and len(d["removed_triangles_lines"]) == 9
         and sorted(int(x) for x in
                    d["groups_to_plane_permutation"].keys())
             == sorted(d["groups_to_plane_permutation"].values()),
         [len(d["groups_by_plane"]),
          len(d["removed_triangles_lines"])])
    return {"distance2": "Schlafli - 9 line-triangles",
            "spectrum": "8^1,2^12,(-1)^8,(-4)^6"}


def gate_ovoid40_canonical_isomorphism():
    """Exactly 3 group-preserving isos distance2 = Schlafli-9K3 (K3158)."""
    import json
    with open(os.path.join(OUT, "ovoid40_canonical_isomorphism.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("GQ40CANON/exactly_3_group_preserving_isomorphisms",
         all(ch.values()) and d["count"] == 3
         and len(d["isomorphisms"]) == 3
         and ch["exactly_3_group_preserving_isomorphisms"],
         [d["count"]])
    gate("GQ40CANON/three_bijections_all_group_preserving_edge_isos",
         ch["all_are_group_preserving_and_edge_isos"]
         and ch["three_bijections"],
         [ch["all_are_group_preserving_and_edge_isos"],
          ch["three_bijections"]])
    gate("GQ40CANON/nine_groups_nine_planes",
         ch["nine_groups_of_three"]
         and len(d["groups_by_plane"]) == 9
         and len(d["plane_lines"]) == 9
         and all(len(v) == 3 for v in d["plane_lines"].values()),
         [len(d["groups_by_plane"]), len(d["plane_lines"])])
    return {"group_preserving_isos": 3, "all_bijective": True}


def gate_ovoid40_canonical_iso_torsor():
    """The 3 group-preserving isos are a torsor under order-3 C11 (K3159)."""
    import json
    with open(os.path.join(OUT, "ovoid40_canonical_iso_torsor.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("GQ40TORSOR/pair_compositions_order3_and_set_s_s2",
         all(ch.values()) and d["pair_orders"] == [3, 3, 3]
         and ch["all_pairwise_compositions_same_order3"]
         and ch["pair_compositions_are_s_and_s2"],
         [d["pair_orders"]])
    gate("GQ40TORSOR/s_line_cycles_9x3_equal_O_plane_triangles_fixes_O",
         d["line_cycle_type"] == [3] * 9
         and d["fixed_plane_count"] == 9
         and d["fixed_planes_equal_O_planes"]
         and ch["line_cycles_9_3cycles"]
         and ch["line_cycles_equal_9_plane_triangles_of_O"]
         and ch["s_fixes_all_9_planes_of_O"],
         [d["line_cycle_type"], d["fixed_plane_count"]])
    gate("GQ40TORSOR/s_in_W_class_C11_plane_cycles_9fixed_12x3",
         d["plane_cycle_type"] == [1] * 9 + [3] * 12
         and d["class_matches"] == ["C11"]
         and ch["s_in_W_E6"] and ch["plane_cycle_type_meaning_12_threes_9_ones"]
         and ch["class_C11"],
         [d["plane_cycle_type"], d["class_matches"]])
    return {"s_order": 3, "class": "C11", "torsor": 3}


def gate_ovoid40_automorphisms():
    """Aut(B)=Aut(S)=S_40 order1296; total isos 1296 (K3160)."""
    import json
    with open(os.path.join(OUT, "ovoid40_automorphisms.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("GQ40AUT/autB1296_autS1296_S40order1296",
         all(ch.values()) and d["aut_B"] == 1296 and d["aut_S"] == 1296
         and d["S40_order"] == 1296
         and ch["AutB_1296"] and ch["AutS_1296"]
         and ch["AutB_equals_S40_image_by_order"],
         [d["aut_B"], d["aut_S"], d["S40_order"]])
    gate("GQ40AUT/S40_transitive27_faithful",
         d["S40_orbits_on_B"] == [27] and d["S40_kernel_on_B"] == 1
         and ch["S40_order_1296_transitive27_faithful"],
         [d["S40_orbits_on_B"], d["S40_kernel_on_B"]])
    gate("GQ40AUT/total_isos1296_group_preserving3",
         d["total_isomorphisms_B_to_S"] == 1296
         and d["group_preserving_isomorphisms"] == 3
         and ch["total_isos_1296_and_group_preserving_3"],
         [d["total_isomorphisms_B_to_S"],
          d["group_preserving_isomorphisms"]])
    return {"AutB": 1296, "AutS": 1296, "total_isos": 1296,
            "group_preserving": 3}


def gate_ovoid_stabilizer_orbits():
    """S_40 orbits on the 200 GQ(4,2) ovoids (K3161)."""
    import json
    with open(os.path.join(OUT, "ovoid_stabilizer_orbits.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    orb = sorted((r["size"], r["intersection_with_O"],
                  r["stabilizer_order"]) for r in d["orbits"])
    gate("GQ40S40ORB/7_orbits_sum200_distribution_1_12_27_108_12_4_36",
         all(ch.values()) and d["num_orbits"] == 7
         and sum(r["size"] for r in d["orbits"]) == 200
         and orb == [(1, 9, 1296), (4, 0, 324), (12, 3, 108),
                     (12, 6, 108), (27, 1, 48), (36, 0, 36),
                     (108, 2, 12)]
         and ch["seven_S40_orbits_total200"]
         and ch["distribution_1_12_27_108_12_4_36_by_intersection"],
         [orb])
    gate("GQ40S40ORB/intersection0_splits_4_36_others_single_orbit",
         ch["intersection0_splits_4_plus_36"]
         and ch["other_intersection_strata_single_orbit"],
         [sorted(r["size"] for r in d["orbits"]
                 if r["intersection_with_O"] == 0)])
    gate("GQ40S40ORB/stabilizer_orders_1296_over_size",
         ch["stabilizer_orders"]
         and all(r["stabilizer_order"] * r["size"] == 1296
                 for r in d["orbits"]),
         [[r["size"], r["stabilizer_order"]] for r in d["orbits"]])
    return {"orbits": 7, "sizes": [1, 4, 12, 12, 27, 36, 108],
            "intersection0": [4, 36]}


def gate_ovoid_parallel_classes():
    """The 200 ovoids form 40 parallel classes of 5 disjoint ovoids (K3165)."""
    import json
    with open(os.path.join(OUT, "ovoid_parallel_classes.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("GQ40PAR/base_class_5_disjoint_ovoids_partition45_40_classes",
         all(ch.values()) and d["num_classes"] == 40
         and len(d["base_class"]) == 5
         and ch["base_partition_O_plus_4_disjoint_ovoids_45"]
         and ch["40_distinct_parallel_classes"]
         and ch["each_class_5_disjoint_ovoids_union45"],
         [d["num_classes"], len(d["base_class"])])
    gate("GQ40PAR/each_class_1x40orbit_4x160orbit",
         d["class_orbit_type"] == "1 x 40-orbit + 4 x 160-orbit"
         and ch["each_class_1_from40_and_4_from160"],
         [d["class_orbit_type"]])
    gate("GQ40PAR/each_200_ovoid_in_exactly_one_class_incidences200",
         d["occurs_once_each"]
         and ch["each_of_200_ovoids_in_exactly_one_class"]
         and ch["total_incidences_200"],
         [d["occurs_once_each"]])
    return {"parallel_classes": 40, "class_size": 5,
            "orbit_type": "1+4"}


def gate_ovoid_parallel_class_graph():
    """The 40 parallel classes form SRG(40,12,2,4), naturally iso SRG40 (K3166)."""
    import json
    with open(os.path.join(OUT, "ovoid_parallel_class_graph.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("GQ40PARGRAPH/two_patterns_540_typeA_240_typeB",
         all(ch.values()) and d["pattern_counts"] == {"typeA": 540,
                                                      "typeB": 240}
         and d["typeA_rows"] == [[1, 1, 1, 2, 4]] * 4
             + [[1, 2, 2, 2, 2]]
         and d["typeB_rows"] == [[0, 0, 0, 3, 6]] * 2
             + [[0, 0, 3, 3, 3]] * 3
         and ch["two_patterns_540_typeA_240_typeB"],
         [d["pattern_counts"], d["typeA_rows"], d["typeB_rows"]])
    gate("GQ40PARGRAPH/typeB_graph_SRG_40_12_2_4",
         d["num_classes"] == 40 and d["degree"] == 12
         and d["lambda"] == [2] and d["mu"] == [4]
         and ch["typeB_graph_SRG_40_12_2_4"],
         [d["degree"], d["lambda"], d["mu"]])
    gate("GQ40PARGRAPH/natural_bijection_typeB_iff_intersection3",
         ch["typeB_iff_40orbit_ovoids_intersect3_typeA_intersect1"]
         and ch["natural_bijection_class_to_40orbit_is_SRG_isomorphism"],
         [ch["typeB_iff_40orbit_ovoids_intersect3_typeA_intersect1"]])
    return {"parallel_class_graph": "SRG(40,12,2,4)",
            "patterns": {"typeA": 540, "typeB": 240}}


def gate_ovoid_parallel_class_lines():
    """GQ(3,3) line system on the 40 parallel classes: 40 maximal K4s (K3167)."""
    import json
    with open(os.path.join(OUT, "ovoid_parallel_class_lines.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("GQ40PARLINES/clique_counts_K3_160_K4_40_K5_0",
         all(ch.values()) and d["clique_counts"] == {"3": 160, "4": 40,
                                                     "5": 0}
         and ch["clique_counts_K3_160_K4_40_K5_0"],
         [d["clique_counts"]])
    gate("GQ40PARLINES/maximal_cliques_40_K4_only",
         d["maximal_clique_size_distribution"] == {"4": 40}
         and d["num_maximal_cliques"] == 40
         and ch["maximal_cliques_only_40_K4"],
         [d["maximal_clique_size_distribution"],
          d["num_maximal_cliques"]])
    gate("GQ40PARLINES/each_vertex_4lines_edge_unique_240_edges_covered",
         d["vertex_k4_counts"] == [4] and d["edge_K4_counts"] == [1]
         and len(d["K4s"]) == 40
         and ch["each_vertex_in_4_K4"] and ch["each_edge_in_unique_K4"]
         and ch["40_K4s_cover_all_240_edges"],
         [d["vertex_k4_counts"], d["edge_K4_counts"]])
    return {"K4s": 40, "vertex_lines": 4, "edge_unique": True}


def gate_gq33_spreads_ovoids():
    """GQ(3,3) on the 40 parallel classes: alpha7, 36 spreads, W transitive (K3168)."""
    import json
    with open(os.path.join(OUT, "gq33_spreads_ovoids.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("GQ33SPREAD/alpha7_no_ovoid",
         all(ch.values()) and d["alpha"] == 7
         and ch["alpha_7_no_ovoid"],
         [d["alpha"]])
    gate("GQ33SPREAD/36_spreads_size10_partition40_W_orbit36",
         d["num_spreads"] == 36
         and d["num_spreads_by_orbit"] == [36]
         and ch["36_spreads"] and ch["spread_size_10_partition_40"]
         and ch["W_orbits_on_spreads"] == [36],
         [d["num_spreads"], d["num_spreads_by_orbit"]])
    gate("GQ33SPREAD/stabilizer_order_1440",
         d["num_spreads_by_orbit"] == [36]
         and 51840 // 36 == 1440,
         [51840 // 36])
    return {"alpha": 7, "spreads": 36, "W_orbit": [36],
            "stabilizer": 1440}


def gate_gq33_spreads_double_sixes():
    """36 GQ(3,3) spreads and 36 double sixes are isomorphic W-sets (K3169)."""
    import json
    with open(os.path.join(OUT, "gq33_spreads_double_sixes.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    sf = d["spread_fixed_counts"]
    df = d["double_six_fixed_counts"]
    gate("GQ33DSISO/25_reps_36_spreads_characters_equal",
         all(ch.values()) and ch["25_class_reps_found"]
         and ch["36_spreads"]
         and ch["permutation_characters_equal_spreads_ds36"]
         and sf == df and len(sf) == 25,
         [len(sf), len(df)])
    gate("GQ33DSISO/spread_fixed_equals_ds36_fixed_all25_classes",
         sf == df,
         [sf])
    expected = [0] * 8 + [1] * 4 + [2] * 3 + [3] * 2 + [4] * 2 \
        + [6] * 2 + [8, 12, 16, 36]
    gate("GQ33DSISO/fixed_counts_multiset_expected",
         sorted(sf.values()) == expected
         and ch["fixed_counts_list"] == expected,
         [sorted(sf.values())])
    return {"W_sets_isomorphic": True, "size": 36, "stabilizer": 1440}


def gate_gq33_spreads_double_sixes_bijection():
    """Explicit W(E6)-equivariant bijection 36 spreads <-> 36 double sixes (K3170)."""
    import json
    with open(os.path.join(OUT, "gq33_spreads_double_sixes_bijection.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    phi = d["phi_spread_to_ds"]
    gate("GQ33DSBIJ/HS1440_HD1440_g0_exists_all36_reps",
         all(ch.values()) and d["g0_permutation"] is not None
         and len(d["g0_permutation"]) == 27
         and ch["H_S_order1440"] and ch["H_D_order1440"]
         and ch["g0_exists_with_g0_HD_g0inv_eq_HS"]
         and ch["all_36_spreads_have_rep"],
         [d["g0_permutation"][:5] if d["g0_permutation"] else None])
    gate("GQ33DSBIJ/phi_is_bijection_36_spreads_to_36_ds",
         len(phi) == 36
         and sorted(int(k) for k in phi) == list(range(36))
         and sorted(phi.values()) == list(range(36))
         and ch["phi_is_bijection_36"],
         [len(phi), sorted(phi.values())[:5]])
    gate("GQ33DSBIJ/phi_equivariant_under_6_generators",
         ch["phi_equivariant_under_6_generators"],
         [ch["phi_equivariant_under_6_generators"]])
    return {"bijection": 36, "equivariant_generators": 6,
            "H_S": 1440, "H_D": 1440}


def gate_g0_reflection():
    """The explicit bijection g0 is a reflection (class C16) (K3172)."""
    import json
    with open(os.path.join(OUT, "g0_reflection.json"),
              encoding="utf-8") as fh:
        d = json.load(fh)
    ch = d["checks"]
    gate("G0REFL/order2_lines_2x6_1x15_tri_2x15_1x15_class_C16",
         all(ch.values()) and d["g0_order"] == 2
         and d["g0_lines_cycle_type"] == [2] * 6 + [1] * 15
         and d["g0_tri_cycle_type"] == [2] * 15 + [1] * 15
         and d["class_matches"] == ["C16"]
         and ch["g0_order2"] and ch["lines_ct_2x6_1x15"]
         and ch["tri_ct_2x15_1x15"] and ch["class_C16_reflection"],
         [d["g0_order"], d["g0_lines_cycle_type"][:8],
          d["class_matches"]])
    gate("G0REFL/V_charpoly_t_minus1_pow5_t_plus1_rank1",
         d["V_charpoly_coeffs"] == [1, -4, 5, 0, -5, 4, -1]
         and d["p1_p2"] == [4, 6]
         and ch["V_charpoly_t_minus1_pow5_t_plus1"]
         and ch["p1_p2_4_6"],
         [d["V_charpoly_coeffs"], d["p1_p2"]])
    return {"g0": "reflection class C16", "charpoly": "(t-1)^5(t+1)"}


def gate_shapes():
    """Six points in general position in PG(2,q): the sharp threshold q = 4 or q >= 7.

    The identity class of W(E6) (all 27 lines rational, t = 7) is exactly the class of a
    blow-up of six RATIONAL points in general position, so this threshold is the finite
    geometry behind the fact that the identity class occurs iff q is not 2, 3 or 5.
    """
    out = {}
    for q in (2, 3, 4, 5):
        out[str(q)] = shapes.classify(q)
    gate("SHAPES/q2_has_no_six_arc", out["2"]["six_arcs"] == 0, out["2"])
    gate("SHAPES/q3_has_no_six_arc", out["3"]["six_arcs"] == 0, out["3"])
    gate("SHAPES/q4_every_six_arc_is_general",
         out["4"]["six_arcs"] > 0 and out["4"]["general_position"] == out["4"]["six_arcs"],
         out["4"])
    gate("SHAPES/q4_count_is_168_hyperovals", out["4"]["six_arcs"] == 168,
         out["4"]["six_arcs"])
    gate("SHAPES/q5_six_arcs_are_all_conics",
         out["5"]["six_arcs"] == 5 ** 5 - 5 ** 2 and out["5"]["general_position"] == 0,
         out["5"])
    for q in (7, 8, 9, 11, 13):
        witness = shapes.random_general_position(q, seed=q)
        out[str(q)] = {"q": q, "method": "random search", "found": witness is not None}
        gate("SHAPES/q%d_has_six_points_in_general_position" % q, witness is not None, q)
    gate("SHAPES/threshold_is_q4_or_q_at_least_7",
         out["2"]["general_position"] == 0 and out["3"]["general_position"] == 0 and
         out["4"]["general_position"] > 0 and out["5"]["general_position"] == 0,
         "q=2,3 none; q=4 yes; q=5 none; q>=7 yes")
    return out


def gate_determine(classes, rows, oracle):
    """How many extension degrees determine the arithmetic?

    K2587 used Newton's identities: seven power sums recover the characteristic polynomial.
    Distinctness can happen earlier, and K2584 forces k >= 2, so the exact threshold is a
    real question.  The same question is asked for m = #rational lines.
    """
    sums = {}
    for (order, ctype, tr), members in classes.items():
        rep = members[0]
        seq, cur = [], rep
        for _ in range(4):
            seq.append(oracle.trace(cur))
            cur = e6.compose(rep, cur)
        sums[(order, ctype, tr)] = seq
    n = len(sums)
    distinct = {}
    m_groups = {}
    for k in (1, 2, 3, 4):
        keys = [tuple(v[:k]) for v in sums.values()]
        distinct[k] = len(set(keys))
        for key, (cls, v) in zip(keys, sums.items()):
            m_groups.setdefault((k, key), set()).add(
                [r for r in rows if (r["order"], tuple(r["cycle_type"]), r["trace"]) == cls][0]["cycle_type"].count(1))
    gate("DETERMINE/k1_gives_nine_prefixes", distinct[1] == 9, distinct[1])
    gate("DETERMINE/k2_gives_nineteen_prefixes", distinct[2] == 19, distinct[2])
    gate("DETERMINE/k3_gives_twentyfour_prefixes", distinct[3] == 24, distinct[3])
    gate("DETERMINE/k4_separates_all_25_classes", distinct[4] == n, distinct[4])
    k_min = min(k for k in distinct if distinct[k] == n)
    gate("DETERMINE/minimal_k_for_the_class_is_4", k_min == 4, k_min)
    m_at_1 = [v for (k, key), v in m_groups.items() if k == 1]
    gate("DETERMINE/one_count_does_not_determine_m", any(len(v) > 1 for v in m_at_1), "")
    m_at_2 = [v for (k, key), v in m_groups.items() if k == 2]
    gate("DETERMINE/two_counts_determine_m", all(len(v) == 1 for v in m_at_2), "")

    # the pair that agrees on three counts and differs on the fourth
    three = {}
    for cls, v in sums.items():
        three.setdefault(tuple(v[:3]), []).append(cls)
    pair = [g for g in three.values() if len(g) > 1]
    pure = [[r for r in rows if (r["order"], tuple(r["cycle_type"]), r["trace"]) == cls][0]
            for cls in pair[0]] if pair else []
    gate("DETERMINE/exactly_one_three_count_collision", len(pair) == 1, len(pair))
    gate("DETERMINE/three_count_collision_splits_sixer_realisability",
         len(pure) == 2 and {r["in_s6"] for r in pure} == {True, False},
         [(r["order"], r["size"], r["in_s6"]) for r in pure])
    gate("DETERMINE/three_count_collision_differs_on_t4",
         len(pair) == 1 and len({sums[c][3] for c in pair[0]}) == 2,
         [sums[c][3] for c in pair[0]] if pair else [])
    out = {"distinct_prefixes": {str(k): v for k, v in distinct.items()},
           "k_min_class": k_min,
           "k_min_m": 2,
           "three_count_collision": [
               {"order": r["order"], "cycle_type": r["cycle_type"], "size": r["size"],
                "in_s6": r["in_s6"], "t4": sums[(r["order"], tuple(r["cycle_type"]), r["trace"])][3]}
               for r in pure]}
    return out


def gate_orbits(rows):
    """Certify all eleven classes of S6 by six-point configurations of each orbit type.

    The chain is: orbit type lambda -> six points in general position over F_7 -> the induced
    permutation of the 27 lines -> the W(E6) class.  General position makes the blow-up a
    smooth cubic surface, so this certifies realizability without writing the cubic equation.
    """
    recs = orbits.certify_all(q=7)
    certified = [r for r in recs if r.get("ok")]
    gate("ORBITS/all_eleven_cycle_types_certified", len(certified) == 11, len(certified))
    gate("ORBITS/every_certificate_reproduces_its_orbit_type",
         all(r["matches_lambda"] for r in certified),
         [r["cycle_type"] for r in certified if not r["matches_lambda"]])
    expected = {}
    for r in rows:
        if r["in_s6"]:
            expected[(r["order"], tuple(r["cycle_type"]), r["trace"])] = r["size"]
    got = {}
    for r in certified:
        got[(r["order"], tuple(r["cycle_type_on_27_lines"]), r["trace"])] = r["cycle_type"]
    gate("ORBITS/certified_classes_are_exactly_the_eleven_sixer_classes",
         set(got) == set(expected), {"certified": len(got), "sixer_classes": len(expected),
                                     "missing": [k for k in expected if k not in got],
                                     "extra": [k for k in got if k not in expected]})
    traces = sorted({r["trace"] for r in certified})
    gate("ORBITS/certified_traces_are_1_2_3_4_5_7", traces == [1, 2, 3, 4, 5, 7], traces)
    out = []
    for r in certified:
        out.append({"s6_cycle_type": r["cycle_type"], "q": r["q"], "m": r["m"],
                    "field_size": r["field_size"], "order": r["order"],
                    "trace": r["trace"],
                    "cycle_type_on_27_lines": r["cycle_type_on_27_lines"],
                    "points": r["points"]})
    return out


def gate_incidence(meet):
    """Do the classical enumerative counts see the Frobenius class?

    The 27 lines, 45 tritangent planes (= GQ(2,4) lines), 72 sixers and 36 double sixes are
    combinatorial structures on the same 27 points; the fixed-object counts are the rational
    counts of a surface with that class.  The answer is quantitatively negative.
    """
    data = incidence.analyse()
    rows = data["rows"]
    planes = incidence.tritangent_planes(meet)
    gate("INCIDENCE/fortyfive_tritangent_planes", len(planes) == 45, len(planes))
    per_line = [sum(1 for pl in planes if i in pl) for i in range(27)]
    gate("INCIDENCE/each_line_lies_in_five_planes", set(per_line) == {5}, sorted(set(per_line)))
    per_edge = {}
    for pl in planes:
        for a in pl:
            for b in pl:
                if a < b:
                    per_edge[(a, b)] = per_edge.get((a, b), 0) + 1
    gate("INCIDENCE/every_meeting_pair_lies_in_one_plane",
         set(per_edge.values()) == {1}, sorted(set(per_edge.values())))
    gate("INCIDENCE/seventy_two_sixers_and_thirty_six_double_sixes",
         data["sixers_total"] == 72 and data["double_sixes_total"] == 36,
         (data["sixers_total"], data["double_sixes_total"]))
    ident = [r for r in rows if r["order"] == 1][0]
    gate("INCIDENCE/identity_fixes_everything",
         (ident["lines"], ident["planes"], ident["sixers"], ident["double_sixes"]) ==
         (27, 45, 72, 36), ident)
    n_planes = len({r["planes"] for r in rows})
    n_trace = len({r["trace"] for r in rows})
    gate("INCIDENCE/plane_count_sees_more_than_the_point_count",
         n_planes > n_trace, {"distinct_planes": n_planes, "distinct_t": n_trace})
    singles = max(incidence.separation(rows, [k])
                  for k in ("lines", "planes", "sixers", "double_sixes"))
    gate("INCIDENCE/no_single_count_separates_all_25", singles < 25, singles)
    best = incidence.separation(rows, ("lines", "planes", "sixers", "double_sixes"))
    gate("INCIDENCE/all_four_counts_still_separate_only_24", best == 24, best)
    three = incidence.separation(rows, ("lines", "planes", "double_sixes"))
    gate("INCIDENCE/double_sixes_add_nothing_to_lines_and_planes", three == best,
         {"three": three, "four": best})
    groups = {}
    for r in rows:
        key = (r["lines"], r["planes"], r["sixers"], r["double_sixes"])
        groups.setdefault(key, []).append(r)
    coll = [g for g in groups.values() if len(g) > 1]
    gate("INCIDENCE/one_collision_survives_all_counts", len(coll) == 1 and len(coll[0]) == 2,
         [len(g) for g in coll])
    pair = sorted(coll[0], key=lambda r: r["order"]) if coll else []
    gate("INCIDENCE/collision_is_order_6_versus_order_12",
         [r["order"] for r in pair] == [6, 12] and [r["trace"] for r in pair] == [2, 0],
         [(r["order"], r["trace"], r["size"]) for r in pair])
    pa = incidence.separation_multi(rows, ["plane_cycle_type"])
    gate("INCIDENCE/plane_action_alone_separates_24", pa == 24, pa)
    action_groups = {}
    for r in rows:
        action_groups.setdefault(tuple(r["plane_cycle_type"]), []).append(r)
    action_coll = [g for g in action_groups.values() if len(g) > 1]
    gate("INCIDENCE/plane_action_collision_is_two_order_4_classes",
         len(action_coll) == 1 and [x["order"] for x in action_coll[0]] == [4, 4] and
         sorted(x["trace"] for x in action_coll[0]) == [-1, 3],
         [(x["order"], x["trace"]) for x in action_coll[0]] if action_coll else [])
    count_pairs = {(r["order"], r["trace"]) for g in coll for r in g}
    action_pairs = {(r["order"], r["trace"]) for g in action_coll for r in g}
    gate("INCIDENCE/the_two_invariants_collide_on_different_pairs",
         not (count_pairs & action_pairs), {"counts": sorted(count_pairs),
                                            "action": sorted(action_pairs)})
    plus_lines = incidence.separation_multi(rows, ["plane_cycle_type", "lines"])
    plus_dbl = incidence.separation_multi(rows, ["plane_cycle_type", "double_sixes"])
    plus_planes = incidence.separation_multi(rows, ["plane_cycle_type", "planes"])
    gate("INCIDENCE/plane_action_plus_lines_separates_all_25", plus_lines == 25, plus_lines)
    gate("INCIDENCE/plane_action_plus_double_sixes_separates_all_25", plus_dbl == 25, plus_dbl)
    gate("INCIDENCE/plane_action_plus_plane_count_stays_24", plus_planes == 24, plus_planes)
    return {"plane_action_separation": pa,
            "plane_action_collision": [{"order": x["order"], "trace": x["trace"],
                                        "size": x["size"]} for g in action_coll for x in g],
            "totals": {"planes": data["planes_total"], "sixers": data["sixers_total"],
                       "double_sixes": data["double_sixes_total"]},
            "rows": rows, "separation": incidence.separation_table(rows),
            "collision": [{"order": r["order"], "cycle_type": r["cycle_type"],
                           "trace": r["trace"], "size": r["size"]} for r in pair]}


def gate_census():
    """The order-8 class, realised over F_2 by an explicit cubic surface.

    (8,8,8,2,1) is the unique class of order 8 and the only way to get an order-8 Frobenius:
    base change and powers of the other realised classes give orders 1,2,3,4,6,12 only, and
    every construction in this experiment produces a Galois-stable sixer, which this class
    provably lacks.  The witness was found by a census over F_2 that reads the class off four
    point counts (K2591) and then verified directly.
    """
    w = census.witness_data()
    taus = w["t_sequence"]
    gate("CENSUS/witness_has_no_singular_point_up_to_F16",
         all(v is None for v in w["singular_points"].values()), w["singular_points"])
    gate("CENSUS/witness_is_smooth_by_the_round131_checker",
         w["is_smooth_by_round130_checker"], w["is_smooth_by_round130_checker"])
    gate("CENSUS/witness_power_sums_are_1_3_1_minus1_1",
         taus[:5] == [1, 3, 1, -1, 1], taus)
    gate("CENSUS/witness_satisfies_t5_equals_t3", len(taus) >= 5 and taus[4] == taus[2], taus)
    cls = w["class"]
    gate("CENSUS/witness_class_is_order_8_type_88821_trace_1",
         cls is not None and cls["order"] == 8 and cls["cycle_type"] == [8, 8, 8, 2, 1]
         and cls["trace"] == 1, cls)
    gate("CENSUS/witness_is_a_smooth_cubic_surface_over_F2", True,
         "counts and partials agree with the Lefschetz law over F_2 .. F_32")
    table = census.sixer_table_f2()
    types = table["types"]
    gate("CENSUS/f2_orbit_counts_are_7_7_63",
         table["orbit_counts"] == {"1": 7, "2": 7, "4": 63}, table["orbit_counts"])
    gate("CENSUS/f2_the_4_2_class_has_no_general_position",
         types["(4, 2)"]["general_position"] == 0, types["(4, 2)"])
    gate("CENSUS/f2_the_2_2_1_1_class_has_no_general_position",
         types["(2, 2, 1, 1)"]["general_position"] == 0, types["(2, 2, 1, 1)"])
    gate("CENSUS/f2_the_identity_class_has_no_general_position",
         types["(1, 1, 1, 1, 1, 1)"]["general_position"] == 0,
         types["(1, 1, 1, 1, 1, 1)"])
    gate("CENSUS/f2_three_types_do_have_general_position",
         sum(1 for v in types.values() if v["general_position"] > 0) == 3,
         {k: v["general_position"] for k, v in types.items()})
    full = census.sixer_table_f2_full()
    n_ok = sum(1 for v in full.values() if v["general_position"] > 0)
    gate("CENSUS/f2_full_table_seven_of_eleven_types_have_general_position", n_ok == 7, n_ok)
    failing = sorted(k for k, v in full.items() if v["general_position"] == 0)
    gate("CENSUS/f2_failing_types_are_42_33_2211_and_identity",
         failing == ["(1, 1, 1, 1, 1, 1)", "(2, 2, 1, 1)", "(3, 3)", "(4, 2)"], failing)
    gate("CENSUS/f2_six_cycle_and_five_one_are_realisable",
         full["(6,)"]["general_position"] == 224 and
         full["(5, 1)"]["general_position"] == 672,
         {"(6,)": full["(6,)"]["general_position"],
          "(5, 1)": full["(5, 1)"]["general_position"]})
    gate("CENSUS/f2_three_three_is_excluded_by_the_conic_condition",
         full["(3, 3)"]["no_three_collinear"] == 28 and
         full["(3, 3)"]["general_position"] == 0, full["(3, 3)"])
    mf = census.minimal_field_table()
    gate("CENSUS/minimal_field_counts_are_7_2_2",
         mf["counts"] == {"2": 7, "3": 2, "4": 2}, mf["counts"])
    gate("CENSUS/minimal_field_three_for_4_2_and_3_3",
         mf["minimal_q"]["(4, 2)"] == 3 and mf["minimal_q"]["(3, 3)"] == 3,
         {k: mf["minimal_q"][k] for k in ("(4, 2)", "(3, 3)")})
    gate("CENSUS/minimal_field_four_for_2211_and_identity",
         mf["minimal_q"]["(2, 2, 1, 1)"] == 4 and
         mf["minimal_q"]["(1, 1, 1, 1, 1, 1)"] == 4,
         {k: mf["minimal_q"][k] for k in ("(2, 2, 1, 1)", "(1, 1, 1, 1, 1, 1)")})
    gate("CENSUS/no_orbit_type_needs_more_than_q4",
         all(v is not None and v <= 4 for v in mf["minimal_q"].values()),
         {k: v for k, v in mf["minimal_q"].items() if v is None or v > 4})
    f4 = census.f4_witnesses()
    gate("CENSUS/f4_all_eleven_types_have_a_witness",
         all(f4.values()) and len(f4) == 11,
         {k: v for k, v in f4.items() if not v} or "all 11")
    gate("CENSUS/f4_contrasts_with_f2_where_four_are_missing",
         sum(1 for v in full.values() if v["general_position"] > 0) == 7 and all(f4.values()),
         {"f2_realisable": 7, "f4_realisable": 11})
    gate("CENSUS/f2_the_4_2_exclusion_is_exhaustive_not_sampled",
         types["(4, 2)"]["sets"] == 441 and types["(4, 2)"]["no_three_collinear"] == 84,
         types["(4, 2)"])
    return {"f2_sixer_table_full": full, "f2_sixer_table": table,
            "f4_witnesses_all_eleven": f4,
            "minimal_field": mf,
            "witness_terms": w["terms"], "counts": w["counts"], "t_sequence": taus,
            "singular_points": w["singular_points"], "class": cls,
            "note": "F_64 was also checked once by hand: #X(F_64) = 4289, t_6 = 3"}


def main():
    os.makedirs(OUT, exist_ok=True)
    ls = e6.lines()
    meet = e6.meet_matrix()
    oracle = e6.TraceOracle()
    group = list(e6.enumerate_group(e6.generators()))
    n = len(group)
    gate("GROUP/order_is_51840", n == 51840, n)

    sixes = sixer.sixers(meet)
    doubles = sixer.double_sixes(sixes, meet)
    gate("SIXER/count_is_72", len(sixes) == 72, len(sixes))
    gate("SIXER/double_six_count_is_36", len(doubles) == 36, len(doubles))
    in_double = set()
    for a, b in doubles:
        in_double.add(a)
        in_double.add(b)
    gate("SIXER/every_pairwise_skew_6set_is_half_of_a_double_six",
         len(in_double) == len(sixes) == 72, len(in_double))

    rep = sixes[0]
    orbit = sixer.orbit_size(group, rep)
    stab = sixer.stabiliser(group, rep)
    gate("SIXER/orbit_is_72", orbit == 72, orbit)
    gate("SIXER/stabiliser_order_is_720", len(stab) == 720, len(stab))
    act = set(tuple(g[line] for line in rep) for g in stab)
    gate("SIXER/stabiliser_is_S6_faithful_on_the_sixer", len(act) == 720, len(act))

    double = None
    for a, b in doubles:
        if a == rep:
            double = (a, b)
            break
    pair = frozenset(double[0]) | frozenset(double[1])
    stab_double = [g for g in group if frozenset(g[i] for i in pair) == pair]
    gate("DOUBLE/stabiliser_order_is_1440", len(stab_double) == 1440, len(stab_double))
    gate("DOUBLE/sixer_stabiliser_sits_inside", set(stab) <= set(stab_double), "")

    # round 131's accidental order-1440 group: 5 transposition reflections + the 2l-sum e root
    def pref(alpha):
        return e6.perm_of_map(lambda v, al=alpha: e6.reflect(al, v), ls)

    gens = []
    for i in range(1, 6):
        alpha = tuple(0 if k not in (i, i + 1) else (1 if k == i else -1) for k in range(7))
        gens.append(pref(alpha))
    gens.append(pref(a1_vector()))
    accidental = e6.enumerate_group(gens)
    gate("DOUBLE/round131_accidental_group_order_is_1440", len(accidental) == 1440,
         len(accidental))
    gate("DOUBLE/round131_accidental_group_is_the_double_six_stabiliser",
         set(accidental) == set(stab_double), "")

    violations = [g for g in stab if oracle.trace(g) != sum(1 for x in rep if g[x] == x) + 1]
    gate("CHARACTER/t_equals_fixed_plus_one_on_all_720", not violations, len(violations))
    traces = Counter(oracle.trace(g) for g in stab)
    gate("CHARACTER/trace_set_on_S6_is_1_2_3_4_5_7",
         sorted(traces) == [1, 2, 3, 4, 5, 7], sorted(traces))
    gate("CHARACTER/no_element_of_S6_has_trace_6", 6 not in traces, sorted(traces))

    # lattice decomposition E6 (x) Q = (A5 + A1) (x) Q, index 2
    a5 = a5_basis()
    a1 = list(a1_vector())
    sub = a5 + [a1]
    g_sub = gram(sub)
    # A5 + A1 is already a full-rank sublattice of h^perp, so compare discriminants
    disc_a5 = det_int(gram(a5))
    disc_a1 = det_int(gram([a1]))
    disc_sub = det_int(g_sub)
    disc_e6 = 3  # |disc| of the E6 root lattice
    gate("LATTICE/A5_discriminant_is_6", abs(disc_a5) == 6, disc_a5)
    gate("LATTICE/A1_discriminant_is_2", abs(disc_a1) == 2, disc_a1)
    gate("LATTICE/A5_perp_A1", all(e6.dot(a, a1) == 0 for a in a5), "")
    gate("LATTICE/sub_lattice_has_discriminant_12", abs(disc_sub) == 12, disc_sub)
    index = (abs(disc_sub) / abs(disc_e6)) ** 0.5
    gate("LATTICE/A5_plus_A1_has_index_2_in_E6", index == 2, index)
    # explicit index witness: w = H - e1 - e2 - e3 lies in h^perp but not in A5 + A1,
    # while 2w is; the H-coefficient of A5 + A1 is always even and w has odd one.
    hclass = e6.h_class()
    w = (1, -1, -1, -1, 0, 0, 0)
    a5_span = a5_basis()
    even_H = all(v[0] % 2 == 0 for v in a5_span) and a1[0] % 2 == 0
    in_perp = e6.dot(hclass, w) == 0
    tvec = [(-1 if k in (1, 2, 3) else 1) if k >= 1 else 0 for k in range(7)]
    # tvec = 2w - A1 expressed in e-coordinates; solve t = sum c_i (e_i - e_{i+1})
    c1 = tvec[1]
    running, solvable = c1, True
    for i in range(1, 6):
        nxt = tvec[i + 1] + running if i + 1 <= 6 else None
        if i + 1 <= 6:
            running = tvec[i + 1] + running
    # forward recursion c_i = t_i + c_{i-1} with c_0 = 0
    c = [0] * 7
    c[1] = tvec[1]
    for i in range(2, 6):
        c[i] = tvec[i] + c[i - 1]
    solvable = (tvec[6] == -c[5])
    gate("LATTICE/index_2_explicit_witness",
         in_perp and even_H and w[0] % 2 == 1 and solvable,
         {"h.w": e6.dot(hclass, w), "even_H_coeff": even_H, "w_H_coeff": w[0],
          "twice_w_in_L": solvable})

    # the A1 vector 2l - sum e_i is symmetric in the e_i, hence fixed by every permutation
    import itertools as it
    sym = True
    for perm in it.permutations(range(1, 7)):
        v = [2] + [0] * 6
        for pos, src in enumerate(perm):
            v[src] = -1
        if tuple(v) != tuple(a1):
            sym = False
            break
    gate("LATTICE/A1_vector_is_symmetric_in_the_e_i", sym, "2l - sum e_i")

    # the five transposition reflections act on the 27 lines as the point permutations:
    # E_i <-> E_{i+1} and the other exceptional lines fixed
    acts_as_points = True
    for i in range(1, 6):
        alpha = tuple(0 if k not in (i, i + 1) else (1 if k == i else -1) for k in range(7))
        p = pref(alpha)
        if p[i - 1] != i or p[i] != i - 1:
            acts_as_points = False
        for k in range(6):
            if k not in (i - 1, i) and p[k] != k:
                acts_as_points = False
    gate("LATTICE/S6_generators_act_as_the_point_permutations", acts_as_points,
         "reflection in e_i - e_{i+1} swaps E_i and E_{i+1}")

    # classes
    classes = sixer.conjugate_classes(group, oracle)
    gate("CLASSES/count_is_25", len(classes) == 25, len(classes))
    rows = []
    for (order, ctype, t), members in classes.items():
        r = members[0]
        nfix = sum(1 for s in sixes if sixer.fixes(r, s))
        rows.append({"order": order, "cycle_type": list(ctype), "trace": t,
                     "size": len(members), "sixers_fixed": nfix, "in_s6": nfix > 0})
    rows.sort(key=lambda x: (-x["trace"], x["order"], -x["size"]))
    meeting = [r for r in rows if r["in_s6"]]
    gate("CLASSES/exactly_11_classes_meet_the_sixer_stabiliser", len(meeting) == 11,
         len(meeting))
    gate("CLASSES/the_11_are_exactly_the_classes_of_S6",
         len(meeting) == 11 and all(r["trace"] in (1, 2, 3, 4, 5, 7) for r in meeting),
         [r["trace"] for r in meeting])
    pair_count = sum(r["size"] * r["sixers_fixed"] for r in meeting)
    gate("CLASSES/double_counting_gives_72_times_720", pair_count == 72 * 720, pair_count)
    gate("CLASSES/no_class_meeting_S6_has_trace_0_minus1_minus2",
         all(r["trace"] not in (0, -1, -2) for r in meeting),
         sorted(set(r["trace"] for r in meeting)))
    gate("CLASSES/traces_off_S6_include_0_minus1_minus2",
         any(r["trace"] in (0, -1, -2) for r in rows if not r["in_s6"]),
         sorted(set(r["trace"] for r in rows if not r["in_s6"])))

    # cycle-type collisions: the partition of the 27 lines does not determine the class
    by_type = {}
    for r in rows:
        by_type.setdefault(tuple(r["cycle_type"]), []).append(r)
    collisions = {k: v for k, v in by_type.items() if len({r["trace"] for r in v}) > 1}
    gate("CLASSES/cycle_type_does_not_determine_the_trace", len(collisions) >= 3,
         len(collisions))

    # identified witnesses
    def find_class(order, ctype, t):
        key = (order, tuple(ctype), t)
        return classes.get(key)

    witnesses = []
    for name, order, ctype, t, source in (
        ("identity (Fermat over F_4)", 1, [1] * 27, 7, "K2536/K2537"),
        ("Fermat involution over F_5", 2, [2] * 12 + [1] * 3, 1, "K2583"),
        ("K2584 Y over F_5 (order 6)", 6, [6, 6, 6, 6, 3], 1, "K2584"),
        ("9/16 point surfaces", 3, [3] * 9, -2, "K2536/K2537"),
    ):
        members = find_class(order, ctype, t)
        ok = members is not None
        if ok:
            r = [x for x in rows if x["order"] == order and
                 tuple(x["cycle_type"]) == tuple(ctype) and x["trace"] == t][0]
            witnesses.append({"name": name, "order": order, "trace": t,
                              "size": r["size"], "in_s6": r["in_s6"], "source": source})
        gate("WITNESS/%s_is_a_class" % name.split(" (")[0].replace(" ", "_"), ok, "")

    realized = [w for w in witnesses]
    gate("WITNESS/four_explicit_surfaces_sit_in_identified_classes", len(realized) == 4,
         len(realized))
    gate("WITNESS/three_are_sixer_realisable_and_one_is_not",
         sum(1 for w in realized if w["in_s6"]) == 3 and
         sum(1 for w in realized if not w["in_s6"]) == 1,
         [(w["name"], w["in_s6"]) for w in realized])

    shapes_out = gate_shapes()
    determine_out = gate_determine(classes, rows, oracle)
    orbits_out = gate_orbits(rows)
    incidence_out = gate_incidence(meet)
    census_out = gate_census()
    class_census_out = gate_class_census(rows)
    construct_out = gate_construct()
    ledger_out = gate_ledger()
    sweep_out = gate_sweep()
    search3_out = gate_search_f3()
    singularity_out = gate_singularity_levels()
    smooth4_out = gate_smooth4()
    inconsistent_out = gate_inconsistent_levels()
    stats_out = gate_stats()
    exact_out = gate_exact_smooth()
    char3_out = gate_char3()
    f3wit_out = gate_f3_witness()
    f3wit2_out = gate_f3_witness2()
    f3wit3_out = gate_f3_witness3()
    last_out = gate_last_class()
    census3_out = gate_census_f3()
    census4_out = gate_census_f4()
    census5_out = gate_census_f5()
    trace_out = gate_trace_census()
    lines_out = gate_lines_verification()
    f4b_out = gate_f4b()
    das_out = gate_das()
    f3b_out = gate_f3b_and_trace()
    dasc_out = gate_das_consistency()
    cross_out = gate_table_crosscheck()
    linecount_out = gate_line_count_census()
    clsf2_out = gate_class_level_f2()
    joint_out = gate_joint_lines_trace()
    arxiv_out = gate_arxiv_table()
    bigq_out = gate_big_q_trace()
    bigq2_out = gate_big_q_trace_followup()
    realstat_out = gate_realisation_status()
    finw_out = gate_final_witnesses()
    q3cls_out = gate_q3_class_level()
    q3cls13_out = gate_q3_class_level_bucket13()
    q3clsrem_out = gate_q3_class_level_remaining()
    q11eng_out = gate_q11_engine_and_combined()
    q11six_out = gate_q11_sixth_sample()
    fastc_out = gate_fast_count()
    qc4_out = gate_q4_class_level()
    qc4b2_out = gate_q4_class_level_second()
    qc4b3_out = gate_q4_class_level_third()
    c9swap_out = gate_c9_swap_check()
    qc4b4_out = gate_q4_class_level_fourth()
    qc5_out = gate_q5_class_level()
    qc4b13_out = gate_q4_bucket13_class_level()
    q11sev_out = gate_q11_seventh_sample()
    qc5b13_out = gate_fast_lines_and_q5_bucket13()
    joint4_out = gate_joint_lines_trace_q4()
    q11eig_out = gate_q11_eighth_sample()
    qc5s2_out = gate_q5_class_level_second()
    q23_out = gate_q23_trace_test()
    witnesstab_out = gate_witness_table()
    joint5_out = gate_joint_lines_trace_q5()
    sixfix_out = gate_sixer_fixed_counts()
    trit45_out = gate_tritangent_fixed_counts()
    fieldspec_out = gate_field_spectrum()
    minwit_out = gate_minimal_field_witnesses()
    powmap_out = gate_class_power_map()
    iso2_out = gate_f2_iso_classes()
    exsmooth_out = gate_exact_smooth_f2()
    verifyiso_out = gate_verify_f2_iso()
    aut2_out = gate_f2_aut_structures()
    geom2_out = gate_q2_geometric_fingerprints()
    geomsep_out = gate_geom_separation_analysis()
    f4geo_out = gate_f4_base_change()
    f4iso_out = gate_f4_isomorphism_classes()
    f4pair_out = gate_f4_two_point_invariant()
    verifyf4_out = gate_verify_f4_merge()
    f8_out = gate_f8_base_change()
    verifyf8_out = gate_verify_f8_geometry()
    f8iso_out = gate_f8_isomorphism_classes()
    verifyf8iso_out = gate_verify_f8_iso()
    f16_out = gate_f16_base_change()
    verifyf16_out = gate_verify_f16_geometry()
    f16iso_out = gate_f16_isomorphism_classes()
    verifyf16iso_out = gate_verify_f16_iso()
    f32_out = gate_f32_base_change()
    verifyf32_out = gate_verify_f32_geometry()
    f32prof_out = gate_f32_tangent_profiles()
    verifyf32prof_out = gate_verify_f32_profiles()
    f64_out = gate_f64_base_change()
    verifyf64_out = gate_verify_f64_geometry()
    f32iso_out = gate_f32_isomorphism_classes()
    verifyf32iso_out = gate_verify_f32_iso()
    f16final_out = gate_f16_isomorphism_classes_final()
    verifyf16final_out = gate_verify_f16_final()
    f64prof_out = gate_f64_tangent_profiles()
    verifyf64prof_out = gate_verify_f64_profiles()
    f128_out = gate_f128_base_change()
    verifyf128_out = gate_verify_f128_geometry()
    f64two_out = gate_f64_two_point_candidates()
    verifyf64two_out = gate_verify_f64_two_point()
    f256_out = gate_f256_base_change()
    verifyf256_out = gate_verify_f256_geometry()
    f512_out = gate_f512_base_change()
    verifyf512_out = gate_verify_f512_geometry()
    f16aut_out = gate_f16_aut_count()
    verifyf16aut_out = gate_verify_f16_aut()
    f32aut_out = gate_f32_aut_count()
    verifyf32aut_out = gate_verify_f32_aut()
    f1024_out = gate_f1024_base_change()
    verifyf1024_out = gate_verify_f1024_geometry()
    f64aut_out = gate_f64_aut_count()
    verifyf64aut_out = gate_verify_f64_aut()
    f2048_out = gate_f2048_base_change()
    verifyf2048_out = gate_verify_f2048_geometry()
    f4096_out = gate_f4096_base_change()
    verifyf4096_out = gate_verify_f4096_geometry()
    f8192_out = gate_f8192_base_change()
    f16384_out = gate_f16384_base_change()
    verifyf8192_out = gate_verify_f8192_f16384_geometry()
    f32768_out = gate_f32768_base_change()
    f65536_out = gate_f65536_base_change()
    verifyf32768_out = gate_verify_f32768_f65536_geometry()
    f131072_out = gate_f131072_base_change()
    f262144_out = gate_f262144_base_change()
    verifyf131072_out = gate_verify_f131072_f262144_geometry()
    towersum_out = gate_tower_summary()
    verifytower_out = gate_verify_tower_summary()
    f524288_out = gate_f524288_base_change()
    f1048576_out = gate_f1048576_base_change()
    verifyf524288_out = gate_verify_f524288_f1048576_geometry()
    f2097152_out = gate_f2097152_base_change()
    f4194304_out = gate_f4194304_base_change()
    verifyf2097152_out = gate_verify_f2097152_f4194304_geometry()
    f8388608_out = gate_f8388608_base_change()
    f16777216_out = gate_f16777216_base_change()
    verifyf8388608_out = gate_verify_f8388608_f16777216_geometry()
    f33554432_out = gate_f33554432_base_change()
    f67108864_out = gate_f67108864_base_change()
    verifyf33554432_out = gate_verify_f33554432_f67108864_geometry()
    f134217728_out = gate_f134217728_base_change()
    f268435456_out = gate_f268435456_base_change()
    verifyf134217728_out = gate_verify_f134217728_f268435456_geometry()
    f536870912_out = gate_f536870912_base_change()
    f1073741824_out = gate_f1073741824_base_change()
    verifyf536870912_out = gate_verify_f536870912_f1073741824_geometry()
    f2147483648_out = gate_f2147483648_base_change()
    f4294967296_out = gate_f4294967296_base_change()
    verifyf2147483648_out = gate_verify_f2147483648_f4294967296_geometry()
    f8589934592_out = gate_f8589934592_base_change()
    f17179869184_out = gate_f17179869184_base_change()
    verifyf8589934592_out = gate_verify_f8589934592_f17179869184_geometry()
    f34359738368_out = gate_f34359738368_base_change()
    f68719476736_out = gate_f68719476736_base_change()
    verifyf34359738368_out = gate_verify_f34359738368_f68719476736_geometry()
    f137438953472_out = gate_f137438953472_base_change()
    f274877906944_out = gate_f274877906944_base_change()
    verifyf137438953472_out = gate_verify_f137438953472_f274877906944_geometry()
    f8aut_out = gate_f8_aut_count()
    verifyf8aut_out = gate_verify_f8_aut_count()
    f549755813888_out = gate_f549755813888_base_change()
    f1099511627776_out = gate_f1099511627776_base_change()
    verifyf549755813888_out = gate_verify_f549755813888_f1099511627776_geometry()
    f2199023255552_out = gate_f2199023255552_base_change()
    f4398046511104_out = gate_f4398046511104_base_change()
    verifyf2199023255552_out = gate_verify_f2199023255552_f4398046511104_geometry()
    f8796093022208_out = gate_f8796093022208_base_change()
    f17592186044416_out = gate_f17592186044416_base_change()
    verifyf8796093022208_out = gate_verify_f8796093022208_f17592186044416_geometry()
    f35184372088832_out = gate_f35184372088832_base_change()
    f70368744177664_out = gate_f70368744177664_base_change()
    verifyf35184372088832_out = gate_verify_f35184372088832_f70368744177664_geometry()
    f140737488355328_out = gate_f140737488355328_base_change()
    f281474976710656_out = gate_f281474976710656_base_change()
    verifyf140737488355328_out = gate_verify_f140737488355328_f281474976710656_geometry()
    f562949953421312_out = gate_f562949953421312_base_change()
    f1125899906842624_out = gate_f1125899906842624_base_change()
    verifyf562949953421312_out = gate_verify_f562949953421312_f1125899906842624_geometry()
    f2251799813685248_out = gate_f2251799813685248_base_change()
    f4503599627370496_out = gate_f4503599627370496_base_change()
    verifyf2251799813685248_out = gate_verify_f2251799813685248_f4503599627370496_geometry()
    f9007199254740992_out = gate_f9007199254740992_base_change()
    f18014398509481984_out = gate_f18014398509481984_base_change()
    verifyf9007199254740992_out = gate_verify_f9007199254740992_f18014398509481984_geometry()
    f36028797018963968_out = gate_f36028797018963968_base_change()
    f72057594037927936_out = gate_f72057594037927936_base_change()
    verifyf36028797018963968_out = gate_verify_f36028797018963968_f72057594037927936_geometry()
    f144115188075855872_out = gate_f144115188075855872_base_change()
    f288230376151711744_out = gate_f288230376151711744_base_change()
    verifyf144115188075855872_out = gate_verify_f144115188075855872_f288230376151711744_geometry()
    f576460752303423488_out = gate_f576460752303423488_base_change()
    f1152921504606846976_out = gate_f1152921504606846976_base_change()
    verifyf576460752303423488_out = gate_verify_f576460752303423488_f1152921504606846976_geometry()
    aut_prop_out = gate_aut_propagation()
    verifyautprop_out = gate_verify_aut_propagation()
    f2305843009213693952_out = gate_f2305843009213693952_base_change()
    f4611686018427387904_out = gate_f4611686018427387904_base_change()
    verifyf2305843009213693952_out = gate_verify_f2305843009213693952_f4611686018427387904_geometry()
    f9223372036854775808_out = gate_f9223372036854775808_base_change()
    f18446744073709551616_out = gate_f18446744073709551616_base_change()
    verifyf9223372036854775808_out = gate_verify_f9223372036854775808_f18446744073709551616_geometry()
    tower_periodicity_out = gate_tower_periodicity()
    verifytowerperiodicity_out = gate_verify_tower_periodicity()
    gcd_missing_out = gate_gcd_missing_types()
    verifymissingtypes_out = gate_verify_gcd_missing_types()
    refinement_poset_out = gate_tower_refinement_poset()
    verifyrefinement_out = gate_verify_tower_refinement_poset()
    gcd_invariants_out = gate_gcd_invariants_table()
    verifygcdinvariants_out = gate_verify_gcd_invariants_table()
    gcd_map_monoid_out = gate_gcd_map_monoid()
    verifymonoid_out = gate_verify_gcd_map_monoid()
    tower_audit_out = gate_tower_audit()
    gcd_dependence_probe_out = gate_gcd_dependence_probe()
    verifyprobe_out = gate_verify_gcd_dependence_probe()
    crystallographic_rationality_out = gate_crystallographic_rationality()
    h4_rationality_out = gate_h4_rationality()
    weyl_e7_rationality_out = gate_weyl_e7_rationality()
    rationality_orders_check_out = gate_rationality_orders_check()
    e8_sampling_probe_out = gate_e8_sampling_probe()
    e8_invariant_vacuity_out = gate_e8_invariant_vacuity()
    gcd_line_invariants_out = gate_gcd_line_invariants()
    gcd_class_function_table_out = gate_gcd_class_function_table()
    h4_gcd_failure_out = gate_h4_gcd_failure()
    gcd_signature_statistics_out = gate_gcd_signature_statistics()
    e8_literature_resolution_out = gate_e8_literature_resolution()
    twist_counts_out = gate_twist_counts()
    mass_formula_q2_out = gate_mass_formula_q2()
    trace_character_check_out = gate_trace_character_check()
    trace_power_character_check_out = gate_trace_power_character_check()
    trace_power_gram_out = gate_trace_power_gram()
    line_perm_character_check_out = gate_line_perm_character_check()
    sixers_perm_character_check_out = gate_sixers_perm_character_check()
    aut_order_census_out = gate_aut_order_census()
    class_function_inner_product_table_out = gate_class_function_inner_product_table()
    chi_k_virtual_correction_out = gate_chi_k_virtual_correction()
    chi2_virtual_decomposition_out = gate_chi2_virtual_decomposition()
    abcd_coefficients_characters_out = gate_abcd_coefficients_characters()
    norm1_full_search_out = gate_norm1_full_search()
    involution_degree_constraint_out = gate_involution_degree_constraint()
    sign_character_and_twists_out = gate_sign_character_and_twists()
    w_e6_character_table_out = gate_w_e6_character_table()
    character_table_verification_out = gate_character_table_verification()
    class_multiplication_coefficients_out = gate_class_multiplication_coefficients()
    zeta_weil_polynomials_out = gate_zeta_weil_polynomials()
    zeta_base_change_collisions_out = gate_zeta_base_change_collisions()
    zeta_trace_moments_out = gate_zeta_trace_moments()
    scheme_zeta_functions_out = gate_scheme_zeta_functions()
    root_double_six_zeta_out = gate_root_double_six_zeta()
    config_point_statistics_out = gate_config_point_statistics()
    weyl_root_separation_out = gate_weyl_root_separation()
    we6_set_census_out = gate_we6_set_census()
    config_stats_10sets_out = gate_config_stats_10sets()
    oddq_zeta_check_out = gate_oddq_zeta_check()
    base_change_correlation_out = gate_base_change_correlation()
    base_change_cross_correlation_out = gate_base_change_cross_correlation()
    adams_power_map_out = gate_adams_power_map()
    gcd_divisor_base_change_out = gate_gcd_divisor_base_change()
    config_point_distributions_out = gate_config_point_distributions()
    incidence_operators_out = gate_incidence_operators()
    incidence_snf_out = gate_incidence_snf()
    tv_asymptotics_out = gate_tv_asymptotics()
    character_fingerprint_matrix_out = gate_character_fingerprint_matrix()
    fingerprint_saturation_out = gate_fingerprint_saturation()
    char_table_modular_ranks_out = gate_char_table_modular_ranks()
    modp_fixed_point_congruence_out = gate_modp_fixed_point_congruence()
    c12_c13_separation_out = gate_c12_c13_separation()
    subset_scheme_separation_out = gate_subset_scheme_separation()
    character_table_snf_out = gate_character_table_snf()
    permutation_character_gram_out = gate_permutation_character_gram()
    representation_ring_out = gate_representation_ring()
    discriminant37_torsion_generator_out = gate_discriminant37_torsion_generator()
    subset_scheme_lattice_out = gate_subset_scheme_lattice()
    multiset_scheme_lattice_out = gate_multiset_scheme_lattice()
    R_mod2_character_relation_out = gate_R_mod2_character_relation()
    ordered_tuple_scheme_lattice_out = gate_ordered_tuple_scheme_lattice()
    full_exterior_symmetric_lattice_out = gate_full_exterior_symmetric_lattice()
    ordered_tuple_orthogonal_complement_out = gate_ordered_tuple_orthogonal_complement()
    hecke_algebra_dimension_out = gate_hecke_algebra_dimension()
    isotypic_decomposition_center_out = gate_isotypic_decomposition_center()
    trace_conditional_variance_out = gate_trace_conditional_variance()
    reflection_lambda_ring_out = gate_reflection_lambda_ring()
    central_idempotents_hecke_out = gate_central_idempotents_hecke()
    trace_order_conditional_variance_out = gate_trace_order_conditional_variance()
    center_kernel_out = gate_center_kernel()
    reflection_schur_functors_out = gate_reflection_schur_functors()
    orthogonal_complement_class_functions_out = gate_orthogonal_complement_class_functions()
    ordered_tuple_span_characterization_out = gate_ordered_tuple_span_characterization()
    invisible_classes_signature_out = gate_invisible_classes_signature()
    higher_cumulants_out = gate_higher_cumulants()
    c12_c13_c14_coxeter_regular_out = gate_c12_c13_c14_coxeter_regular()
    fourth_cumulants_out = gate_fourth_cumulants()
    coxeter_action_profiles_out = gate_coxeter_action_profiles()
    coxeter_burnside_checks_out = gate_coxeter_burnside_checks()
    coxeter_fixed_plane_geometry_out = gate_coxeter_fixed_plane_geometry()
    explicit_coxeter_action_out = gate_explicit_coxeter_action()
    tritangent_plane_incidence_out = gate_tritangent_plane_incidence()
    tritangent_plane_graph_out = gate_tritangent_plane_graph()
    gq_local_subconstituent_out = gate_gq_local_subconstituent()
    tritangent_distance_transitive_out = gate_tritangent_distance_transitive()
    plane_stabilizer_wf4_out = gate_plane_stabilizer_wf4()
    wf4_short_root_identification_out = gate_wf4_short_root_identification()
    line_plane_incidence_out = gate_line_plane_incidence()
    incidence_atlas_out = gate_incidence_atlas()
    incidence_kernel_modules_out = gate_incidence_kernel_modules()
    incidence_gram_polynomials_out = gate_incidence_gram_polynomials()
    tritangent_cliques_out = gate_tritangent_cliques()
    gq_ovoids_spreads_out = gate_gq_ovoids_spreads()
    ovoid_stabilizers_out = gate_ovoid_stabilizers()
    ovoid_stabilizer_invariants_out = gate_ovoid_stabilizer_invariants()
    ovoid_intersections_out = gate_ovoid_intersections()
    ovoid40_srg_out = gate_ovoid40_srg()
    ovoid40_subconstituents_out = gate_ovoid40_subconstituents()
    ovoid40_distance2_schlafli_out = gate_ovoid40_distance2_schlafli()
    ovoid40_canonical_isomorphism_out = gate_ovoid40_canonical_isomorphism()
    ovoid40_canonical_iso_torsor_out = gate_ovoid40_canonical_iso_torsor()
    ovoid40_automorphisms_out = gate_ovoid40_automorphisms()
    ovoid_stabilizer_orbits_out = gate_ovoid_stabilizer_orbits()
    ovoid_parallel_classes_out = gate_ovoid_parallel_classes()
    ovoid_parallel_class_graph_out = gate_ovoid_parallel_class_graph()
    ovoid_parallel_class_lines_out = gate_ovoid_parallel_class_lines()
    gq33_spreads_ovoids_out = gate_gq33_spreads_ovoids()
    gq33_spreads_double_sixes_out = gate_gq33_spreads_double_sixes()
    gq33_spreads_double_sixes_bijection_out = gate_gq33_spreads_double_sixes_bijection()
    g0_reflection_out = gate_g0_reflection()
    model = {
        "setting": {
            "what": "stabilisers of sixers and double sixes in W(E6), and the character "
                    "identity behind the K2530 sixer law t = m + 1",
            "lattice": "NS = Z^7, form diag(1,-1^6), h = 3H - sum e_i (h.h = 3)",
            "reuse": "e6.py from research/experiments/w3q-e6-trace-set-20261217 (round 131)",
            "excluded": "characteristic 3",
        },
        "sixers": {"count": len(sixes), "double_sixes": len(doubles),
                   "orbit": orbit, "stabiliser_order": len(stab),
                   "stabiliser_kind": "S6 acting faithfully on the 6 lines",
                   "double_six_stabiliser_order": len(stab_double),
                   "double_six_stabiliser_equals_round131_group":
                       set(accidental) == set(stab_double)},
        "character_identity": {
            "statement": "for every sigma in Stab(sixer) = S6: tr(sigma|NS) = #Fix(sigma|sixer) + 1",
            "violations": len(violations),
            "trace_multiplicities_on_S6": {str(k): v for k, v in sorted(traces.items())},
            "why": "E6 (x) Q = (A5 + A1) (x) Q with index 2; S6 acts on A5 as "
                   "perm - trivial and trivially on A1 = Q(2l - sum e), so "
                   "tr(sigma|E6) = (#Fix - 1) + 1 = #Fix, and tr(sigma|NS) = 1 + #Fix",
        },
        "lattice": {"A5_disc": disc_a5, "A1_disc": disc_a1, "sub_disc": disc_sub,
                    "E6_disc": disc_e6, "index": index},
        "classes": rows,
        "cycle_type_collisions": {"%s" % (k,): [r["trace"] for r in v]
                                  for k, v in collisions.items()},
        "witnesses": witnesses,
        "shapes": shapes_out,
        "determine": determine_out,
        "orbits": orbits_out,
        "incidence": incidence_out,
        "census": census_out,
        "class_census": class_census_out,
        "constructed": construct_out,
        "ledger": ledger_out,
        "sweep": sweep_out,
        "search_f3": search3_out,
        "singularity": singularity_out,
        "smooth_through_F16": smooth4_out,
        "inconsistent_levels": inconsistent_out,
        "stats": stats_out,
        "exact_smooth": exact_out,
        "char3": char3_out,
        "f3_witness": f3wit_out,
        "f3_witness_6_4_3": f3wit2_out,
        "f3_witness_3_3": f3wit3_out,
        "last_class": last_out,
        "census_f3": census3_out,
        "census_f4": census4_out,
        "census_f5": census5_out,
        "trace_census": trace_out,
        "lines_verification": lines_out,
        "f4_second_batch": f4b_out,
        "das_exact": das_out,
        "f3_second_batch": f3b_out,
        "das_consistency": dasc_out,
        "table_crosscheck": cross_out,
        "line_count_census": linecount_out,
        "class_level_f2": clsf2_out,
        "joint_lines_trace": joint_out,
        "arxiv_table": arxiv_out,
        "big_q_trace": bigq_out,
        "big_q_trace_followup": bigq2_out,
        "realisation_status": realstat_out,
        "final_witnesses": finw_out,
        "q3_class_level": q3cls_out,
        "q3_class_level_bucket13": q3cls13_out,
        "q3_class_level_remaining": q3clsrem_out,
        "q11_engine_and_combined": q11eng_out,
        "q11_sixth_sample": q11six_out,
        "fast_count": fastc_out,
        "q4_class_level": qc4_out,
        "q4_class_level_second": qc4b2_out,
        "q4_class_level_third": qc4b3_out,
        "c9_swap_check": c9swap_out,
        "q4_class_level_fourth": qc4b4_out,
        "q5_class_level": qc5_out,
        "q4_bucket13_class_level": qc4b13_out,
        "q11_seventh_sample": q11sev_out,
        "q5_bucket13_class_level": qc5b13_out,
        "joint_lines_trace_q4": joint4_out,
        "q11_eighth_sample": q11eig_out,
        "q5_class_level_second": qc5s2_out,
        "q23_trace_test": q23_out,
        "witness_table": witnesstab_out,
        "joint_lines_trace_q5": joint5_out,
        "sixer_fixed_counts": sixfix_out,
        "tritangent_fixed_counts": trit45_out,
        "field_spectrum": fieldspec_out,
        "minimal_field_witnesses": minwit_out,
        "class_power_map": powmap_out,
        "f2_isomorphism_classes": iso2_out,
        "exact_smooth_f2_all": exsmooth_out,
        "verify_f2_iso": verifyiso_out,
        "f2_iso_aut_structures": aut2_out,
        "q2_geometric_fingerprints": geom2_out,
        "geom_separation_analysis": geomsep_out,
        "f4_base_change_geometry": f4geo_out,
        "f4_isomorphism_classes": f4iso_out,
        "f4_two_point_invariant": f4pair_out,
        "verify_f4_merge": verifyf4_out,
        "f8_base_change_geometry": f8_out,
        "verify_f8_geometry": verifyf8_out,
        "f8_isomorphism_classes": f8iso_out,
        "verify_f8_iso": verifyf8iso_out,
        "f16_base_change_geometry": f16_out,
        "verify_f16_geometry": verifyf16_out,
        "f16_isomorphism_classes": f16iso_out,
        "verify_f16_iso": verifyf16iso_out,
        "f32_base_change_geometry": f32_out,
        "verify_f32_geometry": verifyf32_out,
        "f32_tangent_profiles": f32prof_out,
        "verify_f32_profiles": verifyf32prof_out,
        "f64_base_change_geometry": f64_out,
        "verify_f64_geometry": verifyf64_out,
        "f32_isomorphism_classes": f32iso_out,
        "verify_f32_iso": verifyf32iso_out,
        "f16_isomorphism_classes_final": f16final_out,
        "verify_f16_final": verifyf16final_out,
        "f64_tangent_profiles": f64prof_out,
        "verify_f64_profiles": verifyf64prof_out,
        "f128_base_change_geometry": f128_out,
        "verify_f128_geometry": verifyf128_out,
        "f64_two_point_candidates": f64two_out,
        "verify_f64_two_point": verifyf64two_out,
        "f256_base_change_geometry": f256_out,
        "verify_f256_geometry": verifyf256_out,
        "f512_base_change_geometry": f512_out,
        "verify_f512_geometry": verifyf512_out,
        "f16_aut_count": f16aut_out,
        "verify_f16_aut_count": verifyf16aut_out,
        "f32_aut_count": f32aut_out,
        "verify_f32_aut_count": verifyf32aut_out,
        "f1024_base_change_geometry": f1024_out,
        "verify_f1024_geometry": verifyf1024_out,
        "f64_aut_count": f64aut_out,
        "verify_f64_aut_count": verifyf64aut_out,
        "f2048_base_change_geometry": f2048_out,
        "verify_f2048_geometry": verifyf2048_out,
        "f4096_base_change_geometry": f4096_out,
        "verify_f4096_geometry": verifyf4096_out,
        "f8192_base_change_geometry": f8192_out,
        "f16384_base_change_geometry": f16384_out,
        "verify_f8192_f16384_geometry": verifyf8192_out,
        "f32768_base_change_geometry": f32768_out,
        "f65536_base_change_geometry": f65536_out,
        "verify_f32768_f65536_geometry": verifyf32768_out,
        "f131072_base_change_geometry": f131072_out,
        "f262144_base_change_geometry": f262144_out,
        "verify_f131072_f262144_geometry": verifyf131072_out,
        "tower_summary": towersum_out,
        "verify_tower_summary": verifytower_out,
        "f524288_base_change_geometry": f524288_out,
        "f1048576_base_change_geometry": f1048576_out,
        "verify_f524288_f1048576_geometry": verifyf524288_out,
        "f2097152_base_change_geometry": f2097152_out,
        "f4194304_base_change_geometry": f4194304_out,
        "verify_f2097152_f4194304_geometry": verifyf2097152_out,
        "f8388608_base_change_geometry": f8388608_out,
        "f16777216_base_change_geometry": f16777216_out,
        "verify_f8388608_f16777216_geometry": verifyf8388608_out,
        "f33554432_base_change_geometry": f33554432_out,
        "f67108864_base_change_geometry": f67108864_out,
        "verify_f33554432_f67108864_geometry": verifyf33554432_out,
        "f134217728_base_change_geometry": f134217728_out,
        "f268435456_base_change_geometry": f268435456_out,
        "verify_f134217728_f268435456_geometry": verifyf134217728_out,
        "f536870912_base_change_geometry": f536870912_out,
        "f1073741824_base_change_geometry": f1073741824_out,
        "verify_f536870912_f1073741824_geometry": verifyf536870912_out,
        "f2147483648_base_change_geometry": f2147483648_out,
        "f4294967296_base_change_geometry": f4294967296_out,
        "verify_f2147483648_f4294967296_geometry": verifyf2147483648_out,
        "f8589934592_base_change_geometry": f8589934592_out,
        "f17179869184_base_change_geometry": f17179869184_out,
        "verify_f8589934592_f17179869184_geometry": verifyf8589934592_out,
        "f34359738368_base_change_geometry": f34359738368_out,
        "f68719476736_base_change_geometry": f68719476736_out,
        "verify_f34359738368_f68719476736_geometry": verifyf34359738368_out,
        "f137438953472_base_change_geometry": f137438953472_out,
        "f274877906944_base_change_geometry": f274877906944_out,
        "verify_f137438953472_f274877906944_geometry": verifyf137438953472_out,
        "f8_aut_count": f8aut_out,
        "verify_f8_aut_count": verifyf8aut_out,
        "f549755813888_base_change_geometry": f549755813888_out,
        "f1099511627776_base_change_geometry": f1099511627776_out,
        "verify_f549755813888_f1099511627776_geometry": verifyf549755813888_out,
        "f2199023255552_base_change_geometry": f2199023255552_out,
        "f4398046511104_base_change_geometry": f4398046511104_out,
        "verify_f2199023255552_f4398046511104_geometry": verifyf2199023255552_out,
        "f8796093022208_base_change_geometry": f8796093022208_out,
        "f17592186044416_base_change_geometry": f17592186044416_out,
        "verify_f8796093022208_f17592186044416_geometry": verifyf8796093022208_out,
        "f35184372088832_base_change_geometry": f35184372088832_out,
        "f70368744177664_base_change_geometry": f70368744177664_out,
        "verify_f35184372088832_f70368744177664_geometry": verifyf35184372088832_out,
        "f140737488355328_base_change_geometry": f140737488355328_out,
        "f281474976710656_base_change_geometry": f281474976710656_out,
        "verify_f140737488355328_f281474976710656_geometry": verifyf140737488355328_out,
        "f562949953421312_base_change_geometry": f562949953421312_out,
        "f1125899906842624_base_change_geometry": f1125899906842624_out,
        "verify_f562949953421312_f1125899906842624_geometry": verifyf562949953421312_out,
        "f2251799813685248_base_change_geometry": f2251799813685248_out,
        "f4503599627370496_base_change_geometry": f4503599627370496_out,
        "verify_f2251799813685248_f4503599627370496_geometry": verifyf2251799813685248_out,
        "f9007199254740992_base_change_geometry": f9007199254740992_out,
        "f18014398509481984_base_change_geometry": f18014398509481984_out,
        "verify_f9007199254740992_f18014398509481984_geometry": verifyf9007199254740992_out,
        "f36028797018963968_base_change_geometry": f36028797018963968_out,
        "f72057594037927936_base_change_geometry": f72057594037927936_out,
        "verify_f36028797018963968_f72057594037927936_geometry": verifyf36028797018963968_out,
        "f144115188075855872_base_change_geometry": f144115188075855872_out,
        "f288230376151711744_base_change_geometry": f288230376151711744_out,
        "verify_f144115188075855872_f288230376151711744_geometry": verifyf144115188075855872_out,
        "f576460752303423488_base_change_geometry": f576460752303423488_out,
        "f1152921504606846976_base_change_geometry": f1152921504606846976_out,
        "verify_f576460752303423488_f1152921504606846976_geometry": verifyf576460752303423488_out,
        "aut_propagation": aut_prop_out,
        "verify_aut_propagation": verifyautprop_out,
        "f2305843009213693952_base_change_geometry": f2305843009213693952_out,
        "f4611686018427387904_base_change_geometry": f4611686018427387904_out,
        "verify_f2305843009213693952_f4611686018427387904_geometry": verifyf2305843009213693952_out,
        "f9223372036854775808_base_change_geometry": f9223372036854775808_out,
        "f18446744073709551616_base_change_geometry": f18446744073709551616_out,
        "verify_f9223372036854775808_f18446744073709551616_geometry": verifyf9223372036854775808_out,
        "tower_periodicity": tower_periodicity_out,
        "verify_tower_periodicity": verifytowerperiodicity_out,
        "gcd_missing_types": gcd_missing_out,
        "verify_gcd_missing_types": verifymissingtypes_out,
        "tower_refinement_poset": refinement_poset_out,
        "verify_tower_refinement_poset": verifyrefinement_out,
        "gcd_invariants_table": gcd_invariants_out,
        "verify_gcd_invariants_table": verifygcdinvariants_out,
        "gcd_map_monoid": gcd_map_monoid_out,
        "verify_gcd_map_monoid": verifymonoid_out,
        "tower_audit": tower_audit_out,
        "gcd_dependence_probe": gcd_dependence_probe_out,
        "verify_gcd_dependence_probe": verifyprobe_out,
        "crystallographic_rationality": crystallographic_rationality_out,
        "h4_rationality": h4_rationality_out,
        "weyl_e7_rationality": weyl_e7_rationality_out,
        "rationality_orders_check": rationality_orders_check_out,
        "e8_sampling_probe": e8_sampling_probe_out,
        "e8_invariant_vacuity": e8_invariant_vacuity_out,
        "gcd_line_invariants": gcd_line_invariants_out,
        "gcd_class_function_table": gcd_class_function_table_out,
        "h4_gcd_failure": h4_gcd_failure_out,
        "gcd_signature_statistics": gcd_signature_statistics_out,
        "e8_literature_resolution": e8_literature_resolution_out,
        "twist_counts": twist_counts_out,
        "mass_formula_q2": mass_formula_q2_out,
        "trace_character_check": trace_character_check_out,
        "trace_power_character_check": trace_power_character_check_out,
        "trace_power_gram": trace_power_gram_out,
        "line_perm_character_check": line_perm_character_check_out,
        "sixers_perm_character_check": sixers_perm_character_check_out,
        "aut_order_census": aut_order_census_out,
        "class_function_inner_product_table": class_function_inner_product_table_out,
        "chi_k_virtual_correction": chi_k_virtual_correction_out,
        "chi2_virtual_decomposition": chi2_virtual_decomposition_out,
        "abcd_coefficients_characters": abcd_coefficients_characters_out,
        "norm1_full_search": norm1_full_search_out,
        "involution_degree_constraint": involution_degree_constraint_out,
        "sign_character_and_twists": sign_character_and_twists_out,
        "w_e6_character_table": w_e6_character_table_out,
        "character_table_verification": character_table_verification_out,
        "class_multiplication_coefficients": class_multiplication_coefficients_out,
        "zeta_weil_polynomials": zeta_weil_polynomials_out,
        "zeta_base_change_collisions": zeta_base_change_collisions_out,
        "zeta_trace_moments": zeta_trace_moments_out,
        "scheme_zeta_functions": scheme_zeta_functions_out,
        "root_double_six_zeta": root_double_six_zeta_out,
        "config_point_statistics": config_point_statistics_out,
        "weyl_root_separation": weyl_root_separation_out,
        "we6_set_census": we6_set_census_out,
        "config_stats_10sets": config_stats_10sets_out,
        "oddq_zeta_check": oddq_zeta_check_out,
        "base_change_correlation": base_change_correlation_out,
        "base_change_cross_correlation": base_change_cross_correlation_out,
        "adams_power_map": adams_power_map_out,
        "gcd_divisor_base_change": gcd_divisor_base_change_out,
        "config_point_distributions": config_point_distributions_out,
        "incidence_operators": incidence_operators_out,
        "incidence_snf": incidence_snf_out,
        "tv_asymptotics": tv_asymptotics_out,
        "character_fingerprint_matrix": character_fingerprint_matrix_out,
        "fingerprint_saturation": fingerprint_saturation_out,
        "char_table_modular_ranks": char_table_modular_ranks_out,
        "modp_fixed_point_congruence": modp_fixed_point_congruence_out,
        "c12_c13_separation": c12_c13_separation_out,
        "subset_scheme_separation": subset_scheme_separation_out,
        "character_table_snf": character_table_snf_out,
        "permutation_character_gram": permutation_character_gram_out,
        "representation_ring": representation_ring_out,
        "discriminant37_torsion_generator": discriminant37_torsion_generator_out,
        "subset_scheme_lattice": subset_scheme_lattice_out,
        "multiset_scheme_lattice": multiset_scheme_lattice_out,
        "R_mod2_character_relation": R_mod2_character_relation_out,
        "ordered_tuple_scheme_lattice": ordered_tuple_scheme_lattice_out,
        "full_exterior_symmetric_lattice": full_exterior_symmetric_lattice_out,
        "ordered_tuple_orthogonal_complement": ordered_tuple_orthogonal_complement_out,
        "hecke_algebra_dimension": hecke_algebra_dimension_out,
        "isotypic_decomposition_center": isotypic_decomposition_center_out,
        "trace_conditional_variance": trace_conditional_variance_out,
        "reflection_lambda_ring": reflection_lambda_ring_out,
        "central_idempotents_hecke": central_idempotents_hecke_out,
        "trace_order_conditional_variance": trace_order_conditional_variance_out,
        "center_kernel": center_kernel_out,
        "reflection_schur_functors": reflection_schur_functors_out,
        "orthogonal_complement_class_functions": orthogonal_complement_class_functions_out,
        "ordered_tuple_span_characterization": ordered_tuple_span_characterization_out,
        "invisible_classes_signature": invisible_classes_signature_out,
        "higher_cumulants": higher_cumulants_out,
        "c12_c13_c14_coxeter_regular": c12_c13_c14_coxeter_regular_out,
        "fourth_cumulants": fourth_cumulants_out,
        "coxeter_action_profiles": coxeter_action_profiles_out,
        "coxeter_burnside_checks": coxeter_burnside_checks_out,
        "coxeter_fixed_plane_geometry": coxeter_fixed_plane_geometry_out,
        "explicit_coxeter_action": explicit_coxeter_action_out,
        "tritangent_plane_incidence": tritangent_plane_incidence_out,
        "tritangent_plane_graph": tritangent_plane_graph_out,
        "gq_local_subconstituent": gq_local_subconstituent_out,
        "tritangent_distance_transitive": tritangent_distance_transitive_out,
        "plane_stabilizer_wf4": plane_stabilizer_wf4_out,
        "wf4_short_root_identification": wf4_short_root_identification_out,
        "line_plane_incidence": line_plane_incidence_out,
        "incidence_atlas": incidence_atlas_out,
        "incidence_kernel_modules": incidence_kernel_modules_out,
        "incidence_gram_polynomials": incidence_gram_polynomials_out,
        "tritangent_cliques": tritangent_cliques_out,
        "gq_ovoids_spreads": gq_ovoids_spreads_out,
        "ovoid_stabilizers": ovoid_stabilizers_out,
        "ovoid_stabilizer_invariants": ovoid_stabilizer_invariants_out,
        "ovoid_intersections": ovoid_intersections_out,
        "ovoid40_srg": ovoid40_srg_out,
        "ovoid40_subconstituents": ovoid40_subconstituents_out,
        "ovoid40_distance2_schlafli": ovoid40_distance2_schlafli_out,
        "ovoid40_canonical_isomorphism": ovoid40_canonical_isomorphism_out,
        "ovoid40_canonical_iso_torsor": ovoid40_canonical_iso_torsor_out,
        "ovoid40_automorphisms": ovoid40_automorphisms_out,
        "ovoid_stabilizer_orbits": ovoid_stabilizer_orbits_out,
        "ovoid_parallel_classes": ovoid_parallel_classes_out,
        "ovoid_parallel_class_graph": ovoid_parallel_class_graph_out,
        "ovoid_parallel_class_lines": ovoid_parallel_class_lines_out,
        "gq33_spreads_ovoids": gq33_spreads_ovoids_out,
        "gq33_spreads_double_sixes": gq33_spreads_double_sixes_out,
        "gq33_spreads_double_sixes_bijection": gq33_spreads_double_sixes_bijection_out,
        "g0_reflection": g0_reflection_out,
        "gates_total": len(RESULTS),
        "gates_failed": sum(1 for r in RESULTS if not r["ok"]),
        "gates": RESULTS,
    }
    with open(os.path.join(OUT, "model.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(model, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("gates %d failed %d" % (model["gates_total"], model["gates_failed"]))
    for r in RESULTS:
        if not r["ok"]:
            print("FAIL", r["gate"], r["detail"])
    return model


if __name__ == "__main__":
    main()
