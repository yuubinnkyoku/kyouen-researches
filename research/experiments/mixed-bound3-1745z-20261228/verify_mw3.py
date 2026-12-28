#!/usr/bin/env python3
"""verify_mw3.py - machine verification for Lemma L2 + Theorem MW3 (bound-3 diagonal).

Engine pin 447f639d. Published results used: AO/K3641, ST/K3643, DS/K3644,
DST/K3646 (+ D7 from PROOF-DST), TW M/R/S-lines + spike (K3654),
MW0/MW1/MW2 (K3657).

New universal claims (PROOF-MW3.md):
  L2 : z=2, X no-1s, d=s-3>=1 -> H = sigma, except H(5,(2,2),2)=2 (TW T(2,0,2))
       and H(5,(4),2)=1 (ST, d=1 in P(2))
  MW3(2): z=2, mixed X, d=s-3>=1 -> H = 2 if X=(2,2,1^k) k>=1 or X=(4,1); else sigma
  MW3(1): z=1, mixed X, d=s-4>=1 -> H = 1 xor sigma if X=(2,2,1^k) k>=1 or X=(4,1); else sigma
  MW3(0): z=0, mixed X, d=s-5>=1 -> H = 1 xor sigma if X=(2,2,1^k) k>=2;
          H = 2 if X=(4,1,1) or X=(3,1^k) k>=3; else sigma

Layer closure (why the induction is well-founded):
  A-child: (Y, z, d), s(Y)=s-1 -> bound-2 layer (MW0/MW1/MW2ii at same z) or AO
  B-child: (X\\1, z+1, d), s'=s-1 -> bound-3 layer at z+1 (smaller s)
  C-child: (X, z-1, d-1) -> bound-3 layer at z-1 (same s, inner z-order 0->1->2)
  z=3 B-children of MW3(2): DST (s>=6) or finite edges (s in {4,5})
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

def isW(X):
    return len(X) >= 2 and X[0] == 2 and X[1:] == (1,) * (len(X) - 1)

def isE2(X):
    return len(X) >= 3 and X[0] == 2 and X[1] == 2 and X[2:] == (1,) * (len(X) - 2)

def isT31(X):
    return len(X) >= 2 and X[0] == 3 and X[1:] == (1,) * (len(X) - 1)

def children(R, X, z):
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
            yield (H(R - 1, Y, z), (R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            yield (H(R - 1, Y, z + 1), (R - 1, Y, z + 1))
    if z >= 1:
        yield (1 ^ H(R - 1, X, z - 1), (R - 1, X, z - 1))

def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

# ---------- published-law classifiers (the hand proof's predictions) ----------

def ao_claim(X, d, z):
    """K3641 all-ones closed form, main domain d >= 1. X = (1^k)."""
    k = len(X)
    assert d >= 1 and allones(X)
    if z == 0:
        return (k % 2) ^ (1 if (d % 4 == (k + 1) % 4 and d <= k - 3) else 0)
    if z % 2 == 1:
        return (k % 2) ^ (1 if (d % 4 == (k + 3 - z) % 4 and d <= k - 1 - z) else 0)
    if d == k - z + 1:
        return 2
    return (k % 2) ^ (1 if (d % 4 == (k + 1 + z) % 4 and d <= k - 3 - z) else 0)

def mw0_claim(X):
    """K3657 MW0: z=0, mixed, d=s-4>=1."""
    if isW(X) and len(X) >= 4:
        return 1 ^ sig(X)
    return sig(X)

def mw1_claim(X):
    """K3657 MW1: z=1, mixed, d=s-3>=1."""
    if (isW(X) and len(X) >= 3) or X == (3, 1):
        return 2
    return sig(X)

def mw2_claim(X, d):
    """K3657 MW2: z=2, token>=2, d in {s-2,s-1}, d>=1."""
    if X == (2,) and d == 1:
        return 2
    if X == (3,) and d == 1:
        return 0
    return sig(X)

def l2_claim(X, d):
    """NEW Lemma L2: z=2, no-1s, d=s-3>=1."""
    if X == (2, 2) and d == 1:
        return 2
    if X == (4,) and d == 1:
        return 1
    return sig(X)

def mw3_claim(X, z):
    """NEW Theorem MW3: mixed X, d=s-5+z>=1."""
    if z == 2:
        return 2 if (isE2(X) or X == (4, 1)) else sig(X)
    if z == 1:
        return (1 ^ sig(X)) if (isE2(X) or X == (4, 1)) else sig(X)
    # z == 0
    if isE2(X) and len(X) >= 4:
        return 1 ^ sig(X)
    if X == (4, 1, 1) or (isT31(X) and len(X) >= 4):
        return 2
    return sig(X)

# finite cells cited in the proof (d=0 or z=3 edges outside all law domains)
EDGES = {
    (6, (3, 1), 3): 0,      # MW3(2) s=5 B-child (T31(2))
    (6, (2, 1, 1), 3): 0,   # MW3(2) s=5 B-child (W(3))
    (4, (3,), 3): 1,        # MW3(2) s=4 B-child (T31(1))
    (4, (2, 1), 3): 1,      # MW3(2) s=4 B-child (W(2))
    (6, (4,), 3): 1,        # MW3(2) s=5 B-child (F41)
    (6, (2, 2), 3): 0,      # MW3(2) s=5 B-child (E2(1))
    (4, (3, 1), 1): 0,      # MW3(2) s=4 C-child at d=0 (T31(1))
    (4, (2, 1, 1), 1): 0,   # MW3(2) s=4 C-child at d=0 (W(2))
    (5, (4, 1), 0): 0,      # MW3(1) s=5 C-child at d=0 (F41)
    (5, (2, 2, 1), 0): 0,    # MW3(1) s=5 C-child at d=0 (E2(1))
    (5, (3, 1, 1), 0): 2,    # MW3(1) s=5 C-child at d=0 (T31(2)); GM M=3 spike
    (5, (2, 1, 1, 1), 0): 1,  # MW3(1) s=5 C-child at d=0 (W(3))
    (4, (2, 2), 1): 1,      # L2 s=4 C-child at d=0
    (4, (4,), 1): 1,        # L2 s=4 C-child at d=0
    (5, (2, 2), 2): 2,      # L2 exception = TW T(2,0,2) spike
    (5, (4,), 2): 1,        # L2 exception = ST d=1 in P(2)
    (5, (3, 1), 1): 2,      # MW1 (3,1) spike (A-child of F41 at MW3(1))
}

# ---------- L0: dependency spot checks ----------
print("== L0: AO closed form on all cells used by the kernels (z<=3, d>=1, k<=18) ==")
cnt = 0
for k in range(1, 19):
    for z in range(0, 4):
        for d in range(1, 20):
            X = (1,) * k
            if k + d < 1:
                continue
            v = H(k + d, X, z)
            c = ao_claim(X, d, z)
            cnt += 1
            if v != c:
                bad(f"AO k={k} z={z} d={d}: engine={v} claim={c}")
print(f"L0 AO done: {cnt} cells")

print("== L0b: TW line cells for the E2 family cross-check (k<=25) ==")
for k in range(0, 26):
    X = (2, 2) + (1,) * k
    s = sum(X)
    for w in (0, 1, 2):
        R = 6 + 2 * k + w - 3
        v = H(R, X, w)
        # TW: w < z_fam=2 -> 1^(k mod 2); w = 2 -> 2
        c = 2 if w == 2 else 1 ^ (k % 2)
        if v != c:
            bad(f"TW T(2,{k},{w}): engine={v} claim={c}")
        # MW3 agreement where in domain (mixed: k>=1, and d = k+w-1 >= 1)
        d = R - s
        if d >= 1 and k >= 1:
            if v != mw3_claim(X, w):
                bad(f"MW3/TW disagree: X=(2,2,1^{k}) w={w} engine={v} mw3={mw3_claim(X, w)}")
print("L0b done")

# ---------- L2 ----------
print("== L2: z=2, no-1s, d=s-3>=1: sigma except (2,2)@d=1 -> 2, (4)@d=1 -> 1 ==")
cnt = 0
for s in range(4, 17):
    for X in partitions(s):
        if 1 in X:
            continue
        d = s - 3
        if d < 1:
            continue
        v = H(s + d, X, 2)
        cnt += 1
        if v != l2_claim(X, d):
            bad(f"L2 violated: X={X} d={d} v={v} claim={l2_claim(X, d)}")
print(f"L2 statement done: {cnt} cells")

print("== L2 KERNEL: option-level ==")
cnt = 0
for s in range(4, 15):
    for X in partitions(s):
        if 1 in X:
            continue
        d = s - 3
        if d < 1:
            continue
        R = s + d
        v = H(R, X, 2)
        opts = list(children(R, X, 2))
        cnt += 1
        pred = set()
        for val, (Rc, Y, zc) in opts:
            sc = sum(Y)
            dc = Rc - sc
            if zc == 2:  # A-child -> MW2(ii) at d = s(Y)-2 (Y has token>=2 or is mixed)
                p = mw2_claim(Y, dc)
                if val != p:
                    bad(f"L2 A-child X={X}: engine={val} pred={p}")
                pred.add(val)
            elif zc == 1:  # C-child (z=1, d-1 = s-4)
                if s >= 5:
                    p = sig(X)  # D7: z=1, no-1s, s>=5, d in {s-4,s-3}
                    if val != 1 ^ p:
                        bad(f"L2 C-option X={X}: engine={val} pred={1 ^ p}")
                    pred.add(1 ^ p)
                else:  # s=4: X in {(2,2),(4)}: d=0 edge
                    p = EDGES[(Rc, X, 1)]
                    if val != 1 ^ p:
                        bad(f"L2 C-option edge X={X}: engine={val} pred={1 ^ p}")
                    pred.add(1 ^ p)
            else:
                bad(f"L2 unexpected child X={X} zc={zc}")
        if v != mex(pred) or v != l2_claim(X, d):
            bad(f"L2 kernel X={X}: v={v} mex={mex(pred)} claim={l2_claim(X, d)}")
print(f"L2 KERNEL done: {cnt} cells")

# ---------- MW3 statements ----------
print("== MW3 statements: mixed X, d=s-5+z>=1, z in {0,1,2}, s<=16 ==")
cnt = 0
for z in (0, 1, 2):
    for s in range(4, 17):
        for X in partitions(s):
            if not mixed(X):
                continue
            d = s - 5 + z
            if d < 1:
                continue
            v = H(s + d, X, z)
            cnt += 1
            if v != mw3_claim(X, z):
                bad(f"MW3({z}) violated: X={X} d={d} v={v} claim={mw3_claim(X, z)}")
print(f"MW3 statements done: {cnt} cells")

# ---------- MW3 KERNEL ----------
print("== MW3 KERNEL: option-level verification of the hand proof ==")
cnt = 0
for z in (0, 1, 2):
    for s in range(4, 15):
        for X in partitions(s):
            if not mixed(X):
                continue
            d = s - 5 + z
            if d < 1:
                continue
            R = s + d
            v = H(R, X, z)
            opts = list(children(R, X, z))
            cnt += 1
            pred = set()
            for val, (Rc, Y, zc) in opts:
                sc = sum(Y)
                dc = Rc - sc
                if zc == z:  # A-child: bound-2 layer at same z, or AO
                    if allones(Y):
                        p = ao_claim(Y, dc, z)
                    elif z == 0:
                        p = mw0_claim(Y)  # child d = s(Y)-4
                    elif z == 1:
                        p = mw1_claim(Y)  # child d = s(Y)-3
                    else:
                        p = mw2_claim(Y, dc)  # child d = s(Y)-2
                    if val != p:
                        bad(f"MW3({z}) A-child X={X}: engine={val} pred={p}")
                    pred.add(val)
                elif zc == z + 1:  # B-child: bound-3 at z+1, smaller s
                    if z == 0:
                        p = mw3_claim(Y, 1) if mixed(Y) else sig(Y)  # D7 (s(Y)>=5)
                        if not mixed(Y) and sc < 5:
                            bad(f"MW3(0) B-child D7 domain X={X} Y={Y}")
                    elif z == 1:
                        p = mw3_claim(Y, 2) if mixed(Y) else l2_claim(Y, dc)
                    else:  # z == 2: child at z=3
                        if s >= 6:
                            p = sig(Y)  # DST: d >= max(1, s(Y)-2, 3)
                        else:
                            p = EDGES[(Rc, Y, 3)]
                    if val != p:
                        bad(f"MW3({z}) B-child X={X}: engine={val} pred={p}")
                    pred.add(val)
                else:  # C-child: bound-3 at z-1, same s
                    if dc >= 1:
                        p = mw3_claim(X, z - 1)
                    else:
                        p = EDGES[(Rc, X, z - 1)]
                    if val != 1 ^ p:
                        bad(f"MW3({z}) C-option X={X}: engine={val} pred={1 ^ p}")
                    pred.add(1 ^ p)
            if v != mex(pred) or v != mw3_claim(X, z):
                bad(f"MW3({z}) kernel X={X}: v={v} mex={mex(pred)} claim={mw3_claim(X, z)}")
print(f"MW3 KERNEL done: {cnt} cells")

# ---------- EDGES ----------
print("== EDGES: finite cells cited in PROOF-MW3.md ==")
for (R, X, z), exp in sorted(EDGES.items()):
    got = H(R, X, z)
    if got != exp:
        bad(f"edge ({R},{X},{z}): engine={got} expected={exp}")
print(f"EDGES done: {len(EDGES)} cells")

# ---------- GM cross-check (observation-level consistency, not a new claim) ----------
print("== GM cross-check: (3,1^k)@(z=0, d=s-5) = 2 for k>=3 (GM K3656 spike d*=s-5) ==")
for k in range(3, 20):
    X = (3,) + (1,) * k
    s = sum(X)
    d = s - 5
    v = H(s + d, X, 0)
    if v != 2:
        bad(f"GM cross-check k={k}: v={v} != 2")
print("GM cross-check done (k=3..19)")

print()
print(f"TOTAL BAD = {BAD}")
print("ALL PASS" if BAD == 0 else "FAILED")
