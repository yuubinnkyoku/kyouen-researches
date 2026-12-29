#!/usr/bin/env python3
"""verify_pairing.py - PAIRING law for even s: T_s(4q, j, z) == T_s(4q+2, j, z)
for all j, z with R>=1, 4q+2 <= s. Big grid core+holdout.
Also: EVENROW band law with onset j0(m) = s/2 + 1 + 2*floor(m/4):
  band = {j < j0(m)} for even m in [2, s-2]; top row m=s handled separately.
Engine pin 447f639d."""
import sys
sys.setrecursionlimit(3_000_000)
from engine import H

def T(s, m, j, z):
    return H(m + 2*j + z - s, tuple([m] + [1]*j), z)

def evenrow(s, j, z):
    w = s - 1 - 2*(j // 2)
    b = j % 2
    if w < 0:
        return b
    if z > w:
        return b
    return 2 if (z - w) % 2 == 0 else 0

def main():
    ZCAP = 46
    JEX = 6   # j up to s/2+5+JEX... use generous j cap: s+4
    core = [6, 8, 10, 12, 14, 16, 18]
    hold = [20, 22]
    # --- Part 1: pairing ---
    ptot = pbad = 0
    pfails = []
    for s in core + hold:
        for q in range(1, (s - 2) // 4 + 1):
            m1, m2 = 4*q, 4*q + 2
            for j in range(0, s + 5):
                for z in range(0, s + ZCAP + 1):
                    R = m1 + 2*j + z - s
                    if R < 1: continue
                    ptot += 1
                    if T(s, m1, j, z) != T(s, m2, j, z):
                        pbad += 1
                        if len(pfails) < 6: pfails.append((s, m1, m2, j, z))
    print(f"PAIRING T_s(4q)=T_s(4q+2): {ptot} cells BAD={pbad}")
    for f in pfails: print("  PFAIL", f)
    # --- Part 2: EVENROW band, m in [2, s-2] even, j < j0(m); plus recovery zone j>=s for s=0(4) ---
    btot = bbad = 0
    bfails = []
    for s in core + hold:
        sbad = sn = 0
        for m in range(2, s, 2):
            j0 = s // 2 + 1 + 2 * (m // 4)
            for j in range(0, j0):
                for z in range(0, s + ZCAP + 1):
                    R = m + 2*j + z - s
                    if R < 1: continue
                    sn += 1
                    if evenrow(s, j, z) != T(s, m, j, z):
                        sbad += 1
                        if len(bfails) < 6: bfails.append((s, m, j, z))
        # recovery zone: j >= s, all even m in [2, s-2], only when s % 4 == 0
        if s % 4 == 0:
            for m in range(2, s, 2):
                for j in range(s, s + 5):
                    for z in range(0, s + ZCAP + 1):
                        R = m + 2*j + z - s
                        if R < 1: continue
                        sn += 1
                        if evenrow(s, j, z) != T(s, m, j, z):
                            sbad += 1
                            if len(bfails) < 6: bfails.append((s, m, j, z))
        # top row m=s: EVENROW for all probed j when s%4==0
        if s % 4 == 0:
            for j in range(0, s + 5):
                for z in range(0, s + ZCAP + 1):
                    R = s + 2*j + z - s
                    if R < 1: continue
                    sn += 1
                    if evenrow(s, j, z) != T(s, s, j, z):
                        sbad += 1
                        if len(bfails) < 6: bfails.append(("top", s, s, j, z))
        btot += sn; bbad += sbad
        print(f"s={s:2d} [{'core' if s in core else 'HOLD'}] band+recovery+top: {sn} cells BAD={sbad}")
    print(f"BAND TOTAL: {btot} cells BAD={bbad}")
    for f in bfails: print("  BFAIL", f)

if __name__ == "__main__":
    main()
