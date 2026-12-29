#!/usr/bin/env python3
"""classify_window.py - classify the anomaly-window rows for even s:
window = even m in [2, s-2], j in [j0(m), s)  where j0 = s/2+1+2*floor(m/4);
plus (s%4==2): all even m in [2,s], j >= s (no-recovery zone).
Classify each (s,m,j) row against ECHO(w,b), FIT1(h), FIT0(h), PURE(b).
Engine pin 447f639d."""
import sys
sys.setrecursionlimit(3_000_000)
from engine import H

def T(s, m, j, z):
    return H(m + 2*j + z - s, tuple([m] + [1]*j), z)

def echo(w, b, z):
    if w < 0: return b
    if z > w: return b
    return 2 if (z - w) % 2 == 0 else 0

def fit1(h, z):
    return 2 if z == h else (1 if z < h else 0)

def fit0(h, z):
    return 2 if z == h else (0 if z < h else 1)

def classify(s, m, j, zmax):
    zs = [z for z in range(0, zmax + 1) if m + 2*j + z - s >= 1]
    vals = [T(s, m, j, z) for z in zs]
    matches = []
    for b in (0, 1):
        if all(v == b for v in vals): matches.append(f"PURE({b})")
    for h in range(0, zmax + 2):
        if all(fit1(h, z) == v for z, v in zip(zs, vals)): matches.append(f"FIT1({h})")
        if all(fit0(h, z) == v for z, v in zip(zs, vals)): matches.append(f"FIT0({h})")
    for w in range(-2, zmax + 2):
        for b in (0, 1):
            if all(echo(w, b, z) == v for z, v in zip(zs, vals)): matches.append(f"ECHO({w},{b})")
    return matches

def main():
    ZCAP = 46
    for s in [6, 8, 10, 12, 14, 16]:
        print(f"=== s={s} ===")
        for m in range(2, s + 1, 2):
            j0 = s // 2 + 1 + 2 * (m // 4)
            jhi = s - 1
            if s % 4 == 2:
                jhi = s + 3   # include no-recovery zone
            if m == s:
                j0 = s if s % 4 == 2 else jhi + 1  # top row: window only when s=2(4), from j=s
            parts = []
            for j in range(max(0, j0), jhi + 1):
                ms = classify(s, m, j, s + ZCAP)
                parts.append(f"j{j}:{'|'.join(ms) if ms else '??'}")
            if parts:
                print(f" m={m:2d} " + ' '.join(parts))

if __name__ == "__main__":
    main()
