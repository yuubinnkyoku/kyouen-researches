"""Smith normal form of the W(E6) character table (K3095).

For the 25x25 ordinary character table C of W(E6) compute the Smith normal form
invariant factors over Z, the determinant factorization, and check consistency
with the mod-p ranks / nullities (K3091) and p-regular class counts.

Result:
  invariant factors = [1^6, 2^6, 6^4, 12^2, 24^3, 72, 144, 720, 51840]
  |det C| = 2^41 * 3^19 * 5^2 = 63895999874124585369600
  number of invariant factors divisible by p = 25 - rank_Fp = left nullity
  (2: 19, 3: 13, 5: 2, p>=7: 0); largest invariant factor = |W(E6)| = 51840.

Writes output/character_table_snf.json.
"""
import json
import math
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from incidence_snf import invariant_factors, rank_mod, factor_small  # noqa: E402

OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def det_bareiss(A):
    """exact integer determinant by fraction-free Bareiss elimination."""
    a = [row[:] for row in A]
    n = len(a)
    sign = 1
    prev = 1
    for k in range(n - 1):
        piv = None
        for i in range(k, n):
            if a[i][k] != 0:
                piv = i
                break
        if piv is None:
            return 0
        if piv != k:
            a[k], a[piv] = a[piv], a[k]
            sign = -sign
        pv = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] * pv - a[i][k] * a[k][j]) // prev
            a[i][k] = 0
        prev = pv
    return sign * a[n - 1][n - 1]


def main():
    ct = load("w_e6_character_table.json")
    C = ct["character_values"]
    labels = ct["labels"]
    inv = invariant_factors(C)
    assert len(inv) == 25
    mult = dict(Counter(inv))
    prod = math.prod(inv)
    det = det_bareiss(C)
    det_abs = abs(det)
    det_fac = factor_small(det_abs)
    # mod p consistency
    primes = [2, 3, 5, 7, 11, 13]
    ranks = {p: rank_mod(C, p) for p in primes}
    div_by_p = {p: sum(1 for d in inv if d % p == 0) for p in primes}
    nullity = {p: 25 - ranks[p] for p in primes}
    # SNF of transpose must be the same nonzero invariant factors
    invT = invariant_factors([list(r) for r in zip(*C)])
    checks = {
        "snf_expected": inv == ([1] * 6 + [2] * 6 + [6] * 4 + [12] * 2
                                + [24] * 3 + [72, 144, 720, 51840]),
        "det_abs_equals_product": det_abs == prod,
        "det_factorization_2_41_3_19_5_2": det_fac == {2: 41, 3: 19, 5: 2},
        "number_divisible_by_p_equals_nullity": all(
            div_by_p[p] == nullity[p] for p in primes),
        "p_ranks_2_3_5_7_11_13": ranks == {2: 6, 3: 12, 5: 23, 7: 25,
                                           11: 25, 13: 25},
        "largest_invariant_is_W": inv[-1] == 51840,
        "snf_transpose_same": invT == inv,
    }
    out = {
        "title": "Smith normal form of the W(E6) character table",
        "character_table_size": 25,
        "invariant_factors": inv,
        "invariant_factor_multiplicities": {str(k): v for k, v in mult.items()},
        "det_abs": str(det_abs),
        "det_sign": det // det_abs if det_abs else 0,
        "det_factorization": {str(k): v for k, v in det_fac.items()},
        "ranks_mod_p": {str(p): ranks[p] for p in primes},
        "nullity": {str(p): nullity[p] for p in primes},
        "divisible_by_p": {str(p): div_by_p[p] for p in primes},
        "largest_invariant": inv[-1],
        "checks": checks,
    }
    with open(os.path.join(OUT, "character_table_snf.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("invariant factors:", inv)
    print("det abs:", det_abs, "factor:", det_fac, "sign:", det // det_abs)
    print("ranks mod p:", ranks, "nullity:", nullity, "divisible:", div_by_p)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
