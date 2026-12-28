#!/usr/bin/env python3
"""verify_mw4.py - machine verification for Lemma L3 + Theorem MW4 (bound-4 diagonal).

Engine pin 447f639d (file sha256 952fcdae..., 1042 bytes). Published results used:
AO/K3641 (main+overstocked), ST/K3643 (main+overstocked), DST/K3646 (+D3/D4/D7
from PROOF-DST), MW0/MW1/MW2/K3657, L2/MW3/K3659, BMK/K3661 (the (5,1^k) cells
on this diagonal are BMK's m=5 slice; MW4 states them as exceptions).

New universal claims (PROOF-MW4.md):
  L3 : no-1s multi-token X, d=s-6+z>=1, z in {0,1,2,3}:
       z=3: H=2 iff X=(2,2,2); else sigma
       z=2: H=1^sig iff X=(2,2,2); else sigma
       z=1: H=1^sig iff X=(2,2,2); H=2 iff X=(4,2); else sigma
       z=0: H=sigma
  MW4: mixed X, d=s-6+z>=1, z in {0,1,2,3}, sig=s mod 2:
       z=3: H=2 iff X=E3(k)=(2,2,2,1^k) k>=1 or X=(5,1); else sig
       z=2: H=1^sig iff X=E3(k) or X=(5,1); else sig
       z=1: H=1^sig iff X=E3(k) or X=(5,1);
            H=2 iff X=T32(k)=(3,2,1^k) k>=1 or X=(5,1,1); else sig
       z=0: H=1^sig iff X=E3(k) or X=T32(k) or X=(5,1,1); else sig

Layer closure (why the induction is well-founded):
  outer strong induction on s; inner z order 0->1->2->3 with L3(z) before MW4(z).
  A-child: (Y, z, d), s(Y)=s-1 -> bound-3 diagonal at z:
      z<=2 mixed -> MW3(z); z<=2 no-1s -> D4(z=0)/D7(z=1)/L2(z=2);
      z=3 -> DST (s(Y)>=5) or finite edges (s(Y)<=4); all-ones -> AO.
  B-child: (X\\1, z+1, d), s'=s-1 -> bound-4 at z+1:
      z+1<=3 -> MW4(z+1)/L3(z+1) at s-1 (outer); single token -> ST;
      z+1=4 -> DST (s'>=6) or finite edges (s'<=5).
  C-child: (X, z-1, d-1) -> bound-4 at z-1 (same s, inner); d-1=0 -> finite edges.
  For s >= 8 the step never touches an edge cell; all edge cells live at s <= 7.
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

def mixed(X):
    return 1 in X and max(X) >= 2

def allones(X):
    return max(X) == 1

def no1s(X):
    return 1 not in X

def isE2(X):
    return len(X) >= 3 and X[0] == 2 and X[1] == 2 and X[2:] == (1,) * (len(X) - 2)

def isT31(X):
    return len(X) >= 2 and X[0] == 3 and X[1:] == (1,) * (len(X) - 1)

def isE3(X):
    return len(X) >= 4 and X[0] == 2 and X[1] == 2 and X[2] == 2 and X[3:] == (1,) * (len(X) - 3)

def isT32(X):
    return len(X) >= 3 and X[0] == 3 and X[1] == 2 and X[2:] == (1,) * (len(X) - 2)

def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

# ---------- published-law classifiers ----------

def ao_claim(X, d, z):
    """K3641 all-ones closed form: main d>=1 + overstocked d<=0."""
    k = len(X)
    if d >= 1:
        if z == 0:
            return (k % 2) ^ (1 if (d % 4 == (k + 1) % 4 and d <= k - 3) else 0)
        if z % 2 == 1:
            return (k % 2) ^ (1 if (d % 4 == (k + 3 - z) % 4 and d <= k - 1 - z) else 0)
        if d == k - z + 1:
            return 2
        return (k % 2) ^ (1 if (d % 4 == (k + 1 + z) % 4 and d <= k - 3 - z) else 0)
    n = k + d
    if n % 2 == 0:
        return 1 if (z % 4 == (n - 1) % 4 and z <= n - 1) else 0
    if z % 2 == 1 or z >= n:
        return 2
    return 1 if z % 4 == (n - 1) % 4 else 0

def st_claim(m, d, z):
    """K3643 single-token closed form: main d>=1 + overstocked d<=0."""
    b = m % 2
    if d >= 1:
        P = {dd for dd in range(1, max(1, z)) if dd % 2 == (z - 1) % 2}
        if m < z:
            return b
        if m == z:
            return 2 if d in P else b
        return (1 ^ b) if d in P else b
    n = m + d
    if z <= n - 1:
        return (n + z) % 2
    return 2 if n % 2 == 1 else 0

def mw3_claim(X, z):
    """K3659 MW3: mixed X, d=s-5+z>=1, z in {0,1,2}."""
    if z == 2:
        return 2 if (isE2(X) or X == (4, 1)) else sig(X)
    if z == 1:
        return (1 ^ sig(X)) if (isE2(X) or X == (4, 1)) else sig(X)
    if isE2(X) and len(X) >= 4:
        return 1 ^ sig(X)
    if X == (4, 1, 1) or (isT31(X) and len(X) >= 4):
        return 2
    return sig(X)

def l2_claim(X, d):
    """K3659 L2: z=2, no-1s, d=s-3>=1."""
    if X == (2, 2) and d == 1:
        return 2
    if X == (4,) and d == 1:
        return 1
    return sig(X)

def d4_claim(X):
    """K3646 D4: z=0, no-1s, s>=6, d=s-5>=1: H=sigma."""
    assert no1s(X) and sum(X) >= 6
    return sig(X)

def d7_claim(X):
    """K3646 D7: z=1, no-1s, s>=5, d in {s-4,s-3}: H=sigma."""
    assert no1s(X) and sum(X) >= 5
    return sig(X)

# ---------- NEW claims ----------

def mw4_claim(X, z):
    """NEW Theorem MW4: mixed X, d=s-6+z>=1, z in {0,1,2,3}."""
    g = sig(X)
    E3 = isE3(X)
    T32 = isT32(X)
    if z == 3:
        return 2 if (E3 or X == (5, 1)) else g
    if z == 2:
        return (1 ^ g) if (E3 or X == (5, 1)) else g
    if z == 1:
        if E3 or X == (5, 1):
            return 1 ^ g
        if T32 or X == (5, 1, 1):
            return 2
        return g
    if z == 0:
        if E3 or T32 or X == (5, 1, 1):
            return 1 ^ g
        return g
    raise AssertionError

def l3_claim(X, z):
    """NEW Lemma L3: no-1s multi-token X, d=s-6+z>=1, z in {0,1,2,3}."""
    g = sig(X)
    if z == 3:
        return 2 if X == (2, 2, 2) else g
    if z == 2:
        return (1 ^ g) if X == (2, 2, 2) else g
    if z == 1:
        if X == (2, 2, 2):
            return 1 ^ g
        if X == (4, 2):
            return 2
        return g
    return g

# ---------- finite edge cells (direct engine computation; proof cites them as tables) ----------

EDGES = {
    # d=0 C-children (z=1, s=6)
    (6, (5, 1), 0): 1, (6, (4, 1, 1), 0): 0, (6, (3, 2, 1), 0): 1,
    (6, (2, 2, 1, 1), 0): 0, (6, (3, 1, 1, 1), 0): 0, (6, (2, 1, 1, 1, 1), 0): 0,
    (6, (4, 2), 0): 1, (6, (3, 3), 0): 0, (6, (2, 2, 2), 0): 1,
    # d=0 C-children (z=2, s=5)
    (5, (4, 1), 1): 1, (5, (3, 1, 1), 1): 2, (5, (2, 2, 1), 1): 1,
    (5, (2, 1, 1, 1), 1): 1, (5, (3, 2), 1): 2,
    # d=0 C-children (z=3, s=4)
    (4, (3, 1), 2): 0, (4, (2, 1, 1), 2): 0, (4, (2, 2), 2): 0,
    # z=3 A-children with s(Y) <= 4 (outside DST)
    (4, (2, 1), 3): 1, (6, (3, 1), 3): 0, (6, (2, 1, 1), 3): 0, (6, (2, 2), 3): 0,
    # z=4 B-children with s' <= 5 (outside DST)
    (4, (2, 1), 4): 1,
    (6, (2, 2), 4): 0, (6, (3, 1), 4): 0, (6, (2, 1, 1), 4): 0,
    (8, (4, 1), 4): 1, (8, (3, 2), 4): 1, (8, (3, 1, 1), 4): 1,
    (8, (2, 2, 1), 4): 1, (8, (2, 1, 1, 1), 4): 1,
}

# ---------- kernel child predictor ----------

def predict(W, z, d):
    """Predict H(s(W)+d, W, z) from the theorem stack (published + new + edges)."""
    s = sum(W)
    if d <= 0:
        return EDGES[(s + d, W, z)]
    if len(W) == 1:
        return st_claim(W[0], d, z)
    if allones(W):
        return ao_claim(W, d, z)
    # multi-token, d >= 1
    if d == s - 5 + z:  # bound-3 diagonal
        if z <= 2:
            if mixed(W):
                return mw3_claim(W, z)
            if z == 0:
                return d4_claim(W)
            if z == 1:
                return d7_claim(W)
            return l2_claim(W, d)
        # z == 3: DST if s >= 5 (d = s-2 = max(1, s-2, 3)), else edge
        if s >= 5:
            return sig(W)
        return EDGES[(s + d, W, z)]
    if d == s - 6 + z:  # bound-4 diagonal
        if z <= 3:
            return mw4_claim(W, z) if mixed(W) else l3_claim(W, z)
        # z == 4: DST if s >= 6 (d = s-2 = max(1, s-2, 4)), else edge
        if s >= 6:
            return sig(W)
        return EDGES[(s + d, W, z)]
    raise AssertionError(f"unexpected child cell W={W} z={z} d={d}")

# ---------- L0: published-dependency spot checks ----------

print("== L0: MW3 classifier vs engine (mixed, s<=14, z in {0,1,2}) ==")
cnt = 0
for s in range(4, 15):
    for X in partitions(s):
        if not mixed(X):
            continue
        for z in (0, 1, 2):
            d = s - 5 + z
            if d < 1:
                continue
            v = H(s + d, X, z)
            c = mw3_claim(X, z)
            cnt += 1
            if v != c:
                bad(f"L0 MW3 X={X} z={z}: engine={v} claim={c}")
print(f"L0 MW3 done: {cnt} cells")

print("== L0b: L2/D4/D7 vs engine (no-1s) ==")
cnt = 0
for s in range(4, 17):
    for X in partitions(s):
        if not no1s(X) or len(X) == 1:
            continue
        d = s - 3
        if d >= 1:
            cnt += 1
            if H(s + d, X, 2) != l2_claim(X, d):
                bad(f"L0b L2 X={X}: engine={H(s+d,X,2)} claim={l2_claim(X,d)}")
        d = s - 5
        if d >= 1 and s >= 6:
            cnt += 1
            if H(s + d, X, 0) != d4_claim(X):
                bad(f"L0b D4 X={X}: engine={H(s+d,X,0)} claim={d4_claim(X)}")
        for d in (s - 4, s - 3):
            if d >= 1 and s >= 5:
                cnt += 1
                if H(s + d, X, 1) != d7_claim(X):
                    bad(f"L0b D7 X={X} d={d}: engine={H(s+d,X,1)} claim={d7_claim(X)}")
print(f"L0b done: {cnt} cells")

print("== L0c: DST spot checks (z in {3,4}, d = s-2, all X) ==")
cnt = 0
for s in range(3, 15):
    for X in partitions(s):
        for z in (3, 4):
            d = s - 2
            if d < 1:
                continue
            if d < max(1, s - 2, z):
                continue
            cnt += 1
            if H(s + d, X, z) != sig(X):
                bad(f"L0c DST X={X} z={z}: engine={H(s+d,X,z)} claim={sig(X)}")
print(f"L0c done: {cnt} cells")

print("== L0d: EDGES vs engine ==")
for (R, X, z), v in EDGES.items():
    if H(R, X, z) != v:
        bad(f"L0d EDGES ({R},{X},{z}): engine={H(R,X,z)} table={v}")
print(f"L0d done: {len(EDGES)} cells")

# ---------- NEW statement checks ----------

print("== MW4 statement: mixed X, s in [4,17], z in {0,1,2,3} ==")
cnt = 0
for s in range(4, 18):
    for X in partitions(s):
        if not mixed(X):
            continue
        for z in (0, 1, 2, 3):
            d = s - 6 + z
            if d < 1:
                continue
            v = H(s + d, X, z)
            c = mw4_claim(X, z)
            cnt += 1
            if v != c:
                bad(f"MW4 X={X} z={z}: engine={v} claim={c}")
print(f"MW4 statement done: {cnt} cells")

print("== L3 statement: no-1s multi-token X, s in [4,17], z in {0,1,2,3} ==")
cnt = 0
for s in range(4, 18):
    for X in partitions(s):
        if not no1s(X) or len(X) == 1:
            continue
        for z in (0, 1, 2, 3):
            d = s - 6 + z
            if d < 1:
                continue
            v = H(s + d, X, z)
            c = l3_claim(X, z)
            cnt += 1
            if v != c:
                bad(f"L3 X={X} z={z}: engine={v} claim={c}")
print(f"L3 statement done: {cnt} cells")

# ---------- KERNEL: option-level audit of the hand proof ----------

print("== KERNEL: MW4+L3 cells s in [4,12], z in {0,1,2,3} ==")
cnt = 0
for s in range(4, 13):
    for X in partitions(s):
        if len(X) == 1 or allones(X):
            continue
        if not (mixed(X) or no1s(X)):
            continue
        for z in (0, 1, 2, 3):
            d = s - 6 + z
            if d < 1:
                continue
            R = s + d
            v = H(R, X, z)
            claim = mw4_claim(X, z) if mixed(X) else l3_claim(X, z)
            opts = set()
            seen = set()
            for i, x in enumerate(X):
                if x in seen:
                    continue
                seen.add(x)
                if x >= 2:
                    Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
                    p = predict(Y, z, d)
                    va = H(R - 1, Y, z)
                    if va != p:
                        bad(f"KERNEL A-child X={X} z={z}: child Y={Y} engine={va} pred={p}")
                    opts.add(va)
                else:
                    Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
                    p = predict(Y, z + 1, d)
                    vb = H(R - 1, Y, z + 1)
                    if vb != p:
                        bad(f"KERNEL B-child X={X} z={z}: child Y={Y} engine={vb} pred={p}")
                    opts.add(vb)
            if z >= 1:
                p = 1 ^ predict(X, z - 1, d - 1)
                vc = 1 ^ H(R - 1, X, z - 1)
                if vc != p:
                    bad(f"KERNEL C-option X={X} z={z}: engine={vc} pred={p}")
                opts.add(vc)
            if v != mex(opts) or v != claim:
                bad(f"KERNEL X={X} z={z}: v={v} mex={mex(opts)} claim={claim}")
            cnt += 1
print(f"KERNEL done: {cnt} cells")

# ---------- X-checks ----------

print("== X1: BMK m=5 slice agreement ((5,1^k) on bound-4 = BMK diagonal) ==")
for k in range(1, 8):
    X = (5,) + (1,) * k
    s = 5 + k
    for z in (0, 1, 2, 3):
        d = s - 6 + z
        if d < 1:
            continue
        # BMK: spike at z = m-2k = 5-2k; prefix z < 5-2k: 1^sig; suffix: sig
        bmk = 2 if z == 5 - 2 * k else ((1 ^ (s % 2)) if z < 5 - 2 * k else (s % 2))
        if H(s + d, X, z) != bmk or mw4_claim(X, z) != bmk:
            bad(f"X1 BMK X={X} z={z}: engine={H(s+d,X,z)} bmk={bmk} mw4={mw4_claim(X,z)}")
print("X1 done")

print("== X2: published-cell agreement (MW3(2) B-children = MW4(3) cells; census cells) ==")
checks = [
    (H(11, (2, 2, 2, 1), 3), 2, "E3(1)@z=3 = 2"),
    (H(10, (2, 2, 2, 1), 2), 0, "E3(1)@z=2 = 1^sig = 0"),
    (H(9, (2, 2, 2, 1), 1), 0, "E3(1)@z=1 = 1^sig = 0"),
    (H(8, (2, 2, 2, 1), 0), 0, "E3(1)@z=0 = 1^sig = 0"),
    (H(7, (3, 2, 1), 1), 2, "T32(1)@z=1 = 2"),
    (H(8, (3, 2, 1, 1), 0), 0, "T32(2)@z=0 = 1^sig = 0"),
    (H(10, (3, 2, 1, 1), 2), 1, "T32(2)@z=2 = sig = 1"),
    (H(9, (5, 1), 3), 2, "(5,1)@z=3 = 2 (BMK spike)"),
    (H(9, (5, 1, 1), 1), 2, "(5,1,1)@z=1 = 2 (BMK spike)"),
    (H(9, (2, 2, 2), 3), 2, "L3 (2,2,2)@z=3 = 2"),
    (H(7, (4, 2), 1), 2, "L3 (4,2)@z=1 = 2"),
    (H(8, (4, 2), 2), 0, "L3 (4,2)@z=2 = sig = 0"),
]
for got, exp, desc in checks:
    if got != exp:
        bad(f"X2 {desc}: engine={got} expected={exp}")
print("X2 done")

print()
print(f"TOTAL BAD = {BAD}")
print("ALL PASS" if BAD == 0 else "FAILED")
