"""Invariants by gcd(d,360) type: blocks, 27-line orbits, |Aut_F(66880)| (K3006).

For each of the 24 divisors g of 360, using the tower convention
class(e) -> class(g^e) and the 36 F2 orbits:

  n_blocks      = number of distinct target classes (size of the partition P_g)
  n27           = size of the C1 block = # orbits whose 27 lines are all F_q-rational
                  (depends only on gcd(d,360), hence on the gcd type)
  aut_66880     = |Aut_{F_{2^d}}(66880)| for d with gcd(d,360)=g:
                  25920 if g is even, 720 if g is odd.
                  (K3000 for d<=64; the K3000 proof works verbatim for all d>=1:
                   d even => F4 subset F_{2^d} => Aut_F4 subset Aut_F subset Aut_geom
                   => 25920; d odd => F4 cap F_{2^d}=F2 and Aut_geom subset PGL4(F4)
                   => Aut_F = Aut_geom cap PGL4(F2) = Aut_F2 = 720.  Since
                   2 | gcd(d,360) <=> 2 | d, aut is a function of the gcd type:
                   18 even gcd types -> 25920, 6 odd gcd types -> 720.)

Checks: n_blocks agrees with tower_refinement_poset.json for all 24 types;
n27 agrees with tower_summary.json for d=1..64 and with gcd_missing_types.json
for d=72,90,120,180,360; aut parity classification agrees with the six computed
anchors (d=1..6); 18 even / 6 odd gcd types.

Writes output/gcd_invariants_table.json.
"""
import json
import os
from collections import defaultdict
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
AUT_EVEN = 25920
AUT_ODD = 720


def main():
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        fs = json.load(fh)
    pc = {r["short_label"]: r for r in fs["per_class"]}
    with open(os.path.join(OUT, "class_power_map.json"), encoding="utf-8") as fh:
        power = json.load(fh)["power"]
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    with open(os.path.join(OUT, "tower_refinement_poset.json"), encoding="utf-8") as fh:
        rp = json.load(fh)
    with open(os.path.join(OUT, "tower_summary.json"), encoding="utf-8") as fh:
        tower = json.load(fh)
    with open(os.path.join(OUT, "gcd_missing_types.json"), encoding="utf-8") as fh:
        missing = json.load(fh)

    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    M = {0: {c: "C1" for c in pc}}
    for k in range(1, 7):
        M[k] = power[str(k)]
    M[7] = {c: c for c in pc}
    M[8] = {c: power["2"][power["4"][c]] for c in pc}
    M[9] = {c: power["3"][power["3"][c]] for c in pc}
    M[10] = {c: power["2"][power["5"][c]] for c in pc}
    M[11] = {c: c for c in pc}

    def mapd(d):
        return {c: M[d % pc[c]["order"]][c] for c in pc}

    divs = [d for d in range(1, 361) if 360 % d == 0]
    rows = []
    for g in divs:
        md = mapd(g)
        bs = defaultdict(int)
        for r in reps:
            bs[md[cls_f2[r]]] += 1
        rows.append({
            "gcd_type": g,
            "n_blocks": len(bs),
            "n27_C1_block_size": bs.get("C1", 0),
            "aut_66880": AUT_EVEN if g % 2 == 0 else AUT_ODD,
            "even": g % 2 == 0,
        })
    by_g = {r["gcd_type"]: r for r in rows}

    # checks
    bc_ok = all(by_g[g]["n_blocks"] == rp["block_count_by_d"][str(g)]
                for g in divs)
    # n27: d=1..64 tower rows (n_27_line_orbits) vs gcd type
    n27_64 = {}
    for row in tower["rows"]:
        d = row["degree"]
        g = gcd(d, 360)
        n27_64[d] = row["n_27_line_orbits"]
    n27_64_ok = all(n27_64[d] == by_g[gcd(d, 360)]["n27_C1_block_size"]
                    for d in n27_64)
    # n27: missing five fields from K3004
    n27_missing = {f["degree"]: f["n_27_line_orbits"] for f in missing["fields"]}
    n27_missing_ok = all(n27_missing[d] == by_g[d]["n27_C1_block_size"]
                         for d in n27_missing)
    # aut: six computed anchors d=1..6
    anchors = {1: 720, 2: 25920, 3: 720, 4: 25920, 5: 720, 6: 25920}
    aut_anchor_ok = all(by_g[gcd(d, 360)]["aut_66880"] == a
                        for d, a in anchors.items())
    # tower aut values (only d=1..6 known) equal classification
    tower_aut_ok = all(row["aut"] == by_g[gcd(row["degree"], 360)]["aut_66880"]
                       for row in tower["rows"] if row.get("aut") is not None)
    even_g = [r["gcd_type"] for r in rows if r["even"]]
    odd_g = [r["gcd_type"] for r in rows if not r["even"]]
    # parity of d equals parity of gcd(d,360) for d=1..1000
    parity_ok = all((d % 2 == 0) == (gcd(d, 360) % 2 == 0) for d in range(1, 1001))

    checks = {
        "n_blocks_match_refinement_poset_24_types": bc_ok,
        "n27_matches_64_field_tower": n27_64_ok,
        "n27_matches_missing_five_fields": n27_missing_ok,
        "aut_matches_six_computed_anchors": aut_anchor_ok,
        "tower_aut_matches_classification": tower_aut_ok,
        "18_even_gcd_types_25920": len(even_g) == 18,
        "6_odd_gcd_types_720": len(odd_g) == 6,
        "odd_gcd_types_are_1_3_5_9_15_45": odd_g == [1, 3, 5, 9, 15, 45],
        "parity_d_equals_parity_gcd_d_360": parity_ok,
    }

    out = {
        "n_types": 24,
        "aut_even": AUT_EVEN,
        "aut_odd": AUT_ODD,
        "n_even_types": len(even_g),
        "n_odd_types": len(odd_g),
        "odd_gcd_types": odd_g,
        "rows": rows,
        "checks": checks,
        "note": "n27 = size of the C1 block of the Frobenius partition P_g; "
                "aut_66880 = 25920 (g even) / 720 (g odd) for every d >= 1 with "
                "gcd(d,360)=g (K3000 proof extended to all d).",
    }
    with open(os.path.join(OUT, "gcd_invariants_table.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    for r in rows:
        print("g=%-3d blocks=%-2d n27=%-2d aut=%d" % (
            r["gcd_type"], r["n_blocks"], r["n27_C1_block_size"], r["aut_66880"]))
    print("checks all true:", all(checks.values()))
    return out


if __name__ == "__main__":
    main()
