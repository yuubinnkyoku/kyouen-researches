#!/usr/bin/env python3
# q2exact.py — q=2 exact-accounting test by complete enumeration of c1
# (0330z session). At q=2 the distribution is (c0, c1) with c0 + c1 = k and
# the moment congruences pin c1 mod 2 (c1 = S = sq mod 2), so the full
# enumeration is O(k/2) with exact big-int arithmetic (the published JS
# OOMs at k ~ 10^6 because of its per-count Uint8Array DP allocations).
#   tri[0] = C(c0,3) + c0*C(c1,2)   tri[1] = C(c1,3) + C(c0,2)*c1
#   tri[s] = ext[(2-s)%2] + [s == su mod 2],  ext[r] = B[r] - c[r]
# Usage: python3 q2exact.py <k> <n> <S> <sq>
import sys

def C(a, b):
    if b < 0 or b > a:
        return 0
    r = 1
    for i in range(b):
        r = r * (a - i) // (i + 1)
    return r

def bcount(n, q, r):
    nonneg = (n - r) // q + 1
    rr = (q - r) % q
    neg = n // q if rr == 0 else (n - rr) // q + 1
    return nonneg + neg

def main():
    k, n, S, sq = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    B = [bcount(n, 2, 0), bcount(n, 2, 1)]
    assert B[0] + B[1] - k == C(k, 3) - 1, "not budget-1"
    Smod, sqMod = S % 2, sq % 2
    su = (S * (k * (k - 3) // 2)) % 2
    d = [1 if su == 0 else 0, 1 if su == 1 else 0]
    print(f"# q2exact: k={k} n={n} S={S} B={B} Smod={Smod} sqMod={sqMod} su={su}")
    if Smod != sqMod:
        print(f"RESULT: k={k}: moment congruences inconsistent at q=2 (S != sq mod 2) -> KILLED at q=2")
        return
    found = []
    for c1 in range(Smod, k + 1, 2):
        c0 = k - c1
        tri0 = C(c0, 3) + c0 * C(c1, 2)
        tri1 = C(c1, 3) + C(c0, 2) * c1
        if tri0 == B[0] - c0 + d[0] and tri1 == B[1] - c1 + d[1]:
            found.append((c0, c1))
    for f in found[:5]:
        print(f"FEASIBLE c={f}")
    print(f"RESULT: k={k} q=2 exact-accounting feasible distributions = {len(found)} "
          + ("-> KILLED at q=2" if not found else "-> survives q=2"))

if __name__ == '__main__':
    main()
