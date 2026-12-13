#!/usr/bin/env python3
# b1cong.py — congruence-based budget-1 moment scanner.
#
# Solves the integrality condition of the K2226 budget-1 moment lemma
# DIRECTLY as a quadratic congruence:
#     D | N + 2A*S^2      (S in [-Smax, Smax], Smax = 6n/(k(k-3)) floor)
#   <=> 2A*S^2 = -N (mod D),  D = k^2-5k+8,  A = k^2(k-3)^2/4-(k-2),
#        N = 2n(n+1)(2n+1)/3, n = (C(k,3)+k-2)/2 (budget-1, k != 1 mod 4).
#
# Method: factor D(k) for all k in range by a root-sieve
# (p | D(k) <=> k = (5 +- sqrt(-7))/2 mod p; Tonelli-Shanks per prime),
# solve a*x^2 = b mod each prime power as residue classes (r mod p^c),
# CRT-combine, intersect with the S range, then verify each candidate
# exactly with big-int arithmetic (D | N + 2A*S^2) and apply the parity
# condition sum(t^2) = S (mod 2).
#
# Cross-validated against b1direct.py (faithful port of the published
# b1moment.mjs) on k=4..10^4: identical valid-S sets and classifications.
#
# Usage: python3 b1cong.py <kmin> <kmax> [mode] [chunk]
#   mode=all: print every k; mode=kills: only kills; mode=surv: only survivors.
import sys
from math import isqrt
from collections import defaultdict

# ---------- number theory helpers ----------

def prime_sieve(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b'\x00\x00'
    for i in range(2, isqrt(n) + 1):
        if s[i]:
            s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(2, n + 1) if s[i]]

def tonelli(n, p):
    """sqrt(n) mod p (p odd prime) or None."""
    n %= p
    if n == 0:
        return 0
    if pow(n, (p - 1) // 2, p) != 1:
        return None
    if p % 4 == 3:
        return pow(n, (p + 1) // 4, p)
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2; s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    m, c, t, r = s, pow(z, q, p), pow(n, q, p), pow(n, (q + 1) // 2, p)
    while t != 1:
        i, tmp = 0, t
        while tmp != 1:
            tmp = tmp * tmp % p; i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c = i, b * b % p
        t = t * c % p
        r = r * b % p
    return r

def hensel_lift(r, c, p, f):
    """lift r^2 = c mod p to mod p^f (p odd, p does not divide 2r)."""
    x, mod = r % p, p
    while mod < p ** f:
        step = mod
        mod *= p
        diff = ((c - x * x) // step) % p
        t = diff * pow(2 * x % p, -1, p) % p
        x = x + t * step
    return x % p ** f

def sqrt_mod_2power(c, f):
    """all x mod 2^f with x^2 = c mod 2^f (c odd), or None."""
    if f == 1:
        return [1]
    if f == 2:
        return [1, 3] if c % 4 == 1 else None
    if c % 8 != 1:
        return None
    x, mod = 1, 8
    while mod < 2 ** f:
        mod *= 2
        if (x * x - c) % mod != 0:
            x += mod // 2
    M = 2 ** f
    x0 = x % M
    return sorted({x0, (M - x0) % M, (x0 + M // 2) % M, (M - x0 - M // 2) % M})

def solve_pp(a, b, p, e):
    """Classes [(r, m)] (m = p^c, c in 0..e) whose union is exactly the
    solution set of a*x^2 = b (mod p^e). (0,1) = all x. None = no solution."""
    pe = p ** e
    a %= pe; b %= pe
    if a == 0:
        return [(0, 1)] if b == 0 else None
    t, aa = 0, a
    while aa % p == 0:
        aa //= p; t += 1          # t < e (a != 0 mod pe)
    if b == 0:
        c = (e - t + 1) // 2       # ceil((e-t)/2) >= 1
        return [(0, p ** c)]
    s, bb = 0, b
    while bb % p == 0:
        bb //= p; s += 1          # s < e (b != 0 mod pe)
    if s < t or (s - t) % 2 == 1:
        return None
    v = (s - t) // 2
    f = e - s                     # >= 1
    pf = p ** f
    c_unit = bb * pow(aa, -1, pf) % pf   # x'^2 = c_unit mod p^f, x' unit
    if p == 2:
        roots = sqrt_mod_2power(c_unit, f)
        if roots is None:
            return None
    else:
        r0 = tonelli(c_unit, p)
        if r0 is None:
            return None
        roots = [hensel_lift(r0, c_unit, p, f)]
        if r0 != 0:
            roots.append(hensel_lift(p - r0, c_unit, p, f))
    mod_c = p ** (f + v)
    pv = p ** v
    return [((pv * r) % mod_c, mod_c) for r in roots]

def crt(r1, m1, r2, m2):
    """x = r1 mod m1, r2 mod m2 with gcd(m1,m2)=1."""
    t = (r2 - r1) % m2 * pow(m1, -1, m2) % m2
    return (r1 + m1 * t, m1 * m2)

def is_probable_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

# ---------- scanner ----------

def C3(k):
    return k * (k - 1) * (k - 2) // 6

class Scanner:
    def __init__(self, kmax):
        # primes up to sqrt(D(kmax)) fully factor every D(k), k <= kmax
        self.Pmax = isqrt(kmax * kmax - 5 * kmax + 8) + 1
        self.primes = prime_sieve(self.Pmax)
        # roots of k^2-5k+8 = 0 mod p for each odd prime p
        self.roots = {}
        for p in self.primes:
            if p == 2:
                continue
            r = tonelli((-7) % p, p)
            if r is None:
                continue
            inv2 = pow(2, -1, p)
            r1 = (5 + r) * inv2 % p
            r2 = (5 - r) * inv2 % p
            self.roots[p] = (r1, r2) if r1 != r2 else (r1,)

    def factor_chunk(self, k0, k1):
        """factor D(k) for k in [k0, k1); returns (cof, facs) where
        cof[i] = residual cofactor (1 or a single prime > Pmax),
        facs[i] = list of (p, e) with p <= Pmax."""
        L = k1 - k0
        cof = [k * k - 5 * k + 8 for k in range(k0, k1)]
        facs = [[] for _ in range(L)]
        # 2-adic part directly
        for i in range(L):
            v = 0
            while cof[i] % 2 == 0:
                cof[i] //= 2; v += 1
            if v:
                facs[i].append((2, v))
        for p, rs in self.roots.items():
            for r in rs:
                start = (r - k0) % p
                for i in range(start, L, p):
                    if cof[i] % p == 0:
                        e = 0
                        while cof[i] % p == 0:
                            cof[i] //= p; e += 1
                        facs[i].append((p, e))
        return cof, facs

    def valid_S(self, k, n, D, A, N, Smax, fac):
        """all S in [-Smax, Smax] with D | N + 2A*S^2 (exact big-int verify)."""
        a2 = 2 * A
        classlists = []
        for (p, e) in fac:
            cl = solve_pp(a2 % (p ** e), (-N) % (p ** e), p, e)
            if cl is None:
                return []
            classlists.append(cl)
        combined = [(0, 1)]
        for cl in classlists:
            newc = []
            for (R, M) in combined:
                for (r, m) in cl:
                    newc.append(crt(R, M, r, m))
            combined = newc
            if len(combined) > 200000:
                # degenerate blow-up guard: fall back to direct scan
                return self._direct(k, n, D, A, N, Smax)
        out = []
        seen = set()
        for (R, M) in combined:
            j0 = -((Smax + R) // M)      # ceil((-Smax - R)/M)
            S = R + M * j0
            while S <= Smax:
                if S not in seen and (N + 2 * A * S * S) % D == 0:
                    seen.add(S)
                    out.append(S)
                S += M
        return sorted(out)

    def _direct(self, k, n, D, A, N, Smax):
        return [S for S in range(-Smax, Smax + 1)
                if (N + 2 * A * S * S) % D == 0]

def main():
    kmin = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    kmax = int(sys.argv[2]) if len(sys.argv) > 2 else 100
    mode = sys.argv[3] if len(sys.argv) > 3 else 'all'
    chunk = int(sys.argv[4]) if len(sys.argv) > 4 else 50000
    sc = Scanner(kmax)
    kills = 0
    robust = 0
    survivors_all = []
    k = kmin
    while k <= kmax:
        k1 = min(k + chunk, kmax + 1)
        cof, facs = sc.factor_chunk(k, k1)
        for i in range(k1 - k):
            kk = k + i
            if kk < 4:
                continue
            if (C3(kk) + kk - 1) % 2 == 0:
                continue  # budget-0 board (k = 1 mod 4): K2223/K2229
            n = (C3(kk) + kk - 2) // 2
            D = kk * kk - 5 * kk + 8
            A = (kk * kk * (kk - 3) * (kk - 3)) // 4 - (kk - 2)
            N = 2 * n * (n + 1) * (2 * n + 1) // 3
            Smax = (6 * n) // (kk * (kk - 3))
            fac = list(facs[i])
            c = cof[i]
            if c > 1:
                if not is_probable_prime(c):
                    print(f"# ERROR: k={kk} cofactor {c} not prime!", file=sys.stderr)
                    sys.exit(1)
                fac.append((c, 1))
            Ss = sc.valid_S(kk, n, D, A, N, Smax, fac)
            # parity filter
            surv = []
            for S in Ss:
                st2 = (N + 2 * A * S * S) // D
                if st2 % 2 == S % 2:
                    surv.append((S, st2))
                elif mode == 'all':
                    pass
            if not surv:
                kills += 1
                if mode in ('all', 'kills'):
                    why = ('no integer S (integrality kill)' if not Ss
                           else 'all valid S die: ' + ' '.join(
                               f"S={S}:parity" for S in Ss))
                    print(f"k={kk} n={n}: MOMENT-KILL ({why})")
            else:
                robust += 1
                survivors_all.append((kk, n, surv, fac))
                if mode in ('all', 'surv'):
                    print(f"k={kk} n={n}: survives moment - S candidates: " +
                          ', '.join(f"S={S} sumsq={sq}" for S, sq in surv))
        k = k1
    print(f"# b1cong: k={kmin}..{kmax} (k!=1 mod 4): moment-kills={kills} survivors={robust}")

if __name__ == '__main__':
    main()
