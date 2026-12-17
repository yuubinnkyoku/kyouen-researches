#!/usr/bin/env python3
"""Bounded M-scan of the refined class invariant.

For every M <= BOUND that is a sum of two squares with r2(M) >= 20, and every
q0 in 3..Q0MAX, enumerate the primitive residue classes mod q0 with >= 5
representations and compute ncut5 (minimal board holding >= 5 class points).
Report per-q0 the minimum ncut5 and the argmin M.

Interpretation: under the scan bound BOUND, a denominator q0 can first appear
at board n <= 41 only if ncut*(q0, M<=BOUND) <= 41. Anything outside the
reported set would require a loophole class with M > BOUND.
"""
import json, sys
from math import isqrt
from itertools import combinations

BOUND = 10 ** 6
Q0MAX = 64


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def spf_sieve(n):
    spf = list(range(n + 1))
    for i in range(2, isqrt(n) + 1):
        if spf[i] == i:
            for j in range(i * i, n + 1, i):
                if spf[j] == j:
                    spf[j] = i
    return spf


def factor(n, spf):
    fs = {}
    while n > 1:
        p = spf[n]
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        fs[p] = e
    return fs


def admissible(fs):
    """sum of two squares with r2 >= 20"""
    prod = 1
    for p, e in fs.items():
        if p % 4 == 3:
            if e % 2 == 1:
                return False
        elif p % 4 == 1:
            prod *= (e + 1)
        # p == 2 contributes nothing to r2
    return prod >= 5


def reps(M):
    r = isqrt(M)
    out = []
    for x in range(0, r + 1):
        y2 = M - x * x
        if y2 < 0:
            break
        y = isqrt(y2)
        if y * y == y2:
            for sx in ({x} if x == 0 else {x, -x}):
                for sy in ({y} if y == 0 else {y, -y}):
                    out.append((sx, sy))
    return out


def ncut5_of(pts):
    if len(pts) < 5:
        return None
    best = 10 ** 9
    for T in combinations(range(len(pts)), 5):
        tx = [pts[i][0] for i in T]
        ty = [pts[i][1] for i in T]
        s = max(max(tx) - min(tx), max(ty) - min(ty)) + 1
        if s < best:
            best = s
    return best


def main():
    spf = spf_sieve(BOUND)
    best = {}  # q0 -> (ncut5, M)
    nM = 0
    for M in range(325, BOUND + 1):
        fs = factor(M, spf)
        if not admissible(fs):
            continue
        nM += 1
        zs = reps(M)
        if len(zs) < 20:
            continue
        for q0 in range(3, Q0MAX + 1):
            groups = {}
            for z in zs:
                r = (z[0] % q0, z[1] % q0)
                groups.setdefault(r, []).append(z)
            for r, gz in groups.items():
                if len(gz) < 5:
                    continue
                if gcd(gcd(r[0], r[1]), q0) != 1:
                    continue
                w0 = ((-r[0]) % q0, (-r[1]) % q0)
                pts = [((z[0] + w0[0]) // q0, (z[1] + w0[1]) // q0) for z in gz]
                nc = ncut5_of(pts)
                if nc is not None and (q0 not in best or nc < best[q0][0] or
                                       (nc == best[q0][0] and M < best[q0][1])):
                    best[q0] = (nc, M)
    rows = {str(q0): {"ncut5": v[0], "argminM": v[1]} for q0, v in sorted(best.items())}
    at41 = {q0: v for q0, v in rows.items() if v["ncut5"] <= 41}
    print(f"scanned M<= {BOUND}: {nM} admissible M values; q0 range 3..{Q0MAX}")
    print(f"q0 with ncut*(M<=BOUND) <= 41: {sorted(int(k) for k in at41)}")
    for k in sorted(at41, key=int):
        print(f"  q0={k}: ncut5={at41[k]['ncut5']} argminM={at41[k]['argminM']}")
    json.dump({"bound": BOUND, "q0max": Q0MAX, "n_admissible_M": nM,
               "per_q0": rows, "at_or_below_41": at41},
              open(sys.argv[1] if len(sys.argv) > 1 else "mscan.json", "w"), indent=1)


if __name__ == "__main__":
    main()
