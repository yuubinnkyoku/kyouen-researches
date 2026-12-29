#!/usr/bin/env python3
"""x2_diffcheck_cm2.py - INDEPENDENT claim implementation vs raw engine, K3689.

My claim is re-implemented from the K3689 STATEMENT only (NOTES-cm2thm.md):
  C_b(m,j,z) = H(m+b+2j+z-2, (m,b,1^j), z) = sandwich(z; z*, sigma),
  z* = m-b-1 (j=0) / m-b+1-2j (j>=1), sigma = (m+j+2-b) mod 2,
  except 3 cells per b (j=0, z=0): (b+1,b+2,b+3) -> (1,0,2).
Domain: b>=1, m>=max(b,2), j>=0, z>=0.

Windows deliberately EXCEED the authors' published windows
(theirs: b<=10, m<=20, j<=15, z<=20, 31,498 cells):
  W1  wide:      b in [1,16], m in [max(b,2),34], j in [0,13], z in [0,36]
  W2  deep-b:    b in {15,20,30,40}, m in [b,b+8]:
                 j=0, z in [0,6]  (exception band (b+1,b+2,b+3)@z=0 at large b)
                 and j in [1,4], z in [0,10]
  W3  large-j:   b in [1,3], m in [max(b,2),24], j in {14,16,18,20}, z in [0,30]
  W4  far-z:     b in [1,3], m in [max(b,2),18], j in [0,8], z in [21,110]
  W5  double-b:  b in [10,40], m=b, j in [0,8], z in [0,24]
  W6  b=1 rider: b=1 (=CK3 K3683), m in {20,30,45,60}, j in [0,19], z in [0,26]
Plus a naive-engine differential on a cm2-domain sample.
"""
import sys
sys.setrecursionlimit(10000000)
from engine import H
import naive_engine

def myval(m, b, j, z):
    """Independent re-implementation from the K3689 statement."""
    if j == 0 and z == 0 and m - b in (1, 2, 3):
        return (1, 0, 2)[m - b - 1]
    zstar = (m - b - 1) if j == 0 else (m - b + 1 - 2 * j)
    s = (m + j + 2 - b) & 1
    if z == zstar:
        return 2
    return (1 ^ s) if z < zstar else s

def C_engine(m, b, j, z):
    X = tuple(sorted((m, b) + (1,) * j, reverse=True))
    R = m + b + 2 * j + z - 2
    return H(R, X, z)

def window(b_lo, b_hi, m_lo_fn, m_hi, j_set, z_lo, z_hi, label):
    bad = tot = 0
    for b in range(b_lo, b_hi + 1):
        for m in range(max(b, m_lo_fn(b) if callable(m_lo_fn) else m_lo_fn), m_hi + 1):
            for j in j_set:
                for z in range(z_lo, z_hi + 1):
                    tot += 1
                    if myval(m, b, j, z) != C_engine(m, b, j, z):
                        bad += 1
                        if bad <= 5:
                            print(f"BAD {label}: m={m} b={b} j={j} z={z} "
                                  f"claim={myval(m,b,j,z)} engine={C_engine(m,b,j,z)}")
    print(f"{label}: cells={tot} BAD={bad}")
    return tot, bad

def main():
    T = B = 0
    t, b = window(1, 16, 2, 34, range(0, 14), 0, 36, "W1 wide b<=16 m<=34 j<=13 z<=36")
    T += t; B += b
    t, b = window(15, 15, lambda b: b, 23, range(0, 1), 0, 6, "W2a deep-b j=0 b=15")
    T += t; B += b
    for bb in (20, 30, 40):
        t, b = window(bb, bb, lambda b: b, bb + 8, range(0, 1), 0, 6, f"W2a deep-b j=0 b={bb}")
        T += t; B += b
    for bb in (15, 20, 30, 40):
        t, b = window(bb, bb, lambda b: b, bb + 8, range(1, 5), 0, 10, f"W2b deep-b j in 1..4 b={bb}")
        T += t; B += b
    t, b = window(1, 3, 2, 24, [14, 16, 18, 20], 0, 30, "W3 large-j")
    T += t; B += b
    t, b = window(1, 3, 2, 18, range(0, 9), 21, 110, "W4 far-z 21..110")
    T += t; B += b
    # W5 double-b: m=b exactly
    bad5 = tot5 = 0
    for bb in range(10, 41):
        for j in range(0, 9):
            for z in range(0, 25):
                tot5 += 1
                if myval(bb, bb, j, z) != C_engine(bb, bb, j, z):
                    bad5 += 1
                    if bad5 <= 5:
                        print(f"BAD W5: m=b={bb} j={j} z={z}")
    print(f"W5 double-b m=b, b in [10,40]: cells={tot5} BAD={bad5}")
    T += tot5; B += bad5
    t, b = window(1, 1, 20, 60, range(0, 20), 0, 26, "W6 b=1 rider CK3")
    T += t; B += b

    # naive engine differential on a cm2-domain sample
    nd = 0
    NT = 0
    for b in range(1, 8):
        for m in range(max(b, 2), 15):
            for j in range(0, 7):
                for z in range(0, 9):
                    X = tuple(sorted((m, b) + (1,) * j, reverse=True))
                    R = m + b + 2 * j + z - 2
                    NT += 1
                    if naive_engine.H2(R, X, z) != H(R, X, z):
                        nd += 1
                        if nd <= 5:
                            print(f"NAIVE-DIFF m={m} b={b} j={j} z={z}")
    print(f"naive-engine differential: cells={NT} DIFF={nd}")
    print(f"TOTAL claim-vs-engine cells={T} BAD={B}  naive-diff={nd}")
    print("X2 ALL PASS" if (B == 0 and nd == 0) else "X2 FAIL")

if __name__ == "__main__":
    main()
