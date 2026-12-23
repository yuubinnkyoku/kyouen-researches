"""Exhaustive {-1,0,1} norm-1 search over the 13 known W(E6) class functions (K3032).

The 13 functions: 1, t, chi6, pi, chi20, f, chi2, chi3, chi4, coef0..coef3.
For all 3^13 = 1,594,323 coefficient vectors c in {-1,0,1}^13 we compute the
norm <sum c_i g_i, sum c_i g_i> (via the Gram matrix) and the degree; we
collect the norm-1 positive-degree combinations.

Result: 38 combinations, which collapse to exactly 7 distinct functions:
    1 (deg 1), chi_6 (deg 6), psi_15 (deg 15), chi_15a = -coef0 (deg 15),
    chi_20 (deg 20), chi_30 = f - pi + coef0 (deg 30), chi_81 = coef1 (deg 81).
So no further irreducible character lies in this lattice span with
coefficients in {-1,0,1} (K3031 found the same 7 with <=4 nonzero terms and
coefficients +-1,+-2).

Search is meet-in-the-middle: split 13 = 7 + 6, enumerate 3^7 x 3^6 pairs.

Writes output/norm1_full_search.json.
"""
import itertools
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
W = 51840
NAMES = ["1", "t", "chi6", "pi", "chi20", "f", "chi2", "chi3", "chi4",
         "coef0", "coef1", "coef2", "coef3"]


def main():
    fs = json.load(open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8"))
    pc = fs["per_class"]

    def mk(name):
        if name == "1":
            return lambda r: 1
        if name == "t":
            return lambda r: r["trace"]
        if name == "chi6":
            return lambda r: r["trace"] - 1
        if name == "pi":
            return lambda r: r["cycle_type_27"].count(1)
        if name == "chi20":
            return lambda r: r["cycle_type_27"].count(1) - r["trace"]
        if name == "f":
            return lambda r: r["sixers_fixed"]
        if name in ("chi2", "chi3", "chi4"):
            k = int(name[-1])
            return lambda r, k=k: r["t_prefix"][k - 1] - 1
        i = int(name[-1])
        return lambda r, i=i: r["abcd"][i]

    F = [mk(n) for n in NAMES]
    vals = [[F[i](r) for r in pc] for i in range(13)]
    sizes = [r["size"] for r in pc]
    M = [[sum(sizes[k] * vals[i][k] * vals[j][k] for k in range(25))
          for j in range(13)] for i in range(13)]
    deg = [vals[i][0] for i in range(13)]

    n1, n2 = 7, 6
    half1 = list(itertools.product((0, 1, -1), repeat=n1))
    half2 = list(itertools.product((0, 1, -1), repeat=n2))
    hits = set()
    for y in half2:
        qy = sum(y[i] * y[j] * M[n1 + i][n1 + j] for i in range(n2)
                 for j in range(n2))
        dy = sum(y[i] * deg[n1 + i] for i in range(n2))
        w = [sum(M[i][n1 + j] * y[j] for j in range(n2)) for i in range(n1)]
        for x in half1:
            qx = sum(x[i] * x[j] * M[i][j] for i in range(n1)
                     for j in range(n1))
            if qx + qy + 2 * sum(x[i] * w[i] for i in range(n1)) == W:
                dx = sum(x[i] * deg[i] for i in range(n1))
                if dx + dy > 0:
                    hits.add(x + y)

    distinct = {}
    for c in hits:
        d = sum(c[i] * deg[i] for i in range(13))
        vv = tuple(vals[i][k] * c[i] for i in range(13) for k in [0])
        # key by value vector
        key = tuple(sum(c[i] * vals[i][k] for i in range(13)) for k in range(25))
        distinct.setdefault((d, key), c)
    degs = sorted({d for (d, _) in distinct})
    checks = {
        "n_combinations_3_pow_13": len(half1) * len(half2) == 3 ** 13,
        "38_norm1_combinations": len(hits) == 38,
        "7_distinct_functions": len(distinct) == 7,
        "degrees_1_6_15_20_30_81": degs == [1, 6, 15, 20, 30, 81],
        "15_has_two_functions": sum(1 for (d, _) in distinct if d == 15) == 2,
    }
    out = {
        "n_combinations": len(half1) * len(half2),
        "n_hits": len(hits),
        "n_distinct_functions": len(distinct),
        "degrees": degs,
        "checks": checks,
    }
    with open(os.path.join(OUT, "norm1_full_search.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("combos", len(half1) * len(half2), "hits", len(hits),
          "distinct", len(distinct), "degrees", degs)
    print("checks all true:", all(checks.values()))


if __name__ == "__main__":
    main()
