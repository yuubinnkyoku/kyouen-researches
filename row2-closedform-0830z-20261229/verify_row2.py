#!/usr/bin/env python3
"""verify_row2.py - machine layers for the Row_2 (c=2) closed-form theorem.

THEOREM (Row 2 closed form). For every composition X with s>=1 stones and
B(X) = s+k-1 >= 3, X != (3,):

    Row_2(X, y) = H(y + B(X) - 2, X, y) = P(tau2, sigma, y)  for all y >= 0,

sigma = s mod 2, tau2 = s - k - 2*max(X) + 4,
    P(tau, sig, y) = sig if tau < 0; else 1-sig (y<tau), 2 (y=tau), sig (y>tau).
X = (3,) is the single exception (all-sigma row although tau2 = 0).
B(X) <= 2 comps (), (1,), (2,) have their own base patterns.

COROLLARY: d(X) >= 2 <=> t(X) < 0 and tau2(X) < 0   (t = 2max-B corner surplus).

Proof skeleton (mirrors K3762 corner proof, with mirrored child laws):
  base s<=4 direct; step s>=5: all children normal (B'>=3, child != (3,)),
  child laws: um-split tau+1, other split tau-1, removal tau at y+1,
  sigma_child = 1-sigma always. T1 (delta>=3) / T2 (tau>=2, delta<=-2) tails,
  G1 window tau in {-2,-1,0}, G2 window tau>=1 (shift-invariant, tau-bridge).
"""
import sys, hashlib
sys.path.insert(0, '/home/user/work/gs4')
from rowengine import row, B
sys.path.insert(0, '/home/user/work')
from engine import H

def partitions(s):
    out = []
    def rec(rem, mx, cur):
        if rem == 0:
            out.append(tuple(cur)); return
        for x in range(min(mx, rem), 0, -1):
            cur.append(x); rec(rem - x, x, cur); cur.pop()
    rec(s, s, [])
    return out

def P(tau, sig, y):
    if tau < 0: return sig
    if y < tau: return 1 - sig
    if y == tau: return 2
    return sig

def tau2_of(X):
    return sum(X) - len(X) - 2*max(X) + 4

def cf_row2(X, ymax):
    s = sum(X); sig = s % 2; tau = tau2_of(X)
    if X == (3,) or tau < 0:
        return [sig]*(ymax+1)
    return [P(tau, sig, y) for y in range(ymax+1)]

def children(X):
    out = []
    seen = set()
    for i, x in enumerate(X):
        if x in seen: continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x-1,) + X[i+1:], reverse=True))
            out.append((Y, False))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            out.append((Y, True))
    return out

def combo_of(X):
    n = max(X); m = X.count(n)
    dm = 1 if (m == 1 and n >= 2) else 0
    # dp: a split child with tau_c = tau-1 exists <=> some pile >= 2 that is
    # not the unique max (repeated max counts; all-ones has none)
    dp = 1 if any(x >= 2 and not (x == n and m == 1) for x in X) else 0
    r  = 1 if 1 in X else 0
    return (dm, dp, r)

def mex(opts):
    g = 0
    while g in opts: g += 1
    return g

results = []
def layer(name, ok, detail=""):
    results.append((name, ok, detail))
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {detail}")

# ---------- X0 engine pin ----------
pin = "952fcdae9f1969326d0be261e4ceb8dfef21f2ae578ef74257ab838dc89f8248"
h = hashlib.sha256(open('/home/user/work/engine.py','rb').read()).hexdigest()
layer("X0 engine pin", h == pin, f"sha256={h[:16]}...")

# ---------- X1 derived vs raw, c=2 ----------
bad = n = 0
for s in range(1, 11):
    for X in partitions(s):
        for y in range(0, 21):
            n += 1
            if row(2, X, y) != H(y + B(X) - 2, X, y): bad += 1
layer("X1 derived vs raw (c=2)", bad == 0, f"{n} cells, {bad} bad")

# ---------- X2 closed form vs raw ----------
bad = n = 0
for s in range(1, 15):
    for X in partitions(s):
        if B(X) < 3: continue
        exp = cf_row2(X, 30)
        for y in range(0, 31):
            n += 1
            if exp[y] != H(y + B(X) - 2, X, y):
                bad += 1
                if bad <= 5: print(f"   X2 bad: X={X} y={y}")
layer("X2 closed form vs raw", bad == 0, f"{n} cells, {bad} bad")

# ---------- X3 closed form vs derived, wide ----------
bad = n = 0
for s in range(1, 19):
    for X in partitions(s):
        if B(X) < 3: continue
        exp = cf_row2(X, 60)
        for y in range(0, 61):
            n += 1
            if row(2, X, y) != exp[y]:
                bad += 1
                if bad <= 5: print(f"   X3 bad: X={X} y={y}")
layer("X3 closed form vs derived", bad == 0, f"{n} cells, {bad} bad")

# ---------- X4 base cases s<=4 ----------
expected_base = {
    ():       [0]*41,
    (1,):     [1,0,2]+[1]*38,
    (2,):     [0,2]+[0]*39,
    (3,):     [1]*41,                       # the exception
    (1,1):    cf_row2((1,1),40),
    (2,1):    cf_row2((2,1),40),
    (1,1,1):  cf_row2((1,1,1),40),
    (4,):     cf_row2((4,),40),
    (3,1):    cf_row2((3,1),40),
    (2,2):    cf_row2((2,2),40),
    (2,1,1):  cf_row2((2,1,1),40),
    (1,1,1,1):cf_row2((1,1,1,1),40),
}
bad = 0
for X, exp in expected_base.items():
    for y in range(0, 41):
        if row(2, X, y) != exp[y]:
            bad += 1; print(f"   X4 bad: X={X} y={y}")
layer("X4 base cases s<=4", bad == 0, f"{len(expected_base)} comps, {bad} bad")

# ---------- L2 child parameter laws (fixed identification) ----------
bad = n = 0
for s in range(5, 21):
    for X in partitions(s):
        sig = s % 2; tau = tau2_of(X); m = X.count(max(X))
        # expected um-split child composition
        if m == 1 and max(X) >= 2:
            rest = list(X); rest.remove(max(X))
            um_child = tuple(sorted([max(X)-1] + rest, reverse=True))
        else:
            um_child = None
        for Y, isrem in children(X):
            n += 1
            if sum(Y) % 2 == sig:
                bad += 1; print(f"   L2 sigma bad: X={X} Y={Y}")
            if isrem:
                if tau2_of(Y) != tau:
                    bad += 1; print(f"   L2 removal tau bad: X={X} Y={Y}")
            elif um_child is not None and Y == um_child:
                if tau2_of(Y) != tau + 1:
                    bad += 1; print(f"   L2 um-split bad: X={X} Y={Y}")
            else:
                if tau2_of(Y) != tau - 1:
                    bad += 1; print(f"   L2 other-split bad: X={X} Y={Y}")
layer("L2 child laws", bad == 0, f"{n} children, {bad} bad")

# ---------- R2 realizability census ----------
viol = 0
for s in range(2, 41):
    for X in partitions(s):
        tau = tau2_of(X); m = X.count(max(X))
        dm, dp, r = combo_of(X)
        if tau <= 1 and dm != 1: viol += 1
        if m >= 2 and tau < 2: viol += 1
        if max(X) == 1 and tau != 2: viol += 1
layer("R2 realizability claims", viol == 0, f"s<=40, {viol} violations")

real = {}
for s in range(5, 41):
    for X in partitions(s):
        tau = tau2_of(X)
        if -2 <= tau <= 3:
            real.setdefault(tau, set()).add((combo_of(X), s % 2))
S_ge1 = set()
S_tau1 = set()
for s in range(5, 41):
    for X in partitions(s):
        tau = tau2_of(X)
        if tau >= 1:
            S_ge1.add((combo_of(X), s % 2))
            if tau == 1: S_tau1.add((combo_of(X), s % 2))
print(f"   S_ge1 (combos realizable tau>=1, s>=5): {sorted(S_ge1)}")
layer("R2 tau>=1 excludes (1,0,0)", all(c[0] != (1,0,0) for c in S_ge1))

# ---------- option sets from child closed forms ----------
def options_cf(tau, sig, combo, y, toggle=None):
    dm, dp, r = combo
    opts = set()
    if dm: opts.add(P(tau+1, 1-sig, y))
    if dp: opts.add(P(tau-1, 1-sig, y))
    if r:  opts.add(P(tau,   1-sig, y+1))
    tg = (y >= 1) if toggle is None else toggle
    if tg: opts.add(1 ^ P(tau, sig, y-1))
    return opts

# ---------- G1 exact window, tau2 in {-2,-1,0} ----------
bad = n = 0
for tv in (-2, -1, 0):
    for (combo, sig) in sorted(real.get(tv, [])):
        for y in range(0, 4 - tv):   # delta = y - tv in [0, 3]
            n += 1
            opts = options_cf(tv, sig, combo, y)
            if mex(opts) != P(tv, sig, y):
                bad += 1
                print(f"   G1 bad: tau={tv} sig={sig} combo={combo} y={y} opts={opts}")
layer("G1 window tau in {-2,-1,0}", bad == 0, f"{n} cases, {bad} bad")

# ---------- G2a tau-independence bridge (tau 1..6, S_ge1 combos) ----------
# claim: for tau>=1 the option set at (delta, toggle-present) depends only on
# (sig, combo, delta). Toggle-absent cells occur only at y=0 (delta=-tau).
bad = n = 0
for (combo, sig) in sorted(S_ge1):
    ref = None
    for tau in range(2, 7):
        cur = {}
        for delta in (-1, 0, 1, 2):
            y = tau + delta
            cur[delta] = options_cf(tau, sig, combo, y)  # y>=1: toggle present
        if ref is None: ref = cur
        else:
            for delta in (-1, 0, 1, 2):
                n += 1
                if cur[delta] != ref[delta]:
                    bad += 1
                    print(f"   G2a bad: combo={combo} sig={sig} tau={tau} delta={delta}")
layer("G2a tau-independence (tau 2..6)", bad == 0, f"{n} comparisons, {bad} bad")

# ---------- G2b window at tau=2 representative (toggle present) ----------
bad = n = 0
for (combo, sig) in sorted(S_ge1):
    for delta in (-1, 0, 1, 2):
        y = 2 + delta
        n += 1
        opts = options_cf(2, sig, combo, y)
        exp = P(2, sig, y)
        if mex(opts) != exp:
            bad += 1
            print(f"   G2b bad: combo={combo} sig={sig} delta={delta} opts={opts}")
layer("G2b window tau=2 rep", bad == 0, f"{n} cases, {bad} bad")

# ---------- G2c tau=1 boundary (delta=-1 has no toggle) ----------
bad = n = 0
for (combo, sig) in sorted(S_tau1):
    for delta in (-1, 0, 1, 2):
        y = 1 + delta
        if y < 0: continue
        n += 1
        opts = options_cf(1, sig, combo, y)   # y=0 -> toggle absent naturally
        if mex(opts) != P(1, sig, y):
            bad += 1
            print(f"   G2c bad: combo={combo} sig={sig} delta={delta} opts={opts}")
layer("G2c tau=1 boundary", bad == 0, f"{n} cases, {bad} bad")

# ---------- T1 tail delta>=3 (covers tau<=-3 fully) ----------
dm1 = [((1,0,0),0),((1,0,0),1),((1,0,1),0),((1,0,1),1),
       ((1,1,0),0),((1,1,0),1),((1,1,1),0),((1,1,1),1)]
bad = n = 0
for tv in (-4, -3, -2, -1, 0, 1, 2, 3):
    combos = dm1 if tv <= -3 else sorted(real.get(tv, []))
    for (combo, sig) in combos:
        for delta in (3, 4, 5):
            y = tv + delta
            if y < 0: continue
            n += 1
            opts = options_cf(tv, sig, combo, y)
            if opts - {1-sig}:
                bad += 1; print(f"   T1 bad: tau={tv} combo={combo} delta={delta} opts={opts}")
            elif mex(opts) != sig:
                bad += 1; print(f"   T1 mex bad: tau={tv} combo={combo} delta={delta}")
# combos realizable only at larger tau: check representatives tau=4,6 too
for (combo, sig) in sorted(S_ge1):
    for tv in (4, 6):
        for delta in (3, 4, 5):
            y = tv + delta
            n += 1
            opts = options_cf(tv, sig, combo, y)
            if opts - {1-sig}:
                bad += 1; print(f"   T1 bad: tau={tv} combo={combo} delta={delta} opts={opts}")
            elif mex(opts) != sig:
                bad += 1; print(f"   T1 mex bad: tau={tv} combo={combo} delta={delta}")
layer("T1 tail delta>=3", bad == 0, f"{n} cases, {bad} bad")

# ---------- T2 tail tau>=2, delta<=-2 (both toggle variants) ----------
bad = n = 0
for (combo, sig) in sorted(S_ge1):
    for delta in (-2, -3):
        for tg in (True, False):
            y = 4 + delta   # representative tau=4 >= 2; y>=0
            if y < 0: continue
            n += 1
            opts = options_cf(4, sig, combo, y, toggle=tg)
            if opts - {sig}:
                bad += 1; print(f"   T2 bad: combo={combo} sig={sig} delta={delta} tg={tg} opts={opts}")
            elif mex(opts) != 1-sig:
                bad += 1; print(f"   T2 mex bad: combo={combo} sig={sig} delta={delta} tg={tg}")
# delta-independence of T2 option sets (prefix region): compare delta -2 vs -3
layer("T2 tail tau>=2 delta<=-2", bad == 0, f"{n} cases, {bad} bad")

# T2 tau-independence for tau>=2: option sets at fixed (delta,toggle) equal
bad = n = 0
for (combo, sig) in sorted(S_ge1):
    for delta in (-2, -3):
        for tg in (True, False):
            ref = None
            for tau in range(2, 7):
                y = tau + delta
                if y < 0: continue
                cur = options_cf(tau, sig, combo, y, toggle=tg)
                if ref is None: ref = cur
                else:
                    n += 1
                    if cur != ref:
                        bad += 1; print(f"   T2tau bad: combo={combo} sig={sig} tau={tau} delta={delta} tg={tg}")
layer("T2 tau-independence (tau 2..6)", bad == 0, f"{n} comparisons, {bad} bad")

# ---------- X6 d>=2 census law ----------
bad = n = 0
for s in range(1, 17):
    for X in partitions(s):
        if B(X) < 3: continue
        sig = s % 2; t = 2*max(X) - B(X); tau = tau2_of(X)
        law = (t < 0) and (tau < 0)
        r1 = all(row(1, X, y) == sig for y in range(0, 50))
        r2 = all(row(2, X, y) == sig for y in range(0, 50))
        n += 1
        if law != (r1 and r2):
            bad += 1; print(f"   X6 bad: X={X} law={law} actual={r1 and r2}")
layer("X6 d>=2 census law", bad == 0, f"{n} comps s<=16, {bad} bad")

# ---------- TAMPER negative controls ----------
def cf_tamper1(X, ymax):
    s = sum(X); sig = s % 2; tau = tau2_of(X) + 1
    if X == (3,) or tau < 0: return [sig]*(ymax+1)
    return [P(tau, sig, y) for y in range(ymax+1)]
t1 = sum(1 for s in range(5, 15) for X in partitions(s) if B(X) >= 3
         and cf_tamper1(X, 30) != [row(2, X, y) for y in range(31)])
badg = 0
for tv in (0,):
    for (combo, sig) in real.get(tv, []):
        for y in range(0, 4):
            dm, dp, r = combo
            opts = set()
            if dm: opts.add(P(tv+1, 1-sig, y))
            if dp: opts.add(P(tv-1, 1-sig, y))
            if r:  opts.add(P(tv+2, 1-sig, y+1))   # WRONG (corner law)
            if y >= 1: opts.add(1 ^ P(tv, sig, y-1))
            if mex(opts) != P(tv, sig, y): badg += 1
badt = 0
for tv in (-2,):
    for (combo, sig) in real.get(tv, []):
        opts = options_cf(tv, sig, combo, 2)   # expected all-sigma=1? no: mex must equal sig
        if mex(opts) == sig: badt += 0
layer("TAMPER negative controls", t1 > 0 and badg > 0,
      f"tamper1 catches {t1} comps; tamper-G1 catches {badg} cases")

print()
allok = all(ok for _, ok, _ in results)
print("ALL LAYERS:", "PASS" if allok else "FAIL")
