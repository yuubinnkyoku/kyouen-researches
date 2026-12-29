#!/usr/bin/env python3
"""probe_even_left2.py - systematic classification of the LEFT PART (m <= s+1)
of T_s for EVEN s (engine pin 447f639d). For each (m, j) row, classify the
z-pattern against candidate laws:
  - ORACLE: formula_Q(s, j, z)  (K3717 A_{s+1}(j+1, z))
  - EVENROW: ECHO(s-1-2*floor(j/2), j%2)   (m-independent even-row candidate)
  - PURE(c)
  - FIT1(h): 1 below h, 2 at h, 0 above   (base-1 FIT)
  - ECHO(w, b)
Reports the (m, j) -> law table for s in 6..14.
"""
import sys
sys.setrecursionlimit(2_000_000)
from engine import H

def T(s, m, j, z):
    return H(m + 2*j + z - s, tuple([m] + [1]*j), z)

def formula_Q(s, j, z):
    t = s + 1
    k = j + 1
    if k >= t:
        return k % 2
    if k == t - 1:
        return 0 if z == 0 else (2 if z == 1 else 1)
    w = t - 1 - 2*(k // 2)
    if z > w:
        return k % 2
    return 2 if (z - w) % 2 == 0 else 0

def evenrow(s, j, z):
    w = s - 1 - 2*(j // 2)
    b = j % 2
    if w < 0:
        return b
    if z > w:
        return b
    return 2 if (z - w) % 2 == 0 else 0

def classify_row(s, m, j, zlist, vals):
    # try candidates
    def test(fn):
        return all(fn(z) == v for z, v in zip(zlist, vals))
    if test(lambda z: formula_Q(s, j, z)):
        return "ORACLE"
    if test(lambda z: evenrow(s, j, z)):
        return "EVENROW"
    c = vals[0]
    if len(set(vals)) == 1:
        return f"PURE({c})"
    # FIT1(h)
    for h in range(0, s + 8):
        if test(lambda z, h=h: (1 if z < h else (2 if z == h else 0))):
            return f"FIT1({h})"
    # ECHO(w, b)
    for w in range(0, s + 8):
        for b in (0, 1):
            if test(lambda z, w=w, b=b: (b if z > w else (2 if (z - w) % 2 == 0 else 0))):
                return f"ECHO({w},{b})"
    # FIT0(h): 0 below, 2 at, 1 above
    for h in range(0, s + 8):
        if test(lambda z, h=h: (0 if z < h else (2 if z == h else 1))):
            return f"FIT0({h})"
    return "OTHER(" + ",".join(map(str, vals[:12])) + ")"

def main():
    ZCAP = 46
    for s in (6, 8, 10, 12, 14):
        print(f"=== s={s} (t={s+1}, t%4={ (s+1)%4 }) ===")
        for j in range(0, s // 2 + 5):
            labels = []
            for m in range(1, s + 2):
                zlist, vals = [], []
                for z in range(0, s + ZCAP + 1):
                    R = m + 2*j + z - s
                    if R < 1:
                        continue
                    zlist.append(z)
                    vals.append(T(s, m, j, z))
                lab = classify_row(s, m, j, zlist, vals)
                labels.append((m, lab))
            print(f"  j={j:2d}: " + "  ".join(f"m{m}:{l}" for m, l in labels))
        print()

if __name__ == "__main__":
    main()
