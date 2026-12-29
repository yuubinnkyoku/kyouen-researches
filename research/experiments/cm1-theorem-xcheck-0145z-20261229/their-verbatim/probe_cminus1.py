#!/usr/bin/env python3
"""probe_cminus1.py - (m,b,1^j) on the c=j-1 line: structure probe.

Line family: G_b(m,j,z) := value of (m,b,1^j)@(d,z) with c=d-z=j-1,
i.e. d=j-1+z, R=m+b+j+d=m+b+2j+z-1. b=1 -> (m,1^{j+1}) on c=j-1
= GU line c=k-2 (k=j+1) [K3686 theorem: sandwich z*=3-m, k-independent].

Closure: A (m-1 row, same line), D (b->b-1: (m,b-1,1^j) on c=j-1 =
(b-1)-family same line), B (j-1 row, c=j-2 = same line family),
C (flip). Boundary j=0: (m,b) on c=-1 ("pairs/triples-on-c=-1" family
P_b), which closes with P_{b-1} + GU row k=1 (K3686).

(1) pairs (m,2) on c=-1: table + guess.
(2) b=2 family (m,2,1^j) on c=j-1: tables, spikes, sigma guess.
(3) b=3 spot: (m,3,1^j) on c=j-1.
"""
import sys
sys.setrecursionlimit(1000000)
from functools import lru_cache
from engine import H

@lru_cache(maxsize=None)
def G(b, m, j, z):
    X = tuple(sorted((m, b) + (1,) * j, reverse=True))
    R = m + b + 2 * j + z - 1
    return H(R, X, z)

print("== (1) pairs (m,2) on c=-1: rows m=2..14, cols z=0..15 ==")
for m in range(2, 15):
    row = [G(2, m, 0, z) for z in range(16)]
    print(f"  m={m:2d} : " + " ".join(f"{v:2d}" for v in row))

print()
print("== (2) (m,2,1^j) on c=j-1: rows (m,j), cols z=0..13, m in [2,10], j in [0,8] ==")
for m in range(2, 11):
    for j in range(0, 9):
        row = [G(2, m, j, z) for z in range(14)]
        print(f"  m={m:2d} j={j} : " + " ".join(f"{v:2d}" for v in row))

print()
print("== (2b) spike positions (z with value 2) for (m,2,1^j) on c=j-1 ==")
for m in range(2, 13):
    for j in range(0, 10):
        zs = [z for z in range(14) if G(2, m, j, z) == 2]
        if zs:
            print(f"  m={m:2d} j={j} : spikes {zs}")

print()
print("== (3) (m,3,1^j) on c=j-1 spot: m in [3,9], j in [0,5], z in [0,10] ==")
for m in range(3, 10):
    for j in range(0, 6):
        row = [G(3, m, j, z) for z in range(11)]
        print(f"  m={m:2d} j={j} : " + " ".join(f"{v:2d}" for v in row))
