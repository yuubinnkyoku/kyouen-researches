"""Frobenius class-map arithmetic on the 64-field tower: gcd(d, 360) controls everything (K3003).

Convention used throughout the tower: the "F_{2^d}-Frobenius class map" sends the
W(E6) class c (represented by an element g of order n) to class(g^d).

Observed structure (all checked here):
  (a) For every represented class (18 of the 25 W(E6) classes occur among the 36
      F2 orbits), class(g^d) depends only on gcd(d, n), where n = order(c).
      Checked for d = 0..720 by grouping residues by gcd(d, n).
  (b) Since every class order n divides L = lcm(orders) = 360, gcd(d, n) is
      determined by gcd(d, 360); hence the whole class map depends only on
      gcd(d, 360).
  (c) The 24 divisors of 360 give 24 distinct class maps.
  (d) d = 1..64 realises 19 of them: equal signatures <=> equal gcd(d, 360);
      the 11 same-partition groups of tower_summary.json are exactly the
      gcd-classes of size >= 2, and the remaining 8 gcd classes are singletons.
  (e) The identity class map occurs exactly for gcd(d, 360) = 1
      (d = 1,7,11,...,61; the 17-member F128 group).

Writes output/tower_periodicity.json.
"""
import json
import os
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def main():
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        fs = json.load(fh)
    pc = {r["short_label"]: r for r in fs["per_class"]}
    with open(os.path.join(OUT, "class_power_map.json"), encoding="utf-8") as fh:
        pm = json.load(fh)
    power = pm["power"]
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    labels = sorted(set(o["class"] for o in iso["orbits"]))
    assert len(labels) == 18

    orders = sorted(set(pc[c]["order"] for c in pc))
    L = 1
    for o in orders:
        L = L * o // gcd(L, o)
    assert L == 360

    M = {0: {c: "C1" for c in pc}}
    for k in range(1, 7):
        M[k] = power[str(k)]
    M[7] = {c: c for c in pc}
    M[8] = {c: power["2"][power["4"][c]] for c in pc}
    M[9] = {c: power["3"][power["3"][c]] for c in pc}
    M[10] = {c: power["2"][power["5"][c]] for c in pc}
    M[11] = {c: c for c in pc}

    def sig(d):
        return tuple(M[d % pc[c]["order"]][c] for c in labels)

    # (a) per-class gcd(d, n) dependence
    gcd_dep_bad = 0
    for c in labels:
        n = pc[c]["order"]
        seen = {}
        for d in range(0, 721):
            g = gcd(d, n) if d > 0 else n
            t = M[d % n][c]
            if g in seen and seen[g] != t:
                gcd_dep_bad += 1
                break
            seen[g] = t

    # (b) sig(d) = sig(gcd(d, 360)) for d = 1..1000
    period_bad = sum(1 for d in range(1, 1001) if sig(d) != sig(gcd(d, 360)))

    # (c) divisors of 360
    divs = sorted(d for d in range(1, 361) if 360 % d == 0)
    assert len(divs) == 24
    div_sigs = [sig(d) for d in divs]
    n_div_sigs = len(set(div_sigs))

    # (d) d = 1..64
    D = list(range(1, 65))
    types64 = {}
    for d in D:
        types64.setdefault(sig(d), []).append(d)
    gcd_classes = {}
    for d in D:
        gcd_classes.setdefault(gcd(d, 360), []).append(d)
    equal_iff_same_gcd = all((sig(a) == sig(b)) == (gcd(a, 360) == gcd(b, 360))
                             for a in D for b in D)

    with open(os.path.join(OUT, "tower_summary.json"), encoding="utf-8") as fh:
        tower = json.load(fh)
    deg_of_q = {r["q"]: r["degree"] for r in tower["rows"]}
    groups = [sorted(deg_of_q[q] for q in g) for g in tower["same_partition_groups"]]
    nontrivial_gcd = [sorted(v) for v in gcd_classes.values() if len(v) >= 2]
    singletons_gcd = sorted(v[0] for v in gcd_classes.values() if len(v) == 1)
    groups_match_gcd = (sorted(map(tuple, groups)) == sorted(map(tuple, nontrivial_gcd)))

    identity_sig = tuple(labels)
    identity_ds = [d for d in D if sig(d) == identity_sig]
    gcd1_ds = sorted(d for d in D if gcd(d, 360) == 1)
    identity_is_gcd1 = identity_ds == gcd1_ds
    group_with_1 = next(g for g in groups if 1 in g)

    checks = {
        "per_class_gcd_d_n_dependence_all18_d0_720": gcd_dep_bad == 0,
        "sig_d_equals_sig_gcd_d_360_for_d1_1000": period_bad == 0,
        "orders_lcm_360": L == 360,
        "24_divisors_24_distinct_class_maps": len(divs) == 24 and n_div_sigs == 24,
        "d1_64_19_distinct_signatures": len(types64) == 19,
        "d1_64_19_distinct_gcds": len(gcd_classes) == 19,
        "d1_64_sig_equal_iff_gcd_equal": equal_iff_same_gcd,
        "tower_groups_equal_nontrivial_gcd_classes": groups_match_gcd,
        "8_singleton_gcd_classes": len(singletons_gcd) == 8,
        "identity_map_iff_gcd1": identity_is_gcd1,
        "identity_ds_are_F128_group": identity_ds == group_with_1,
    }

    rows = []
    for d in D:
        g = gcd(d, 360)
        rows.append({"degree": d, "q_rows_degree": d, "gcd_360": g,
                     "class_map_id": g,
                     "is_identity_map": d in identity_ds,
                     "n_classes_after_map": len(set(sig(d))),
                     "class_to_target": {c: t for c, t in zip(labels, sig(d))}})

    out = {
        "convention": "F_{2^d}-Frobenius class map = class(g^d) for a representative g "
                      "of the W(E6) class (the tower convention).",
        "n_classes_represented": 18,
        "class_orders": orders,
        "lcm_orders": L,
        "n_divisors_of_360": 24,
        "n_distinct_class_maps_over_1_360": 24,
        "n_distinct_class_maps_over_1_64": len(types64),
        "n_gcd_classes_over_1_64": len(gcd_classes),
        "n_same_partition_groups": len(groups),
        "n_singleton_partition_types": len(singletons_gcd),
        "singleton_degrees": singletons_gcd,
        "identity_degrees": identity_ds,
        "gcd_classes": {str(g): v for g, v in sorted(gcd_classes.items())},
        "checks": checks,
        "rows": rows,
    }
    with open(os.path.join(OUT, "tower_periodicity.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("orders:", orders, "L:", L)
    print("per-class gcd dependence bad:", gcd_dep_bad, "| period bad:", period_bad)
    print("24 divisors -> distinct sigs:", n_div_sigs)
    print("d=1..64: signatures:", len(types64), "gcds:", len(gcd_classes),
          "| groups:", len(groups), "singletons:", singletons_gcd)
    print("groups == nontrivial gcd classes:", groups_match_gcd)
    print("identity d's == gcd1 d's:", identity_is_gcd1, "| == F128 group:", identity_ds == group_with_1)
    print("checks all true:", all(checks.values()))
    return out


if __name__ == "__main__":
    main()
