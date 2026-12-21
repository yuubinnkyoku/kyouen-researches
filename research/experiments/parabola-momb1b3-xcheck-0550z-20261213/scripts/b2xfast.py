#!/usr/bin/env python3
"""Fast independent b2 checker for the full K2234 range k=5..1000.

Same rule as b2xcheck.py (Phase 1), but the folded congruence
w^2 = Xi + S*D (mod 2D) is solved with an independently written
factorization-based solver (trial division + Tonelli-Shanks + Hensel +
2-adic lifting + CRT). Validated against the Phase-1 brute root scan.
"""
from math import comb, isqrt
import sys, time

def D_of(k): return k*k - 5*k + 8
def n0(k): return (comb(k, 3) + k - 1)//2

# ---------- independent congruence solver ----------
def factorize(m):
    fac = {}
    d = 2
    while d*d <= m:
        while m % d == 0: fac[d] = fac.get(d, 0) + 1; m //= d
        d += 1
    if m > 1: fac[m] = fac.get(m, 0) + 1
    return fac

def tonelli_shanks(c, p):
    """sqrt(c) mod p (odd prime), c != 0 mod p. None if non-residue."""
    c %= p
    if pow(c, (p-1)//2, p) != 1: return None
    if p % 4 == 3:
        r = pow(c, (p+1)//4, p)
        return r
    q = p - 1; s = 0
    while q % 2 == 0: q //= 2; s += 1
    z = 2
    while pow(z, (p-1)//2, p) != p - 1: z += 1
    M = s
    C = pow(z, q, p)
    t = pow(c, q, p)
    R = pow(c, (q+1)//2, p)
    while t != 1:
        i = 0; t2 = t
        while t2 != 1: t2 = t2 * t2 % p; i += 1
        B = pow(C, 1 << (M - i - 1), p)
        M = i
        C = B * B % p          # C <- B^2
        t = t * C % p          # t <- t * B^2
        R = R * B % p
    assert R * R % p == c
    return R

def sqrt_prime_power_unit(cc, p, m):
    """roots of y^2 = cc (mod p^m) with p !| cc -> [] or [z, p^m - z]"""
    r = tonelli_shanks(cc % p, p)
    if r is None: return []
    # Hensel lift stepwise
    pk = p
    z = r
    for _ in range(m - 1):
        pk *= p
        # z' = z + t*p^(level), t = ((cc - z^2)/p^level) * inv(2z) mod p
        lev = pk // p
        num = (cc - z*z) // lev
        t = num * pow(2*z, -1, p) % p
        z = z + t * lev
    return [z % p**m, (-z) % p**m]

def roots_mod_pe(c, p, e):
    """all x mod p^e with x^2 = c (mod p^e), p odd prime."""
    pe = p ** e
    c %= pe
    if c == 0:
        h = (e + 1) // 2
        step = p ** h
        return [x for x in range(0, pe, step)]
    s = 0; cc = c
    while cc % p == 0: cc //= p; s += 1
    if s >= e:
        h = (e + 1) // 2
        step = p ** h
        return [x for x in range(0, pe, step)]
    if s % 2 == 1: return []
    m = e - s
    zs = sqrt_prime_power_unit(cc, p, m)
    if not zs: return []
    hs = s // 2
    pm = p ** m
    ph = p ** hs
    mult = p ** hs
    out = []
    for z in zs:
        for u in range(ph):
            out.append(mult * (z + pm * u) % pe)
    return out

def roots_mod_2A(c, A):
    """all x mod 2^A with x^2 = c (mod 2^A), by lifting."""
    if A == 0: return [0]
    c %= (1 << A)
    sols = [c % 2]
    for a in range(1, A):
        mod = 1 << (a + 1); half = 1 << a
        cm = c % mod
        new = []
        for x in sols:
            for cand in (x, x + half):
                if cand * cand % mod == cm: new.append(cand)
        sols = new
        if not sols: return []
    return sols

def crt_combine(parts):
    """parts: list of (roots, modulus), pairwise coprime -> [(r, M)]"""
    combos = [(0, 1)]
    for roots, m in parts:
        new = []
        for (r0, M0) in combos:
            inv = pow(M0, -1, m)
            for r in roots:
                t = (r - r0) * inv % m
                new.append((r0 + M0 * t, M0 * m))
        combos = new
        if not combos: return []
    return combos

def solve_x2(c, M2, fac):
    """all classes (r, M2) with r^2 = c (mod M2); fac = factorization of M2."""
    parts = []
    for p, e in fac.items():
        if p == 2:
            roots = roots_mod_2A(c, e)
        else:
            roots = roots_mod_pe(c, p, e)
        if not roots: return []
        parts.append((roots, p ** e))
    return crt_combine(parts)

# ---------- Qmin/Qmax ----------
def qmin(k, n, S):
    a0 = (S - k*(k-1)//2)//k
    best = None
    for aa in (a0-1, a0, a0+1):
        base = aa*k + k*(k-1)//2
        r = S - base
        if 0 <= r < k:
            mx = aa + k if r > 0 else aa + k - 1
            if aa >= -n and mx <= n:
                s1 = k*aa*aa + 2*aa*(k*(k-1)//2) + (k-1)*k*(2*k-1)//6
                s2 = r*(2*aa+1) + r*(2*k - r - 1)
                q = s1 + s2
                if best is None or q < best: best = q
    if best is None:
        # fallback O(k) with explicit construction
        for aa in (a0-2, a0-1, a0, a0+1, a0+2):
            base = aa*k + k*(k-1)//2
            r = S - base
            if 0 <= r < k:
                xs = list(range(aa, aa+k))
                for i in range(k-r, k): xs[i] += 1
                if len(set(xs)) == k and all(-n <= x <= n for x in xs) and sum(xs) == S:
                    q = sum(x*x for x in xs)
                    if best is None or q < best: best = q
    if best is None:
        raise RuntimeError(f"qmin none k={k} n={n} S={S}")
    return best

def qmax(k, n, S, TS, TSq, BS, BSq):
    best = None
    for j in range(0, k):
        m = k - 1 - j
        x = S - TS[j] - BS[m]
        ok = (-n <= x <= n)
        if ok and j > 0 and x >= n - j + 1: ok = False
        if ok and m > 0 and x <= -n + m - 1: ok = False
        if ok:
            q = TSq[j] + BSq[m] + x*x
            if best is None or q > best: best = q
    for j in range(0, k+1):
        if TS[j] + BS[k-j] == S:
            q = TSq[j] + BSq[k-j]
            if best is None or q > best: best = q
    if best is None:
        raise RuntimeError(f"qmax none k={k} n={n} S={S}")
    return best

# ---------- board scan ----------
def scan_board(k):
    n = n0(k) - 1
    d = D_of(k)
    W3 = n*(n+1)*(2*n+1)//3
    kk = k*(k-3)
    Smax = 4*(3*n-3)//kk
    M2 = 2*d
    fac = factorize(M2)
    TS = [0]*(k+1); TSq = [0]*(k+1); BS = [0]*(k+1); BSq = [0]*(k+1)
    for j in range(1, k+1):
        TS[j] = TS[j-1] + (n - (j-1));  TSq[j] = TSq[j-1] + (n-(j-1))**2
        BS[j] = BS[j-1] + (-n + (j-1)); BSq[j] = BSq[j-1] + (-n+(j-1))**2
    witnesses = []
    for S in range(0, Smax+1):
        e1 = S*kk//2
        wmax = 6*n - 6 - abs(e1)
        if wmax < 0: continue
        Xi = 2*(k-2)*S*S - 2*W3 - e1*e1
        Qmin = qmin(k, n, S)
        L = Xi + Qmin*d
        if L < 0: L = 0
        Hcheap = min(Xi + k*n*n*d, wmax*wmax)
        if L > Hcheap: continue
        c = (Xi + S*d) % M2
        classes = solve_x2(c, M2, fac)
        if not classes: continue
        spar = S % 2
        folded = [(r, M) for (r, M) in classes if r % 2 == spar]
        if not folded: continue
        Qmax = qmax(k, n, S, TS, TSq, BS, BSq)
        H = min(Xi + Qmax*d, wmax*wmax)
        if L > H: continue
        W1 = isqrt(L)
        if W1*W1 < L: W1 += 1
        W2 = isqrt(H)
        if W2 < W1: continue
        intervals = [(W1, W2)] if W1 == 0 else [(W1, W2), (-W2, -W1)]
        for (r, M) in folded:
            for (A, B) in intervals:
                t = (A - r + M - 1)//M
                w = r + t*M
                if A <= w <= B:
                    j = (w*w - Xi)//d
                    witnesses.append((S, w, j, (e1+w)//2, (e1-w)//2))
                    return ("SURVIVE", witnesses)
    return ("KILL", None)

def main():
    klo, khi = int(sys.argv[1]), int(sys.argv[2])
    t0 = time.time()
    kills, surv = [], []
    for k in range(klo, khi+1):
        if k % 4 != 1 or k < 5: continue
        v, w = scan_board(k)
        if v == "SURVIVE":
            surv.append(k)
            print(f"k={k} SURVIVE (S,w,j)={w[0][:3]}", flush=True)
        else:
            kills.append(k)
            print(f"k={k} KILL", flush=True)
    print("KILLS", kills)
    print("NSURVIVE", len(surv))
    print(f"counts: kill={len(kills)} survive={len(surv)} total={len(kills)+len(surv)} elapsed={time.time()-t0:.1f}s")

if __name__ == "__main__":
    main()
