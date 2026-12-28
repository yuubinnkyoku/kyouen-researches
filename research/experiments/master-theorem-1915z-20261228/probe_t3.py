#!/usr/bin/env python3
"""probe_t3.py - (m,3,1^j) on the self-diagonal c=j: structure probe.

Family: T3(m,j,z) := H(m+2j+z+3, (m,3,1^j), z) with d=j+z, c=d-z=j.
m>=3 (m=3 is the double-3 composition (3,3,1^j); m=2 sorts to (3,2,1^j)
= TT row m=3 and is covered by K3685).

Closure (all children are theorems or self; engine moves are x->x-1,
1-removal, flip - there is NO b->1 move):
  A (m->m-1, m>=4): (m-1,3,1^j)@(d,z)  c=j   -> self row m-1
     (m=3): (2,3,1^j) sort -> (3,2,1^j)      -> TT(3,j,z)   [K3685]
  D (3->2, m>=4):   (m,2,1^j)@(d,z)    c=j   -> TT(m,j,z)   [K3685]
     (m=3): (3,2,1^j)                       -> TT(3,j,z)   [K3685]
  B (remove a 1, j>=1): (m,3,1^{j-1})@(d,z+1) c=j-1 -> self row j-1
  C (flip, z>=1): same row z-1

(1) probe sandwich structure: guess z* and sigma; print deviations from
    pure sigma and locate spikes.
(2) mex closure sanity: children values recomputed from the engine.
"""
import sys
sys.setrecursionlimit(1000000)
from functools import lru_cache
from engine import H

def sandwich(z, zstar, sig):
    if z == zstar:
        return 2
    return (1 ^ sig) if z < zstar else sig

@lru_cache(maxsize=None)
def T3(m, j, z):
    R = m + 2 * j + z + 3
    return H(R, tuple(sorted((m, 3) + (1,) * j, reverse=True)), z)

print("== (1) T3 tables: rows (m,j), cols z=0..15, m in [3,12], j in [0,10] ==")
for m in range(3, 13):
    for j in range(0, 11):
        row = [T3(m, j, z) for z in range(16)]
        sig = (m + j) % 2  # placeholder parity guess, printed for reference
        print(f"  m={m:2d} j={j:2d} sig={sig} : " + " ".join(f"{v:2d}" for v in row))

print()
print("== (1b) deviation-from-pure-sigma summary (sigma=(m+j+1) mod 2 and (m+j) mod 2 tried) ==")
for parity_name, sigf in [("sig=(m+j+1)%2", lambda m, j: (m + j + 1) % 2), ("sig=(m+j)%2", lambda m, j: (m + j) % 2)]:
    devs = []
    for m in range(3, 13):
        for j in range(0, 11):
            sig = sigf(m, j)
            for z in range(16):
                v = T3(m, j, z)
                if v != sig:
                    devs.append((m, j, z, v, sig))
    print(f"  {parity_name}: {len(devs)} deviations")
    # locate spike positions per (m,j): z where v==2
    spikes = {}
    for m in range(3, 13):
        for j in range(0, 11):
            zs = [z for z in range(16) if T3(m, j, z) == 2]
            if zs:
                spikes[(m, j)] = zs
    print("  spike cells (z with value 2), first 40:")
    items = list(spikes.items())[:40]
    for (m, j), zs in items:
        print(f"    m={m:2d} j={j:2d} : spikes at z={zs}")

print()
print("== (2) mex closure: children of (m,3,1^j)@(d,z) on c=j, engine-direct ==")
bad = 0
cnt = 0
for m in range(3, 13):
    for j in range(0, 11):
        for z in range(0, 12):
            d = j + z
            R = m + 2 * j + z + 3
            X = tuple(sorted((m, 3) + (1,) * j, reverse=True))
            opts = set()
            # A
            if m >= 4:
                XA = tuple(sorted((m - 1, 3) + (1,) * j, reverse=True))
                opts.add(H(R - 1, XA, z))
            else:
                XA = tuple(sorted((3, 2) + (1,) * j, reverse=True))
                opts.add(H(R - 1, XA, z))
            # D (3->2)  [engine only has x->x-1; NO 3->1 move]
            XD = tuple(sorted((m, 2) + (1,) * j, reverse=True))
            opts.add(H(R - 1, XD, z))
            # B
            if j >= 1:
                XB = tuple(sorted((m, 3) + (1,) * (j - 1), reverse=True))
                opts.add(H(R - 1, XB, z + 1))
            # C
            if z >= 1:
                opts.add(1 ^ H(R - 1, X, z - 1))
            g = 0
            while g in opts:
                g += 1
            cnt += 1
            if g != T3(m, j, z):
                bad += 1
                if bad <= 10:
                    print(f"  BAD m={m} j={j} z={z}: mex={g} engine={T3(m, j, z)}")
print(f"  mex closure: {cnt} cells, BAD = {bad}")
