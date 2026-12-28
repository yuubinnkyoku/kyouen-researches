#!/usr/bin/env python3
"""verify_j3class.py - Theorem J3C verifier: complete classification of
all-AB-2 cells inside the J=3 slice (own C-diagonal).

Theorem J3C (corollary of GM K3656 + GU K3658 + INV K3660):
  For cells (R, X, z) on their own C-diagonal (J = z - d + n = 3, i.e.
  d = n - 3 + z >= 1), all-AB-2 (every existing A/B child has value 2)
  holds exactly for
    (i)  max token M >= 2 with a_M >= 2 and
         Sigma'(X) = 2M + z - 3        [family (M^a_M, Y, 1^j), Y ⊂ [2,M-1]]
    (ii) X = (1^k), z = 1, k >= 3      [pure stock; B-child is the GU spike]
  In particular the z=0 part of the J=3 slice contains NO all-AB-2 cell.

Checks:
  P1  engine all-AB-2  <=>  classification, exhaustive over the J=3 line
      (z=0..4, s<=16; z=1 additionally s<=20).
  P2  GU-predictor (children valued by the GU closed form only) <=> engine
      over the same cells (independent re-verification of GM/GU on every
      child encountered + the spike<=>value-2 equivalence).
  P3  spike-coordinate algebra on family cells (z=1..6, s<=18):
      A-children w* == z, B-child w* == z+1, children on own C-diagonal.
  P4  INV: every child of an enumerated J=3 cell has J == 3.
  P5  census cross-checks: z=1 s<=14 d<=12 -> exactly 42 hits (12 stock +
      30 (a,a,1^j)); z=1 s in [15,20] -> exactly 48 hits (42 mixed + 6
      stock), matching the o2census-ext census; z=2/3/4 zcensus box
      (s<=13, d<=11): every J=3 hit is a family cell and vice versa.
  P6  TAMPER: 4 altered claims must produce mismatches.
"""
import sys
from functools import lru_cache
sys.setrecursionlimit(1000000)
from engine import H, partitions

BAD = 0

def nOf(X): return len(X)
def sOf(X): return sum(X)
def sig(X): return sum(X) % 2
def Sp(X): return sum(t - 1 for t in X if t >= 2)
def MOf(X): return max(X)

def wstar(X):
    # GU: w* = Sigma_{t>=2}(t-1)a_t - 2(M-2); M=1 gives 0 + 2 = 2.
    return Sp(X) - 2 * (MOf(X) - 2)

def gu_val(X, w):
    # GU closed form for the C-diagonal cell (R(a,w), X, w), R >= 0.
    if len(X) == 0:
        return 0            # empty composition: H(R,(),z) = 0 for all R >= 0
    if X == (2,) and w == 0:
        return 0            # GM exception T_(2,)(0) = 0
    if X == (3,) and w == 0:
        return 1            # GM exception T_(3,)(0) = 1
    ws = wstar(X)
    if w < ws:
        return 1 ^ sig(X)
    if w == ws:
        return 2
    return sig(X)

def ab_children(X, z):
    # distinct A/B moves: (kind, Y, z_child); child R = parent R - 1.
    out = []
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i + 1:], reverse=True))
            out.append(('A', Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i + 1:], reverse=True))
            out.append(('B', Y, z + 1))
    return out

def is_all_ab2(R, X, z):
    ch = ab_children(X, z)
    if not ch:
        return False
    return all(H(R - 1, Y, zc) == 2 for (_, Y, zc) in ch)

def j3c_member(X, z):
    # classification predicate (theorem statement)
    if len(X) == 0:
        return False
    if MOf(X) == 1:
        return z == 1 and nOf(X) >= 3
    M = MOf(X)
    if X.count(M) < 2:
        return False
    return Sp(X) == 2 * M + z - 3

def predict_gu(X, z):
    # all children valued 2 by GU closed form alone
    return all(gu_val(Y, zc) == 2 for (_, Y, zc) in ab_children(X, z))

def J(z, d, n):
    return z - d + n

def on_own_cdiag(R, X, z):
    # R == sum((t+1)a_t) + z - 3  <=>  d - z == n - 3
    return R == sum((t + 1) for t in X) + z - 3

print("verify_j3class.py - Theorem J3C (J=3 slice all-AB-2 classification)")

# ---------- P1 + P2 + P4 ----------
p1_cells = 0
p1_hits = 0
p1_bad = 0
p2_bad = 0
p4_bad = 0
p2_gu_child_checks = 0
p2_gu_child_bad = 0
hit_list = []
for z in (0, 1, 2, 3, 4):
    smax = 20 if z == 1 else 16
    for s in range(1, smax + 1):
        for X in partitions(s):
            n = nOf(X)
            d = n - 3 + z
            if d < 1:
                continue
            R = s + d
            p1_cells += 1
            # P4: INV + own-C-diagonal placement of children
            for (kind, Y, zc) in ab_children(X, z):
                Rc = R - 1
                dc = Rc - sOf(Y)
                if J(zc, dc, nOf(Y)) != 3:
                    p4_bad += 1
                if not on_own_cdiag(Rc, Y, zc):
                    p4_bad += 1
                # P2 side check: GU closed form vs engine on the child
                p2_gu_child_checks += 1
                if gu_val(Y, zc) != H(Rc, Y, zc):
                    p2_gu_child_bad += 1
            eng = is_all_ab2(R, X, z)
            mem = j3c_member(X, z)
            if eng != mem:
                p1_bad += 1
                if p1_bad <= 10:
                    print(f"  P1 BAD: z={z} X={X} d={d} engine={eng} member={mem}")
            if eng:
                p1_hits += 1
                hit_list.append((z, X, d, R))
            # P2: GU-predictor vs engine
            if predict_gu(X, z) != eng:
                p2_bad += 1
                if p2_bad <= 10:
                    print(f"  P2 BAD: z={z} X={X} d={d} gu_pred={predict_gu(X, z)} engine={eng}")
print(f"P1 classification vs engine: cells={p1_cells} hits={p1_hits} BAD={p1_bad}")
print(f"P2 GU-predictor vs engine:   BAD={p2_bad} (GU child spot-checks: {p2_gu_child_checks} cells, BAD={p2_gu_child_bad})")
print(f"P4 INV + child C-diagonal placement: BAD={p4_bad}")
BAD += p1_bad + p2_bad + p4_bad + p2_gu_child_bad

# ---------- P3 spike algebra on family cells ----------
p3_cells = 0
p3_bad = 0
for z in range(1, 7):
    for s in range(1, 19):
        for X in partitions(s):
            if not j3c_member(X, z):
                continue
            n = nOf(X)
            d = n - 3 + z
            if d < 1:
                continue
            R = s + d
            p3_cells += 1
            if not is_all_ab2(R, X, z):
                p3_bad += 1
                print(f"  P3 BAD (family not all-AB-2): z={z} X={X} d={d}")
            for (kind, Y, zc) in ab_children(X, z):
                if kind == 'A':
                    if zc != z or wstar(Y) != z:
                        p3_bad += 1
                        print(f"  P3 BAD (A spike coord): z={z} X={X} child Y={Y} w*={wstar(Y)}")
                else:
                    if zc != z + 1 or wstar(Y) != z + 1:
                        p3_bad += 1
                        print(f"  P3 BAD (B spike coord): z={z} X={X} child Y={Y} w*={wstar(Y)}")
                if gu_val(Y, zc) != 2 or H(R - 1, Y, zc) != 2:
                    p3_bad += 1
                    print(f"  P3 BAD (child != 2): z={z} X={X} child Y={Y}")
print(f"P3 family sweep z=1..6 s<=18: cells={p3_cells} BAD={p3_bad}")
BAD += p3_bad

# ---------- P5 census cross-checks ----------
# z=1, s<=14, d<=12 (z1census box): expect exactly 42 J=3 hits
c = 0
for s in range(1, 15):
    for X in partitions(s):
        d = nOf(X) - 2
        if d < 1 or d > 12:
            continue
        if is_all_ab2(s + d, X, 1):
            c += 1
print(f"P5 z=1 s<=14 d<=12 J=3 hits: {c} (expected 42: 12 stock + 30 (a,a,1^j))", "OK" if c == 42 else "BAD")
BAD += (c != 42)

# z=1, s in [15,20] (o2census-ext window): expect exactly 48 hits
c = 0
for s in range(15, 21):
    for X in partitions(s):
        d = nOf(X) - 2
        if d < 1:
            continue
        if is_all_ab2(s + d, X, 1):
            c += 1
print(f"P5 z=1 s=15..20 J=3 hits: {c} (expected 48: 42 mixed (a,a,1^j) + 6 stock)", "OK" if c == 48 else "BAD")
BAD += (c != 48)

# z=2,3,4 zcensus box (s<=13, d<=11): J=3 hits must be exactly family cells
for z in (2, 3, 4):
    c = 0
    b_ex = 0
    bad = 0
    for s in range(1, 14):
        for X in partitions(s):
            d = nOf(X) - 3 + z
            if d < 1 or d > 11:
                continue
            eng = is_all_ab2(s + d, X, z)
            mem = j3c_member(X, z)
            if eng != mem:
                bad += 1
            if eng:
                c += 1
                if any(t == 1 for t in X):
                    b_ex += 1
    print(f"P5 z={z} s<=13 d<=11 (zcensus box): J=3 hits={c} (with B move: {b_ex}, no-B: {c - b_ex}) BAD={bad}")
    BAD += bad

# ---------- P6 tampers ----------
t = 0
# T1: w* off by +1 in the predictor -> must misclassify somewhere
def gu_val_t1(X, w):
    if len(X) == 0:
        return 0
    if X == (2,) and w == 0:
        return 0
    if X == (3,) and w == 0:
        return 1
    ws = wstar(X) + 1
    if w < ws:
        return 1 ^ sig(X)
    if w == ws:
        return 2
    return sig(X)
def predict_t1(X, z):
    return all(gu_val_t1(Y, zc) == 2 for (_, Y, zc) in ab_children(X, z))
mm = 0
for z in (1, 2):
    for s in range(1, 15):
        for X in partitions(s):
            d = nOf(X) - 3 + z
            if d < 1:
                continue
            if predict_t1(X, z) != is_all_ab2(s + d, X, z):
                mm += 1
print(f"P6 T1 (w*+1 tamper): mismatches={mm}", "DETECTED" if mm > 0 else "NOT DETECTED")
t += (mm == 0)

# T2: classification with Sigma' = 2M+z-2 (off-by-one) -> mismatch somewhere
mm = 0
for z in (0, 1, 2):
    for s in range(1, 15):
        for X in partitions(s):
            d = nOf(X) - 3 + z
            if d < 1:
                continue
            M = MOf(X)
            mem2 = (M >= 2 and X.count(M) >= 2 and Sp(X) == 2 * M + z - 2)
            if mem2 != is_all_ab2(s + d, X, z):
                mm += 1
print(f"P6 T2 (Sigma'=2M+z-2 tamper): mismatches={mm}", "DETECTED" if mm > 0 else "NOT DETECTED")
t += (mm == 0)

# T3: drop the a_M>=2 requirement -> mismatch somewhere
mm = 0
for z in (0, 1, 2):
    for s in range(1, 15):
        for X in partitions(s):
            d = nOf(X) - 3 + z
            if d < 1:
                continue
            M = MOf(X)
            mem3 = (M >= 2 and Sp(X) == 2 * M + z - 3) or (M == 1 and z == 1 and nOf(X) >= 3)
            if mem3 != is_all_ab2(s + d, X, z):
                mm += 1
print(f"P6 T3 (a_M>=2 dropped tamper): mismatches={mm}", "DETECTED" if mm > 0 else "NOT DETECTED")
t += (mm == 0)

# T4: allow all-ones at every z -> mismatch somewhere
mm = 0
for z in (0, 2, 3):
    for s in range(1, 15):
        for X in partitions(s):
            d = nOf(X) - 3 + z
            if d < 1:
                continue
            M = MOf(X)
            mem4 = (M >= 2 and X.count(M) >= 2 and Sp(X) == 2 * M + z - 3) or (M == 1 and nOf(X) >= 3)
            if mem4 != is_all_ab2(s + d, X, z):
                mm += 1
print(f"P6 T4 (all-ones any-z tamper): mismatches={mm}", "DETECTED" if mm > 0 else "NOT DETECTED")
t += (mm == 0)
BAD += t

print()
print(f"TOTAL BAD = {BAD}")
print("ALL CHECKS PASSED" if BAD == 0 else "FAILURES PRESENT")
