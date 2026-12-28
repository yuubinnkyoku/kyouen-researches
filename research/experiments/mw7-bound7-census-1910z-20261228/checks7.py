#!/usr/bin/env python3
"""checks7.py - family checks on the bound-7 diagonal (d - z = s - 9).

Engine pin 447f639d (sha256 952fcdae..., 1042 bytes). Raw recursion only.
All claims below are FINITE COMPUTATIONAL CHECKS (observation band), not
universal theorems unless a published K-item is cited.

X6   : Sigma' = s - n = 6 compositions (s in [4,17]) on bound-7 = GU (K3658)
       C-diagonal slice (c = n - 3): sandwich 2@z=w*, 1^sig below, sig above,
       w* = sum_{t>=2}(t-1)a_t - 2(M-2), M = max X.
       Families: E6=(2,2,2,2,2,2,1^k) w*=6, A6=(3,2,2,2,2,1^k) w*=4,
       B6=(3,3,2,2,1^k) w*=4, C6=(3,3,3,1^k) w*=4, D6=(4,2,2,2,1^k) w*=2,
       (4,3,2,1^k) w*=2, (4,4,1^k) w*=2, (5,2,2,1^k) w*=0, (5,3,1^k) w*=0,
       (6,2,1^k) w*=-2 (all sig), (7,1^k) w*=-4 (all sig).
BMK8 : X=(8,1^k) on bound-7 (c = m+k-9 = k-1 = BMK self-diagonal):
       sandwich z* = 8-2k, k in [1,9], z in {0..6}.
CK3  : NEW unified law generalizing the K3678 (5,1^k) anomaly:
       X=(m,1^k) on the diagonal c = d-z = k-3 (bound-(m+1) row),
       m in [5,9], k in [1,10], z in [0..8]:
         k=1 : sandwich z* = m-2  (prefix 1^sig down to the domain floor
                z >= 3, i.e. d = k-3+z >= 1)
         k>=2: sandwich z* = m+2-2k
       m=5 reproduces the bound-6 (5,1^k) anomaly cells exactly;
       m=6 reproduces the bound-7 census (6,1^k) cells.
TT7  : X=(7,2,1^j) on bound-7 (c = s-9 = j = TT self-diagonal, K3677 sec.7):
       sandwich z* = 7-3-2j = 4-2j, j in [0,5], z in {0..6}.
E2   : Sigma'=2 rows on bound-7: (2,2,1^k) k in [1,13] and (3,1^k) k in [1,14]
       both sandwich z* = 2 (prefix 1^sig at z in {0,1} when in domain,
       spike z=2, sig above). Bound-8 persistence: NONE (pure sig, probe).
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H, partitions

BAD = 0
def bad(msg):
    global BAD
    BAD += 1
    print("BAD:", msg)

def sig(X):
    return sum(X) % 2

def wstar(X):
    M = max(X)
    return sum((t - 1) for t in X if t >= 2) - 2 * (M - 2)

def sandwich(X, z, zstar):
    if z == zstar:
        return 2
    return (1 ^ sig(X)) if z < zstar else sig(X)

ZS7 = (0, 1, 2, 3, 4, 5, 6)

# ---------- X6: GU sandwich on the Sigma'=6 slice ----------
print("== X6: GU (K3658) w* sandwich, Sigma'=s-n=6 comps, s in [4,17] ==")
cnt = 0
for s in range(4, 18):
    for X in partitions(s):
        n = len(X)
        if s - n != 6:
            continue
        if n == 1 or max(X) == 1:
            continue
        w = wstar(X)
        for z in ZS7:
            d = s - 9 + z
            if d < 1:
                continue
            v = H(s + d, X, z)
            c = sandwich(X, z, w)
            cnt += 1
            if v != c:
                bad(f"X6 X={X} z={z}: engine={v} gu={c}")
print(f"X6 done: {cnt} cells")

# ---------- BMK8: (8,1^k) self-diagonal on bound-7 ----------
print("== BMK8: (8,1^k) on c=k-1, k in [1,9], z in {0..6} ==")
cnt = 0
for k in range(1, 10):
    X = (8,) + (1,) * k
    s = 8 + k
    for z in ZS7:
        d = (k - 1) + z
        if d < 1:
            continue
        v = H(s + d, X, z)
        c = sandwich(X, z, 8 - 2 * k)
        cnt += 1
        if v != c:
            bad(f"BMK8 k={k} z={z}: engine={v} claim={c}")
print(f"BMK8 done: {cnt} cells")

# ---------- CK3: (m,1^k) on c=k-3, m in [5,9] ----------
print("== CK3: (m,1^k) on c=k-3, m in [5,9], k in [1,10], z in [0..8] ==")
cnt = 0
for m in range(5, 10):
    for k in range(1, 11):
        X = (m,) + (1,) * k
        s = m + k
        zstar = (m - 2 * k) if k == 1 else (m + 2 - 2 * k)
        for z in range(9):
            d = (k - 3) + z
            if d < 1:
                continue
            v = H(s + d, X, z)
            c = sandwich(X, z, zstar)
            cnt += 1
            if v != c:
                bad(f"CK3 m={m} k={k} z={z}: engine={v} claim={c}")
print(f"CK3 done: {cnt} cells (K3678 (5,1^k) anomaly = the m=5 slice)")

# ---------- TT7: (7,2,1^j) self-diagonal on bound-7 ----------
print("== TT7: (7,2,1^j) on c=j, j in [0,5], z in {0..6} ==")
cnt = 0
for j in range(0, 6):
    X = (7, 2) + (1,) * j
    s = 9 + j
    for z in ZS7:
        d = j + z  # bound-7: d-z = s-9 = j
        if d < 1:
            continue
        v = H(s + d, X, z)
        c = sandwich(X, z, 4 - 2 * j)
        cnt += 1
        if v != c:
            bad(f"TT7 j={j} z={z}: engine={v} claim={c}")
print(f"TT7 done: {cnt} cells")

# ---------- E2: Sigma'=2 rows on bound-7 ----------
print("== E2: (2,2,1^k) k in [1,13] / (3,1^k) k in [1,14] on bound-7, z*=2 ==")
cnt = 0
for fam, kmax in [((2, 2), 13), ((3,), 14)]:
    for k in range(1, kmax + 1):
        X = tuple(fam) + (1,) * k
        s = sum(X)
        for z in ZS7:
            d = s - 9 + z
            if d < 1:
                continue
            v = H(s + d, X, z)
            c = sandwich(X, z, 2)
            cnt += 1
            if v != c:
                bad(f"E2 X={X} z={z}: engine={v} claim={c}")
print(f"E2 done: {cnt} cells")

# ---------- E2 negative: no persistence on bound-8 ----------
print("== E2neg: (2,2,1^k)/(3,1^k) on bound-8, k in [1,12]: pure sig ==")
cnt = 0
for fam in [(2, 2), (3,)]:
    for k in range(1, 13):
        X = tuple(fam) + (1,) * k
        s = sum(X)
        for z in range(9):
            d = s - 10 + z
            if d < 1:
                continue
            cnt += 1
            if H(s + d, X, z) != sig(X):
                bad(f"E2neg X={X} z={z}: non-sigma on bound-8")
print(f"E2neg done: {cnt} cells")

print()
print(f"TOTAL BAD = {BAD}")
print("ALL PASS" if BAD == 0 else "FAILED")
