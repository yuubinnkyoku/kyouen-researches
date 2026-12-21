#!/usr/bin/env python3
"""Mod-9 chord-window certificate (K1728 core).

CLAIM: For all integers R and c, at most 4 of the six values
    R - (c+2k)^2,  k = 0..5
are perfect squares (0 included).

PROOF STRUCTURE (machine-mirrored hand proof):
  (F1) The six bases v_k = c+2k (k=0..5) are pairwise distinct mod 9
       (2 is invertible mod 9), and the window W(c) = {c+2k mod 9 : k=0..5}
       is the complement of {c+3, c+5, c+7} mod 9.
  (F2) {c+3, c+5, c+7} are pairwise distinct mod 3, so exactly one of them
       is 0 mod 3; hence W(c) contains exactly 2 of the three residues
       {0,3,6} (the multiples of 3 mod 9).
  (F3) Squares mod 9 are exactly {0,1,4,7}; v^2 = 0 iff 3|v;
       v^2 = 1,4,7 iff v = +-(1), +-(2), +-(4) mod 9 respectively.
  (F4) Case analysis over R mod 9 (exhaustive, 9x9 = 81 pairs with c mod 9):
       the number of k in 0..5 with R-(c+2k)^2 in {0,1,4,7} mod 9 is <= 4.
  Since every integer square is in {0,1,4,7} mod 9, (F4) proves the claim.

This script verifies F1-F4 exhaustively and prints the case table.
It also prints, for context, the max hit count for window sizes W = 1..9
(W <= 9 keeps the window residues distinct mod 9); W=5 and W=6 both
give max 4, which is the basis of the 5-row and 6-row board corollaries.
"""
import sys

SQ9 = {0, 1, 4, 7}

def hits_mod9(R, c):
    n = 0
    for k in range(6):
        v = (c + 2 * k) % 9
        if (R - v * v) % 9 in SQ9:
            n += 1
    return n

def main():
    # F1: window = complement of {c+3, c+5, c+7}; distinctness
    for c in range(9):
        W = [(c + 2 * k) % 9 for k in range(6)]
        assert len(set(W)) == 6, f"F1 distinctness fails at c={c}"
        missed = set(range(9)) - set(W)
        assert missed == {(c + 3) % 9, (c + 5) % 9, (c + 7) % 9}, f"F1 complement fails at c={c}"
    # F2: exactly 2 multiples of 3 in every window
    for c in range(9):
        W = [(c + 2 * k) % 9 for k in range(6)]
        mults = [v for v in W if v % 3 == 0]
        assert len(mults) == 2, f"F2 fails at c={c}: {mults}"
    # F4: exhaustive case analysis
    table = {}
    for R in range(9):
        row = []
        for c in range(9):
            row.append(hits_mod9(R, c))
        table[R] = row
        mx = max(row)
        assert mx <= 4, f"F4 FAILS: R={R} max={mx}"
    print("F1 window-complement structure: PASS (all c mod 9)")
    print("F2 exactly two multiples of 3 per window: PASS (all c mod 9)")
    print("F4 exhaustive (R mod 9) x (c mod 9) hit counts (rows=R, cols=c):")
    print("      c=" + " ".join(f"{c:2d}" for c in range(9)) + "   max")
    for R in range(9):
        print(f"  R={R}:  " + " ".join(f"{n:2d}" for n in table[R]) +
              f"   {max(table[R])}")
    print("F4 max over all 81 pairs =",
          max(max(v) for v in table.values()), "<= 4: PASS")
    print()
    print("Per-R hit conditions (v mod 9 must lie in S_R):")
    for R in range(9):
        allowed_v2 = sorted({(R - q) % 9 for q in SQ9} & SQ9)
        S = sorted({v for v in range(9) if (v * v) % 9 in set(allowed_v2)})
        print(f"  R={R}: v^2 in {allowed_v2} -> v in {S}")
    print()
    print("Context table: max hits mod 9 for window size W (W<=9), over all (R,c):")
    for W in range(1, 10):
        mx = 0
        for R in range(9):
            for c in range(9):
                n = 0
                for k in range(W):
                    v = (c + 2 * k) % 9
                    if (R - v * v) % 9 in SQ9:
                        n += 1
                mx = max(mx, n)
        print(f"  W={W}: max hits = {mx}")
    print()
    print("ALL CHECKS PASS: at most 4 of the 6 window values can be squares.")

if __name__ == "__main__":
    main()
