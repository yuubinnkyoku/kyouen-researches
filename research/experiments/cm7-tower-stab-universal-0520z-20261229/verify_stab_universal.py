#!/usr/bin/env python3
"""verify_stab_universal.py - universal tower stabilization theorem, machine layers.

THEOREM (all j, pinned engine 447f639d semantics):
  For every j >= -1, n >= 1, y >= 0, w >= n + 2j + 2:
      H(y + w, (n, 1^(j+1)), y) = [n == j (mod 2)]
  (j = -1 is the single pile (n); j = 0 is (n,1); j = 15 is the 17-pile
   family of K3752. [n==j (mod 2)] is 1 iff n and j have the same parity.)

Proof = strong induction on R = y + w, uniform in j:
  every child of a stable point is again a stable point (of family j, j-1,
  or the single pile) with value NOT s, where s = [n==j (mod 2)]:
    stone child  (n-1, 1^(j+1)) @ (w-1, y)   : w-1 >= (n-1)+2j+2, value [n-1==j] = 1-s
    pile child   (n, 1^j)      @ (w-2, y+1)   : w-2 >= n+2(j-1)+2, value [n==j-1] = 1-s
    empty child  ()            @ (R-1, z+1)   : only from (1,), value 0 = 1-s
    z child      (n, 1^(j+1)) @ (w, y-1)     : value 1 ^ s        = 1-s
  mex{1-s} = s. Base R=1: the unique stable point at R=1 is (j,n,w,y)=(-1,1,1,0),
  value mex{H(0,(),1)} = 1 = [1==-1 (mod 2)].

Machine layers:
  X0  engine pin (sha256 of engine.py bytes)
  X1  empty-state lemma  H(R, (), z) = 0
  X2  tower recursion identity vs engine (j-uniform move set), j=-1..12 + spot 13..16
  X3  induction-step algebra (mex{1-s}=s) + boundary arithmetic (children stable)
  X4  base point engine check
  X5  direct stable-band engine check j=-1..20
  X6  deep-j extension j=21..26 (beyond every published map)
  X7  independent implementation cross-check (towers + all compositions s<=10)
  X8  sharpness census at w = n+2j+1 (empirical): row already stable iff n<=2j+1
"""
import hashlib
import sys
import time

from engine import H
from indep_engine import V

def sval(n, j):
    return 1 if (n - j) % 2 == 0 else 0

def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

t0 = time.time()
def el():
    return f"[{time.time()-t0:7.1f}s]"

# ---------- X0: engine pin ----------
blob = open("engine.py", "rb").read()
pin = hashlib.sha256(blob).hexdigest()
exp = "952fcdae9f1969326d0be261e4ceb8dfef21f2ae578ef74257ab838dc89f8248"
import hashlib as _h
gitsha = _h.sha1(b"blob " + str(len(blob)).encode() + b"\x00" + blob).hexdigest()
print(f"X0 engine pin: sha256 {pin} match={pin==exp}  git-blob {gitsha[:8]} (expect 447f639d)")
assert pin == exp and gitsha == "447f639ded0c0a9e3857518bf643b5657862094d"

# ---------- X1: empty-state lemma ----------
bad = 0
for R in range(0, 41):
    for z in range(0, 17):
        if H(R, (), z) != 0:
            bad += 1
print(f"X1 empty lemma H(R,(),z)=0, R<=40 z<=16: BAD={bad}")
assert bad == 0

# ---------- X2: tower recursion identity ----------
def tower(j, n):
    return (n,) + (1,) * (j + 1)

bad = 0; cells = 0
for j in list(range(-1, 13)) + [13, 14, 15, 16]:
    nhi = 10 if j <= 12 else 6
    for n in range(1, nhi + 1):
        X = tower(j, n)
        wlo = max(1, n + 2 * j - 2)
        for w in range(wlo, n + 2 * j + 8):
            for y in range(0, 13):
                R = y + w
                if R < 1:
                    continue
                cells += 1
                pv = H(R, X, y)
                opts = set()
                if n >= 2:
                    opts.add(H(R - 1, tower(j, n - 1), y))
                if j >= 0:
                    opts.add(H(R - 1, tower(j - 1, n), y + 1))
                elif n == 1:
                    opts.add(H(R - 1, (), y + 1))
                if y >= 1:
                    opts.add(1 ^ H(R - 1, X, y - 1))
                if pv != mex(opts):
                    bad += 1
                    if bad <= 10:
                        print("  X2 BAD", j, n, w, y, pv, mex(opts))
        H.cache_clear()
print(f"X2 tower identity j=-1..16: {cells} cells, BAD={bad}  {el()}")
assert bad == 0

# ---------- X3: induction-step algebra + boundary arithmetic ----------
ok3 = True
for s in (0, 1):
    if mex({1 - s}) != s:
        ok3 = False
arith = 0
for j in range(-1, 40):
    for n in range(1, 41):
        for e in range(0, 12):
            w = n + 2 * j + 2 + e
            if n >= 2 and not (w - 1 >= (n - 1) + 2 * j + 2):
                arith += 1
            if j >= 0 and not (w - 2 >= n + 2 * (j - 1) + 2):
                arith += 1
            if w < 1:
                arith += 1
            # (j=-1, n=1) empty child: value 0 = 1-s for ALL w (empty lemma), no constraint
print(f"X3 induction step mex{{1-s}}=s ok={ok3}; boundary arithmetic violations={arith} (both parities, j<40 n<40 e<12)")
assert ok3 and arith == 0

# ---------- X4: base point ----------
bv = H(1, (1,), 0)
print(f"X4 base point H(1,(1,),0) = {bv} (expect 1 = [1==-1 (mod 2)])")
assert bv == 1

# ---------- X5: direct stable band ----------
bad = 0; cells = 0
for j in range(-1, 21):
    for n in range(1, 15):
        X = tower(j, n)
        lo = n + 2 * j + 2
        for w in range(lo, lo + 11):
            for y in range(0, 37):
                cells += 1
                if H(y + w, X, y) != sval(n, j):
                    bad += 1
                    if bad <= 10:
                        print("  X5 STAB BAD", j, n, w, y)
        H.cache_clear()
print(f"X5 stable band j=-1..20, n<=14, w in [n+2j+2, +10], y<=36: {cells} cells, BAD={bad}  {el()}")
assert bad == 0

# ---------- X6: deep-j extension ----------
bad = 0; cells = 0
for j in range(21, 27):
    for n in range(1, 11):
        X = tower(j, n)
        lo = n + 2 * j + 2
        for w in range(lo, lo + 7):
            for y in range(0, 31):
                cells += 1
                if H(y + w, X, y) != sval(n, j):
                    bad += 1
                    if bad <= 10:
                        print("  X6 STAB BAD", j, n, w, y)
        H.cache_clear()
print(f"X6 deep-j band j=21..26, n<=10, w in [n+2j+2, +6], y<=30: {cells} cells, BAD={bad}  {el()}")
assert bad == 0

# ---------- X7: independent implementation cross-check ----------
bad = 0; cells = 0
for j in range(-1, 9):
    for n in range(1, 9):
        X = tower(j, n)
        lo = max(1, n + 2 * j)
        for w in range(lo, n + 2 * j + 11):
            for y in range(0, 21):
                R = y + w
                if R < 1:
                    continue
                cells += 1
                if V(R, X, y) != H(R, X, y):
                    bad += 1
                    if bad <= 10:
                        print("  X7 tower MISMATCH", j, n, w, y)
        H.cache_clear()
print(f"X7a indep-vs-engine towers j=-1..8: {cells} cells, BAD={bad}  {el()}")
assert bad == 0

from engine import partitions
bad = 0; cells = 0
for s in range(1, 11):
    for X in partitions(s):
        for R in range(1, 13):
            for z in range(0, 9):
                cells += 1
                if V(R, X, z) != H(R, X, z):
                    bad += 1
                    if bad <= 10:
                        print("  X7b comp MISMATCH", R, X, z)
        H.cache_clear()
print(f"X7b indep-vs-engine all compositions s<=10, R<=12, z<=8: {cells} cells, BAD={bad}  {el()}")
assert bad == 0

# ---------- X8: sharpness census at w = n+2j+1 (empirical) ----------
print("X8 sharpness census at w=n+2j+1 (empirical, y-scan<=60):")
nonsharp_all_match = True
for j in range(0, 13):
    row = []
    for n in range(1, 2 * j + 7):
        X = tower(j, n)
        w = n + 2 * j + 1
        s = sval(n, j)
        wit = None
        for y in range(0, 61):
            if H(y + w, X, y) != s:
                wit = y
                break
        row.append((n, wit))
        H.cache_clear()
    nonsharp = [n for n, w_ in row if w_ is None]
    expect = list(range(1, 2 * j + 2))
    match = nonsharp == expect
    nonsharp_all_match = nonsharp_all_match and match
    print(f"  j={j:2d}: nonsharp n = 1..{max(nonsharp) if nonsharp else 0} "
          f"(law n<=2j+1={2*j+1}) match={match}; first witnesses "
          f"{[(n, w_) for n, w_ in row if w_ is not None][:4]}")
print(f"X8 law 'row w=n+2j+1 already stable iff n<=2j+1' holds for j=0..12: {nonsharp_all_match}")

print(f"ALL LAYERS PASS  {el()}")
