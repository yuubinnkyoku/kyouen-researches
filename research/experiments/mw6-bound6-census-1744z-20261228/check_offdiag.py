#!/usr/bin/env python3
"""check_offdiag.py - (m,1^k) and (a,b,1^k) rows on the bound-6 diagonal.

Engine pin 447f639d (sha256 952fcdae...). Raw recursion only.
Finite computational observation, NOT a theorem.

Part 1: X=(m,1^k), m in [2,12], k in [1,12], z in {0..5}, d=s-8+z>=1.
  Diagonal c = m+k-8. The BMK self-diagonal is c=k-1, so the row sits on
  its self-diagonal iff m=7; GU C-diagonal (c=n-3=k-2) iff m=6.
  Expected: m in {3,4,6,8,9} (+{10,11,12}) all pure sig (negative result);
  m=2 -> W6 spike z=3; m=7 -> full BMK(7) sandwich z*=7-2k;
  m=5 -> anomaly: spikes (k,z) = (1,3),(2,3),(3,1), k>=4 none, plus
  prefix 1^sig at (2,2). BMK(5) (z*=5-2k) matches k=1 only;
  z*=7-2k matches k>=2 only. Isolated, no analogue at other m.

Part 2: X=(a,b,1^k) two-part rows, a>=b>=2, a+b+k<=17, k>=1, z in {0..5}.
  Sandwich-shape check: each row must admit z* (possibly -inf) with
  1^sig strictly below, 2 at, sig strictly above. Rows with observed z*:
  (3,2,1^k): z*=5-2k; (4,3,1^k): z*=1; (6,2,1^j): z*=3-2j (TT);
  (5,3,1^k): k=0-only spike z=1 (row (5,3) itself is no-1s, see census);
  all other rows pure sig.
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H

BAD = 0
def sig(X):
    return sum(X) % 2

ZS = (0, 1, 2, 3, 4, 5)

# ---------- Part 1: (m,1^k) rows ----------
print("== P1: (m,1^k) on bound-6, m in [2,12], k in [1,12] ==")
rows = {}
for m in range(2, 13):
    for k in range(1, 13):
        X = (m,) + (1,) * k
        s = m + k
        for z in ZS:
            d = s - 8 + z
            if d < 1:
                continue
            v = H(s + d, X, z)
            if v != sig(X):
                rows.setdefault(m, []).append((k, z, v))
print("non-sigma cells per m:")
for m in range(2, 13):
    cells = rows.get(m, [])
    print(f"  m={m:2d}: {len(cells):2d} cells: {' '.join(f'(k{k},z{z})={v}' for k,z,v in cells)}")

# claims
cnt = 0
for m in range(2, 13):
    for k in range(1, 13):
        X = (m,) + (1,) * k
        s = m + k
        for z in ZS:
            d = s - 8 + z
            if d < 1:
                continue
            v = H(s + d, X, z)
            if m == 2:
                c = 2 if z == 3 else ((1 ^ sig(X)) if z < 3 else sig(X))
            elif m == 7:
                c = 2 if z == 7 - 2 * k else ((1 ^ sig(X)) if z < 7 - 2 * k else sig(X))
            elif m == 5:
                spikes = {(1, 3), (2, 3), (3, 1)}
                if (k, z) in spikes:
                    c = 2
                elif (k, z) == (2, 2):
                    c = 1 ^ sig(X)
                else:
                    c = sig(X)
            else:
                c = sig(X)
            cnt += 1
            if v != c:
                BAD += 1
                print(f"BAD: P1 m={m} k={k} z={z}: engine={v} claim={c}")
print(f"P1 claims done: {cnt} cells")

# ---------- Part 2: (a,b,1^k) sandwich shape ----------
print("== P2: (a,b,1^k) sandwich-shape, a>=b>=2, k>=1, s<=17 ==")
cnt = 0
for a in range(2, 14):
    for b in range(2, a + 1):
        for k in range(1, 18 - a - b + 1):
            X = (a, b) + (1,) * k
            s = a + b + k
            if s > 17:
                continue
            vals = {}
            for z in ZS:
                d = s - 8 + z
                if d < 1:
                    continue
                vals[z] = H(s + d, X, z)
            if not vals:
                continue
            cnt += 1
            zs = sorted(vals)
            # find z* candidates: shape = prefix 1^sig, one 2, suffix sig
            ok = False
            cand = [None] + zs  # None = no spike (all sig)
            for zstar in cand:
                good = True
                for z in zs:
                    want = sig(X)
                    if zstar is not None:
                        if z < zstar:
                            want = 1 ^ sig(X)
                        elif z == zstar:
                            want = 2
                    if vals[z] != want:
                        good = False
                        break
                if good:
                    ok = True
                    break
            if not ok:
                BAD += 1
                print(f"BAD: P2 shape X={X}: {vals}")
print(f"P2 done: {cnt} rows checked")
print()
print(f"TOTAL BAD = {BAD}")
print("ALL PASS" if BAD == 0 else "FAILED")
