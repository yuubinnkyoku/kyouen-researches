#!/usr/bin/env python3
"""verify_evenmap.py - UNIFIED EVEN-s EVEN-ROW MAP (empirical law, holdout verify).

For even s, even m in [2, s], let q = floor(m/4), j0 = s/2 + 1 + 2q.
For all j in [0, s+4], z in [0, s+46] with R = m+2j+z-s >= 1:

  (E) if j < j0, or (s % 4 == 0 and j >= s):
          T = ECHO(s-1-2*floor(j/2), j%2)            [m-independent EVENROW]
  (W2) if s % 4 == 2 and j >= j0:  h = s/2 - 2q
          j even: z<h:1, z==h:2, z>h:0    (FIT1(h))
          j odd:  z<h:0, z==h:2, z>h:1    (FIT0(h))
  (W0) if s % 4 == 0 and j0 <= j < s:
          T = j%2 (constant row PURE(j%2))

Engine pin 447f639d."""
import sys
sys.setrecursionlimit(3_000_000)
from engine import H

def T(s, m, j, z):
    return H(m + 2*j + z - s, tuple([m] + [1]*j), z)

def law(s, m, j, z):
    q = m // 4
    j0 = s // 2 + 1 + 2 * q
    if j < j0 or (s % 4 == 0 and j >= s):
        w = s - 1 - 2 * (j // 2)
        b = j % 2
        if w < 0: return b
        if z > w: return b
        return 2 if (z - w) % 2 == 0 else 0
    if s % 4 == 2:
        h = s // 2 - 2 * q
        if j % 2 == 0:
            return 2 if z == h else (1 if z < h else 0)
        else:
            return 2 if z == h else (0 if z < h else 1)
    else:  # s % 4 == 0, j0 <= j < s
        return j % 2

def main():
    ZCAP = 46
    core = [4, 6, 8, 10, 12, 14, 16, 18]
    hold = [20, 22, 24]
    tot = bad = 0
    fails = []
    for s in core + hold:
        sn = sbad = 0
        for m in range(2, s + 1, 2):
            for j in range(0, s + 5):
                for z in range(0, s + ZCAP + 1):
                    R = m + 2*j + z - s
                    if R < 1: continue
                    sn += 1
                    if law(s, m, j, z) != T(s, m, j, z):
                        sbad += 1
                        if len(fails) < 10: fails.append((s, m, j, z, law(s, m, j, z), T(s, m, j, z)))
        tot += sn; bad += sbad
        print(f"s={s:2d} [{'core' if s in core else 'HOLD'}] even rows: {sn} cells BAD={sbad}")
    print(f"TOTAL: {tot} cells BAD={bad}")
    for f in fails: print("  FAIL", f)
    # extended-z spot checks: PURE vs far-FIT, FIT rows, top-row EVENROW
    print("--- extended z spot checks (z up to 300) ---")
    ok = True
    for s in [8, 12, 16, 20]:
        for m in [2, 4]:
            q = m // 4; j0 = s // 2 + 1 + 2 * q
            for j in range(j0, min(j0 + 3, s)):
                for z in range(0, 301):
                    R = m + 2*j + z - s
                    if R < 1: continue
                    if law(s, m, j, z) != T(s, m, j, z):
                        ok = False
                        print(f"  EXT FAIL s={s} m={m} j={j} z={z}")
    for s in [6, 10, 14, 18]:
        for m in [2, 4, s]:
            q = m // 4; j0 = s // 2 + 1 + 2 * q
            for j in range(j0, j0 + 3):
                for z in range(0, 301):
                    R = m + 2*j + z - s
                    if R < 1: continue
                    if law(s, m, j, z) != T(s, m, j, z):
                        ok = False
                        print(f"  EXT FAIL s={s} m={m} j={j} z={z}")
    for s in [8, 12, 16, 20]:  # top row s=0(4): EVENROW at large z
        for j in range(0, s + 5):
            for z in range(0, 301):
                R = s + 2*j + z - s
                if R < 1: continue
                if law(s, s, j, z) != T(s, s, j, z):
                    ok = False
                    print(f"  EXT TOP FAIL s={s} j={j} z={z}")
    print("EXTENDED:", "ALL OK" if ok else "FAILURES ABOVE")

if __name__ == "__main__":
    main()
