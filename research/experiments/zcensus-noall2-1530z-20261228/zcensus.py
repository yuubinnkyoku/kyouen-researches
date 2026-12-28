#!/usr/bin/env python3
"""zcensus.py - option-set census of the z=2,3,4 rows (extends o2census.py).

K3642 ({2}-absence / NO-ALL2) had z=0 (s<=20,d<=16) and z=1 (s<=14,d<=12) censuses.
This script adds z in {2,3,4}: s <= 13, d <= 11, all partitions X of s.

Findings (see output_zcensus.txt):
- O = {2}: 0 occurrences at every z in {2,3,4} (4092 cells each). The {2}-absence
  conjecture survives on all censused rows.
- even-R all-AB-children == 2: OCCURS at z >= 2 (x36 / x51 / x43), refuting the
  strong form of NO-ALL2 beyond z=1. Minimal witnesses are single-token:
  z=2: X=(3), d=1, R=4 ; z=3: X=(4), d=2, R=6 ; z=4: X=(5), d=1, R=6.
- odd-R option sets never contain 2 or 3 (PBS: even-R values are binary, so the
  C-entry 1 XOR 2 = 3 cannot arise at odd R).
"""
import sys
from functools import lru_cache
from collections import Counter
sys.setrecursionlimit(1000000)

@lru_cache(maxsize=None)
def H(R, X, z):
    if R == 0:
        return 0
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
            opts.add(H(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            opts.add(H(R - 1, Y, z + 1))
    if z >= 1:
        opts.add(1 ^ H(R - 1, X, z - 1))
    g = 0
    while g in opts:
        g += 1
    return g

def partitions(s):
    out = []
    def rec(rem, mx, cur):
        if rem == 0:
            out.append(tuple(cur))
            return
        for x in range(min(mx, rem), 0, -1):
            cur.append(x)
            rec(rem - x, x, cur)
            cur.pop()
    rec(s, s, [])
    return out

def main():
    S_MAX, D_MAX = 13, 11
    for Z in [2, 3, 4]:
        types = Counter()
        o2 = 0
        ab2_even = 0
        minwit = None
        total = 0
        for s in range(1, S_MAX + 1):
            for X in partitions(s):
                for d in range(1, D_MAX + 1):
                    R = s + d
                    ab = set()
                    seen = set()
                    for i, x in enumerate(X):
                        if x in seen:
                            continue
                        seen.add(x)
                        if x >= 2:
                            Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
                            ab.add(H(R - 1, Y, Z))
                        else:
                            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
                            ab.add(H(R - 1, Y, Z + 1))
                    opts = set(ab)
                    if Z >= 1:
                        opts.add(1 ^ H(R - 1, X, Z - 1))
                    total += 1
                    types[(R % 2, tuple(sorted(opts)))] += 1
                    if opts == {2}:
                        o2 += 1
                    if R % 2 == 0 and ab and ab == {2}:
                        ab2_even += 1
                        if minwit is None:
                            minwit = (s, X, d, R)
        print("z=%d row census: %d cells (s<=%d, d<=%d): O={2} x%d ; even-R all-AB-children==2 x%d%s"
              % (Z, total, S_MAX, D_MAX, o2, ab2_even,
                 (" ; min witness s=%d X=%s d=%d R=%d" % minwit) if minwit else ""))
        for (par, tp), n in sorted(types.items()):
            print("   R %s: %-14s x%d" % ("odd" if par else "even", str(tp), n))
        print()

if __name__ == "__main__":
    main()
