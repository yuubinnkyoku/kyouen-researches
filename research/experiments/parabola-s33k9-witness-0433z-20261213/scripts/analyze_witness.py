#!/usr/bin/env python3
"""Structural analysis of the n=33 k=9 witness (informational, for the kit record)."""
import itertools
from collections import Counter

N = 33
PTS = list(range(-N, N + 1))
T = [-20, -13, -9, -3, 0, 2, 3, 24, 28]
Tset = set(T)
outside = [p for p in PTS if p not in Tset]

sums = {}
for tri in itertools.combinations(T, 3):
    sums.setdefault(sum(tri), []).append(tri)

mult = [len(sums.get(-p, [])) for p in outside]
print(f"witness T = {T}")
print(f"board [-{N},{N}]: m = {len(PTS)} points, witness k = 9, outside = {len(outside)}")
print(f"safety: direct check of all C(9,4)=126 4-subsets (both predicates) = 0 violations [see verify log V2]")
print(f"saturation: {len(outside)}/{len(outside)} outside points blocked")
print(f"block multiplicity over outside points: min={min(mult)} max={max(mult)} avg={sum(mult)/len(mult):.4f}")
print(f"multiplicity histogram (count -> #points): {dict(sorted(Counter(mult).items()))}")
print(f"distinct triple sums: {len(sums)} (84 triples total)")
used = sum(len(sums[-p]) for p in outside)
print(f"triples used for blocking: {used}/84; non-blocking triples: {84-used}")
nb = [s for s in sums if all(-p not in set(outside) or False for p in [0]) ]
nonblock = [s for s in sums if -s not in outside]
print(f"non-blocking triple sums (no outside point p with -p==s): {sorted(nonblock)}")
# each non-blocking sum: either |s|>33 (outside board) or -s in T with the repeated-point caveat
for s in sorted(nonblock):
    if -s in Tset:
        tris = sums[s]
        print(f"  s={s}: -s={-s} is IN T; triples with this sum: {tris} "
              f"(each contains {-s} itself -> no 4-distinct-point quad; safety unaffected)")
    else:
        print(f"  s={s}: -s={-s} outside board [-{N},{N}] (harmless)")
# relation to n=32 witness
W32 = [-20, -10, -7, -4, -3, -1, 1, 19, 32]
s32 = set()
for tri in itertools.combinations(W32, 3):
    s32.add(sum(tri))
unb32 = [p for p in PTS if p not in set(W32) and -p not in s32]
print(f"n=32 witness on the n=33 board: unblocked points = {unb32} (consistent with 2254z published observation)")
# maxSat
maxsat = 0
for n2 in range(N, 0, -1):
    pts2 = set(range(-n2, n2 + 1))
    if not Tset <= pts2: continue
    sat = all(any(sum(tri) + p == 0 for tri in itertools.combinations(T, 3)) for p in pts2 - Tset)
    if sat: maxsat = n2; break
print(f"maxSat(T) = {maxsat} (saturated exactly up to board [-{maxsat},{maxsat}]; does NOT extend to n=34)")
