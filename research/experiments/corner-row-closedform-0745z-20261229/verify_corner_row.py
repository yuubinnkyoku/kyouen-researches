#!/usr/bin/env python3
"""verify_corner_row.py - all machine layers for the corner-row closed form theorem.

THEOREM: for every composition X with s(X) >= 1, with t = 2*max(X) - B(X),
sigma = s mod 2, the corner row Row_1(X, y) = H(y + B(X) - 1, X, y) equals
  P(t, sigma, y) = sigma if t < 0; else (1-sigma if y < t; 2 if y = t; sigma if y > t)
for ALL y >= 0.  Proof: strong induction on s (see NOTES.md).

Layers:
  X0  engine pin (sha256 + git blob of engine.py)
  X1  derived row recursion vs raw pinned engine (derivation cross-check)
  X2  closed form vs RAW engine census (all comps s<=12, y<=28)
  X3  closed form vs derived recursion (all comps s<=18, y<=60)
  X4  base cases: () all-0; (1) row = P(1,1,.) (vs raw engine, y<=60)
  R   realizability lemma scan (comps s<=40): realized (t,sigma,combo) inside region
  G1  exact induction grid over realizable (combo,t,sigma,delta) windows
  G2  shift-form grid covering ALL t >= 1 (children sharp; realizable combos)
  T1  tail lemma spot checks delta >= 3 (all realizable combos, t in [-40,40])
  T2  tail lemma spot checks delta <= -2, t >= 2
  X6  corollary census: g(X) closed form + sharpness witness vs raw engine
  X7  deep sample: big single piles / towers / random comps vs derived recursion
  TAMPER corrupted-form detection
"""
import sys, os, hashlib, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from engine import H
from rowengine import row, B
from cornerform import P, Pshift, f

def partitions(s):
    out = []
    def rec(rem, mx, cur):
        if rem == 0:
            out.append(tuple(cur)); return
        for x in range(min(mx, rem), 0, -1):
            cur.append(x); rec(rem - x, x, cur); cur.pop()
    rec(s, s, [])
    return out

def t_of(X):
    return 2 * max(X) - B(X)

def combo_of(X):
    n = max(X)
    if n == 1:
        return (0, 0, 1)
    m = X.count(n)
    dm = 1 if m == 1 else 0
    dp = 1 if (m >= 2 or any(2 <= x < n for x in X)) else 0
    r = 1 if 1 in X else 0
    return (dm, dp, r)

FAIL = []
def check(cond, tag, detail=""):
    if not cond:
        FAIL.append((tag, detail))
        print("FAIL", tag, detail)
    return cond

# ---------- X0 engine pin ----------
c = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'engine.py'), 'rb').read()
sha256 = hashlib.sha256(c).hexdigest()
blob = hashlib.sha1(b'blob %d\x00' % len(c) + c).hexdigest()
check(sha256 == '952fcdae9f1969326d0be261e4ceb8dfef21f2ae578ef74257ab838dc89f8248', "X0 sha256", sha256)
check(blob == '447f639ded0c0a9e3857518bf643b5657862094d', "X0 git blob", blob)
print("X0 engine pin OK (git blob 447f639d)")

# ---------- X1 derivation cross-check ----------
bad = 0; n = 0
for s in range(0, 10):
    for X in partitions(s):
        for cc in (1, 2, 3):
            for y in range(0, 13):
                n += 1
                if H(y + B(X) - cc, X, y) != row(cc, X, y):
                    bad += 1
check(bad == 0, "X1 derivation", f"{bad}/{n}")
print(f"X1 derivation cross-check: {n} cells, bad={bad}")

# ---------- X2 closed form vs RAW engine ----------
bad = 0; n = 0
for s in range(1, 13):
    for X in partitions(s):
        t = t_of(X); sig = s % 2
        for y in range(0, 29):
            n += 1
            if H(y + B(X) - 1, X, y) != P(t, sig, y):
                bad += 1
                if bad <= 5: print("  X2 BAD", X, y, H(y + B(X) - 1, X, y), P(t, sig, y))
check(bad == 0, "X2 raw census", f"{bad}/{n}")
print(f"X2 closed form vs raw engine: {n} cells (s<=12, y<=28), bad={bad}")

# ---------- X3 closed form vs derived recursion ----------
bad = 0; n = 0
for s in range(1, 19):
    for X in partitions(s):
        t = t_of(X); sig = s % 2
        for y in range(0, 61):
            n += 1
            if row(1, X, y) != P(t, sig, y):
                bad += 1
                if bad <= 5: print("  X3 BAD", X, y, row(1, X, y), P(t, sig, y))
check(bad == 0, "X3 derived census", f"{bad}/{n}")
print(f"X3 closed form vs derived recursion: {n} cells (s<=18, y<=60), bad={bad}")

# ---------- X4 base cases ----------
bad = 0
for y in range(0, 61):
    if H(y - 2, (), y) != 0: bad += 1
    if H(y, (1,), y) != P(1, 1, y): bad += 1
check(bad == 0, "X4 base cases", f"{bad}")
print(f"X4 base cases () and (1): bad={bad}")

# ---------- R realizability lemma scan ----------
# Region (Lemma R, proved in NOTES.md):
#   n=1 (all-ones, k>=2): combo (0,0,1), t = 3-2k <= -1, t=-1 => k=2 => sigma=0
#   n>=2, m=1, R empty: combo (1,0,0), t = n >= 2
#   n>=2, m=1, R=1^j (j>=1): combo (1,0,1), any (t,sigma)
#   n>=2, m=1, R has a pile>=2: combos (1,1,0)/(1,1,1), any (t,sigma)
#   n>=2, m>=2: combos (0,1,0)/(0,1,1), t <= -1; t=-1 iff m=2,R empty iff X=(n,n)
#               => combo (0,1,0), sigma=0; t=-2 impossible
def in_region(t, sig, combo):
    dm, dp, r = combo
    if combo == (0, 0, 1):
        return t <= -1 and (t != -1 or sig == 0) and t % 2 == 1  # t=3-2k odd
    if combo == (1, 0, 0):
        return t >= 2
    if dm == 1:
        return True  # (1,0,1),(1,1,0),(1,1,1): all (t,sigma)
    # dm == 0, n>=2, m>=2: (0,1,0),(0,1,1)
    if t == -1:
        return combo == (0, 1, 0) and sig == 0
    return t <= -3

bad = 0; n = 0
for s in range(2, 41):
    for X in partitions(s):
        n += 1
        t = t_of(X); sig = s % 2
        if not in_region(t, sig, combo_of(X)):
            bad += 1
            if bad <= 8: print("  R BAD", X, t, sig, combo_of(X))
check(bad == 0, "R realizability", f"{bad}/{n}")
print(f"R realizability scan: {n} comps (s<=40) all inside characterized region, bad={bad}")

# ---------- G1 exact induction grid (realizable combos only) ----------
COMBOS_ALL = [(1,0,0),(1,0,1),(1,1,0),(1,1,1),(0,1,0),(0,1,1),(0,0,1)]
def options_exact(t, sig, combo, y):
    dm, dp, r = combo
    opts = set()
    sc = 1 - sig
    if dm: opts.add(P(t - 1, sc, y))
    if dp: opts.add(P(t + 1, sc, y))
    if r:  opts.add(P(t + 2, sc, y + 1))
    if y >= 1: opts.add(1 ^ P(t, sig, y - 1))
    return opts

bad = 0; n = 0
for combo in COMBOS_ALL:
    for t in range(-2, 41):
        for sig in (0, 1):
            if not in_region(t, sig, combo): continue
            for d in range(max(-t, -1), 3):
                y = t + d
                if y < 0: continue
                n += 1
                opts = options_exact(t, sig, combo, y)
                m = 0
                while m in opts: m += 1
                if m != P(t, sig, y):
                    bad += 1
                    if bad <= 8: print("  G1 BAD", t, sig, combo, "y", y, "mex", m, "claim", P(t, sig, y))
check(bad == 0, "G1 exact grid", f"{bad}/{n}")
print(f"G1 exact induction grid (realizable, t in [-2,40]): {n} cases, bad={bad}")

# ---------- G2 shift-form grid (covers ALL t >= 1) ----------
# For t >= 1 all children are sharp (t-1 >= 0), so child values take the f-form:
#   stone d=-1 child: f(-1, sc, delta); stone d=+1 child: f(+1, sc, delta)
#   removal child (t+2 at y+1): 2-position at delta=1 -> value f(1, sc, delta)
#   z child: 1 ^ Pshift(sig, delta-1)
bad = 0; n = 0
for sig in (0, 1):
    for combo in [(1,0,0),(1,0,1),(1,1,0),(1,1,1)]:
        dm, dp, r = combo
        sc = 1 - sig
        for d in (-1, 0, 1, 2):
            zvars = [0, 1] if d == -1 else [1]  # delta>=0 -> y>=1 -> z present
            for zp in zvars:
                if combo == (1, 0, 0) and d == -1 and zp == 0: continue  # t=1 unrealizable
                n += 1
                opts = set()
                if dm: opts.add(f(-1, sc, d))
                if dp: opts.add(f(1, sc, d))
                if r:  opts.add(f(1, sc, d))
                if zp: opts.add(1 ^ Pshift(sig, d - 1))
                m = 0
                while m in opts: m += 1
                if m != Pshift(sig, d):
                    bad += 1
                    if bad <= 8: print("  G2 BAD", sig, combo, d, zp, "mex", m, "claim", Pshift(sig, d))
check(bad == 0, "G2 shift grid", f"{bad}/{n}")
print(f"G2 shift-form grid (all t>=1, realizable combos): {n} cases, bad={bad}")

# ---------- T1/T2 tail spot checks ----------
bad1 = 0; n1 = 0
for combo in COMBOS_ALL:
    for t in range(-40, 41):
        for sig in (0, 1):
            if not in_region(t, sig, combo): continue
            for d in range(3, 31):
                y = t + d
                if y < 0: continue
                n1 += 1
                opts = options_exact(t, sig, combo, y)
                m = 0
                while m in opts: m += 1
                if m != P(t, sig, y): bad1 += 1
check(bad1 == 0, "T1 tail", f"{bad1}/{n1}")
print(f"T1 tail spot checks (delta in [3,30], t in [-40,40], realizable): {n1} cases, bad={bad1}")

bad2 = 0; n2 = 0
for combo in [(1,0,0),(1,0,1),(1,1,0),(1,1,1)]:
    for t in range(2, 41):
        for sig in (0, 1):
            for d in range(-30, -1):
                y = t + d
                if y < 0: continue
                n2 += 1
                opts = options_exact(t, sig, combo, y)
                m = 0
                while m in opts: m += 1
                if m != P(t, sig, y): bad2 += 1
check(bad2 == 0, "T2 tail", f"{bad2}/{n2}")
print(f"T2 tail spot checks (delta in [-30,-2], t in [2,40], dm combos): {n2} cases, bad={bad2}")

# ---------- X6 corollary census vs raw engine ----------
bad = 0; n = 0; nsharp = 0
for s in range(1, 13):
    for X in partitions(s):
        t = t_of(X); sig = s % 2
        n += 1
        g = H(B(X) - 1, X, 0)
        gpred = sig if t < 0 else (2 if t == 0 else 1 - sig)
        if g != gpred: bad += 1
        if t >= 0:
            nsharp += 1
            if g == sig: bad += 1
        else:
            for y in range(0, 25):
                if H(y + B(X) - 1, X, y) != sig: bad += 1
check(bad == 0, "X6 corollary", f"{bad}/{n}")
print(f"X6 corollary census (g closed form + sharpness witness): {n} comps (s<=12), sharp={nsharp}, bad={bad}")

# ---------- X7 deep sample vs derived recursion ----------
random.seed(20261229)
bad = 0; n = 0
for nn in range(1, 41):
    for y in range(0, 81):
        n += 1
        if row(1, (nn,), y) != P(nn, nn % 2, y): bad += 1
for m in range(1, 12):
    for nn in range(1, 41):
        X = tuple([nn] + [1] * m)
        t = t_of(X); sig = sum(X) % 2
        for y in range(0, 50):
            n += 1
            if row(1, X, y) != P(t, sig, y): bad += 1
for _ in range(300):
    s = random.randint(2, 20)
    X = tuple(sorted([random.randint(1, 12) for _ in range(random.randint(1, 6))], reverse=True))
    X = X if sum(X) <= 20 else X[:1]
    t = t_of(X); sig = sum(X) % 2
    for y in range(0, 60):
        n += 1
        if row(1, X, y) != P(t, sig, y): bad += 1
check(bad == 0, "X7 deep sample", f"{bad}/{n}")
print(f"X7 deep sample: {n} cells, bad={bad}")

# ---------- TAMPER ----------
def tamper_check():
    detected = 0
    def P1(t, sig, y):
        if t < 0: return sig
        if y < t: return 1 - sig
        if y == t: return sig
        return 2
    bad = 0
    for s in range(1, 10):
        for X in partitions(s):
            t = t_of(X); sig = s % 2
            for y in range(0, 15):
                if row(1, X, y) != P1(t, sig, y): bad += 1
    if bad > 0: detected += 1; print("  TAMPER T1 (2<->sigma tail swap) detected:", bad)
    bad = 0
    for s in range(1, 10):
        for X in partitions(s):
            t = t_of(X); sig = s % 2
            for y in range(0, 15):
                if row(1, X, y) != P(t + 1, sig, y): bad += 1
    if bad > 0: detected += 1; print("  TAMPER T2 (t -> t+1) detected:", bad)
    def P3(t, sig, y):
        if t < 0: return sig
        if y < t: return sig
        if y == t: return 2
        return sig
    bad = 0
    for s in range(1, 10):
        for X in partitions(s):
            t = t_of(X); sig = s % 2
            if t >= 1 and row(1, X, 0) != P3(t, sig, 0): bad += 1
    if bad > 0: detected += 1; print("  TAMPER T3 (prefix=sigma) detected:", bad)
    bad = 0
    for t in range(-2, 20):
        for sig in (0, 1):
            for combo in COMBOS_ALL:
                if not in_region(t, sig, combo): continue
                dm, dp, r = combo
                for d in range(max(-t, -1), 3):
                    y = t + d
                    if y < 0: continue
                    opts = options_exact(t, sig, (dm, dp, 0), y)
                    m = 0
                    while m in opts: m += 1
                    if m != P(t, sig, y) and r == 1: bad += 1
    if bad > 0: detected += 1; print("  TAMPER T4 (grid: removal child dropped) detected:", bad)
    return detected

det = tamper_check()
check(det == 4, "TAMPER", f"{det}/4")
print(f"TAMPER: {det}/4 detected")

print()
if not FAIL:
    print("ALL LAYERS PASS")
else:
    print("FAILURES:", len(FAIL))
    for tag, d in FAIL: print(" -", tag, d)
    sys.exit(1)
