#!/usr/bin/env python3
"""census_summary.py — aggregate the per-n census outputs into the compact
published summary and the witness-circle list.

Inputs (all produced by the kit scripts, deterministic):
  output/census-n{3..19}.json    census_denom.py   (complete board census)
  output/probe-n{19..22}.json    probe_nonhalf_ext.py (nonhalf extension)
  output/minq-table.json         minq_search.py
  output/rc-theory-log.json      rc_theory.py

Outputs:
  output/census-summary.json    per-n compact rows (n = 3..22), extended
                                first-appearance table, extended census
                                minimum M per denominator, aggregates, and
                                machine checks (published-value cross-checks,
                                the corrected n=9 denominator fact, the
                                board-fit presence rule, probe-vs-census
                                cross-validation at n=19)
  output/witness-circles.json   the circle rows that witness each published
                                claim: all 36 n=9 nonhalf circles (erratum
                                evidence), per-denominator first-appearance
                                minimal-M witnesses, the n=13 denominator-14
                                circles, all 52 n=22 denominator-5 circles and
                                all 124 n=22 denominator-22 circles, and the
                                8 large-radius (R^2 > 144) n=19 circles that
                                the RC-SCAN radius filter excludes.

The full per-n outputs (census-n*.json, probe-n*.json) are NOT republished
in the kit; they regenerate byte-identically via the scripts in ~90 s
total (see README), and their sha256 values are recorded in
output/REGENERABLE-sha256.md.

Usage: census_summary.py SUMMARYJSON WITNESSJSON
stdlib only, deterministic, exact integer arithmetic.
"""
import sys
import json
from collections import Counter

PUB_UNIQUE = {3: 34, 4: 223, 5: 997, 6: 3402, 7: 9141, 8: 21665,
              9: 46390, 10: 90874, 11: 167539, 12: 293443, 13: 487082,
              14: 781537, 15: 1209469, 16: 1816528, 17: 2661113,
              18: 3822203, 19: 5369662}
PUB_M5 = {13: 5063, 14: 7683, 15: 11393, 16: 15581,
          17: 21467, 18: 28908, 19: 38646}
PUB_M5_TOTAL_3_12 = 7966
PUB_NONHALF_2010Z = {9: 36, 10: 124, 11: 240, 12: 416, 13: 756}
PUB_AGG_DENOM_9_13 = {3: 72, 4: 688, 6: 808, 14: 4}
FIRST_APPEARANCE = {2: 4, 1: 5, 4: 9, 6: 9, 3: 12, 14: 13,
                    10: 15, 8: 17, 7: 19, 5: 22, 22: 22}


def load(path):
    with open(path) as f:
        return json.load(f)


def main():
    out_summary, out_witness = sys.argv[1], sys.argv[2]
    per_n = {}
    circles_by_n = {}   # n -> list of m>=5 circle rows (census, all denoms)
    nonhalf_by_n = {}   # n -> list of m>=5 nonhalf rows (census or probe)
    for n in range(3, 20):
        st = load(f"output/census-n{n}.json")
        assert st["allPass"], f"census-n{n} not allPass"
        nh = [c for c in st["m5_circles"] if c[2] >= 3]
        nh_denom = Counter(c[2] for c in nh)
        nh_by_m = Counter(c[4] for c in nh)
        per_n[n] = {"source": "census", "unique": st["unique"],
                    "m5": st["m5"], "m5_by_m": st["m5_by_m"],
                    "denom_hist": st["denom_hist"],
                    "nonhalf": st["nonhalf"],
                    "nonhalf_denom_hist": dict(sorted(nh_denom.items())),
                    "nonhalf_by_m": dict(sorted(nh_by_m.items())),
                    "corner_hist": st["corner_hist"],
                    "allPass": st["allPass"]}
        circles_by_n[n] = st["m5_circles"]
        nonhalf_by_n[n] = nh
    census_n19_nonhalf = None
    for n in range(19, 23):
        p = load(f"output/probe-n{n}.json")
        assert p["allPass"], f"probe-n{n} not allPass"
        assert not p["violations"], f"probe-n{n} violations"
        nh_by_m = dict(sorted(Counter(c[4] for c in p["circles"]).items()))
        if n == 19:
            # cross-validation: probe rows must equal the census nonhalf rows
            census_n19_nonhalf = nonhalf_by_n[19]
            per_n[n]["probe_n19"] = {
                "nonhalf_m5": p["nonhalf_m5"],
                "nonhalf_unique_m3plus": p["nonhalf_unique_m3plus"],
                "denom_hist": p["denom_hist"], "m5_by_m": nh_by_m}
        else:
            per_n[n] = {"source": "probe",
                        "nonhalf_m5": p["nonhalf_m5"],
                        "nonhalf_unique_m3plus": p["nonhalf_unique_m3plus"],
                        "nonhalf_denom_hist": p["denom_hist"],
                        "nonhalf_by_m": nh_by_m,
                        "allPass": p["allPass"]}
            nonhalf_by_n[n] = p["circles"]

    # ---- extended first appearance and census minimum M per denominator ----
    first = {}
    census_minM = {}
    first_count = Counter()
    for n in range(3, 23):
        for c in nonhalf_by_n.get(n, []):
            cd = c[2]
            if cd not in first or n < first[cd]:
                first[cd] = n
            if cd not in census_minM or c[6] < census_minM[cd]:
                census_minM[cd] = c[6]
    for n in range(3, 20):
        # denominators 1, 2 only occur in the full census (half-integer)
        for c in circles_by_n[n]:
            cd = c[2]
            if cd not in first or n < first[cd]:
                first[cd] = n
                first_count[cd] = 0
            if cd not in census_minM or c[6] < census_minM[cd]:
                census_minM[cd] = c[6]
    for n in range(3, 23):
        for c in nonhalf_by_n.get(n, []):
            if first[c[2]] == n:
                first_count[c[2]] += 1
    for n in range(3, 20):
        for c in circles_by_n[n]:
            if c[2] <= 2 and first[c[2]] == n:
                first_count[c[2]] += 1

    checks = []
    ok = True

    def chk(name, cond, data):
        nonlocal ok
        checks.append({"name": name, "pass": bool(cond), "data": data})
        if not cond:
            ok = False

    # ---- checks against published censuses ----
    chk("CHK-PERN", all(per_n[n]["unique"] == PUB_UNIQUE[n] for n in range(3, 20)),
        {"per_n_unique": [per_n[n]["unique"] for n in range(3, 20)]})
    chk("CHK-M5-13-19", all(per_n[n]["m5"] == PUB_M5[n] for n in range(13, 20)),
        {"m5_13_19": [per_n[n]["m5"] for n in range(13, 20)]})
    chk("CHK-M5-TOTAL-3-12",
        sum(per_n[n]["m5"] for n in range(3, 13)) == PUB_M5_TOTAL_3_12,
        {"total": sum(per_n[n]["m5"] for n in range(3, 13))})
    chk("CHK-NONHALF-2010Z",
        all(per_n[n]["nonhalf"] == PUB_NONHALF_2010Z[n] for n in range(9, 14)),
        {"nonhalf_9_13": [per_n[n]["nonhalf"] for n in range(9, 14)]})
    agg = Counter()
    for n in range(9, 14):
        agg.update(per_n[n]["nonhalf_denom_hist"])
    chk("CHK-AGG-DENOM-9-13", dict(sorted(agg.items())) == PUB_AGG_DENOM_9_13,
        {"aggregate": dict(sorted(agg.items()))})
    # the corrected n=9 fact (2010z notes claimed all denominator 4)
    chk("CHK-N9-DENOM", per_n[9]["nonhalf_denom_hist"] == {4: 16, 6: 20},
        {"n9_nonhalf_denom_hist": per_n[9]["nonhalf_denom_hist"],
         "note": "corrects 2010z census-nonhalf-notes.md line 28"})

    # ---- probe vs census cross-validation at n=19 ----
    p19 = {(c[0], c[1], c[2], c[3], c[4]) for c in census_n19_nonhalf}
    probe19 = {(c[0], c[1], c[2], c[3], c[4]) for c in load("output/probe-n19.json")["circles"]}
    chk("CHK-PROBE19-EQ-CENSUS", p19 == probe19,
        {"census_rows": len(p19), "probe_rows": len(probe19)})

    # ---- first appearance and minM cross with minq ----
    minq = load("output/minq-table.json")
    chk("CHK-FIRST", first == FIRST_APPEARANCE, {"first": dict(sorted(first.items()))})
    appearing = sorted(first)
    minm_ok = all(census_minM[q] == minq["results"][str(q)]["minM"] for q in appearing)
    chk("CHK-MINM-EQUAL-MINQ", minm_ok,
        {"census_minM": {q: census_minM[q] for q in appearing},
         "minq_minM": {q: minq["results"][str(q)]["minM"] for q in appearing}})
    # board-fit presence rule: q0 appears at some n <= 22 iff n_full(q0) <= 22
    rule = []
    rule_ok = True
    for q in range(1, 65):
        r = minq["results"][str(q)]
        if r is None:
            continue
        present = q in first
        if (r["n_full"] <= 22) != present:
            rule_ok = False
            rule.append({"q0": q, "n_full": r["n_full"], "present": present})
        elif present and first[q] not in (r["n_full"], r["n_full"] - 1):
            rule_ok = False
            rule.append({"q0": q, "first": first[q], "n_full": r["n_full"]})
    chk("CHK-BOARD-FIT-RULE", rule_ok, {"violations": rule,
        "checked_q0": sum(1 for q in range(1, 65) if minq["results"][str(q)] is not None)})
    # rc-theory-log consistency (n <= 19 part)
    rc = load("output/rc-theory-log.json")
    chk("CHK-RC-LOG-FIRST",
        {int(k): v for k, v in rc["census_first_appearance"].items()} ==
        {q: first[q] for q in first if first[q] <= 19},
        {"rc_census_first": rc["census_first_appearance"]})
    chk("CHK-RC-LOG-MINM",
        {int(k): v for k, v in rc["census_minM_per_denom"].items()} ==
        {q: census_minM[q] for q in first if first[q] <= 19},
        {"rc_census_minM": rc["census_minM_per_denom"]})

    # ---- aggregates ----
    m5_total = sum(per_n[n]["m5"] for n in range(3, 20))
    nonhalf_total = sum(len(nonhalf_by_n[n]) for n in range(3, 23))
    denom_totals = Counter()
    for n in range(3, 23):
        for c in nonhalf_by_n.get(n, []):
            denom_totals[c[2]] += 1

    summary = {
        "meta": {"script": "census_summary.py",
                 "census_n_range": "3..19", "probe_n_range": "19..22",
                 "circle_row": "[cu, cv, cd, base, m, nc, M]",
                 "M_formula": "M = cd*base + cu^2 + cv^2 (= cd^2 * R^2)",
                 "center": "(cu/cd, cv/cd) in lowest terms (gcd = 1)"},
        "per_n": per_n,
        "first_appearance": {str(q): {"n": first[q],
                                      "count_at_first_n": first_count[q],
                                      "census_minM": census_minM[q]}
                             for q in sorted(first)},
        "aggregates": {"m5_total_3_19": m5_total,
                       "nonhalf_m5_total_3_22": nonhalf_total,
                       "nonhalf_denom_totals_3_22": dict(sorted(denom_totals.items()))},
        "checks": checks,
        "allPass": ok,
    }
    with open(out_summary, "w") as f:
        json.dump(summary, f, sort_keys=True, indent=1)
        f.write("\n")

    # ---- witnesses ----
    wit = {"meta": {"circle_row": "[n, cu, cv, cd, base, m, nc, M]"}}
    wit["n9_nonhalf_all36"] = [[9] + c for c in sorted(nonhalf_by_n[9])]
    fa = {}
    for n in range(3, 23):
        for c in nonhalf_by_n.get(n, []):
            if first[c[2]] == n:
                if c[2] not in fa or c[6] < fa[c[2]][6]:
                    fa[c[2]] = [n] + c
    for n in range(3, 20):
        for c in circles_by_n[n]:
            if c[2] <= 2 and first[c[2]] == n:
                if c[2] not in fa or c[6] < fa[c[2]][6]:
                    fa[c[2]] = [n] + c
    wit["first_appearance_minM_witnesses"] = [fa[q] for q in sorted(fa)]
    wit["n13_denom14_all4"] = [[13] + c for c in sorted(nonhalf_by_n[13]) if c[2] == 14]
    wit["n22_denom5_all52"] = [[22] + c for c in sorted(nonhalf_by_n[22]) if c[2] == 5]
    wit["n22_denom22_all124"] = [[22] + c for c in sorted(nonhalf_by_n[22]) if c[2] == 22]
    wit["n19_rcscan_excluded_R2gt144_all8"] = [
        [19] + c for c in sorted(nonhalf_by_n[19]) if c[2] >= 3 and c[6] / (c[2] ** 2) > 144]
    with open(out_witness, "w") as f:
        json.dump(wit, f, sort_keys=True, indent=1)
        f.write("\n")
    print(f"summary allPass={ok} checks={len(checks)} "
          f"first={dict(sorted(first.items()))} "
          f"witnesses={sum(len(v) for k, v in wit.items() if k != 'meta')}")
    sys.exit(0 if ok else 1)


main()
