#!/usr/bin/env python3
# q3crt2.py — SECOND independent implementation of the q=3 exact-accounting
# test (0330z session). Differences from q3crt.py:
#   - checks the equation pair (E0, E1) instead of (E1, E2)
#     (E2 is verified exactly on the final candidates only)
#   - uses small primes 7, 11, 13, ... instead of 101, 103, ...
#   - different CRT merge (incremental filtering instead of full product)
# Same mathematical content: if no (c0,c1,c2) with c0+c1+c2=k satisfies
#   tri[s] = ext[(3-s)%3] + [s == su mod 3]  for all s,
# together with the moment congruences mod 3, the board is KILLED.
# Usage: python3 q3crt2.py <k> <n> <S> <sq>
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
    B = [bcount(n, 3, r) for r in range(3)]
    assert B[0] + B[1] + B[2] - k == C(k, 3) - 1, "not budget-1"
    Smod, sqMod = S % 3, sq % 3
    su = (S * (k * (k - 3) // 2)) % 3
    d = [1 if su == s else 0 for s in range(3)]
    r2c = (Smod - sqMod) % 3
    r1c = (sqMod - r2c) % 3
    print(f"# q3crt2: k={k} n={n} S={S} su={su} pinned (c1,c2)=({r1c},{r2c}) mod 3")

    def Eexact(c0, c1, c2):
        tri0 = C(c0, 3) + c0 * c1 * c2 + C(c1, 3) + C(c2, 3)
        tri1 = C(c0, 2) * c1 + c0 * C(c2, 2) + C(c1, 2) * c2
        tri2 = C(c0, 2) * c2 + c0 * C(c1, 2) + c1 * C(c2, 2)
        return (tri0 - (B[0] - c0 + d[0]),
                tri1 - (B[2] - c2 + d[1]),
                tri2 - (B[1] - c1 + d[2]))

    # candidate set as residue classes (c1 mod M, c2 mod M); start: moment classes mod 3
    M = 3
    cands = [(r1c, r2c)]
    for p in [7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]:
        if M > 8 * k and len(cands) < 10 ** 7:
            # enough modulus; but keep at least 2 primes for cross-strength
            pass
        inv2 = pow(2, -1, p)
        inv6 = pow(6, -1, p)
        kp = k % p
        Bp = [b % p for b in B]
        dp = [d[s] % p for s in range(3)]
        sp = []
        for c1 in range(p):
            for c2 in range(p):
                c0 = (kp - c1 - c2) % p
                tri0 = (c0 * (c0 - 1) % p * (c0 - 2) % p * inv6
                        + c0 * c1 * c2
                        + c1 * (c1 - 1) % p * (c1 - 2) % p * inv6
                        + c2 * (c2 - 1) % p * (c2 - 2) % p * inv6) % p
                tri1 = (c0 * (c0 - 1) % p * inv2 * c1
                        + c0 * (c2 * (c2 - 1) % p * inv2)
                        + c1 * (c1 - 1) % p * inv2 * c2) % p
                e0 = (tri0 - Bp[0] + c0 - dp[0]) % p
                e1 = (tri1 - Bp[2] + c2 - dp[1]) % p
                if e0 == 0 and e1 == 0:
                    sp.append((c1, c2))
        print(f"# p={p}: {len(sp)} (E0,E1) solutions mod p")
        if len(sp) == 0:
            print(f"RESULT: k={k}: KILLED at q=3 (E0,E1 system empty mod {p})")
            return
        # incremental CRT filter
        newc = []
        for (r1, r2) in cands:
            for (a1, a2) in sp:
                t = (a1 - r1) % p * pow(M, -1, p) % p
                nc1 = r1 + M * t
                t2 = (a2 - r2) % p * pow(M, -1, p) % p
                nc2 = r2 + M * t2
                newc.append((nc1, nc2))
        Mp = M * p
        # dedupe mod Mp
        newc = list({(x % Mp, y % Mp) for (x, y) in newc})
        cands = newc
        M = Mp
        print(f"#   M={M} candidate classes={len(cands)}")
        if M > 64 * k and len(cands) < 10 ** 6:
            break
    # final: expand classes to the box and verify exactly (all three equations)
    found = []
    for (r1, r2) in cands:
        c1 = r1 % M
        c2 = r2 % M
        while c1 <= k:
            cc2 = c2
            while cc2 <= k - c1:
                e0, e1, e2 = Eexact(k - c1 - cc2, c1, cc2)
                if e0 == 0 and e1 == 0 and e2 == 0:
                    found.append((k - c1 - cc2, c1, cc2))
                cc2 += M
            c1 += M
    print(f"# final exact verification over {len(cands)} classes: {len(found)} feasible")
    for f in found[:5]:
        print(f"FEASIBLE c={f}")
    print(f"RESULT: k={k} q=3 exact-accounting feasible distributions = {len(set(found))} "
          + ("-> KILLED at q=3" if not found else "-> survives q=3"))

if __name__ == '__main__':
    main()
