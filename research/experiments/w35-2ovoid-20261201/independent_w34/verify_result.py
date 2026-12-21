"""Independent verification of result.json.

Re-implements GF(4) as GF(2)[t]/(t^2+t+1) with bit-pair arithmetic (separate from
w34lib's multiplication table) and re-checks the stored board, the examples, the
spectrum and the counts.  Prints PASS/FAIL lines and exits non-zero on failure.
"""
import json
import sys
from collections import Counter

import numpy as np


def gmul(x, y):
    b0, b1 = x & 1, (x >> 1) & 1
    d0, d1 = y & 1, (y >> 1) & 1
    e0 = (b0 & d0) ^ (b1 & d1)
    e1 = (b0 & d1) ^ (b1 & d0) ^ (b1 & d1)
    return e0 | (e1 << 1)


def B(x, y):
    return (gmul(x[0], y[1]) ^ gmul(x[1], y[0])
            ^ gmul(x[2], y[3]) ^ gmul(x[3], y[2]))


def rank_mod(M, p):
    A = [[x % p for x in row] for row in M]
    n = len(A)
    m = len(A[0]) if n else 0
    rank = 0
    for col in range(m):
        piv = -1
        for r in range(rank, n):
            if A[r][col]:
                piv = r
                break
        if piv < 0:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        inv = pow(A[rank][col], p - 2, p)
        for c in range(col, m):
            A[rank][c] = A[rank][c] * inv % p
        for r in range(rank + 1, n):
            f = A[r][col]
            if f:
                for c in range(col, m):
                    A[r][c] = (A[r][c] - f * A[rank][c]) % p
        rank += 1
    return rank


def hist(S, lines):
    """hist[k] = number of lines meeting S in exactly k points."""
    S = set(S)
    out = [0] * 6
    for L in lines:
        out[sum(1 for p in L if p in S)] += 1
    return out


def main():
    r = json.load(open("result.json", encoding="utf-8"))
    P = [tuple(x) for x in r["board"]["point_representatives"]]
    L = [tuple(x) for x in r["board"]["lines"]]
    n = len(P)
    ok = []

    def check(name, cond):
        ok.append(bool(cond))
        print(("PASS " if cond else "FAIL ") + name)

    check("85 point representatives", n == 85)
    check("85 lines", len(L) == 85)
    check("point representatives distinct", len(set(P)) == n)
    check("normalized (first nonzero coordinate = 1)",
          all(next(x for x in p if x) == 1 for p in P))
    check("B alternating B(x,x)=0", all(B(p, p) == 0 for p in P))
    check("B symmetric", all(B(P[i], P[j]) == B(P[j], P[i])
                             for i in range(n) for j in range(n)))
    deg = [sum(1 for j in range(n) if j != i and B(P[i], P[j]) == 0) for i in range(n)]
    check("every point orthogonal to exactly 20 others", set(deg) == {20})
    check("every line has 5 points", all(len(set(L)) == 5 for L in L))
    check("every line totally isotropic",
          all(B(P[u], P[v]) == 0 for line in L for u in line for v in line))
    degL = [sum(1 for line in L if p in line) for p in range(n)]
    check("every point on exactly 5 lines", set(degL) == {5})
    pair_count = Counter()
    for line in L:
        for i in range(5):
            for j in range(i + 1, 5):
                a, b = sorted((line[i], line[j]))
                pair_count[(a, b)] += 1
    check("any two points on at most one line", max(pair_count.values()) == 1)
    check("850 collinear pairs", sum(1 for c in pair_count.values() if c == 1) == 850)

    # incidence matrix and its rank over F_p (independent construction)
    N = [[0] * len(L) for _ in range(n)]
    for li, line in enumerate(L):
        for p in line:
            N[p][li] = 1
    check("rank(incidence) mod 1e9+7 = 51", rank_mod(N, 1000000007) == 51)

    # adjacency spectrum from the bilinear form
    A = np.zeros((n, n), dtype=float)
    for i in range(n):
        for j in range(n):
            if i != j and B(P[i], P[j]) == 0:
                A[i, j] = 1.0
    ev = np.linalg.eigvalsh(A)
    spec = Counter(round(float(x), 6) for x in ev)
    check("spectrum 20^1, 3^50, (-5)^34",
          spec.get(20.0) == 1 and spec.get(3.0) == 50 and spec.get(-5.0) == 34)

    # examples and histograms
    counts = {}
    for m in range(6):
        d = r["per_m"][str(m)]
        ex = d["example"]
        counts[m] = d["count"]
        check("m=%d example sorted/unique/in range" % m,
              ex == sorted(set(ex)) and all(0 <= p < n for p in ex))
        check("m=%d example size 17m" % m, len(ex) == 17 * m)
        h = hist(ex, L)
        check("m=%d example histogram all %d" % (m, m),
              h[m] == 85 and sum(h) == 85)
        check("m=%d example constant verified" % m, d["constant_verified"])
        check("m=%d search complete" % m, d["complete"] is True)
        check("m=%d count_or_bound is exact int" % m, isinstance(d["count_or_bound"], int))

    # complement examples
    for m in range(6):
        ex = set(r["per_m"][str(m)]["example"])
        comp = sorted(set(range(n)) - ex)
        check("complement of m=%d example constant %d" % (m, 5 - m),
              hist(comp, L)[5 - m] == 85)

    # complement symmetry of counts
    check("counts 0=5", counts[0] == counts[5])
    check("counts 1=4", counts[1] == counts[4])
    check("counts 2=3", counts[2] == counts[3])
    check("m=1,2,3,4 all nonempty", all(counts[m] > 0 for m in (1, 2, 3, 4)))

    # headline values
    check("rank_A = 51", r["rank_A"] == 51)
    check("corank = 34", r["corank"] == 34)
    check("eigenvalue -5 multiplicity = 34", r["eigenvalue_minus5_multiplicity"] == 34)
    check("reported seconds under 480", r["seconds"] < 480)

    print("\n%d/%d checks passed" % (sum(ok), len(ok)))
    print("counts:", counts)
    return 0 if all(ok) else 1


if __name__ == "__main__":
    sys.exit(main())
