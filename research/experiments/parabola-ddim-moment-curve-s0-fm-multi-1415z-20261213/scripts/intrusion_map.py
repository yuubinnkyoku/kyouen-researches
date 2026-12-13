#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Intrusion map: mu-position of F(2)=8m-12 and F(3)=10m-16 across the (m,d) plane.

Registers (d, k=m) (minimal/canonical left branch), m in [7,40], d in [m, 3m].
Pool = Ehat = T(m) U T(2d-m) U {4d+2}, positive values (K2269 mirror decomposition;
A-part contributes only 4d+2 below 16m... here we only compare within the pool).
For F(2) and F(3): report the insertion position = #{pool values < F} + 1
(i.e., the mu-index F would occupy), or "inE" if F is already a pool value
(no intrusion). Output: per-m exception bands + global histogram.
"""
import sys
sys.path.insert(0, ".")

def T_set(x):
    return set(2*s*r for s in range(1, x+1) for r in range(s+1, x+1) if s + r > x)

def pool(m, d):
    q = 2*d - m
    P = T_set(m) | T_set(q) | {4*d + 2}
    return set(v for v in P if v > 0)

def position(P, v):
    if v in P:
        return None       # already in Ehat: no intrusion
    return sum(1 for x in P if x < v) + 1

def main():
    print("== Intrusion map: mu-position of F(2)=8m-12 / F(3)=10m-16, registers (d, k=m)")
    hist2 = {}
    hist3 = {}
    bands2 = {}
    bands3 = {}
    for m in range(7, 41):
        exc2 = []
        exc3 = []
        for d in range(m, 3*m + 1):
            P = pool(m, d)
            p2 = position(P, 8*m - 12)
            p3 = position(P, 10*m - 16)
            hist2[p2] = hist2.get(p2, 0) + 1
            hist3[p3] = hist3.get(p3, 0) + 1
            if p2 != 10:
                exc2.append((d, p2))
            if p3 is None or (p3 and p3 <= 14):
                exc3.append((d, p3))
        bands2[m] = exc2
        bands3[m] = exc3
    print("F(2) mu-index histogram over all (m,d), m in [7,40], d in [m,3m]")
    print("(mu-index = insertion position + 1; mu2 = 1st value, mu8 = 7th):")
    for p in sorted(hist2, key=lambda z: (z is not None, z)):
        print(f"   mu{p+1 if p is not None else 'inE'}: {hist2[p]}")
    print("F(3) mu-index histogram (mu<=17 or inE):")
    for p in sorted(hist3, key=lambda z: (z is not None, z)):
        if p is None or p <= 16:
            print(f"   mu{p+1 if p is not None else 'inE'}: {hist3[p]}")
    print("\nPer-m exception bands for F(2) (mu-index != 11):")
    for m in range(7, 41):
        if bands2[m]:
            print(f"  m={m}: {[(d, 'inE' if p is None else 'mu'+str(p+1)) for d, p in bands2[m]]}")
    print("\nPer-m bands for F(3) where inE or mu-index <= 15:")
    for m in range(7, 41):
        if bands3[m]:
            print(f"  m={m}: {[(d, 'inE' if p is None else 'mu'+str(p+1)) for d, p in bands3[m]]}")

if __name__ == "__main__":
    main()
