#!/usr/bin/env python3
"""Third-party xcheck of 0410z fastlane kits (from published README text only).

Part 1: survivor k=115,965,452 structure + Theorem A/B machine parts.
Target claims (parabola-b1-bigint-1e8-0410z + parabola-d-structure-0410z):
  - n_b(94,906,268) = 71,236,640,181,327,615,922,291 (K2231 anchor)
  - n_b(115,965,452) = 129,958,478,442,598,773,954,675
  - chain anchor n_b(10^8) = 83,333,330,833,333,399,999,999 => s >= 100,000,001
  - D(115,965,452) = 13,447,985,477,737,052 = 2^2 * 11 * 7001 * 43,656,053,933
  - S candidates = +-10,614,118 only (Smax = 57,982,726)
  - Theorem C QR pass for all 3 odd primes
  - Theorem B: 4A = -8(2k-5) (mod D) for k=4..299,999
  - Theorem A: odd p | D, p != 7 => (-7|p) = 1; 7|D <=> k=6 (mod 7); v7(D)=1
  - gcd(2A,D) odd part in {1,7}
"""
import sys
from math import isqrt, comb

def nb_candidates(k):
    C = comb(k, 3)
    return {
        "f1_(C+k-1)/2": (C + k - 1) // 2,
        "f2_(C+k)/2": (C + k) // 2,
        "f3_(C+k+1)/2": (C + k + 1) // 2,
        "f4_ceil(C+k-1)/2": -((-(C + k - 1)) // 2),
        "f5_ceil(C+k)/2": -((-(C + k)) // 2),
    }

def main():
    ok = True
    def chk(name, cond):
        nonlocal ok
        print(("PASS " if cond else "FAIL ") + name)
        ok &= bool(cond)

    # ---------- V-A: identify n_b formula from 3 published anchors ----------
    anchors = [
        (94906268, 71236640181327615922291),
        (115965452, 129958478442598773954675),
        (100000000, 83333330833333399999999),
    ]
    cand = nb_candidates(94906268)
    match = {name: all(nb_candidates(k)[name] == v for k, v in anchors) for name in cand}
    winners = [n for n, m in match.items() if m]
    print("n_b formula candidates matching all 3 anchors:", winners)
    chk("V-A exactly one n_b formula matches all 3 published anchors", len(winners) == 1)
    NB = nb_candidates(anchors[0][0])
    fname = winners[0]
    def nb(k): return nb_candidates(k)[fname]
    chk(f"V-A n_b formula = {fname}", True)

    # ---------- V-B: survivor k=115,965,452 ----------
    k = 115965452
    n = nb(k)
    chk(f"V-B n_b(115,965,452) == 129,958,478,442,598,773,954,675 (got {n})", n == 129958478442598773954675)
    D = k * k - 5 * k + 8
    chk(f"V-B D(115,965,452) == 13,447,985,477,737,052 (got {D})", D == 13447985477737052)
    # published factorization: verify product and primality of each factor
    facs = [2, 2, 11, 7001, 43656053933]
    prod = 1
    for f in facs: prod *= f
    chk("V-B 2^2*11*7001*43,656,053,933 == D", prod == D)
    def is_prime(m):
        if m < 2: return False
        for p in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]:
            if m % p == 0: return m == p
        d = m - 1; r = 0
        while d % 2 == 0: d //= 2; r += 1
        for a in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]:
            x = pow(a, d, m)
            if x in (1, m - 1): continue
            for _ in range(r - 1):
                x = x * x % m
                if x == m - 1: break
            else:
                return False
        return True
    odd_facs = [11, 7001, 43656053933]
    chk("V-B factors 11, 7001, 43,656,053,933 all prime (Miller-Rabin 12 bases)",
        all(is_prime(p) for p in odd_facs))
    chk("V-B exactly 3 odd prime factors (count claim)", len(odd_facs) == 3)
    # A, N, Smax
    def Amm(kk): return (kk * (kk - 3) // 2) ** 2 - (kk - 2)
    def Nmm(kk, nn): return 2 * nn * (nn + 1) * (2 * nn + 1) // 3
    A = Amm(k); N = Nmm(k, n)
    Smax = 6 * n // (k * (k - 3))
    chk(f"V-B Smax = floor(6n/(k(k-3))) == 57,982,726 (got {Smax})", Smax == 57982726)
    # g = gcd(2A, D), reduction
    from math import gcd
    g = gcd(2 * A, D)
    chk(f"V-B g = gcd(2A,D) == 4 (2-part 4, odd part 1; 7 !| D since k mod 7 = {k % 7})", g == 4)
    chk("V-B g | N (necessary for any solution)", N % g == 0)
    Dp = D // g
    a_red = (2 * A) // g
    chk("V-B gcd(2A/g, D/g) == 1", gcd(a_red, Dp) == 1)
    c = (-1 * (N // g)) % Dp
    c = c * pow(a_red, -1, Dp) % Dp
    # roots of S^2 = c (mod D') via CRT over the 3 primes
    def tonelli(cc, p):
        # returns sorted list of roots of x^2 = cc (mod p), p odd prime
        cc %= p
        if cc == 0: return [0]
        if pow(cc, (p - 1) // 2, p) != 1: return []
        if p % 4 == 3:
            r = pow(cc, (p + 1) // 4, p)
            return sorted({r, p - r})
        # Tonelli-Shanks (with c_running update c2 <- b^2; v1 omitted it -> runaway)
        q = p - 1; s = 0
        while q % 2 == 0: q //= 2; s += 1
        z = 2
        while pow(z, (p - 1) // 2, p) != p - 1: z += 1
        m = s
        c2 = pow(z, q, p)
        t = pow(cc, q, p)
        r = pow(cc, (q + 1) // 2, p)
        guard = 0
        while t != 1:
            guard += 1
            if guard > 64: raise RuntimeError("tonelli runaway")
            i = 0; t2 = t
            while t2 != 1:
                i += 1
                if i > 64: raise RuntimeError("tonelli inner runaway")
                t2 = t2 * t2 % p
            b = pow(c2, 1 << (m - i - 1), p)
            m = i
            c2 = b * b % p
            t = t * c2 % p
            r = r * b % p
        assert r * r % p == cc % p
        return sorted({r, p - r})
    roots_per_p = {p: tonelli(c % p, p) for p in odd_facs}
    chk(f"V-B c is QR mod all 3 odd primes (2 roots each): { {p: len(rs) for p, rs in roots_per_p.items()} }",
        all(len(rs) == 2 for rs in roots_per_p.values()))
    # CRT classes
    import itertools
    classes = []
    for combo in itertools.product(*[roots_per_p[p] for p in odd_facs]):
        # CRT: x = r1 mod p1, x = r2 mod p2, x = r3 mod p3
        x, mod = 0, 1
        for p, r in zip(odd_facs, combo):
            t_ = (r - x) % p
            t_ = t_ * pow(mod, -1, p) % p
            x += mod * t_
            mod *= p
        classes.append(x % Dp)
    classes = sorted(set(classes))
    in_range = [x for x in classes if x <= Smax]
    chk(f"V-B exactly one CRT root class in [0,Smax]: {in_range} (all classes {classes})", len(in_range) == 1 and in_range[0] == 10614118)
    chk("V-B S = 10,614,118 satisfies D | N + 2A*S^2 directly",
        (N + 2 * A * 10614118 ** 2) % D == 0)
    # Theorem C form: (N*(2k-5) | p) = 1 for p not dividing N
    x25 = 2 * k - 5
    tc = all(pow((N % p) * (x25 % p) % p, (p - 1) // 2, p) == 1 for p in odd_facs if N % p != 0)
    npdiv = [p for p in odd_facs if N % p == 0]
    chk(f"V-B Theorem C: (N(2k-5)|p)=1 for all 3 primes (p|N cases: {npdiv})", tc and len(npdiv) == 0)
    # Q magnitude
    Q = (N + 2 * A * 10614118 ** 2) // D
    qmag_ok = 2.0 * 10 ** 53 <= Q <= 2.2 * 10 ** 53
    chk(f"V-B Q = (N+2A*S^2)/D ~ 2.18e53 (got {float(Q):.3e})", qmag_ok)

    # ---------- V-C: Theorem B identity 4A = -8(2k-5) (mod D), k=4..299,999 ----------
    bad = 0
    for kk in range(4, 300000):
        DD = kk * kk - 5 * kk + 8
        if (4 * Amm(kk) + 8 * (2 * kk - 5)) % DD != 0:
            bad += 1
            if bad <= 3: print("  first bad k:", kk)
    chk(f"V-C Theorem B: 4A = -8(2k-5) (mod D) for k=4..299,999 (bad={bad})", bad == 0)

    # ---------- V-D: Theorem A, k=4..2000 (own factorization) ----------
    badA = bad7 = badv7 = badg = 0
    for kk in range(4, 2001):
        DD = kk * kk - 5 * kk + 8
        # 7 | D <=> k = 6 (mod 7); v7(D) = 1
        if (DD % 7 == 0) != (kk % 7 == 6): bad7 += 1
        if DD % 7 == 0 and DD % 49 == 0: badv7 += 1
        # factor odd part by trial division
        m = DD
        while m % 2 == 0: m //= 2
        p = 3
        while p * p <= m:
            if m % p == 0:
                if p != 7 and pow(-7 % p, (p - 1) // 2, p) != 1: badA += 1
                while m % p == 0: m //= p
            p += 2
        if m > 1:
            if m != 7 and pow(-7 % m, (m - 1) // 2, m) != 1: badA += 1
        # gcd(2A, D) odd part in {1, 7}
        gg = gcd(2 * Amm(kk), DD)
        while gg % 2 == 0: gg //= 2
        if gg not in (1, 7): badg += 1
    chk(f"V-D Theorem A: odd p|D, p!=7 => (-7|p)=1 for k=4..2000 (bad={badA})", badA == 0)
    chk(f"V-D 7|D <=> k=6 (mod 7) for k=4..2000 (bad={bad7})", bad7 == 0)
    chk(f"V-D v7(D)=1 whenever 7|D, k=4..2000 (bad={badv7})", badv7 == 0)
    chk(f"V-D gcd(2A,D) odd part in {{1,7}}, k=4..2000 (bad={badg})", badg == 0)

    print()
    print("OVERALL:", "XCHECK-0434Z-0410Z-PART1 OK" if ok else "FAIL")
    sys.exit(0 if ok else 1)

main()
