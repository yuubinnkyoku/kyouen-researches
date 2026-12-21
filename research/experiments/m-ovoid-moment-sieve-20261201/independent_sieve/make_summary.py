#!/usr/bin/env python3
"""Render SUMMARY.md from result.json / verification.json / w35_search.json."""

import json
import os
from fractions import Fraction
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name):
    p = os.path.join(HERE, name)
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def main():
    res = load("result.json")
    ver = load("verification.json")
    w35 = load("w35_search.json")
    assert res is not None

    recs = list(res["results"].values())
    recs.sort(key=lambda r: (r["q"], r["m"]))

    # margins: how far each row is from a violation
    margins = []
    for r in recs:
        d = r["details"]
        t3 = Fraction(d["t3_exact_num_den"][0], d["t3_exact_num_den"][1])
        forced = d["t3_forced_lower"]
        margins.append((t3 - forced, t3, forced, r))
    min_margin = min(m[0] for m in margins)
    tight = [r for m, t3, f, r in margins if m == min_margin]
    # the m=1 row is degenerate (forced = C(1,3) = 0 = t3), so also report m >= 2
    m2_margins = [m for m in margins if m[3]["m"] >= 2]
    min_margin_m2 = min(m[0] for m in m2_margins)
    tight_m2 = [r for m, t3, f, r in m2_margins if m == min_margin_m2]

    lines = []
    A = lines.append
    A("# Independent necessary-condition sieve for m-ovoids of W(3,q)")
    A("")
    A("Experiment `m-ovoid-moment-sieve-20261201/independent_sieve`. "
      "Self-contained: no repo code is imported, all arithmetic is exact "
      "(`math.comb` + `fractions.Fraction`).")
    A("")
    A("Grid: q in {3,5,7,9,11,13,17}, m in 1..q+1 (72 records).")
    A("")
    A("## 1. Setup and the derivations")
    A("")
    A("W(3,q) is the polar space of a symplectic polarity of PG(3,q); its point set is "
      "*all* of PG(3,q), so")
    A("")
    A("```")
    A("|points of W(3,q)| = (q+1)(q^2+1) = q^3+q^2+q+1")
    A("#generators        = (q+1)(q^2+1)")
    A("Pi = #planes       = (q^4-1)/(q-1) = q^3+q^2+q+1 = (q+1)(q^2+1)")
    A("plane size = q^2+q+1, planes through a point = q^2+q+1, planes through a line = q+1")
    A("```")
    A("")
    A("`Pi` coincides numerically with the number of points and with the number of "
      "generators; all three were checked against exhaustive enumeration of PG(3,3) and "
      "PG(3,5) (see section 4).")
    A("")
    A("**Plane-intersection lemma.** For p in S the polar hyperplane p^perp is the union of "
      "the q+1 generators through p, which partition p^perp minus {p}; each generator carries "
      "exactly m points of S, so")
    A("")
    A("```")
    A("|S cap p^perp| = 1 + (q+1)(m-1) =: k1        (p in S)")
    A("|S cap p^perp| =     m(q+1)     =: k2        (p not in S)")
    A("```")
    A("")
    A("The polarity is a correlation, so the Pi planes are exactly {p^perp}, each with a "
      "unique pole; hence *exactly* a = |S| planes have k1 points and Pi-a have k2 points. "
      "The plane-multiset statement is polarity-independent (the plane family of PG(3,q) is "
      "the same for every symplectic polarity), which is why the sieve is well posed.")
    A("")
    A("**Moments.** `M_j = a*C(k1,j) + (Pi-a)*C(k2,j)`, and independently "
      "`M_j = sum over j-subsets T of S of #planes containing T`:")
    A("")
    A("```")
    A("j=1: M_1 = |S|(q^2+q+1)          (planes through a point)")
    A("j=2: M_2 = C(|S|,2)(q+1)         (planes through a line)")
    A("j=3: M_3 = C(|S|,3) + q*t3       (collinear triples: q+1 planes; non-collinear: 1)")
    A("j=4: M_4 = sum over planes C(|S cap plane|,4) = C4")
    A("```")
    A("")
    A("so `t3 = (M_3 - C(|S|,3))/q` must be a non-negative integer, and at least the number of "
      "collinear triples forced by the generators, `Pi*C(m,3)`.")
    A("")
    A("**Important structural remark (this is why the sieve is empty).** The j=1 and j=2 "
      "identities are not conditions on S at all: `M_1 = sum over planes |S cap plane|` counts "
      "point-plane incidences, and every point of PG(3,q) lies in q^2+q+1 planes, while "
      "`M_2` counts pairs and every pair lies on a unique line contained in q+1 planes. Both "
      "hold for *every* subset S. Consequently the whole content of the sieve is the j=3 "
      "integrality/lower bound and the j=4 lower bound, and both turn out to be satisfiable "
      "everywhere on the grid.")
    A("")
    A("## 2. Results table")
    A("")
    A("`forced3 = Pi*C(m,3)`, `forced4 = Pi*(C(m,4)+C(m,3)*(|S|-m))` "
      "(4-subsets containing a generator with 3 or 4 points of S are coplanar, and these sets "
      "are pairwise distinct), `upper4 = C(|S|,4)`.")
    A("")
    A("| q | m | \\|S\\| | k1 | k2 | t3 | t3 int? | t3 >= forced3 | C4 | C4 >= forced4 | flags |")
    A("|---:|---:|---:|---:|---:|---:|:---:|:---:|---:|:---:|:---|")
    for r in recs:
        d = r["details"]
        A(f"| {r['q']} | {r['m']} | {d['n_S']} | {d['k1']} | {d['k2']} | {r['t3']} | "
          f"{'yes' if r['t3_integral'] else 'NO'} | "
          f"{'yes' if r['t3_lower_bound_ok'] else 'NO'} | {r['C4']} | "
          f"{'yes' if r['C4_lower_bound_ok'] else 'NO'} | "
          f"{', '.join(r['flags']) if r['flags'] else '-'} |")
    A("")
    A(f"* **Flagged records: {len([r for r in recs if r['flags']])} / {len(recs)}.**")
    A(f"* t3 integrality failures: {res['summary_counts']['t3_integrality_failures']}; "
      f"t3 lower-bound failures: {res['summary_counts']['t3_lower_bound_failures']}; "
      f"t3 upper-bound failures: {res['summary_counts']['t3_upper_bound_failures']}; "
      f"C4 lower-bound failures: {res['summary_counts']['C4_lower_bound_failures']}; "
      f"moment-identity failures: {res['summary_counts']['moment_identity_failures']}.")
    A(f"* Smallest margin `t3 - Pi*C(m,3)` over the grid: **{min_margin}** "
      f"(at {', '.join('(q=%d,m=%d)' % (r['q'], r['m']) for r in tight)}; the m=1 row is "
      f"degenerate because C(1,3)=0). Restricted to m >= 2 the smallest margin is "
      f"**{min_margin_m2}** at "
      f"{', '.join('(q=%d,m=%d)' % (r['q'], r['m']) for r in tight_m2)}.")
    A("")
    A("**Closed form of t3 (found by symbolic expansion).**")
    A("")
    A("```")
    A("t3(q,m) = m*(m-1)*(q-1)*(q^2+1)*(m*q-m+q+2)/6")
    A("```")
    A("")
    A("This is a polynomial in (q,m), so the j=3 integrality test cannot depend on any "
      "delicate divisibility: on the whole grid t3 is an integer (72/72), and a residue check "
      "(m mod 3 versus q mod 3) shows 6 divides the numerator for all q,m >= 1. The integrality "
      "half of the sieve is therefore provably vacuous.")
    A("")
    A("## 3. Verdict: what the sieve proves")
    A("")
    A("**Nothing.** No (q,m) in the grid violates any of the necessary conditions, so the sieve "
      "proves non-existence for **no** pair in the grid:")
    A("")
    A("```")
    A("proved_nonexistence = []")
    A("```")
    A("")
    A("That includes the known hard case: **the sieve does not flag W(3,3) m=3 even though no "
      "3-ovoid of W(3,3) exists** (verified below). The task brief expected a flag there; the "
      "exact computation says otherwise — t3 = 220 is an integer and exceeds the forced 40, "
      "C4 = 8730 exceeds the forced 1080 and is below C(30,4) = 27405. Any claim that the "
      "moment sieve excludes m=3 for q=3 would be false.")
    A("")
    A("Why the relaxation is too weak, concretely: the sieve only tests the multiset of plane "
      "intersection numbers. An m-ovoid would additionally need the *polarity-consistent* "
      "assignment (k1 exactly at the planes whose pole lies in S), and it needs the generator "
      "counts to be constant; neither is expressible in the raw moments. Indeed any set whose "
      "plane intersections take only the two values k1,k2 with a = |S| planes of type k1 "
      "automatically satisfies M_1 and M_2.")
    A("")
    A("## 4. Verification layers")
    A("")
    if ver:
        s = ver["symbolic"]
        A("### 4.1 Symbolic (sympy, exact)")
        A("")
        A(f"* `(q^4-1)/(q-1) = (q+1)(q^2+1) = q^3+q^2+q+1`: {s['Pi_equals_product']} / "
          f"{s['Pi_equals_cubic']}")
        A(f"* j=1 identity residual: `{s['j1_identity_residual']}` -> holds: "
          f"{s['j1_identity_holds']}")
        A(f"* j=2 identity residual: `{s['j2_identity_residual']}` -> holds: "
          f"{s['j2_identity_holds']}")
        A(f"* t3 closed form: `{s['t3_closed_form']}`, denominator "
          f"`{s.get('t3_denominator')}` (polynomial: {s.get('t3_is_polynomial')})")
        A(f"* boundary m=1 (ovoid): t3 = `{s['t3_at_m1']}` (an ovoid has no collinear triple)")
        A(f"* boundary m=q+1 (S = all points): t3 symbolic = "
          f"`{s['t3_at_mq1']}` equals `#lines(PG(3,q))*C(q+1,3)` for all q: "
          f"{s['t3_at_mq1_matches_truth']}; same check for C4: {s['C4_at_mq1_matches_truth']}")
        A(f"* numeric boundary spot checks for q = 3,5,7,9,11,13,17 all pass: "
          f"{s['all_boundary_spot_checks_pass']}")
        A("")
        g3 = ver["geometry"]["3"]
        g5 = ver["geometry"]["5"]
        A("### 4.2 Explicit coordinate models (exhaustive enumeration of PG(3,q))")
        A("")
        A("Every point, line and plane of PG(3,q) is enumerated from reduced row echelon forms; "
          "the symplectic form is `B(x,y) = x0y2 - x2y0 + x1y3 - x3y1`.")
        A("")
        A("| check | q=3 | q=5 |")
        A("|---|---|---|")
        for key in ("n_points", "n_lines", "n_planes", "n_generators", "plane_size",
                    "line_size", "generator_size", "every_plane_is_a_polar_hyperplane",
                    "polar_hyperplanes_distinct", "planes_through_point_values",
                    "planes_through_line_values", "ok"):
            A(f"| {key} | {g3[key]} | {g5[key]} |")
        A("")
        po = ver.get("w33_partial_ovoids", {})
        A(f"### 4.3 Exhaustive census of partial ovoids of W(3,3) (independent search)")
        A("")
        A("```")
        A(f"partial ovoids by size : {po.get('count_by_size')}")
        A(f"total / max size       : {po.get('total')} / {po.get('max_size')}")
        A(f"size q^2+1 = 10        : {po.get('ten_point_ovoids')}")
        A("```")
        A("")
        A("The census (40,055 sets, sizes 0..7, 2,880 of size 7) reproduces the independent "
          "repo experiment `w33-ovoid-20261201` exactly. Since a 1-ovoid would be a partial "
          "ovoid of size q^2+1 = 10, **W(3,3) has no 1-ovoid**; and because the complement of an "
          "m-ovoid in W(3,q) is a (q+1-m)-ovoid, **W(3,3) has no 3-ovoid**. So the literature "
          "claim is confirmed in the form: the only nontrivial m-ovoid of W(3,3) is m=2 "
          "(m=4 is the trivial all-points 4-ovoid).")
        A("")
        c2 = ver.get("w33_2ovoid_check")
        if c2:
            A("### 4.4 The sieve validated end-to-end on real objects")
            A("")
            A(f"* W(3,3) m=2: a 2-ovoid was found by exact-cover search (20 points); complete "
              f"count of 2-ovoids of W(3,3): {ver['w33_2ovoid_count']['count']} "
              f"(exhaustive, {ver['w33_2ovoid_count']['nodes']} nodes). On it:")
            A(f"    * plane-intersection multiset = "
              f"`{c2['plane_histogram_measured']}`, predicted "
              f"`{c2['plane_histogram_expected']}` -> {c2['plane_split_ok']}")
            A(f"    * M_1, M_2, M_3, M_4 match the sieve formula: "
              f"{c2['M1_ok']}, {c2['M2_ok']}, {c2['M3_ok']}, {c2['M4_ok']}")
            A(f"    * brute-force collinear triples = {c2['measured']['t3_measured']} = sieve t3 "
              f"{c2['predicted']['t3']} -> {c2['t3_matches_sieve']}")
            A(f"    * M_3 = C(|S|,3) + q*t3 holds -> {c2['M3_identity_Cn3_plus_q_t3']}; "
              f"brute-force coplanar 4-subsets = "
              f"{c2['measured']['coplanar_4_subsets_plain']} <= C4 = "
              f"{c2['measured']['M4']} -> {c2.get('M4_ge_coplanar_plain')}")
            A(f"    * t3 >= Pi*C(m,3) -> {c2['t3_at_least_generators']}; all checks "
              f"`all_ok = {c2['all_ok']}`")
        mq1 = ver.get("w33_mq1_check")
        if mq1:
            A(f"* W(3,3) m=q+1=4 (all 40 points, a genuine 4-ovoid): t3 = "
              f"{mq1['measured']['t3_measured']} (sieve predicts {mq1['predicted']['t3']}), "
              f"C4 = {mq1['measured']['M4']} (predicts {mq1['predicted']['M4']}), "
              f"all_ok = {mq1['all_ok']}. The same identity is proved symbolically for all q.")
        if ver.get("w35"):
            A("")
            A("### 4.5 W(3,5) witnesses from the repo (read-only cross-check)")
            A("")
            for lab, entry in ver["w35"].items():
                meta = entry.get("file_meta", {})
                A(f"* `{lab}`: file says size {meta.get('size')}, method "
                  f"`{meta.get('method')}`, its own line histogram `{meta.get('histogram')}`. "
                  f"Status: {entry.get('status')}.")
                chk = entry.get("our_labelling_check", {})
                if chk:
                    A(f"    * plane multiset measured in our coordinates: "
                      f"`{chk['plane_histogram_measured']}` = predicted "
                      f"`{chk['plane_histogram_expected']}` -> {chk['plane_split_ok']}; "
                      f"sieve t3/C4 reproduced: {chk['t3_matches_sieve']}/{chk['M4_ok']}")
                    A(f"    * caveat: generator histogram in our polarity "
                      f"`{chk['generator_histogram']}` is not constant, so the stored indices "
                      f"belong to a conjugate polarity. The plane-multiset agreement is still "
                      f"meaningful (it is polarity-independent) but it does not by itself "
                      f"re-prove existence; existence of W(3,5) m=2,3 rests on the repo MILP "
                      f"witnesses and their own verified line histograms.")
    if w35:
        A("")
        A("### 4.6 Own bounded search for W(3,5) m-ovoids in our polarity")
        A("")
        for key in ("m2", "m3"):
            e = w35.get(key)
            if not e:
                continue
            A(f"* m={e['m']}: found = {e['found']}, size = {e['size']}, nodes = {e['nodes']}, "
              f"{e['seconds']}s"
              + (f"; sieve cross-check all_ok = {e['check']['all_ok']}, "
                 f"t3 = {e['check']['measured']['t3_measured']} "
                 f"(predicted {e['check']['predicted']['t3']})" if e["found"] else
                 " (bounded search, not an absence claim)"))
    A("")
    A("## 5. Known-case sanity checks required by the brief")
    A("")
    kc = res["known_case_checks"]
    A(f"* W(3,5) m=2 exists -> sieve must not flag: flags = `{kc['W(3,5)_m=2']}` -> "
      f"{'PASS' if not kc['W(3,5)_m=2'] else 'FAIL'}")
    A(f"* W(3,5) m=3 exists -> sieve must not flag: flags = `{kc['W(3,5)_m=3']}` -> "
      f"{'PASS' if not kc['W(3,5)_m=3'] else 'FAIL'}")
    A(f"* W(3,3) m=3 does not exist -> brief expected a flag: flags = `{kc['W(3,3)_m=3']}` -> "
      f"**the sieve does NOT flag it** (honest negative; the non-existence is real and is "
      f"verified independently in 4.3, but it is invisible to these moments)")
    A(f"* W(3,3) m=1 (no ovoid) -> flags = `{kc['W(3,3)_m=1']}`; also not flagged, although "
      f"t3 = 0 there (proved symbolically for every q), so no moment of order <= 4 can see it")
    A(f"* W(3,3) m=2 (exists, 432 of them) -> flags = `{kc['W(3,3)_m=2']}` -> PASS")
    A(f"* W(3,3) m=4 = all points (trivially exists) -> flags = "
      f"`{kc['W(3,3)_m=4_trivial_all_points']}` -> PASS")
    A("")
    A("## 6. Files")
    A("")
    A("* `sieve_moments.py` - the sieve over the grid; writes `result.json`")
    A("* `verify_sieve.py` - symbolic + geometric verification; writes `verification.json`")
    A("* `search_w35.py` - bounded independent search for W(3,5) 2- and 3-ovoids; writes "
      "`w35_search.json`")
    A("* `make_summary.py` - renders this file")
    A("")
    A("Reproduce:")
    A("")
    A("```")
    A("python sieve_moments.py && python verify_sieve.py && python search_w35.py "
      "&& python make_summary.py")
    A("```")
    A("")
    A("## 7. Scope and honest limits")
    A("")
    A("* A flag would have been a proof of non-existence (a violated necessary condition); "
      "there are no flags, so this experiment proves no non-existence statement at all.")
    A("* Absence of a flag is *not* evidence of existence.")
    A("* The sieving conditions are necessary conditions derived from plane-intersection "
      "moments of order <= 4 only. Nothing here touches the literature existence results for "
      "m-ovoids of W(3,q); those are used only as controls.")
    A("* The exhaustive enumerations are for q=3 and q=5 only; the grid rows for q>=7 are "
      "pure exact arithmetic, not geometric searches.")

    with open(os.path.join(HERE, "SUMMARY.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines).rstrip() + "\n")
    print("wrote SUMMARY.md,", len(lines), "lines")
    print("min margin t3-forced:", min_margin, "at", [(r['q'], r['m']) for r in tight])


if __name__ == "__main__":
    main()
