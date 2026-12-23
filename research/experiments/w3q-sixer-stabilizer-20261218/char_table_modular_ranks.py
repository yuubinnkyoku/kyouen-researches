"""Modular ranks of the W(E6) character table and parity of fixed counts (K3091).

For the 25x25 ordinary character table C of W(E6) (rows = irreducibles,
columns = classes) compute rank_Fp(C) for p=2,3,5,7,11,13.  By Brauer's theory
the rank of the ordinary character table over F_p equals the number of
p-regular conjugacy classes.  Check this directly:

  p=2: 6 p-regular classes (orders not divisible by 2), rank_F2 = 6;
  p=3: 12, rank_F3 = 12;
  p=5: 23, rank_F5 = 23;
  p>=7: 25 (all class orders divide 360 = 2^3*3^2*5), rank_Fp = 25.

Also verify that a permutation character pi_S is 0 mod p (all fixed counts
divisible by p) iff its irreducible-multiplicity vector lies in the left
mod-p nullspace of the character table.  For p=2 the schemes with all fixed
counts even are exactly sixers72, sixerline432, dsline432 (K3090); for p=3,5
none are all-divisible.

Writes output/char_table_modular_ranks.json.
"""
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from incidence_snf import rank_mod  # noqa: E402

OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    ct = load("w_e6_character_table.json")
    cv = ct["character_values"]
    labels = ct["labels"]
    deg = ct["degrees"]
    fs = load("field_spectrum.json")
    pc = {e["short_label"]: e for e in fs["per_class"]}
    cen = load("we6_set_census.json")
    schemes = cen["schemes"]
    cycle_types = cen["cycle_types"]

    primes = [2, 3, 5, 7, 11, 13]
    ranks = {p: rank_mod(cv, p) for p in primes}
    ranks_T = {p: rank_mod([list(r) for r in zip(*cv)], p) for p in primes}
    p_reg = {p: sum(1 for c in labels if pc[c]["order"] % p != 0)
             for p in primes}
    nullity = {p: 25 - ranks[p] for p in primes}

    # all-divisible schemes and multiplicity-vector mod p check
    div_schemes = {}
    for p in primes:
        div = []
        for S in schemes:
            vals = [sum(1 for x in cycle_types[S][c] if x == 1) for c in labels]
            if all(v % p == 0 for v in vals):
                div.append(S)
        div_schemes[str(p)] = div
    # For each scheme, compute its multiplicity vector mod p (from census
    # character_decompositions) and check whether it lies in the left nullspace
    # i.e. sum_i m_i^S chi_i(C) == 0 mod p for all C.
    mult = {S: {it["row"]: it["multiplicity"]
                for it in cen["character_decompositions"][S]}
            for S in schemes}
    left_null_ok = True
    for p in primes:
        for S in schemes:
            in_null = all(
                sum(mult[S].get(i, 0) * (cv[i][k] % p) for i in range(25)) % p == 0
                for k in range(25))
            # equivalent to all fixed counts divisible by p
            vals = [sum(1 for x in cycle_types[S][c] if x == 1) for c in labels]
            all_div = all(v % p == 0 for v in vals)
            if in_null != all_div:
                left_null_ok = False

    # class order histogram
    order_hist = dict(Counter(pc[c]["order"] for c in labels))
    checks = {
        "rank_equals_p_regular_classes": all(
            ranks[p] == p_reg[p] and ranks_T[p] == ranks[p] for p in primes),
        "ranks_expected": ranks == {2: 6, 3: 12, 5: 23, 7: 25, 11: 25, 13: 25},
        "p_regular_counts_expected": p_reg == {2: 6, 3: 12, 5: 23, 7: 25,
                                               11: 25, 13: 25},
        "nullities_expected": nullity == {2: 19, 3: 13, 5: 2, 7: 0, 11: 0, 13: 0},
        "all_divisible_schemes": (
            div_schemes["2"] == ["sixers72", "sixerline432", "dsline432"]
            and div_schemes["3"] == [] and div_schemes["5"] == []
            and div_schemes["7"] == []),
        "multiplicity_mod_p_nullspace_equivalence": left_null_ok,
    }
    out = {
        "title": "Modular ranks of the W(E6) character table and parity of fixed counts",
        "primes": primes,
        "ranks": {str(p): ranks[p] for p in primes},
        "p_regular_counts": {str(p): p_reg[p] for p in primes},
        "left_nullity": {str(p): nullity[p] for p in primes},
        "all_divisible_schemes": div_schemes,
        "order_histogram": order_hist,
        "checks": checks,
    }
    with open(os.path.join(OUT, "char_table_modular_ranks.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("ranks", ranks)
    print("p-regular", p_reg)
    print("nullity", nullity)
    print("all-divisible schemes", div_schemes)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
