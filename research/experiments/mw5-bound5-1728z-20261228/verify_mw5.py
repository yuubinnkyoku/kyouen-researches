#!/usr/bin/env python3
"""verify_mw5.py - machine verification for Lemma L4 + Theorem MW5 (bound-5 diagonal).

Engine pin 447f639d (file sha256 952fcdae..., 1042 bytes). Published results used:
AO/K3641 (main+overstocked), ST/K3643 (main+overstocked), DST/K3646, MW0-MW2/K3657,
L2/MW3/K3659, L3/MW4/K3668 (A-child layer), BMK/K3661 (m=6 slice cross-check),
GU/K3658 (Sigma'=4 C-diagonal slice cross-check).

New universal claims (PROOF-MW5.md), d = s-7+z >= 1, z in {0,1,2,3,4}, sig = s mod 2:
  L4 (no-1s multi-token X):
       X=(2,2,2,2): z=4 -> 2, z in 0..3 -> 1^sig
       X=(3,3): z=2 -> 2, else sig (z>=2 in domain)
       X=(3,2,2) / (5,2): z=1 -> 1^sig, z=2 -> 2, z in {3,4} -> sig
       X=(2,2): z=4 -> 2 (only domain cell)
       else sig
  MW5 (mixed X):
       E4(k)=(2,2,2,2,1^k) k>=1: z=4 -> 2, z in 0..3 -> 1^sig
       (6,1): z=4 -> 2, z in 1..3 -> 1^sig
       A(k)=(3,2,2,1^k) k>=1, B(k)=(3,3,1^k) k>=1, (6,1,1):
            z in {0,1} -> 1^sig, z=2 -> 2, z in {3,4} -> sig
       Q(k)=(4,2,1,1^k) k>=1, (6,1,1,1), (5,2,1): z=0 -> 2, else sig
       sporadics: (4,1,1)@z=2 -> 2, (2,1,1,1,1)@z=2 -> 2,
                  (3,1)@z=4 -> 2, (2,1,1)@z=4 -> 2
       else sig

Layer closure (well-foundedness):
  outer strong induction on s; inner z order 0->4 with L4(z) before MW5(z).
  A-child (Y,z,d), s(Y)=s-1 -> bound-4 diagonal at z:
      z<=3 -> MW4(z)/L3(z) (K3668); z=4 -> DST (s(Y)>=6) or finite edge (s(Y)<=5);
      all-ones -> AO, single -> ST.
  B-child (X\\1,z+1,d), s'=s-1 -> bound-5 at z+1:
      z+1<=4 -> MW5(z+1)/L4(z+1) at s-1 (outer); z+1=5 -> DST (s'>=7) or edge;
      single -> ST, all-ones -> AO.
  C-child (X,z-1,d-1) -> bound-5 at z-1 (same s, inner); d-1=0 -> finite edge.
  All edge cells live at s <= 7 (57 cells, EDGES); s >= 8 never touches one.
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

def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

# ---------- family predicates ----------

def isE4(X):
    return len(X) >= 5 and X[0] == 2 and X[1] == 2 and X[2] == 2 and X[3] == 2 \
        and X[4:] == (1,) * (len(X) - 4)

def isA(X):
    return len(X) >= 4 and X[0] == 3 and X[1] == 2 and X[2] == 2 \
        and X[3:] == (1,) * (len(X) - 3)

def isB(X):
    return len(X) >= 3 and X[0] == 3 and X[1] == 3 \
        and X[2:] == (1,) * (len(X) - 2)

def isQ(X):
    return len(X) >= 4 and X[0] == 4 and X[1] == 2 and X[2] == 1 \
        and X[3:] == (1,) * (len(X) - 3)

# ---------- published-law classifiers (K3641/K3643/K3668, verbatim) ----------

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

def isE3(X):
    return len(X) >= 4 and X[0] == 2 and X[1] == 2 and X[2] == 2 \
        and X[3:] == (1,) * (len(X) - 3)

def isT32(X):
    return len(X) >= 3 and X[0] == 3 and X[1] == 2 \
        and X[2:] == (1,) * (len(X) - 2)

def mw4_claim(X, z):
    """K3668 MW4: mixed X, d=s-6+z>=1, z in {0,1,2,3}."""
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
    """K3668 L3: no-1s multi-token X, d=s-6+z>=1, z in {0,1,2,3}."""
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

# ---------- NEW claims ----------

def mw5_claim(X, z):
    """NEW Theorem MW5: mixed X, d=s-7+z>=1, z in {0,1,2,3,4}."""
    g = sig(X)
    if isE4(X) or X == (6, 1):
        return 2 if z == 4 else (1 ^ g)
    if isA(X) or isB(X) or X == (6, 1, 1):
        return 2 if z == 2 else ((1 ^ g) if z <= 1 else g)
    if isQ(X) or X == (6, 1, 1, 1) or X == (5, 2, 1):
        return 2 if z == 0 else g
    if X == (4, 1, 1) or X == (2, 1, 1, 1, 1):
        return 2 if z == 2 else g
    if (X == (3, 1) or X == (2, 1, 1)) and z == 4:
        return 2
    return g

def l4_claim(X, z):
    """NEW Lemma L4: no-1s multi-token X, d=s-7+z>=1, z in {0,1,2,3,4}."""
    g = sig(X)
    if X == (2, 2, 2, 2):
        return 2 if z == 4 else (1 ^ g)
    if X == (3, 3):
        return 2 if z == 2 else g
    if X == (3, 2, 2) or X == (5, 2):
        if z == 2:
            return 2
        return (1 ^ g) if z == 1 else g
    if X == (2, 2) and z == 4:
        return 2
    return g

# ---------- finite edge cells (direct engine computation; proof cites them as tables) ----------

EDGES = {
    # d=0 C-children (z=1, s=7)
    (7, (2, 1, 1, 1, 1, 1), 0): 2, (7, (2, 2, 1, 1, 1), 0): 1,
    (7, (2, 2, 2, 1), 0): 1, (7, (3, 1, 1, 1, 1), 0): 1,
    (7, (3, 2, 1, 1), 0): 1, (7, (3, 2, 2), 0): 0,
    (7, (3, 3, 1), 0): 0, (7, (4, 1, 1, 1), 0): 2,
    (7, (4, 2, 1), 0): 2, (7, (4, 3), 0): 2,
    (7, (5, 1, 1), 0): 1, (7, (5, 2), 0): 0, (7, (6, 1), 0): 0,
    # d=0 C-children (z=2, s=6)
    (6, (2, 1, 1, 1, 1), 1): 1, (6, (2, 2, 1, 1), 1): 0,
    (6, (2, 2, 2), 1): 0, (6, (3, 1, 1, 1), 1): 0,
    (6, (3, 2, 1), 1): 0, (6, (3, 3), 1): 1,
    (6, (4, 1, 1), 1): 1, (6, (4, 2), 1): 0, (6, (5, 1), 1): 0,
    # d=0 C-children (z=3, s=5)
    (5, (2, 1, 1, 1), 2): 2, (5, (2, 2, 1), 2): 2,
    (5, (3, 1, 1), 2): 2, (5, (3, 2), 2): 1, (5, (4, 1), 2): 2,
    # d=0 C-children (z=4, s=4)
    (4, (2, 1, 1), 3): 1, (4, (2, 2), 3): 1, (4, (3, 1), 3): 1,
    # z=4 A-children with s(Y) <= 5 (outside DST)
    (4, (2, 1), 4): 1,
    (6, (2, 1, 1), 4): 0, (6, (2, 2), 4): 0, (6, (3, 1), 4): 0,
    (8, (2, 1, 1, 1), 4): 1, (8, (2, 2, 1), 4): 1, (8, (3, 1, 1), 4): 1,
    (8, (3, 2), 4): 1, (8, (4, 1), 4): 1,
    # z=5 B-children with s' <= 6 (outside DST)
    (4, (2, 1), 5): 1,
    (6, (2, 1, 1), 5): 0, (6, (2, 2), 5): 0, (6, (3, 1), 5): 0,
    (8, (2, 1, 1, 1), 5): 1, (8, (2, 2, 1), 5): 1, (8, (3, 1, 1), 5): 1,
    (8, (3, 2), 5): 1, (8, (4, 1), 5): 1,
    (10, (2, 1, 1, 1, 1), 5): 0, (10, (2, 2, 1, 1), 5): 0, (10, (2, 2, 2), 5): 0,
    (10, (3, 1, 1, 1), 5): 0, (10, (3, 2, 1), 5): 0, (10, (3, 3), 5): 0,
    (10, (4, 1, 1), 5): 0, (10, (4, 2), 5): 0, (10, (5, 1), 5): 0,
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
    if d == s - 6 + z:  # bound-4 diagonal
        if z <= 3:
            return mw4_claim(W, z) if mixed(W) else l3_claim(W, z)
        # z == 4: DST if s >= 6, else edge
        if s >= 6:
            return sig(W)
        return EDGES[(s + d, W, z)]
    if d == s - 7 + z:  # bound-5 diagonal
        if z <= 4:
            return mw5_claim(W, z) if mixed(W) else l4_claim(W, z)
        # z == 5: DST if s >= 7, else edge
        if s >= 7:
            return sig(W)
        return EDGES[(s + d, W, z)]
    raise AssertionError(f"unexpected child cell W={W} z={z} d={d}")

# ---------- L0: published-dependency spot checks ----------

print("== L0: MW4/L3 classifiers vs engine (s in [4,17], z in {0,1,2,3}) ==")
cnt = 0
for s in range(4, 18):
    for X in partitions(s):
        if len(X) == 1 or allones(X):
            continue
        if not (mixed(X) or no1s(X)):
            continue
        for z in (0, 1, 2, 3):
            d = s - 6 + z
            if d < 1:
                continue
            v = H(s + d, X, z)
            c = mw4_claim(X, z) if mixed(X) else l3_claim(X, z)
            cnt += 1
            if v != c:
                bad(f"L0 X={X} z={z}: engine={v} claim={c}")
print(f"L0 done: {cnt} cells")

print("== L0b: DST spot checks (z in {3,4,5}, d = s-2, all X) ==")
cnt = 0
for s in range(3, 15):
    for X in partitions(s):
        for z in (3, 4, 5):
            d = s - 2
            if d < 1:
                continue
            if d < max(1, s - 2, z):
                continue
            cnt += 1
            if H(s + d, X, z) != sig(X):
                bad(f"L0b DST X={X} z={z}: engine={H(s+d,X,z)} claim={sig(X)}")
print(f"L0b done: {cnt} cells")

print("== L0c: EDGES vs engine ==")
for (R, X, z), v in EDGES.items():
    if H(R, X, z) != v:
        bad(f"L0c EDGES ({R},{X},{z}): engine={H(R,X,z)} table={v}")
print(f"L0c done: {len(EDGES)} cells")

# ---------- NEW statement checks ----------

print("== MW5 statement: mixed X, s in [4,17], z in {0..4} ==")
cnt = 0
for s in range(4, 18):
    for X in partitions(s):
        if not mixed(X):
            continue
        for z in range(5):
            d = s - 7 + z
            if d < 1:
                continue
            v = H(s + d, X, z)
            c = mw5_claim(X, z)
            cnt += 1
            if v != c:
                bad(f"MW5 X={X} z={z}: engine={v} claim={c}")
print(f"MW5 statement done: {cnt} cells")

print("== L4 statement: no-1s multi-token X, s in [4,17], z in {0..4} ==")
cnt = 0
for s in range(4, 18):
    for X in partitions(s):
        if not no1s(X) or len(X) == 1:
            continue
        for z in range(5):
            d = s - 7 + z
            if d < 1:
                continue
            v = H(s + d, X, z)
            c = l4_claim(X, z)
            cnt += 1
            if v != c:
                bad(f"L4 X={X} z={z}: engine={v} claim={c}")
print(f"L4 statement done: {cnt} cells")

# ---------- KERNEL: option-level audit of the hand proof ----------

print("== KERNEL: MW5+L4 cells s in [4,12], z in {0..4} ==")
cnt = 0
for s in range(4, 13):
    for X in partitions(s):
        if len(X) == 1 or allones(X):
            continue
        if not (mixed(X) or no1s(X)):
            continue
        for z in range(5):
            d = s - 7 + z
            if d < 1:
                continue
            R = s + d
            v = H(R, X, z)
            claim = mw5_claim(X, z) if mixed(X) else l4_claim(X, z)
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

print("== X1: GU (K3658) Sigma'=4 C-diagonal slice agreement ==")
# bound-5 = C-diagonal iff s-n = 4. GU: w* = sum_{t>=2}(t-1)a_t - 2(M-2), M = max,
# value = 2 if z == w*, 1^sig if z < w*, sig if z > w*.
cnt = 0
for s in range(4, 18):
    for X in partitions(s):
        n = len(X)
        if s - n != 4:
            continue
        if n == 1 or allones(X):
            continue
        M = max(X)
        wstar = sum((t - 1) for t in X if t >= 2) - 2 * (M - 2)
        for z in range(5):
            d = s - 7 + z
            if d < 1:
                continue
            gu = 2 if z == wstar else ((1 ^ sig(X)) if z < wstar else sig(X))
            v = H(s + d, X, z)
            c = mw5_claim(X, z) if mixed(X) else l4_claim(X, z)
            cnt += 1
            if v != gu or v != c:
                bad(f"X1 GU X={X} z={z}: engine={v} gu={gu} claim={c}")
print(f"X1 done: {cnt} cells")

print("== X2: BMK (K3661) m=6 slice agreement ==")
for k in range(1, 6):
    X = (6,) + (1,) * k
    s = 6 + k
    for z in range(5):
        d = s - 7 + z
        if d < 1:
            continue
        # BMK: spike at z = m-2k = 6-2k; prefix z < spike: 1^sig; suffix: sig
        spike = 6 - 2 * k
        bmk = 2 if z == spike else ((1 ^ (s % 2)) if z < spike else (s % 2))
        if H(s + d, X, z) != bmk or mw5_claim(X, z) != bmk:
            bad(f"X2 BMK X={X} z={z}: engine={H(s+d,X,z)} bmk={bmk} claim={mw5_claim(X,z)}")
print("X2 done")

print("== X3: SL1'/SL2' slice checks (AO/ST child slices on bound-5) ==")
cnt = 0
for k in range(0, 26):
    for z in range(5):
        d = k + z - 4
        if d < 1:
            continue
        X = (2,) + (1,) * k
        if ao_claim((1,) * (k + 1), d, z) != 1 ^ sig(X):
            bad(f"X3 SL1' k={k} z={z}")
        cnt += 1
for m in range(2, 26):
    for z in range(5):
        d = m + z - 6
        if d < 1:
            continue
        X = (m, 1)
        v = st_claim(m, d, z + 1)
        cnt += 1
        # deviations allowed exactly at (4,1)@z=3 (survival, st=2) and F61=(6,1)
        if X == (4, 1) and z == 3:
            if v != 2:
                bad(f"X3 SL2' (4,1)@z=3: st={v} want=2")
        elif X == (6, 1):
            pass  # F61 exception family, own analysis
        elif v != 1 ^ sig(X):
            bad(f"X3 SL2' m={m} z={z}: st={v} want={1^sig(X)}")
print(f"X3 done: {cnt} cells")

print("== X4: TT observation ((m,2,1^j) sandwich on its own diagonal c=j) ==")
# census-level observation recorded in PROOF-MW5.md section 7 (NOT a proof):
# on the diagonal d-z = j, X=(m,2,1^j) has spike z* = m-3-2j (2 at z=z*,
# 1^sig before, sig after; z* < 0 means all-suffix). Band: m in [2,14], j in [0,5].
cnt = 0
for m in range(2, 15):
    for j in range(6):
        X = tuple(sorted((m, 2) + (1,) * j, reverse=True))
        s = sum(X)
        zstar = m - 3 - 2 * j
        for z in range(9):
            d = j + z  # TT diagonal c = d-z = j
            if d < 1:
                continue
            tt = 2 if z == zstar else ((1 ^ sig(X)) if z < zstar else sig(X))
            v = H(s + d, X, z)
            cnt += 1
            if v != tt:
                bad(f"X4 TT X={X} z={z}: engine={v} tt={tt}")
print(f"X4 done: {cnt} cells (observation band, not a proof)")

print()
print(f"TOTAL BAD = {BAD}")
print("ALL PASS" if BAD == 0 else "FAILED")
