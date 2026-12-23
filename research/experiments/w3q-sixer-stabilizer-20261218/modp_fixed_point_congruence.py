"""Mod-p fixed-point congruence and p-regular parts for natural W(E6)-sets (K3092).

Elementary lemma: for a permutation character pi_S of a finite group and any
g with decomposition g = s u (s p-element, u p'-element, commuting),
Fix(g) = Fix(u)^s, and the p-group s acting on Fix(u) has #fixed points
congruent to |Fix(u)| mod p.  Hence

    pi_S(g) == pi_S(u)  (mod p),   u = g_{p'} = g^{p^a} (p^a || ord(g)).

We verify this for all 10 schemes, all 25 classes and p=2,3,5,7,11,13; then show
that the mod-p fingerprint row of a class depends only on its p-regular part:

  p | #p-regular classes (=fibers) | distinct mod-p rows | p-regular collisions
  2 | 6 | 6 | none
  3 | 12 | 11 | C3,C4
  5 | 23 | 22 | C12,C13
  7 | 25 | 24 | C12,C13
 11 | 25 | 24 | C12,C13
 13 | 25 | 24 | C12,C13

Over Z the 10 fixed-count rows have 24 distinct values: C12 and C13 coincide
(all pi_S equal), even though the 10 cycle types separate all 25 classes
(K3069; sixers cycle type distinguishes C12,C13).

Writes output/modp_fixed_point_congruence.json.
"""
import json
import math
import os
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    fs = load("field_spectrum.json")
    pc = {e["short_label"]: e for e in fs["per_class"]}
    labels = sorted(pc, key=lambda c: int(c[1:]))
    zeta = load("zeta_weil_polynomials.json")["class_results"]
    cen = load("we6_set_census.json")
    schemes = cen["schemes"]
    ct = cen["cycle_types"]
    key = {(pc[c]["order"], pc[c]["trace"], tuple(pc[c]["cycle_type_27"])): c
           for c in labels}

    def pow_ct(ctd, d):
        out = []
        for L in ctd:
            g = math.gcd(L, d)
            out += [L // g] * g
        return tuple(sorted(out, reverse=True))

    def classpow(c, d):
        e = pc[c]
        tr = zeta[c]["trace_word"]
        td = tr[(d - 1) % len(tr)]
        order = e["order"] // math.gcd(e["order"], d)
        return key[(order, td, pow_ct(e["cycle_type_27"], d))]

    def pi(S, c):
        return sum(1 for x in ct[S][c] if x == 1)

    primes = [2, 3, 5, 7, 11, 13]
    per_p = {}
    bad_congruence = []
    for p in primes:
        preg = {}
        for c in labels:
            o = pc[c]["order"]
            d = 1
            while o % p == 0:
                o //= p
                d *= p
            preg[c] = classpow(c, d)
        for c in labels:
            for S in schemes:
                if pi(S, c) % p != pi(S, preg[c]) % p:
                    bad_congruence.append([p, c, S])
        fibers = defaultdict(list)
        for c in labels:
            fibers[preg[c]].append(c)
        row = {c: tuple(pi(S, c) % p for S in schemes) for c in labels}
        nonconstant = [f for f in fibers.values()
                       if len({row[c] for c in f}) > 1]
        p_regular = [c for c in labels if pc[c]["order"] % p != 0]
        colgrp = defaultdict(list)
        for c in p_regular:
            colgrp[row[c]].append(c)
        p_collisions = sorted([sorted(v) for v in colgrp.values() if len(v) > 1])
        per_p[str(p)] = {
            "p_regular_class_count": len(p_regular),
            "num_fibers": len(fibers),
            "distinct_mod_p_rows": len(set(row.values())),
            "p_regular_collisions": p_collisions,
            "nonconstant_fibers": len(nonconstant),
            "p_regular_part_map": {c: preg[c] for c in labels},
        }

    # over Z: fingerprint rows (fixed counts only) have 24 values; C12=C13
    rowZ = {c: tuple(pi(S, c) for S in schemes) for c in labels}
    zgrp = defaultdict(list)
    for c in labels:
        zgrp[rowZ[c]].append(c)
    z_collisions = sorted([sorted(v) for v in zgrp.values() if len(v) > 1])
    z_distinct = len(set(rowZ.values()))
    # cycle-type separation vs fixed-count separation: sixers ct distinguishes C12/C13
    sixer_ct = {c: tuple(ct["sixers72"][c]) for c in labels}
    sixers_ct_distinct = len(set(sixer_ct.values()))

    checks = {
        "mod_p_fixed_point_congruence_all": bad_congruence == [],
        "rows_constant_on_p_regular_fibers": all(
            per_p[str(p)]["nonconstant_fibers"] == 0 for p in primes),
        "distinct_rows_expected": {
            str(p): per_p[str(p)]["distinct_mod_p_rows"] for p in primes}
            == {"2": 6, "3": 11, "5": 22, "7": 24, "11": 24, "13": 24},
        "p_regular_collisions_expected": (
            per_p["2"]["p_regular_collisions"] == []
            and per_p["3"]["p_regular_collisions"] == [["C3", "C4"]]
            and per_p["5"]["p_regular_collisions"] == [["C12", "C13"]]
            and per_p["7"]["p_regular_collisions"] == [["C12", "C13"]]
            and per_p["11"]["p_regular_collisions"] == [["C12", "C13"]]
            and per_p["13"]["p_regular_collisions"] == [["C12", "C13"]]),
        "distinct_fixed_count_rows_over_Z_24_only_C12_C13": (
            z_distinct == 24 and z_collisions == [["C12", "C13"]]),
        "sixers_cycle_type_separates_all_25": sixers_ct_distinct == 25,
    }
    out = {
        "title": "Mod-p fixed-point congruence and p-regular parts (W(E6)-sets)",
        "lemma": "pi_S(g) == pi_S(g^{p^a}) mod p (p^a || ord(g)) for any permutation character",
        "primes": primes,
        "per_p": per_p,
        "over_Z_fixed_count_rows": {
            "distinct": z_distinct,
            "collision_groups": z_collisions,
        },
        "sixers_cycle_type_distinct": sixers_ct_distinct,
        "bad_congruences": bad_congruence,
        "checks": checks,
    }
    with open(os.path.join(OUT, "modp_fixed_point_congruence.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    for p in primes:
        v = per_p[str(p)]
        print("p=%2d fibers %2d distinct %2d collisions %s" % (
            p, v["num_fibers"], v["distinct_mod_p_rows"],
            v["p_regular_collisions"]))
    print("over Z distinct", z_distinct, "collisions", z_collisions,
          "sixers ct distinct", sixers_ct_distinct)
    print("bad congruences", len(bad_congruence))
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
