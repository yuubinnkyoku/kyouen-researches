#!/usr/bin/env python3 -*-
# -*- coding: utf-8 -*-
"""gtype.py -- K63-GAMMATYPE verifier (2026-12-26 0645z fastlane).

THEOREM (gamma-type bridge, universal over the M = 5^K q families).
With the K3354 goodness parity gamma (gamma = F xor (C/2 mod 2),
F = sum_p e_p*[Re(pi_p) even], C = sum_I e_p*ell_p + sum_R 2 e_p*[ell = 2
mod 4], ell = dlog in GF(9)* base g = 1+i; faithful port of
k63class.js theoryInfo) and the K3347/K3349 mod-6 type classification
of pi_q = a+bi canonical:

(B1) R-family (K even, q = 1 mod 12 prime):
     gamma = [a even] xor [3|a] xor ((K/2) mod 2).
     Type R (pi_q mod 6 in {(1,0),(5,0),(0,1),(0,5)}) iff
     [a even] xor [3|a] = 0 (four-regime proof via (a^2,b^2) mod 12:
     q = 1 mod 12 forces (a^2,b^2) in {(0,1),(1,0),(4,9),(9,4)} and the
     four regimes map exactly onto type R/M x gamma).
     Hence: type R <=> gamma = (K/2) mod 2, type M <=> gamma = 1 xor that.

(B2) I-family (K odd, q = 5 mod 12 prime, q != 5):
     gamma = 1 xor [a even] xor ([ell_q = 3 mod 4] if K = 1 mod 4 else
                                 [ell_q = 1 mod 4]).
     Type A (pi_q mod 6 in {(1,2),(4,1),(5,4),(2,5)}) iff
     gamma = ((K-1)/2) mod 2; type B iff the opposite (eight-residue
     proof: each of the 8 residues gives exactly the predicted gamma).

(B3) Unified: type R (K even) / type A (K odd) <=> gamma = floor(K/2)
     mod 2.

(B4) k (points per class, K3354 counting formulas specialized to
     M = 5^K q; sq = 0 always since e_q = 1):
     R-family (Case 2): k(gamma=0) = (K+3)//2, k(gamma=1) = (K+1)//2.
       K=2 (I2R1): k = 2 / 1  -> type M k=2, type R k=1 (singleton!)
       K=4 (I4R1): k = 3 / 2  -> type R k=3 (K3347), type M k=2 (K3348)
       K=6 (I6R1): k = 4 / 3  -> type M k=4, type R k=3 (prediction)
     I-family (Case 1, gamma-independent): k = (K+1)//2.
       K=1: k=1; K=3: k=2; K=5 (I1I5): k=3 (K3349); K=7: k=4.
     Consistent with K3354's table (I4R1:0, I6R1:1, I1I5:0/1).

(B5) Direct brute-force verification: for every q < QMAX in each
     family and K in the checked set, enumerate ALL lattice points on
     x^2+y^2 = 5^K q, form the classes (im > 0, im = 0 mod 6,
     re = kx mod 6, kx in {1,5}) and check every nonempty class has
     exactly k predicted points (independent of K3347/K3349/K3354
     code paths).

modes:
  verify    run all checks and print a JSON report.
Deterministic, stdlib only.
"""

import json
import math
import sys

DLOG = {'1,0': 0, '1,1': 1, '0,2': 2, '1,2': 3,
        '2,0': 4, '2,2': 5, '0,1': 6, '2,1': 7}
PI5 = (2, 1)
ELL5 = DLOG['2,1']  # 7


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def rep_of(p):
    """canonical a >= b >= 1 with a^2+b^2 = p (p = 1 mod 4 prime)."""
    a = math.isqrt(p)
    while a >= 1:
        b2 = p - a * a
        b = math.isqrt(b2)
        if b * b == b2 and a >= b >= 1:
            return (a, b)
        a -= 1
    raise ValueError(p)


def dlog(pi):
    return DLOG["%d,%d" % (pi[0] % 3, pi[1] % 3)]


def gamma_of(K, q, pi_q):
    """Faithful port of k63class.js theoryInfo for M = 5^K q."""
    F = (K * 1 + (1 if pi_q[0] % 2 == 0 else 0)) % 2  # 5: f=[Re even]=1
    C = (K * ELL5) % 4
    lq = dlog(pi_q)
    if q % 12 == 1:  # R-type
        if lq % 4 == 2:
            C = (C + 2 * 1) % 4
    else:  # I-type
        C = (C + lq * 1) % 4
    return F ^ ((C // 2) % 2)


def type_of(K, pi_q):
    """K3347 / K3349 mod-6 type. Returns 'R'/'M' (K even) or 'A'/'B'."""
    r = (pi_q[0] % 6, pi_q[1] % 6)
    if K % 2 == 0:
        return 'R' if r in {(1, 0), (5, 0), (0, 1), (0, 5)} else 'M'
    return 'A' if r in {(1, 2), (4, 1), (5, 4), (2, 5)} else 'B'


def k_pred(K, q):
    """Points per class from the K3354 counting formulas (B4)."""
    if q % 12 == 1:  # R-family, K even, Case 2, sq=0
        # k(gamma) = A*D_gamma/2 with A=2, D_0=(K+2)/2... I0=K+1:
        # D_0=(I0+1)/2, D_1=(I0-1)/2 -> k = D_gamma
        return lambda g: (K + 3) // 2 if g == 0 else (K + 1) // 2
    # I-family, Case 1: k = A*I0/4 = 2(K+1)/4 = (K+1)//2, gamma-independent
    return lambda g: (K + 1) // 2


def enumerate_classes(M):
    """All class points of x^2+y^2=M: (kx -> list of (x,y))."""
    cls = {1: [], 5: []}
    y = 6
    while y * y <= M:
        x2 = M - y * y
        x = math.isqrt(x2)
        if x * x == x2 and x % 2 == 1:
            kx = x % 6
            if kx in (1, 5):
                cls[kx].append((x, y))
            if x != 0:
                kx2 = (-x) % 6
                if kx2 in (1, 5):
                    cls[kx2].append((-x, y))
        y += 6
    return cls


def main():
    QMAX_SWEEP = 200000   # gamma closed forms + bridge
    QMAX_ENUM = 20000      # brute-force class enumeration
    K_R = [2, 4, 6, 8]
    K_I = [1, 3, 5, 7]
    checks = []

    def check(name, ok, detail=""):
        checks.append({"name": name, "ok": bool(ok), "detail": detail})

    primes_r = [q for q in range(13, QMAX_SWEEP, 12) if is_prime(q)]
    primes_i = [q for q in range(5, QMAX_SWEEP, 12) if is_prime(q) and q != 5]

    # (B1) closed-form gamma, R-family
    bad = []
    n = 0
    for K in K_R:
        for q in primes_r:
            pi_q = rep_of(q)
            g = gamma_of(K, q, pi_q)
            want = (1 if pi_q[0] % 2 == 0 else 0) ^ (1 if pi_q[0] % 3 == 0 else 0) ^ ((K // 2) % 2)
            if g != want:
                bad.append((K, q, g, want))
            n += 1
    check("B1: R-family gamma = [a even]^[3|a]^((K/2)%2), K in {2,4,6,8}",
          not bad, "%d instances, %d bad" % (n, len(bad)))

    # (B2) closed-form gamma, I-family
    bad = []
    n = 0
    for K in K_I:
        for q in primes_i:
            pi_q = rep_of(q)
            g = gamma_of(K, q, pi_q)
            l = dlog(pi_q)
            ind = (1 if l % 4 == 3 else 0) if K % 4 == 1 else (1 if l % 4 == 1 else 0)
            want = 1 ^ (1 if pi_q[0] % 2 == 0 else 0) ^ ind
            if g != want:
                bad.append((K, q, g, want))
            n += 1
    check("B2: I-family gamma = 1^[a even]^[ell=3 or 1 mod 4 by K mod 4], K in {1,3,5,7}",
          not bad, "%d instances, %d bad" % (n, len(bad)))

    # (B3) bridge: type R/A <=> gamma = floor(K/2) mod 2
    bad = []
    n = 0
    tally = {}
    for K in K_R:
        for q in primes_r:
            pi_q = rep_of(q)
            g = gamma_of(K, q, pi_q)
            t = type_of(K, pi_q)
            want_g = (K // 2) % 2
            ok = (t == 'R') == (g == want_g)
            tally[(K, t)] = tally.get((K, t), 0) + 1
            if not ok:
                bad.append((K, q, t, g))
            n += 1
    for K in K_I:
        for q in primes_i:
            pi_q = rep_of(q)
            g = gamma_of(K, q, pi_q)
            t = type_of(K, pi_q)
            want_g = ((K - 1) // 2) % 2
            ok = (t == 'A') == (g == want_g)
            tally[(K, t)] = tally.get((K, t), 0) + 1
            if not ok:
                bad.append((K, q, t, g))
            n += 1
    check("B3: type R (K even) / type A (K odd) <=> gamma = floor(K/2) mod 2",
          not bad, "%d instances, %d bad, tally %s" % (
              n, len(bad), {str(k): v for k, v in sorted(tally.items())}))

    # (B1b/B2b) finite residue case analysis (the proof core)
    # R-family: the four (a^2,b^2) mod 12 regimes
    regimes = [
        # (a mod 6, b mod 6), expected type, expected [a even]^[3|a]
        ((0, 1), 'R', 0), ((0, 5), 'R', 0),
        ((1, 0), 'R', 0), ((5, 0), 'R', 0),
        ((2, 3), 'M', 1), ((4, 3), 'M', 1),
        ((3, 2), 'M', 1), ((3, 4), 'M', 1),
    ]
    bad = []
    for ((am, bm), want_t, want_x) in regimes:
        # realize a residue-compatible (a,b) with a^2+b^2 = 1 mod 12
        found = False
        for a in range(1, 200):
            if a % 6 != am:
                continue
            for b in range(1, a + 1):
                if b % 6 != bm:
                    continue
                q = a * a + b * b
                if q % 12 == 1 and is_prime(q):
                    pi_q = (a, b)
                    t = type_of(4, pi_q)
                    x = (1 if a % 2 == 0 else 0) ^ (1 if a % 3 == 0 else 0)
                    g = gamma_of(4, q, pi_q)
                    if t != want_t or x != want_x or (g != (x ^ 0)):
                        bad.append(((am, bm), q, t, x, g))
                    found = True
                    break
            if found:
                break
        if not found:
            bad.append(((am, bm), "no instance"))
    check("B1b: four-regime case analysis (a^2,b^2) mod 12 -> type/x/gamma",
          not bad, "%d regimes, %d bad" % (len(regimes), len(bad)))

    # I-family: the eight residues
    ires = [
        ((1, 2), 'A'), ((4, 1), 'A'), ((5, 4), 'A'), ((2, 5), 'A'),
        ((1, 4), 'B'), ((4, 5), 'B'), ((5, 2), 'B'), ((2, 1), 'B'),
    ]
    bad = []
    for ((am, bm), want_t) in ires:
        found = False
        for a in range(1, 300):
            if a % 6 != am:
                continue
            for b in range(1, a + 1):
                if b % 6 != bm:
                    continue
                q = a * a + b * b
                if q % 12 == 5 and is_prime(q) and q != 5:
                    pi_q = (a, b)
                    t = type_of(5, pi_q)
                    g = gamma_of(5, q, pi_q)
                    if t != want_t or (t == 'A') != (g == ((5 - 1) // 2) % 2):
                        bad.append(((am, bm), q, t, g))
                    found = True
                    break
            if found:
                break
        if not found:
            bad.append(((am, bm), "no instance"))
    check("B2b: eight-residue case analysis -> type/gamma (K=5)",
          not bad, "%d residues, %d bad" % (len(ires), len(bad)))

    # (B5) brute-force class enumeration vs k predictions
    bad = []
    n = 0
    stats = {}
    for K in K_R + K_I:
        pool = primes_r if K % 2 == 0 else primes_i
        for q in pool:
            if q >= QMAX_ENUM:
                continue
            M = 5 ** K * q
            cls = enumerate_classes(M)
            g = gamma_of(K, q, rep_of(q))
            kp = k_pred(K, q)(g)
            t = type_of(K, rep_of(q))
            for kx in (1, 5):
                cnt = len(cls[kx])
                if cnt == 0:
                    bad.append((K, q, kx, "empty class"))
                elif cnt != kp:
                    bad.append((K, q, kx, cnt, kp))
                n += 1
            stats[(K, t)] = stats.get((K, t), 0) + 1
    check("B5: brute-force class point counts = k predictions "
          "(K in {1..8}, q < %d, both classes nonempty)" % QMAX_ENUM,
          not bad, "%d classes, %d bad, stats %s" % (
              n, len(bad), {str(k): v for k, v in sorted(stats.items())}))
    if bad:
        print(json.dumps(bad[:8], indent=1))

    all_ok = all(c["ok"] for c in checks)
    report = {
        "mode": "verify",
        "theorem": "K63-GAMMATYPE",
        "checks": checks,
        "all_ok": all_ok,
        "qmax_sweep": QMAX_SWEEP,
        "qmax_enum": QMAX_ENUM,
    }
    print(json.dumps(report, indent=1))
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
