#!/usr/bin/env python3
"""verify_grand_stab.py - GRAND stabilization theorem (all compositions), machine layers.

THEOREM (universal, pinned engine 447f639d semantics):
  For every composition X = (a1 >= a2 >= ... >= ak), k >= 0 (k = 0 is the
  empty composition ()), with total stones s = sum(X), for every y >= 0 and
  every w >= s + k - 1:
      H(y + w, X, y) = s mod 2.

  Special cases (all previously known, now one theorem):
    - single pile (n):        B = n,        value = n mod 2          (K3757 j=-1)
    - tower (n, 1^(j+1)):     B = n+2j+2,   value = [n==j (mod 2)]   (K3757, ALL j)
    - line family (m,b,1^j):  B = m+b+2j+1, value = (m+b+j) mod 2    (new, all b)
    - all-ones (1^k):         B = 2k-1,     value = k mod 2
    - empty ():               B = -1,       value = 0               (empty lemma)

Proof = strong induction on R = y + w, uniform over ALL compositions
  (no saturation in k, s, or shape). Let sig = s mod 2, B(X) = s + k - 1.
  Children of a stable point X @ (w, y), w >= B:
    - decrement a part v >= 2: X' has s-1 stones and k parts, so
      B(X') = B - 1 <= w - 1: stable, value (s-1) mod 2 = 1 - sig   [IH, R-1]
    - remove a 1-part (if any): X' has s-1 stones and k-1 parts, so
      B(X') = B - 2 <= w - 2: stable, value 1 - sig                [IH, R-1]
    - z child (y >= 1): same X at (w, y-1): stable, value sig, and
      the child value is 1 ^ sig = 1 - sig                          [IH, R-1]
  Every child value is 1 - sig; opts is nonempty for X != (); the empty
  composition only has the z child (value 1^0 = 1 = 1 - sig) and at y = 0
  has opts = {} -> mex = 0 = s mod 2. Hence mex{1-sig} = sig.
  Base R = 0: the only stable point at R = 0 is () (s=k=0, B=-1),
  H(0, (), z) = 0. Well-founded: every child has R-1 < R.

Machine layers:
  X0  engine pin (sha256 + git blob of engine.py bytes)
  X1  empty composition lemma H(R, (), z) = 0
  X2  boundary band: ALL compositions s <= 12, w in [B, B+3], y <= 14
  X2b tower-slice identity: s%2 formula == K3757 [n==j(2)] formula (numeric)
  X3  deep-w: line family (m,b,1^j) m,b<=6, j<=6 and all-ones (1^k) k<=10,
      w in [B+4, B+8], y <= 10
  X4  independent implementation cross-check: all compositions s <= 7,
      w in [B, B+1], y <= 5: indep == engine == s%2
  X5  induction-step census: all compositions s <= 8, w in {B, B+2}, y <= 6:
      every engine child of a stable point has value 1 - s%2
  X6  sharpness census (EMPIRICAL): w0(X) vs B for all compositions s <= 8;
      asserts w0 <= B (theorem implication) and that tower instances match
      the K3757 X8 law (sharp iff n >= 2j+2)
  TAMPER 4: flipped value / boundary B-1 / broken empty lemma / value (s+k)%2
      must each be DETECTED (BAD > 0)
"""
import hashlib
import sys
import time

from engine import H
from indep_engine import V

t0 = time.time()
def el():
    return f"[{time.time()-t0:7.1f}s]"

def comps(s):
    out = []
    def rec(rem, mx, cur):
        if rem == 0:
            out.append(tuple(cur))
            return
        for x in range(min(mx, rem), 0, -1):
            cur.append(x)
            rec(rem - x, x, cur)
            cur.pop()
    rec(s, s, [])
    return out

def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

# ---------- X0: engine pin ----------
blob = open("engine.py", "rb").read()
pin = hashlib.sha256(blob).hexdigest()
exp = "952fcdae9f1969326d0be261e4ceb8dfef21f2ae578ef74257ab838dc89f8248"
gitsha = hashlib.sha1(b"blob " + str(len(blob)).encode() + b"\x00" + blob).hexdigest()
print(f"X0 engine pin: sha256 match={pin==exp}  git-blob {gitsha[:8]} (expect 447f639d)")
assert pin == exp and gitsha == "447f639ded0c0a9e3857518bf643b5657862094d"

# ---------- X1: empty composition lemma ----------
bad = 0
for R in range(0, 61):
    for z in range(0, 21):
        if H(R, (), z) != 0:
            bad += 1
H.cache_clear()
print(f"X1 empty lemma H(R,(),z)=0, R<=60 z<=20: BAD={bad}  {el()}")
assert bad == 0

# ---------- X2: boundary band, ALL compositions s<=12 ----------
bad = 0; cells = 0
for s in range(0, 13):
    for X in comps(s):
        k = len(X); B = s + k - 1
        for w in range(B, B + 4):
            for y in range(0, 15):
                cells += 1
                if H(y + w, X, y) != (s % 2):
                    bad += 1
                    if bad <= 5:
                        print("  BAD", X, "w", w, "y", y)
    H.cache_clear()
print(f"X2 boundary band all comps s<=12, w in [B,B+3], y<=14: {cells} cells BAD={bad}  {el()}")
assert bad == 0

# ---------- X2b: tower-slice identity with K3757 ----------
bad = 0; cells = 0
for j in range(-1, 13):
    for n in range(1, 12):
        X = (n,) + (1,) * (j + 1)
        s = n + j + 1; k = j + 2; B = s + k - 1
        for w in range(B, B + 2):
            for y in range(0, 9):
                cells += 1
                v = H(y + w, X, y)
                k3757 = 1 if (n - j) % 2 == 0 else 0
                if v != (s % 2) or v != k3757:
                    bad += 1
    H.cache_clear()
print(f"X2b tower slice: grand s%2 == K3757 [n==j(2)] on {cells} cells, BAD={bad}  {el()}")
assert bad == 0

# ---------- X3: deep-w, line family + all-ones ----------
bad = 0; cells = 0
for m in range(1, 7):
    for b in range(1, m + 1):
        for j in range(0, 7):
            X = tuple(sorted([m, b] + [1] * j, reverse=True))
            s = m + b + j; k = 2 + j; B = s + k - 1
            for w in range(B + 4, B + 9):
                for y in range(0, 11):
                    cells += 1
                    if H(y + w, X, y) != (s % 2):
                        bad += 1
                        if bad <= 5:
                            print("  BAD line", X, w, y)
            H.cache_clear()
for kk in range(1, 11):
    X = (1,) * kk
    s = kk; B = 2 * kk - 1
    for w in range(B + 4, B + 9):
        for y in range(0, 11):
            cells += 1
            if H(y + w, X, y) != (s % 2):
                bad += 1
    H.cache_clear()
print(f"X3 deep-w line family + all-ones, w in [B+4,B+8], y<=10: {cells} cells BAD={bad}  {el()}")
assert bad == 0

# ---------- X4: independent implementation cross-check ----------
memo = {}
bad = 0; cells = 0
for s in range(0, 8):
    for X in comps(s):
        k = len(X); B = s + k - 1
        for w in range(B, B + 2):
            for y in range(0, 6):
                cells += 1
                R = y + w
                vi = V(R, X, y, _memo=memo)
                ve = H(R, X, y)
                if vi != ve or ve != (s % 2):
                    bad += 1
                    if bad <= 5:
                        print("  BAD indep", X, w, y, vi, ve)
    H.cache_clear()
print(f"X4 independent engine, all comps s<=7, w in [B,B+1], y<=5: {cells} cells BAD={bad}  {el()}")
assert bad == 0

# ---------- X5: induction-step census (children of stable points) ----------
bad = 0; cells = 0; nch = 0
for s in range(1, 9):
    for X in comps(s):
        k = len(X); B = s + k - 1
        for w in (B, B + 2):
            for y in range(0, 7):
                cells += 1
                R = y + w
                # enumerate children exactly as the engine does
                vals = sorted(set(X), reverse=True)
                childvals = set()
                for v in vals:
                    lst = list(X)
                    lst.remove(v)
                    if v >= 2:
                        lst.append(v - 1)
                        childvals.add(H(R - 1, tuple(sorted(lst, reverse=True)), y))
                    else:
                        childvals.add(H(R - 1, tuple(sorted(lst, reverse=True)), y + 1))
                if y >= 1:
                    childvals.add(1 ^ H(R - 1, X, y - 1))
                nch += len(childvals)
                for cv in childvals:
                    if cv != 1 - (s % 2):
                        bad += 1
                        if bad <= 5:
                            print("  BAD child", X, w, y, "child val", cv)
        H.cache_clear()
print(f"X5 child census all comps s<=8: {cells} stable points, every child-value SET == {{1-s%2}} (sets size-1: {nch==cells}), BAD={bad}  {el()}")
assert bad == 0

# ---------- X6: sharpness census (EMPIRICAL) ----------
print("X6 sharpness census (EMPIRICAL, y<=10, w-window 4):")
from collections import Counter
diffcnt = Counter()
tower_law_ok = True
for s in range(1, 9):
    for X in comps(s):
        k = len(X); B = s + k - 1
        w0 = None
        for w in range(max(1, B - 7), B + 1):
            ok = all(H(y + ww, X, y) == (s % 2)
                     for ww in range(w, w + 4) for y in range(0, 11))
            if ok:
                w0 = w
                break
            H.cache_clear()
        assert w0 is not None and w0 <= B, f"census failure {X}"
        diffcnt[w0 - B] += 1
        # tower instances must obey the K3757 X8 law: sharp iff n >= 2j+2
        if len(X) >= 2 and X[-1] == 1 and all(t == 1 for t in X[1:]):
            n = X[0]; j = len(X) - 2
            sharp = (w0 == B)
            expect_sharp = (n >= 2 * j + 2)
            if sharp != expect_sharp:
                tower_law_ok = False
                print(f"  tower law MISMATCH {X} w0={w0} B={B}")
    H.cache_clear()
print(f"  diff = w0 - B distribution (s<=8): {dict(sorted(diffcnt.items()))}")
print(f"  sharp count: {diffcnt[0]}  |  tower instances match K3757 X8 law (sharp iff n>=2j+2): {tower_law_ok}")
assert tower_law_ok

# ---------- TAMPER ----------
def tamper(name, claim, wlo=0):
    bad = 0; cells = 0
    for s in range(0, 9):
        for X in comps(s):
            k = len(X); B = s + k - 1
            for w in range(B - 1 + wlo, B + 2):
                for y in range(0, 8):
                    cells += 1
                    if H(y + w, X, y) != claim(s, k, X, w, y):
                        bad += 1
        H.cache_clear()
    print(f"TAMPER {name}: {cells} cells, BAD={bad} -> {'DETECTED' if bad > 0 else 'NOT DETECTED (FAIL)'}")
    assert bad > 0

tamper("flipped value 1-s%2", lambda s, k, X, w, y: 1 - (s % 2))
tamper("boundary B-1 (w>=s+k-2)", lambda s, k, X, w, y: (s % 2) if w >= s + k - 2 else -1)
tamper("value (s+k)%2", lambda s, k, X, w, y: (s + k) % 2)
bad = sum(1 for R in range(1, 30) for z in range(0, 10) if H(R, (), z) != 1)
H.cache_clear()
print(f"TAMPER broken empty lemma H(R,(),z)=1: BAD={bad} -> {'DETECTED' if bad > 0 else 'NOT DETECTED (FAIL)'}")
assert bad > 0

print(f"ALL LAYERS PASS  {el()}")
print("epistemic: 11x11 empty board out of scope (UNKNOWN unchanged); verdicts not consumed;")
print("all rows adoption-pending scratch; WIN/LOSS adjudication is the chain owner's exclusive right.")
print("check.py / build.py NOT run (PC unreachable, scheduled task).")
