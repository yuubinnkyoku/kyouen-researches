#!/usr/bin/env python3
# q3crt.py — independent second implementation of the q=3 exact-accounting
# test, by modular projection + CRT lifting (0330z session).
#
# The JS q3exact.mjs scans the whole (c1,c2) box directly; this solver never
# scans the box: it computes the solution sets of the two integer cubic
# equations
#     E1(c1,c2) = tri[1] - ext[2] - [1==su]  = 0
#     E2(c1,c2) = tri[2] - ext[1] - [2==su]  = 0      (c0 = k-c1-c2)
# modulo several primes (plus the moment-pinned classes mod 3), CRT-combines
# them to modulus M > k, and exactly verifies the O(1) resulting candidates.
# If the combined candidate set in the box is empty, the board is KILLED.
#
# Usage: python3 q3crt.py <k> <n> <S> <sq>
import sys
from itertools import product

def C(a, b):
    if b < 0 or b > a:
        return 0
    r = 1
    for i in range(b):
        r = r * (a - i) // (i + 1)
    return r

def board_counts(n, q, r):
    nonneg = (n - r) // q + 1
    rr = (q - r) % q
    neg = n // q if rr == 0 else (n - rr) // q + 1
    return nonneg + neg

def tri_counts(c0, c1, c2):
    """(tri[0], tri[1], tri[2]) for residue distribution (c0,c1,c2) mod 3."""
    tri0 = C(c0, 3) + c0 * c1 * c2 + C(c1, 3) + C(c2, 3)
    tri1 = C(c0, 2) * c1 + c0 * C(c2, 2) + C(c1, 2) * c2
    tri2 = C(c0, 2) * c2 + c0 * C(c1, 2) + c1 * C(c2, 2)
    return tri0, tri1, tri2

def crt2(r1, m1, r2, m2):
    """x = r1 mod m1, r2 mod m2 (coprime)."""
    t = (r2 - r1) % m2 * pow(m1, -1, m2) % m2
    return r1 + m1 * t

def main():
    k, n, S, sq = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    B = [board_counts(n, 3, r) for r in range(3)]
    assert B[0] + B[1] + B[2] - k == C(k, 3) - 1, "not budget-1"
    Smod, sqMod = S % 3, sq % 3
    su = (S * (k * (k - 3) // 2)) % 3
    r2c = (Smod - sqMod) % 3          # c2 class mod 3
    r1c = (sqMod - r2c) % 3           # c1 class mod 3
    d1 = 1 if su == 1 else 0
    d2 = 1 if su == 2 else 0
    d0 = 1 if su == 0 else 0

    def E(c0, c1, c2):
        t0, t1, t2 = tri_counts(c0, c1, c2)
        return (t1 - (B[2] - c2 + d1), t2 - (B[1] - c1 + d2), t0 - (B[0] - c0 + d0))

    # mod-3 component: the moment congruences pin (c1 mod 3, c2 mod 3).
    # NOTE: the accounting equations mod 3 involve C(x,3) = x(x-1)(x-2)/6,
    # whose value mod 3 depends on x mod 9 (6 is not invertible mod 3), so
    # the accounting is NOT checked in this component — it is enforced by the
    # p>=5 prime components and the final exact verification.
    s3 = [(r1c, r2c)]
    print(f"# mod-3 pinned (c1,c2)=({r1c},{r2c}) su={su} (moment classes only)")

    # prime components
    primes = [101, 103, 107, 109, 113, 127, 131, 137, 139, 149]
    comps = []      # list of (modulus, [(c1,c2), ...])
    M = 3
    for p in primes:
        if M > 4 * k:
            break
        sp = []
        Bp = [b % p for b in B]
        kp = k % p
        inv2 = pow(2, -1, p)
        inv6 = pow(6, -1, p)
        dp = [d0 % p, d1 % p, d2 % p]
        for c1 in range(p):
            for c2 in range(p):
                c0 = (kp - c1 - c2) % p
                # tri counts mod p (exact integer formulas reduced mod p)
                tri0 = (c0 * (c0 - 1) % p * (c0 - 2) % p * inv6 + c0 * c1 * c2
                        + c1 * (c1 - 1) % p * (c1 - 2) % p * inv6
                        + c2 * (c2 - 1) % p * (c2 - 2) % p * inv6) % p
                tri1 = (c0 * (c0 - 1) % p * inv2 * c1 + c0 * (c2 * (c2 - 1) % p * inv2)
                        + c1 * (c1 - 1) % p * inv2 * c2) % p
                tri2 = (c0 * (c0 - 1) % p * inv2 * c2 + c0 * (c1 * (c1 - 1) % p * inv2)
                        + c1 * (c2 * (c2 - 1) % p * inv2)) % p
                e1 = (tri1 - Bp[2] + c2 - dp[1]) % p
                e2 = (tri2 - Bp[1] + c1 - dp[2]) % p
                e0 = (tri0 - Bp[0] + c0 - dp[0]) % p
                if e1 == 0 and e2 == 0 and e0 == 0:
                    sp.append((c1, c2))
        print(f"# p={p}: {len(sp)} solutions mod p")
        if len(sp) > 300:
            print(f"#   p={p} degenerate (too many), skipped")
            continue
        comps.append((p, sp))
        M *= p
    if M <= k:
        print("ERROR: modulus too small", file=sys.stderr)
        sys.exit(1)

    # CRT combine: coordinate-wise
    found = []
    combos = product(s3, *[sp for (_, sp) in comps])
    ncombo = 0
    for combo in combos:
        ncombo += 1
        if ncombo > 5_000_000:
            print("ERROR: too many combos", file=sys.stderr)
            sys.exit(1)
        c1 = combo[0][0]
        c2 = combo[0][1]
        m = 3
        for (p, _), (a1, a2) in zip(comps, combo[1:]):
            c1 = crt2(c1, m, a1, p)
            c2 = crt2(c2, m, a2, p)
            m *= p
        # unique representative in [0, M)
        if c1 <= k and c2 <= k and c1 + c2 <= k:
            c0 = k - c1 - c2
            e1, e2, e0 = E(c0, c1, c2)
            if e1 == 0 and e2 == 0 and e0 == 0:
                found.append((c0, c1, c2))
    print(f"# CRT modulus M={M} combos={ncombo}")
    if found:
        for f in found:
            print(f"FEASIBLE c={f}")
    print(f"RESULT: k={k} q=3 exact-accounting feasible distributions = {len(set(found))} "
          + ("-> KILLED at q=3" if not found else "-> survives q=3"))

if __name__ == '__main__':
    main()
