#!/usr/bin/env python3
"""k=4616155: QR + mom3-first ordering (existence claim only needs
S-cands passing mom3; qmax's O(k) loop runs only for those)."""
import sys, time
from math import comb, gcd, isqrt
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b2xfast import factorize, solve_x2, qmin as qmin_fast

def ts(j, n): return j*n - j*(j-1)//2
def tsq(j, n): return j*n*n - n*j*(j-1) + (j-1)*j*(2*j-1)//6
def bs(m, n): return -m*n + m*(m-1)//2
def bsq(m, n): return m*n*n - n*m*(m-1) + (m-1)*m*(2*m-1)//6

def qmax_cf(k, n, S):
    best = None
    for j in range(0, k):
        m = k - 1 - j
        x = S - ts(j, n) - bs(m, n)
        ok = (-n <= x <= n)
        if ok and j > 0 and x >= n - j + 1: ok = False
        if ok and m > 0 and x <= -n + m - 1: ok = False
        if ok:
            q = tsq(j, n) + bsq(m, n) + x*x
            if best is None or q > best: best = q
    for j in range(0, k+1):
        if ts(j, n) + bs(k-j, n) == S:
            q = tsq(j, n) + bsq(k-j, n)
            if best is None or q > best: best = q
    return best

def run(k):
    t0 = time.time()
    n = (comb(k, 3) + k - 2)//2
    assert comb(k, 3) - (2*n + 1 - k) == 1
    d = k*k - 5*k + 8
    A = (k*(k-3)//2)**2 - (k-2)
    N = 2*n*(n+1)*(2*n+1)//3
    Smax = 2*(3*n-3)//(k*(k-3))
    c1 = 1 - (k-2)*(k-7)//2
    g = gcd(2*A, d)
    assert N % g == 0
    M = d // g
    a2 = (2*A)//g
    cc = ((-N//g) % M) * pow(a2 % M, -1, M) % M
    print(f"setup done M={M} ({time.time()-t0:.1f}s)", flush=True)
    fac = factorize(M)
    print(f"factorize done {fac} ({time.time()-t0:.1f}s)", flush=True)
    classes = solve_x2(cc, M, fac)
    print(f"solve done classes={len(classes)} ({time.time()-t0:.1f}s)", flush=True)
    cands = []
    npre = nm3 = 0
    for (r, mod) in classes:
        tlo = (-Smax - r + mod - 1)//mod
        thi = (Smax - r)//mod
        for t in range(tlo, thi+1):
            S = r + t*mod
            npre += 1
            if (N + 2*A*S*S) % d != 0: continue
            Q = (N + 2*A*S*S)//d
            if Q % 2 != S % 2: continue
            u = k*(k-3)//2*S
            if (c1*S + u**3 - 3*(k-2)*S*Q) % 6 != 0: continue  # mom3 FIRST
            nm3 += 1
            if qmin_fast(k, n, S) > Q: continue
            if Q > qmax_cf(k, n, S): continue
            cands.append((S, Q, u))
    print(f"filter done pre={npre} mom3pass={nm3} full-cands={len(cands)} ({time.time()-t0:.1f}s)", flush=True)
    for c in cands: print("  S-cand(mom3) S=%d Q=%d u=%d" % c)
    pub = -772406
    pub_in = any(c[0] == pub or c[0] == -pub for c in cands)
    ok = len(cands) >= 1 and pub_in
    print(f"pubS({pub}) in mom3-S-cands={pub_in} -> {'OK: no new kill by mom3' if ok else 'FAIL'}", flush=True)

run(4616155)
