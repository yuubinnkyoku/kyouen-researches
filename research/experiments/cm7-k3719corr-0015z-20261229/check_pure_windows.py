#!/usr/bin/env python3
"""Unified PURE-window check for K3731 (both s mod 4 classes).
Claim: for even s, odd m in [3,s+1]:
  - rows m = s+1 (mod 4) have PURE columns EXACTLY at even j in
    [j*, J*] = [(s-m+1)/2, (s+m-5)/2], intersected with the alive range
    (s=0(4): j <= jm(m) = floor((s+m)/2)-[m=1(4)]; s=2(4): no death through cap)
  - rows m = s-1 (mod 4) have NO PURE column in the alive range.
Verified against engine, R>=1, z<=s+50, j<=30."""
import sys
sys.setrecursionlimit(3000000)
from engine import H

def T(s, m, j, z):
    return H(m + 2*j + z - s, tuple([m] + [1]*j), z)

JCAP = 30
bad = 0; chk = 0
for s in (4, 6, 8, 10, 12, 14, 16, 18):
    zcap = s + 50
    for m in range(3, s + 2, 2):
        # death index for s=0(4); None for s=2(4) (alive through caps)
        if s % 4 == 0:
            jm = (s + m)//2 - (1 if m % 4 == 1 else 0)
        else:
            jm = None
        pure = []
        for j in range(0, JCAP + 1):
            col = [T(s, m, j, z) for z in range(0, zcap + 1) if m + 2*j + z - s >= 1]
            if len(set(col)) == 1:
                pure.append(j)
        if m % 4 == (s + 1) % 4:
            jstar = (s - m + 1)//2
            jend = (s + m - 5)//2
            hi = jm if jm is not None else JCAP
            expect = sorted(set(j for j in range(0, min(JCAP, hi) + 1) if j % 2 == 0 and jstar <= j <= min(jend, hi)))
            # for s=0(4) also dead columns beyond jm are PURE; restrict comparison to alive range j<=hi
            got = sorted(j for j in pure if j <= hi)
            chk += 1
            if got != expect:
                bad += 1
                print(f"BAD s={s} m={m}: got {got} != expect {expect} (jm={jm})")
        else:
            hi = jm if jm is not None else JCAP
            got = sorted(j for j in pure if j <= hi)
            chk += 1
            if got:
                bad += 1
                print(f"BAD s={s} m={m}: unexpected PURE {got} (jm={jm})")
print(f"unified PURE-window: {chk} rows, BAD={bad}")
print("RESULT:", "ALL PASS" if bad == 0 else "FAILED")
