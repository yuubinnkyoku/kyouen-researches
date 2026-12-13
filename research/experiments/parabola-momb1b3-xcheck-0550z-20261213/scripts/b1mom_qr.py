#!/usr/bin/env python3
"""QR-based independent b1 S-candidate solver, cross-validated against
full enumeration on the 16 enumerable b1 survivors.

2A*S^2 = -N (mod D)  ->  g = gcd(2A, D), need g | N,
S^2 = (-N/g)*inv(2A/g) (mod M=D/g), solved with the independent solver.
Candidates S = r + t*M in [-Smax, Smax], then parity + Q-range + mom3.
The 17th survivor k=4616155 is covered by b1mom_qr_fast2.py (the O(k)-memory
qmin/qmax used here do not fit for k=4.6e6 in a small container).
"""
import sys, time
from math import comb, gcd
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b2xfast import factorize, solve_x2
from b2xcheck import qmin, qmax

def b1_scan_qr(k):
    n = (comb(k, 3) + k - 2)//2
    assert comb(k, 3) - (2*n + 1 - k) == 1
    d = k*k - 5*k + 8
    A = (k*(k-3)//2)**2 - (k-2)
    N = 2*n*(n+1)*(2*n+1)//3
    Smax = 2*(3*n-3)//(k*(k-3))
    c1 = 1 - (k-2)*(k-7)//2
    g = gcd(2*A, d)
    if N % g != 0:
        return n, Smax, []
    M = d // g
    a2 = (2*A) // g
    cc = ((-N // g) % M) * pow(a2 % M, -1, M) % M if gcd(a2 % M, M) == 1 else None
    if cc is None:
        return n, Smax, []
    fac = factorize(M)
    classes = solve_x2(cc, M, fac)
    cands = []
    for (r, mod) in classes:
        # S = r + t*mod in [-Smax, Smax]
        tlo = (-Smax - r + mod - 1)//mod
        thi = (Smax - r)//mod
        for t in range(tlo, thi+1):
            S = r + t*mod
            if (N + 2*A*S*S) % d != 0:
                continue
            Q = (N + 2*A*S*S)//d
            if Q % 2 != S % 2:
                continue
            if qmin(k, n, S) > Q or Q > qmax(k, n, S):
                continue
            u = k*(k-3)//2*S
            m3 = (c1*S + u**3 - 3*(k-2)*S*Q) % 6 == 0
            cands.append((S, Q, u, m3))
    return n, Smax, cands

def main():
    BOARDS = [8, 11, 12, 16, 19, 28, 56, 143, 1362, 2679, 7887, 22576, 25723,
              25884, 34095, 2837612]
    from b1mom import scan_b1_mom3
    # cross-validate QR vs full enumeration on all 16 boards
    all_ok = True
    for k in BOARDS:
        t0 = time.time()
        n, Smax, cands = b1_scan_qr(k)
        n2, Smax2, ecands = scan_b1_mom3(k)
        match = sorted(c[:2] for c in cands) == sorted(c[:2] for c in ecands)
        n_m3 = sum(1 for c in cands if c[3])
        ok = n_m3 >= 1 and (match is None or match)
        all_ok = all_ok and ok
        print(f"k={k}: S-cands={len(cands)} mom3-pass={n_m3} qr-vs-enum={match} "
              f"-> {'OK' if ok else 'FAIL'} ({time.time()-t0:.1f}s)", flush=True)
    print("ALL OK" if all_ok else "FAIL")

if __name__ == "__main__":
    main()
