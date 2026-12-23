"""All W(E6) class functions are gcd(d,360)-type invariants; trace distribution table (K3016).

K3003: the Frobenius class map target_d(c) = class(g^d) depends only on
gcd(d,360).  Therefore, for ANY class function f on the 25 W(E6) classes
(trace, order, cycle_type_27, sixers_fixed, t_prefix, t1, t2, ...), the value
f(target_d(c)) is a gcd-type invariant.  In particular the trace t (which
gives #X(F_{2^d}) = q^2 + 1 + q*t) and the point count formula are controlled
by the gcd type through t.

This script:
  - builds the trace histogram per gcd type (24 rows; 36 reps),
  - verifies it against the stored per-rep t values of every available field
    census (63 fields, 2268 rows; d=3,4,5,6 lack a t/n_points row key),
    and verifies the stored point counts equal q^2+1+q*t,
  - records the class-function fields of field_spectrum and notes that they
    all inherit gcd-type dependence.

d=1,2 lack stored row data (no f*_base_change_geometry with rows); their
histograms are given by the formula and marked synthetic.

Writes output/gcd_class_function_table.json.
"""
import json
import os
from collections import Counter, defaultdict
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def main():
    fs = json.load(open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8"))
    pc = {r["short_label"]: r for r in fs["per_class"]}
    pm = json.load(open(os.path.join(OUT, "class_power_map.json"), encoding="utf-8"))
    power = pm["power"]
    iso = json.load(open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8"))
    tower = json.load(open(os.path.join(OUT, "tower_summary.json"), encoding="utf-8"))
    deg = {r["q"]: r["degree"] for r in tower["rows"]}
    reps = sorted(o["rep"] for o in iso["orbits"])
    c2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    labels = sorted(pc)

    M = {0: {c: "C1" for c in labels}}
    for k in range(1, 7):
        M[k] = power[str(k)]
    M[7] = {c: c for c in labels}
    M[8] = {c: power["2"][power["4"][c]] for c in labels}
    M[9] = {c: power["3"][power["3"][c]] for c in labels}
    M[10] = {c: power["2"][power["5"][c]] for c in labels}
    M[11] = {c: c for c in labels}

    def map_g(g):
        return {c: M[g % pc[c]["order"]][c] for c in labels}

    divs = [d for d in range(1, 361) if 360 % d == 0]
    t_hist = {}
    for g in divs:
        tg = map_g(g)
        h = Counter(pc[tg[c2[r]]]["trace"] for r in reps)
        t_hist[str(g)] = {str(k): v for k, v in sorted(h.items())}

    # collect fields with row data
    fields = []
    for fn in os.listdir(OUT):
        if not (fn.startswith("f") and fn.endswith("_base_change_geometry.json")):
            continue
        try:
            dd = json.load(open(os.path.join(OUT, fn), encoding="utf-8"))
        except Exception:
            continue
        if "rows" in dd and "q_to" in dd and "n_f2_orbits" in dd:
            fields.append((deg[dd["q_to"]], dd))
    gm = json.load(open(os.path.join(OUT, "gcd_missing_types.json"), encoding="utf-8"))
    for f in gm["fields"]:
        fields.append((f["degree"], f))

    t_mism = 0
    p_mism = 0
    checked_fields = 0
    checked_rows = 0
    seen_degrees = set()
    for d, dd in fields:
        tg = map_g(gcd(d, 360))
        q = 1 << d
        r0 = dd["rows"][0]
        tkey = [k for k in r0 if (k == "t" or (k.startswith("t") and k != "t_values"
                                              and k[1:].isdigit()))]
        nkey = [k for k in r0 if k.startswith("n_points")]
        if not tkey or not nkey:
            continue
        tk, nk = tkey[0], nkey[0]
        checked_fields += 1
        seen_degrees.add(d)
        for r in dd["rows"]:
            checked_rows += 1
            exp_t = pc[tg[c2[r["rep"]]]]["trace"]
            if r[tk] != exp_t:
                t_mism += 1
            if r[nk] != q * q + 1 + q * exp_t:
                p_mism += 1

    # class functions present in field_spectrum
    scalar_cf = ["trace", "order", "sixers_fixed", "t1", "t2"]
    list_cf = ["cycle_type_27", "t_prefix", "abcd"]
    cf_present = [k for k in scalar_cf + list_cf if k in pc["C1"]]

    checks = {
        "trace_hist_24_types": len(t_hist) == 24,
        "trace_matches_stored_67_fields": t_mism == 0,
        "point_count_formula_matches_rows": p_mism == 0,
        "checked_63_fields_2268_rows": checked_fields == 63 and checked_rows == 2268,
        "all_listed_class_functions_present": len(cf_present) == len(scalar_cf + list_cf),
    }
    out = {
        "principle": "target_d(c) = class(g^d) depends only on gcd(d,360) (K3003); "
                     "hence f(target_d(c)) is a gcd-type invariant for every class "
                     "function f on the 25 W(E6) classes.",
        "class_function_fields": cf_present,
        "n_fields_checked": checked_fields,
        "n_rows_checked": checked_rows,
        "degrees_checked": sorted(seen_degrees),
        "synthetic_degrees_not_covered": [1, 2],
        "t_histogram_by_gcd": t_hist,
        "trace_mismatches": t_mism,
        "point_formula_mismatches": p_mism,
        "checks": checks,
    }
    with open(os.path.join(OUT, "gcd_class_function_table.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("fields", checked_fields, "rows", checked_rows,
          "t_mismatches", t_mism, "p_mismatches", p_mism)
    for g in (1, 2, 3, 360):
        print("g=%-3d t_hist %s" % (g, t_hist[str(g)]))
    print("checks all true:", all(checks.values()))


if __name__ == "__main__":
    main()
