"""The number of F_q-rational lines is also a gcd(d,360)-type invariant (K3015).

For the 36 F2 isomorphism orbits and a field F_{2^d}, the number of F_{2^d}-
rational lines on orbit c is

    L_d(c) = sum_{l | d} l * c_l(c)   =   c_1(target_d(c)),

where target_d(c) = class(g^d) is the gcd(d,360)-type class map (K3003) and
c_l is the number of l-cycles in the 27-line permutation of the W(E6) element
of the F2 class c.  (The equality c_1(target_d(c)) = sum_{l|d} l*c_l(c) is the
fixed-point formula for the power g^d.)

Since every cycle length l divides the element order, which divides
360 = lcm of the W(E6) class orders, we get:
if gcd(d,360) = g and l | d, l | 360, then l | g.  Hence L_d(c) depends only
on g = gcd(d,360): the F_q-rational line count is a gcd-type invariant
(just like n_blocks, n27 and |Aut|, K3006).

Verified here against every available field census (67 fields: 62 tower fields
with row data + 5 missing-type fields): L_d(c) computed from the gcd formula
equals the stored per-rep n_lines for every row; and the line-count histograms
are constant inside each gcd class.

Writes output/gcd_line_invariants.json.
"""
import json
import os
from collections import defaultdict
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

    labels = sorted(pc)
    reps = sorted(o["rep"] for o in iso["orbits"])
    c2 = {o["rep"]: o["class"] for o in iso["orbits"]}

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

    def line_counts_from_gcd(g):
        # number of F_{2^d}-rational lines = fixed lines of g^d
        #   = sum_{l | d} l * c_l(base class);  l | 360 and l | d <=> l | gcd(d,360) = g
        out = {}
        for r in reps:
            cc = {}
            for l in pc[c2[r]]["cycle_type_27"]:
                cc[l] = cc.get(l, 0) + 1
            out[r] = sum(l * n for l, n in cc.items() if g % l == 0)
        return out

    # collect all fields with row data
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

    mism = []
    checked_fields = 0
    checked_rows = 0
    for d, dd in fields:
        g = gcd(d, 360)
        expect = line_counts_from_gcd(g)
        r0 = dd["rows"][0]
        ks = [k for k in r0 if k.startswith("n_lines")]
        if not ks:
            continue
        k = ks[0]
        checked_fields += 1
        for r in dd["rows"]:
            checked_rows += 1
            if r[k] != expect[r["rep"]]:
                mism.append((d, r["rep"], r[k], expect[r["rep"]]))

    divs = [d for d in range(1, 361) if 360 % d == 0]
    hists = {}
    for g in divs:
        lc = line_counts_from_gcd(g)
        h = defaultdict(int)
        for r in reps:
            h[lc[r]] += 1
        hists[str(g)] = {str(k): v for k, v in sorted(h.items())}

    checks = {
        "all_available_fields_match_gcd_formula": mism == [],
        "24_gcd_type_histograms": len(hists) == 24,
        "checked_at_least_60_fields": checked_fields >= 60,
    }
    out = {
        "formula": "L_d(c) = sum_{l|d} l * c_l(target_d(c)); depends only on gcd(d,360)",
        "n_fields_checked": checked_fields,
        "n_rows_checked": checked_rows,
        "mismatches": len(mism),
        "line_count_histogram_by_gcd": hists,
        "checks": checks,
    }
    with open(os.path.join(OUT, "gcd_line_invariants.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("fields checked:", checked_fields, "rows:", checked_rows, "mismatches:", len(mism))
    for g in (1, 2, 3, 4, 6, 8, 9, 60, 72, 360):
        print("g=%-3d histogram %s" % (g, hists[str(g)]))
    print("checks all true:", all(checks.values()) if all(isinstance(v, bool) for v in checks.values()) else "non-bool present")
    return out


if __name__ == "__main__":
    main()
