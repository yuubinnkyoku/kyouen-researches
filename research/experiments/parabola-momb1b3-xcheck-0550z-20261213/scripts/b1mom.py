#!/usr/bin/env python3
"""Independent verification of K2234's b1 x mom3 claim:
for each of the 16 enumerable published b1 survivors, at least one S-candidate
passing the b1 necessary conditions also passes mom3 (no new kills).

b1 board: k, n = (C(k,3)+k-2)//2 (budget b = 1).
b1 conditions for S (|S| <= Smax = 2(3n-3)//(k(k-3))):
  D | N + 2*A*S^2   with D=k^2-5k+8, A=(k(k-3)/2)^2-(k-2), N=2n(n+1)(2n+1)/3
  Q = (N+2AS^2)/D,  Q == S (mod 2),  Qmin(k,n,S) <= Q <= Qmax(k,n,S)
mom3 (b=1): c1*S + u^3 - 3(k-2)*S*Q == 0 (mod 6),
  c1 = 1-(k-2)(k-7)/2,  u = k(k-3)/2*S.
"""
import sys, time
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b2xcheck import qmin, qmax
from math import comb

def b1_board(k):
    n = (comb(k, 3) + k - 2)//2
    assert comb(k, 3) - (2*n + 1 - k) == 1, f"budget != 1 for k={k}"
    return n

def scan_b1_mom3(k, ts=None):
    n = b1_board(k)
    d = k*k - 5*k + 8
    A = (k*(k-3)//2)**2 - (k-2)
    N = 2*n*(n+1)*(2*n+1)//3
    Smax = 2*(3*n-3)//(k*(k-3))
    c1 = 1 - (k-2)*(k-7)//2
    Nmod = N % d; Amod = A % d
    cands = []
    for S in range(-Smax, Smax+1):
        if (Nmod + 2*Amod*((S*S) % d)) % d != 0:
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

# k=4616155 (17th survivor): full S-enumeration is too slow here; it is
# covered by the QR-based scripts (b1mom_qr.py / b1mom_qr_fast2.py).
BOARDS = [8, 11, 12, 16, 19, 28, 56, 143, 1362, 2679, 7887, 22576, 25723,
          25884, 34095, 2837612]
# published example S values (negative in the log; mirror symmetric)
PUB_S = {8: -4, 11: -3, 12: 0, 16: 0, 19: -3, 28: -1, 56: -16, 143: -20,
         1362: -174, 2679: -558, 7887: -631, 22576: -10694, 25723: -4304,
         25884: -10910, 34095: -16301, 2837612: -259722, 4616155: -772406}

def main():
    t0 = time.time()
    all_ok = True
    for k in BOARDS:
        n, Smax, cands = scan_b1_mom3(k)
        n_m3 = sum(1 for c in cands if c[3])
        pub = PUB_S[k]
        pub_in = any(c[0] == pub or c[0] == -pub for c in cands)
        pub_m3 = any((c[0] == pub or c[0] == -pub) and c[3] for c in cands)
        ok = n_m3 >= 1 and pub_in
        all_ok = all_ok and ok
        print(f"k={k}: n={n} Smax={Smax} S-cands={len(cands)} mom3-pass={n_m3} "
              f"pubS({pub}) in cands={pub_in} pubS mom3={pub_m3} -> {'OK' if ok else 'FAIL'}", flush=True)
    print(f"ALL {'OK: no new kills by mom3 on b1 survivors' if all_ok else 'FAIL'} ({time.time()-t0:.1f}s)")

if __name__ == "__main__":
    main()
