"""k-subset schemes of the 10 natural W(E6)-sets and the C12/C13 gap (K3094).

For a base W-set S with cycle lengths L on an element g, the number of
g-invariant k-element subsets of S is the coefficient of t^k in

    prod_{cycles of length L} (1 + t^L).

These fixed counts (k = 1,2,...) see longer cycles, unlike the basic fixed-point
fingerprint pi_S(C)=F_{S,1}(C).  We compute F_{S,k}(C) for k=1..12 all 10 schemes
and all 25 classes, and record:

  * distinct counts of F_{S,k} per k (k=1 reproduces the 24-row basic fingerprint);
  * minimal k for which F_{S,k}(C12) != F_{S,k}(C13) (separating the unique
    basic fixed-count collision): per S = lines6, ds3, tri2, sixers6, int3,
    skew6, pairs3, flags3, sixerline6, dsline6;
  * basic fingerprint + F_{S,k} separates all 25 classes exactly for those k
    (since the basic fingerprint has only the C12/C13 collision);
  * the union over k (all subset sizes) distinguishes all 25 classes (the
    polynomial prod(1+t^L) determines the cycle multiset);
  * the full power-set scheme (fixed count 2^{#cycles}) has 9..23 distinct values
    and also separates C12,C13.

Writes output/subset_scheme_separation.json.
"""
import json
import os
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def subset_fixed(cycles, k):
    dp = [0] * (k + 1)
    dp[0] = 1
    for L in cycles:
        for j in range(k, L - 1, -1):
            dp[j] += dp[j - L]
    return dp[k]


def main():
    cen = load("we6_set_census.json")
    schemes = cen["schemes"]
    ct = cen["cycle_types"]
    labels = sorted(ct["lines27"], key=lambda c: int(c[1:]))
    i12, i13 = labels.index("C12"), labels.index("C13")
    basic = {c: tuple(sum(1 for x in ct[S][c] if x == 1)
                      for S in schemes) for c in labels}
    basic_distinct = len(set(basic.values()))

    KMAX = 12
    per_scheme = {}
    min_k_c12c13 = {}
    min_k_combined = {}
    all_distinct = {}
    for S in schemes:
        rows = {}
        for k in range(1, KMAX + 1):
            vec = tuple(subset_fixed(ct[S][c], k) for c in labels)
            rows[k] = vec
        distinct_k = {k: len(set(v)) for k, v in rows.items()}
        mk = next((k for k in range(1, KMAX + 1) if rows[k][i12] != rows[k][i13]),
                  None)
        min_k_c12c13[S] = mk
        # combined with basic fingerprint
        mc = None
        for k in range(1, KMAX + 1):
            comb = {(basic[c], rows[k][labels.index(c)]) for c in labels}
            if len(comb) == 25:
                mc = k
                break
        min_k_combined[S] = mc
        union = {tuple(rows[k][labels.index(c)] for k in range(1, KMAX + 1))
                 for c in labels}
        all_distinct[S] = len(union)
        ps = [2 ** len(ct[S][c]) for c in labels]
        per_scheme[S] = {
            "distinct_Fk": {str(k): distinct_k[k] for k in range(1, KMAX + 1)},
            "max_distinct": max(distinct_k.values()),
            "min_k_C12_ne_C13": mk,
            "F_k_C12_C13_at_min": [rows[mk][i12], rows[mk][i13]] if mk else None,
            "min_k_basic_plus_Fk_separates_25": mc,
            "all_k_union_distinct": len(union),
            "power_set_distinct": len(set(ps)),
            "power_set_C12_C13": [ps[i12], ps[i13]],
        }

    expected_min = {"lines27": 6, "ds36": 3, "tri45": 2, "sixers72": 6,
                    "int135": 3, "skew216": 6, "pairs351": 3, "flags135": 3,
                    "sixerline432": 6, "dsline432": 6}
    checks = {
        "basic_fingerprint_distinct_24": basic_distinct == 24,
        "min_k_C12_ne_C13_expected": min_k_c12c13 == expected_min,
        "min_k_combined_equals_min_k": min_k_combined == expected_min,
        "all_k_union_equals_cycle_type_distinct": all(
            all_distinct[S] == cen["distinct_counts"][S] for S in schemes),
        "only_sixers72_all_k_union_25": (
            [S for S in schemes if all_distinct[S] == 25] == ["sixers72"]),
        "power_set_separates_C12_C13": all(
            per_scheme[S]["power_set_C12_C13"][0]
            != per_scheme[S]["power_set_C12_C13"][1] for S in schemes),
        "single_Fk_distinct_at_most_22": all(
            per_scheme[S]["max_distinct"] <= 22 for S in schemes),
    }
    out = {
        "title": "k-subset schemes of natural W(E6)-sets: fixed counts and the C12/C13 gap",
        "KMAX": KMAX,
        "basic_distinct": basic_distinct,
        "cycle_type_distinct_reference": cen["distinct_counts"],
        "per_scheme": per_scheme,
        "checks": checks,
    }
    with open(os.path.join(OUT, "subset_scheme_separation.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("basic distinct", basic_distinct)
    for S in schemes:
        print("%-14s min_k %s F_k(C12,C13)=%s all_k %2d power_set %2d" % (
            S, min_k_c12c13[S], per_scheme[S]["F_k_C12_C13_at_min"],
            all_distinct[S], per_scheme[S]["power_set_distinct"]))
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
