#!/usr/bin/env python3
"""Independent third-party check of K2234's b3 sweep (k=6..40, 27 boards,
all SURVIVE). b3 boards: k not = 1 mod 4, n = n_b(k)-1 (budget b = 3).

Rule (b=3 case of the general budget-b moment lemma):
  e1 = k(k-3)/2 * S,  |S| <= Smax = 6(3n-3)//(k(k-3))
  u1, u2, u3 with sum = e1, |u_i| <= 3n-3
  (iii) Q*D = N - 2(k-2)S^2 + 2*(u1^2+u2^2+u3^2),  Q in [Qmin,Qmax], Q = S mod 2
Fold (independent choice): fix (S, u1); P = e1 - u1 = u2+u3, w = u2 - u3:
  w^2 = j*D + Xi3(S,u1),  Xi3 = -N + 2(k-2)S^2 - 2u1^2 - P^2,  j = Q
  j = S mod 2 folded via modulus 2D:  w^2 = Xi3 + S*D (mod 2D)
  w = P (mod 2),  |w| <= 2(3n-3) - |P|
Roots of x^2 = c (mod 2D) via a complete precomputed residue table
(different code path from the published square-class map).
"""
import sys, time
from math import comb, isqrt
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b2xcheck import qmin, qmax

def n_b3(k):
    n = (comb(k, 3) + k - 4)//2
    assert comb(k, 3) - (2*n + 1 - k) == 3, f"budget != 3 for k={k}"
    return n

def scan_b3(k):
    n = n_b3(k)
    d = k*k - 5*k + 8
    M2 = 2*d
    N = 2*n*(n+1)*(2*n+1)//3
    kk = k*(k-3)
    Smax = 6*(3*n-3)//kk
    M3 = 3*n - 3
    # complete root table mod 2D
    table = [[] for _ in range(M2)]
    for x in range(M2):
        table[x*x % M2].append(x)
    for S in range(0, Smax+1):
        e1 = S*kk//2
        Qmin = qmin(k, n, S); Qmax = qmax(k, n, S)
        C0 = -N + 2*(k-2)*S*S - e1*e1   # Xi3 = C0 - 2u1^2 + 2*e1*u1 ... expand below
        for u1 in range(-M3, M3+1):
            P = e1 - u1
            wmax = 2*M3 - abs(P)
            if wmax < 0: continue
            Xi3 = -N + 2*(k-2)*S*S - 2*u1*u1 - P*P
            L = Xi3 + Qmin*d
            if L < 0: L = 0
            H = min(Xi3 + Qmax*d, wmax*wmax)
            if L > H: continue
            c = (Xi3 + S*d) % M2
            roots = table[c]
            if not roots: continue
            W1 = isqrt(L)
            if W1*W1 < L: W1 += 1
            W2 = isqrt(H)
            if W2 < W1: continue
            intervals = [(W1, W2)] if W1 == 0 else [(W1, W2), (-W2, -W1)]
            ppar = P % 2
            for r in roots:
                if r % 2 != ppar: continue
                for (A, B) in intervals:
                    t = (A - r + M2 - 1)//M2
                    w = r + t*M2
                    if A <= w <= B:
                        j = (w*w - Xi3)//d
                        u2 = (P + w)//2; u3 = (P - w)//2
                        return ("SURVIVE", (S, u1, u2, u3, j))
    return ("KILL", None)

def pass_check_b3(k, S, u1, u2, u3, j):
    n = n_b3(k)
    d = k*k - 5*k + 8
    N = 2*n*(n+1)*(2*n+1)//3
    kk = k*(k-3)
    e1 = S*kk//2
    errs = []
    if abs(S) > 6*(3*n-3)//kk: errs.append("S range")
    if u1 + u2 + u3 != e1: errs.append("sum u != e1")
    M3 = 3*n - 3
    if max(abs(u1), abs(u2), abs(u3)) > M3: errs.append("|u| > 3n-3")
    if j % 2 != S % 2: errs.append("j parity")
    if not (qmin(k, n, S) <= j <= qmax(k, n, S)): errs.append("j out of [Qmin,Qmax]")
    lhs = j*d
    rhs = N - 2*(k-2)*S*S + 2*(u1*u1 + u2*u2 + u3*u3)
    if lhs != rhs: errs.append(f"identity: {lhs} != {rhs}")
    return (len(errs) == 0, errs)

PUB = [
    (6, 0, -30, 4, 26, 372), (7, 0, -52, 5, 47, 898), (8, 0, -87, 0, 87, 2128),
    (10, 0, -183, 5, 178, 8134), (11, 0, -255, 33, 222, 14780),
    (12, 0, -322, 23, 299, 25964), (14, 0, -558, 22, 536, 74532),
    (15, 0, -696, 56, 640, 118790), (16, 0, -853, 77, 776, 184928),
    (18, 0, -1240, 25, 1215, 420130), (19, 0, -1471, 71, 1400, 611446),
    (20, 0, -1725, 124, 1601, 874170), (22, 0, -2333, 64, 2269, 1708666),
    (23, 0, -2682, 179, 2503, 2332874), (24, 0, -3063, 192, 2871, 3148052),
    (26, 0, -3930, 110, 3820, 5537656), (27, 0, -4419, 117, 4302, 7226704),
    (28, 0, -4947, 200, 4747, 9339018), (30, 0, -6126, 220, 5906, 15201620),
    (31, 0, -6779, 214, 6565, 19164332), (32, 0, -7473, 292, 7181, 23980654),
    (34, 0, -9018, 68, 8950, 36814424), (35, 1, -9861, 1079, 9342, 45168389),
    (36, 0, -10755, 357, 10398, 55123320), (38, 0, -12702, 146, 12556, 80782996),
    (39, 0, -13754, 333, 13421, 97050238), (40, 0, -14869, 621, 14248, 116051116),
]

def main():
    # 1) all published witnesses pass my independent condition checker
    bad = 0
    for (k, S, u1, u2, u3, j) in PUB:
        ok, errs = pass_check_b3(k, S, u1, u2, u3, j)
        if not ok:
            bad += 1
            print(f"PUBWIT FAIL k={k}: {errs}")
    print(f"published b3 witnesses: {len(PUB)} checked, failures={bad}")
    # 2) independent scan of all 27 boards
    t0 = time.time()
    kills, surv, own = [], [], {}
    for k in range(6, 41):
        if k % 4 == 1: continue
        v, w = scan_b3(k)
        if v == "SURVIVE":
            surv.append(k); own[k] = w
            print(f"k={k} SURVIVE witness(S,u1,u2,u3,j)={w} ({time.time()-t0:.1f}s)", flush=True)
        else:
            kills.append(k)
            print(f"k={k} KILL ({time.time()-t0:.1f}s)", flush=True)
    print(f"scan: kill={len(kills)} survive={len(surv)} total={len(kills)+len(surv)}")
    print("KILLS", kills)
    print("SURVIVORS", surv)
    # 3) the scan's own (differently-ordered) witnesses also pass the checker
    own_bad = 0
    for k in sorted(own):
        S, u1, u2, u3, j = own[k]
        ok, errs = pass_check_b3(k, S, u1, u2, u3, j)
        if not ok:
            own_bad += 1
            print(f"OWN FAIL k={k}: {errs}")
    print(f"own witnesses: {len(own)} checked, failures={own_bad}")

if __name__ == "__main__":
    main()
