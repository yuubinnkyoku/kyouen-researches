#!/usr/bin/env python3
"""checks6.py - family checks on the bound-6 diagonal (d - z = s - 8).

Engine pin 447f639d (sha256 952fcdae..., 1042 bytes). Raw recursion only.
All claims below are FINITE COMPUTATIONAL CHECKS (observation band), not
universal theorems unless a published K-item is cited.

X5  : Sigma' = s - n = 5 compositions (s in [4,17]) on bound-6 = GU (K3658)
      C-diagonal slice (c = n - 3): sandwich 2@z=w*, 1^sig below, sig above,
      w* = sum_{t>=2}(t-1)a_t - 2(M-2), M = max X. Expected 409 cells.
      Families: E5=(2,2,2,2,2,1^k) w*=5, A5=(3,2,2,2,1^k) w*=3,
      B5=(3,3,2,1^k) w*=3, C5=(4,2,2,1^k) w*=1, D5=(4,3,1^k) w*=1,
      (5,2,1^k) w*=-1 (all sig), (6,1^k) w*=-3 (all sig).
W6  : X=(2,1^k), k in [1,15] on bound-6: spike z=3 unique (sandwich).
      The bound-5 double structure z in {1,3} simplifies to z=3 only.
BMK : X=(m,1^k) on its SELF-diagonal c = k-1 (bound-(m-1)), m in [2,9],
      k in [1,9], z in {0..5}: sandwich 2@z*=m-2k, 1^sig below, sig above.
      Generalizes K3661 (m=6 single slice) to m in [2,9]. 53 cells each.
TT  : X=(6,2,1^j) on bound-6 (c = j = TT self-diagonal, K3677 sec.7):
      sandwich 2@z*=3-2j (j=0: z=3, j=1: z=1, j>=2: pure sig).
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

ZS = (0, 1, 2, 3, 4, 5)

# ---------- X5: GU sandwich on the Sigma'=5 slice ----------
print("== X5: GU (K3658) w* sandwich, Sigma'=s-n=5 comps, s in [4,17] ==")
cnt = 0
fam = {}
for s in range(4, 18):
    for X in partitions(s):
        n = len(X)
        if s - n != 5:
            continue
        if n == 1 or max(X) == 1:
            continue
        w = wstar(X)
        for z in ZS:
            d = s - 8 + z
            if d < 1:
                continue
            v = H(s + d, X, z)
            c = sandwich(X, z, w)
            cnt += 1
            if v != c:
                bad(f"X5 X={X} z={z}: engine={v} gu={c}")
    # family tally
for X in [(2,2,2,2,2), (3,2,2,2), (3,3,2), (4,2,2), (4,3), (5,2), (6,1)]:
    print(f"   w*({X}) = {wstar(X)}")
print(f"X5 done: {cnt} cells")

# ---------- W6: (2,1^k) single spike z=3 ----------
print("== W6: (2,1^k) k in [1,15], spike z=3 unique ==")
cnt = 0
for k in range(1, 16):
    X = (2,) + (1,) * k
    s = 2 + k
    for z in ZS:
        d = s - 8 + z
        if d < 1:
            continue
        v = H(s + d, X, z)
        c = sandwich(X, z, 3)
        cnt += 1
        if v != c:
            bad(f"W6 X={X} z={z}: engine={v} claim={c}")
print(f"W6 done: {cnt} cells")

# ---------- BMK(m): self-diagonal c=k-1 generalization ----------
print("== BMK(m): (m,1^k) on c=k-1, m in [2,9], k in [1,9], z in {0..5} ==")
cnt = 0
for m in range(2, 10):
    mcnt = 0
    for k in range(1, 10):
        X = (m,) + (1,) * k
        s = m + k
        for z in ZS:
            d = (k - 1) + z  # c = k-1 self-diagonal
            if d < 1:
                continue
            v = H(s + d, X, z)
            c = sandwich(X, z, m - 2 * k)
            cnt += 1
            mcnt += 1
            if v != c:
                bad(f"BMK m={m} k={k} z={z}: engine={v} claim={c}")
    print(f"   m={m}: {mcnt} cells")
print(f"BMK done: {cnt} cells (K3661 = the m=6 slice)")

# ---------- TT: (6,2,1^j) on bound-6 = TT self-diagonal ----------
print("== TT: (6,2,1^j) j in [0,5], z*=3-2j (K3677 sec.7 on bound-6) ==")
cnt = 0
for j in range(0, 6):
    X = (6, 2) + (1,) * j
    s = 8 + j
    for z in ZS:
        d = j + z  # bound-6: d-z = s-8 = j
        if d < 1:
            continue
        v = H(s + d, X, z)
        c = sandwich(X, z, 3 - 2 * j)
        cnt += 1
        if v != c:
            bad(f"TT j={j} z={z}: engine={v} claim={c}")
print(f"TT done: {cnt} cells")

print()
print(f"TOTAL BAD = {BAD}")
print("ALL PASS" if BAD == 0 else "FAILED")
