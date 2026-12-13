#!/usr/bin/env python3
# b1ext2.py — budget-1 boundary-board scan beyond the published 1e4 frontier.
# Congruence-root moment candidate enumeration (O(polylog) per k) + q2 cubic
# hybrid test + q3 exact enumeration fallback.
#
# Moment condition [K2226]: exists S in [0, Smax], Smax = 6n//(k(k-3)),
#   D | 2(N + S^2*A), parity sq%2 == S%2,
#   D = k^2-5k+8, A = k^2(k-3)^2/4-(k-2), N = n(n+1)(2n+1)/3.
# Congruence: 2A*S^2 = -2N (mod D). Reduce by g = gcd(2A, D):
#   S^2 = c (mod m), m = D/g, c = (b/g)*inv(a/g) mod m.
# Roots mod each odd prime power of m (complete case analysis incl. p | c),
# CRT over odd part m_odd, then scan S in window per class with the FULL
# condition (handles the 2-part of m exactly). Fallback: direct window scan.
#
# Hybrid q=2 [K2227/K2230]: single cubic in e = c_1:
#   4e^3 - 6k e^2 + (3k^2-3k+8) e - 6*B[1] - 6*d1 = 0,
#   e in [0,k], e = S (mod 2), caps e<=B[1], k-e<=B[0], d1 = [S*k(k-3)/2 odd].
# q=3 exact for q=2 survivors (k <= Q3_KMAX only).
#
# Validated against published k=5..1e4: moment survivors exactly
# {8,11,12,16,19,28,56,143,1362,2679,7887}; open after q2+q3 exactly
# {(8,31),(11,87),(16,287),(19,493)} (published kills at q=8,4,11,4).
import sys, time, random
from math import gcd, isqrt

def n_b(k):
    return (k*(k-1)*(k-2)//6 + k - 1)//2

def board_counts2(n):
    if n % 2 == 0: return (n+1, n)
    return (n, n+1)

def primes_upto(x):
    sieve = bytearray([1])*(x+1)
    sieve[0:2] = b'\x00\x00'
    for i in range(2, isqrt(x)+1):
        if sieve[i]:
            sieve[i*i::i] = b'\x00'*len(sieve[i*i::i])
    return [i for i in range(2, x+1) if sieve[i]]

SMALL = primes_upto(10000)

# ---------- primality / factoring ----------
def is_prime(n):
    if n < 2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % p == 0: return n == p
    d = n-1; r = 0
    while d % 2 == 0: d //= 2; r += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(r-1):
            x = x*x % n
            if x == n-1: break
        else:
            return False
    return True

def pollard_rho(n):
    if n % 2 == 0: return 2
    while True:
        x = random.randrange(2, n); y = x; c = random.randrange(1, n)
        d = 1
        while d == 1:
            x = (x*x + c) % n
            y = (y*y + c) % n; y = (y*y + c) % n
            d = gcd(abs(x-y), n)
        if d != n:
            return d

def factor(n):
    """Return dict p->e. n <= ~1e14."""
    fac = {}
    for p in SMALL:
        if p*p > n: break
        while n % p == 0:
            fac[p] = fac.get(p, 0) + 1
            n //= p
    if n == 1: return fac
    stack = [n]
    while stack:
        v = stack.pop()
        if v == 1: continue
        if is_prime(v):
            fac[v] = fac.get(v, 0) + 1
            continue
        s = isqrt(v)
        if s*s == v:
            stack.append(s); stack.append(s)
            continue
        d = pollard_rho(v)
        stack.append(d); stack.append(v//d)
    return fac

# ---------- square roots mod prime powers ----------
def tonelli(c, p):
    """Roots of x^2 = c (mod p), p odd prime, p ∤ c. None if unsolvable."""
    if pow(c, (p-1)//2, p) != 1: return None
    if p % 4 == 3:
        x = pow(c, (p+1)//4, p)
        return (x, p-x)
    # Tonelli-Shanks
    q = p-1; s = 0
    while q % 2 == 0: q //= 2; s += 1
    z = 2
    while pow(z, (p-1)//2, p) != p-1: z += 1
    m = s
    cc = pow(z, q, p)               # current constant, order 2^m
    t = pow(c, q, p)
    r = pow(c, (q+1)//2, p)
    while t != 1:
        i = 0; tt = t
        while tt != 1:
            tt = tt*tt % p; i += 1
        b = pow(cc, 1 << (m-i-1), p)
        m = i
        cc = b*b % p
        t = t*cc % p
        r = r*b % p
    return (r, p-r)

def roots_mod_pe(c, p, e):
    """COMPLETE list of residue classes mod p^e solving x^2 = c (mod p^e),
    p odd. Returns None if unsolvable; may be a large list (caller caps)."""
    pe = p**e
    c %= pe
    if c == 0:
        h = (e+1)//2
        step = p**h
        return list(range(0, pe, step))
    v = 0; cc = c
    while cc % p == 0: cc //= p; v += 1
    if v >= e: return None   # cannot happen (c % pe != 0)
    if v % 2 == 1: return None
    h = v//2
    ee = e - v
    pee = p**ee
    r = tonelli(cc % p, p)
    if r is None: return None
    # Hensel lift y^2 = cc (mod pee), p ∤ cc: 2 roots
    y0 = r[0]; y1 = r[1]
    mod = p
    for j in range(1, ee):
        mod *= p
        y0 = (y0 - (y0*y0 - cc) * pow(2*y0, -1, mod)) % mod
        y1 = (y1 - (y1*y1 - cc) * pow(2*y1, -1, mod)) % mod
    # x classes mod p^e: x = p^h * y, y in {y0, y1} mod pee, lifted to mod pe:
    # x = p^h*(y + t*pee), t = 0..p^h - 1
    out = []
    ph = p**h
    for y in (y0, y1):
        base = (p**h * y) % pe
        for t in range(ph):
            out.append((base + t*ph*pee) % pe)
    return out

def crt_combine(classes_list, mod_list):
    """Combine per-prime-power root classes into classes mod prod(mods)."""
    classes = [0]; mod = 1
    for cls, pm in zip(classes_list, mod_list):
        newc = []
        for r0 in classes:
            for r1 in cls:
                # CRT: find x = r0 (mod mod), x = r1 (mod pm)
                inv = pow(mod % pm, -1, pm)
                t = (r1 - r0) % pm * inv % pm
                newc.append((r0 + mod*t) % (mod*pm))
        classes = newc; mod *= pm
        if len(classes) > 200000: return None, mod
    return classes, mod

def moment_cands(k, n, D, A, N):
    """Exact list of (S, sq) moment candidates, S >= 0. Fast path via
    congruence roots; adaptive fallback to direct scan."""
    Smax = (6*n)//(k*(k-3))
    a = (2*A) % D
    b = (-2*N) % D
    g = gcd(a, D)
    if b % g != 0:
        return []
    m = D // g
    twoN, twoA = 2*N, 2*A
    if m == 1:
        # all S pass integrality; direct parity scan
        return [(S, (twoN + S*S*twoA)//D) for S in range(0, Smax+1)
                if (twoN + S*S*twoA) % D == 0 and ((twoN + S*S*twoA)//D) % 2 == S % 2]
    a2 = a // g
    c = (b // g) * pow(a2, -1, m) % m
    # odd part of m
    m_odd = m
    e2 = 0
    while m_odd % 2 == 0: m_odd //= 2; e2 += 1
    use_roots = False
    if m_odd > 1:
        fac = factor(m_odd)
        classes_list = []; mod_list = []
        ok = True
        for p in sorted(fac):
            e = fac[p]
            cls = roots_mod_pe(c % (p**e), p, e)
            if cls is None:
                return []          # unsolvable prime power -> kill
            if len(cls) > 4096:
                ok = False; break
            classes_list.append(cls); mod_list.append(p**e)
        if ok:
            classes, modc = crt_combine(classes_list, mod_list)
            if classes is not None:
                # estimated work vs direct scan
                work = len(classes) * (Smax//m_odd + 2)
                if work <= max(2000, Smax):
                    use_roots = True
    out = []
    if use_roots:
        for r0 in classes:
            S = r0
            while S <= Smax:
                num = twoN + S*S*twoA
                if num % D == 0:
                    sq = num // D
                    if sq % 2 == S % 2:
                        out.append((S, sq))
                S += m_odd
        out.sort()
        return out
    # fallback: direct scan
    for S in range(0, Smax+1):
        num = twoN + S*S*twoA
        if num % D == 0:
            sq = num // D
            if sq % 2 == S % 2:
                out.append((S, sq))
    return out

# ---------- q=2 cubic hybrid test ----------
def q2_feasible(k, n, S, sq):
    B0, B1 = board_counts2(n)
    su = (S * k*(k-3)//2) % 2
    d1 = 1 if su == 1 else 0
    C0 = 3*k*k - 3*k + 8
    K = 6*B1 + 6*d1
    def P(e):
        return 4*e*e*e - 6*k*e*e + C0*e - K
    def check(e):
        if not (0 <= e <= k): return False
        if e % 2 != S % 2: return False
        if e > B1 or (k - e) > B0: return False
        c0 = k - e
        tri1 = e*(c0*(c0-1)//2) + e*(e-1)*(e-2)//6
        tri0 = c0*(c0-1)*(c0-2)//6 + (e*(e-1)//2)*c0
        return tri1 == B1 - e + d1 and tri0 == B0 - c0 + (1-d1)
    disc = 48*(3*k - 8)
    if disc > 0:
        s = isqrt(disc)
        f1 = max(0, (12*k - s)//24)
        f2 = min(k, (12*k + s)//24 + 1)
    else:
        f1 = f2 = k//2
    for e in {0, k, f1, f1+1, f2, f2-1, f2+1}:
        if check(e): return True
    def mono_search(ea, eb):
        if ea >= eb: return False
        pa = P(ea)
        if pa == 0 and check(ea): return True
        pb = P(eb)
        if pb == 0 and check(eb): return True
        if (pa > 0) == (pb > 0): return False
        while eb - ea > 1:
            mid = (ea + eb)//2
            pm = P(mid)
            if pm == 0 and check(mid): return True
            if (pm > 0) == (pa > 0): ea, pa = mid, pm
            else: eb, pb = mid, pm
        return False
    if mono_search(0, f1): return True
    if mono_search(f1+1, f2): return True
    if mono_search(f2+1, k): return True
    return False

def tri_of_c3(c0, c1, c2):
    tri = [0, 0, 0]
    if c0 >= 3: tri[0] += c0*(c0-1)*(c0-2)//6
    if c1 >= 3: tri[0] += c1*(c1-1)*(c1-2)//6
    if c2 >= 3: tri[0] += c2*(c2-1)*(c2-2)//6
    if c0 >= 2 and c1 >= 1: tri[1] += c0*(c0-1)//2*c1
    if c0 >= 2 and c2 >= 1: tri[2] += c0*(c0-1)//2*c2
    if c0 >= 1 and c1 >= 2: tri[2] += c0*c1*(c1-1)//2
    if c0 >= 1 and c2 >= 2: tri[1] += c0*c2*(c2-1)//2
    if c1 >= 2 and c2 >= 1: tri[1] += c1*(c1-1)//2*c2
    if c1 >= 1 and c2 >= 2: tri[2] += c1*c2*(c2-1)//2
    if c0 >= 1 and c1 >= 1 and c2 >= 1: tri[0] += c0*c1*c2
    return tri

def board_counts3(n):
    B = [0]*3
    for r in range(3):
        f = lambda x: (n - x)//3 + 1 if x <= n else 0
        B[r] = f(r) + f((-r) % 3) - (1 if r == 0 else 0)
    return B

def q3_feasible_count(k, n, S, sq):
    B = board_counts3(n)
    tot = 0
    for Sg in ([S, -S] if S else [0]):
        su = (Sg * k*(k-3)//2) % 3
        for c0 in range(k+1):
            for c1 in range(k - c0 + 1):
                c2 = k - c0 - c1
                if (c1 + 2*c2) % 3 != Sg % 3: continue
                if (c1 + c2) % 3 != sq % 3: continue
                tri = tri_of_c3(c0, c1, c2)
                ok = True
                for s in range(3):
                    rs = (3-s) % 3
                    cr = c0 if rs == 0 else (c1 if rs == 1 else c2)
                    if tri[s] != B[rs] - cr + (1 if s == su else 0):
                        ok = False; break
                if ok: tot += 1
    return tot

Q3_KMAX = 12000

def q3_feasible_tri1(k, n, S, sq):
    """q=3 feasibility via the tri[1]-system: for each c0, the equation
    tri[1](c0,c1,c2) = B[2]-c2+d1  (c2 = t-c1, t = k-c0)
    reduces to an exact-integer CUBIC in c1:
      2g(x) = -x^3 + (t+c0+1)x^2 + (c0^2-2c0t-t)x + c0(t^2-t) - 2(B[2]-t+d1).
    Roots found by critical-point segmentation + integer bisection; every
    candidate is re-verified by the definitional tri_of_c3 system.
    Validated: 8 published boards + fuzz400 vs q3_feasible_count (2026-12-13)."""
    B = board_counts3(n)
    for Sg in ([S, -S] if S else [0]):
        su = (Sg * k*(k-3)//2) % 3
        d1 = 1 if 1 == su else 0
        for c0 in range(0, k+1):
            t = k - c0
            T1 = B[2] - t + d1
            def g2(x):
                c2 = t - x
                return 2*((c0*(c0-1)//2)*x + c0*(c2*(c2-1)//2)
                          + (x*(x-1)//2)*c2 - x - T1)
            L = c0*c0 - 2*c0*t - t
            bb = 2*(t + c0 + 1); cc = L
            crit = []
            disc = bb*bb + 12*cc
            if disc >= 0:
                s = isqrt(disc)
                crit = [(bb + s)//6, (bb - s)//6]
            pts = sorted(set([0, t] + [max(0, min(t, c)) for c in crit] +
                             [max(0, min(t, c+1)) for c in crit]))
            for i in range(len(pts)-1):
                ea, eb = pts[i], pts[i+1]
                if eb <= ea: continue
                ga, gb = g2(ea), g2(eb)
                cands = []
                if ga == 0: cands = [ea]
                if gb == 0 and eb != ea: cands.append(eb)
                if ga != 0 and gb != 0 and (ga > 0) != (gb > 0):
                    while eb - ea > 1:
                        mid = (ea + eb)//2
                        gm = g2(mid)
                        if gm == 0:
                            cands = [mid]; break
                        if (gm > 0) == (ga > 0): ea, ga = mid, gm
                        else: eb, gb = mid, gm
                for c1 in set(cands):
                    c2 = t - c1
                    c = (c0, c1, c2)
                    if (c1 + 2*c2) % 3 != Sg % 3: continue
                    if (c1 + c2) % 3 != sq % 3: continue
                    if c1 > B[1] or c2 > B[2] or c0 > B[0]: continue
                    tri = tri_of_c3(c0, c1, c2)
                    if all(tri[s] == B[(3-s)%3] - c[(3-s)%3] + (1 if s == su else 0) for s in range(3)):
                        return True
    return False

def scan(k_lo, k_hi, verbose_every=50000):
    t0 = time.time()
    counts = {'gkill': 0, 'pkil': 0, 'mkill': 0, 'q2kill': 0, 'q3kill': 0}
    moment_surv = []
    opens = []
    for k in range(k_lo, k_hi+1):
        if k < 5 or k % 4 == 1: continue
        n = n_b(k)
        D = k*k - 5*k + 8
        A = k*k*(k-3)*(k-3)//4 - (k-2)
        N = n*(n+1)*(2*n+1)//3
        a = (2*A) % D; b = (-2*N) % D; g = gcd(a, D)
        if b % g != 0:
            counts['gkill'] += 1; continue
        cands = moment_cands(k, n, D, A, N)
        if not cands:
            counts['mkill'] += 1; continue
        moment_surv.append((k, n, cands))
        if not any(q2_feasible(k, n, S, sq) for (S, sq) in cands):
            counts['q2kill'] += 1; continue
        if all(not q3_feasible_tri1(k, n, S, sq) for (S, sq) in cands):
            counts['q3kill'] += 1; continue
        opens.append((k, n, cands))
        print(f"OPEN: k={k} n={n} cands={cands}", flush=True)
    dt = time.time() - t0
    return counts, moment_surv, opens, dt

def main():
    k_lo = int(sys.argv[1]); k_hi = int(sys.argv[2])
    counts, ms, opens, dt = scan(k_lo, k_hi)
    print(f"# scan k={k_lo}..{k_hi} (k%4!=1) in {dt:.1f}s")
    print(f"# {counts}")
    print(f"# moment survivors ({len(ms)}): {[k for k,_,_ in ms]}")
    print(f"# OPEN after q2+q3 ({len(opens)}): {[(k, n) for k, n, _ in opens]}")

if __name__ == '__main__':
    main()
