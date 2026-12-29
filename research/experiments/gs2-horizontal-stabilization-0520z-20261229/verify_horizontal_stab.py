#!/usr/bin/env python3
"""verify_horizontal_stab.py - HORIZONTAL (y-direction) eventual stabilization.

THEOREM (universal, pinned engine 447f639d semantics):
  For every composition X (multiset of piles, sorted tuple; empty allowed),
  with total stones s = sum(X), and every integer w, the row
      y -> H(y + w, X, y)
  is eventually constant with value s mod 2: there is Y(X, w) such that
  H(y+w, X, y) = s mod 2 for all y >= Y(X, w).

  Two regimes:
    - w >= B(X) = s + k - 1  (c = B - w <= -1): Y = 0, i.e. constant for ALL
      y >= 0. This is the grand stabilization theorem (K3758).
    - w = B(X) - c with c >= 0 fixed: eventual stabilization. Proof: strong
      induction on s. Children of a c-below point (X, w=B-c, y):
        * part child (stone or removal): X' has s-1 stones and
          B(X') = B(X) - 1 (stone) or B(X) - 2 (removal), and the child cell
          sits at width w-1 resp. w-2, i.e. exactly B(X') - c: SAME c.
        * toggle child: same X, z-1 (same row).
      By IH the part children's c-below rows are eventually (s-1) mod 2 =
      1 - sigma. So for large y: f(X,y) = mex{1-sigma, 1 ^ f(X,y-1)}.
      The map phi(g) = mex{1-sigma, 1^g} satisfies
        phi(sigma)=sigma, phi(2)=sigma, phi(3)=sigma, phi(1-sigma)=2,
      so the row reaches sigma within 2 steps and stays there. QED
      (base s=0: empty row value 0 = sigma).

Layers:
  X1  c-below rows, all comps s<=8, c=1..6, y<=50 -> eventual sigma
  X2  general (X,w) spot checks (w << B and w > B mixed)
  X3  phi-dynamics census: pre-threshold values in {0,1,2,sigma};
      value at Y-1 in {1-sigma, 2, sigma}
  X4  independent engine cross-check (c-below rows, s<=5, c=1..3, y<=25)
  X5  threshold table Y(X,c), s<=6, c=0..4 (empirical record only)
  TAMPER  negative controls (flip / xor corruptions must be detected)
"""
import sys
import time
from engine import H, partitions
from indep_engine import V

t0 = time.time()
def el(): return f"[{time.time()-t0:6.1f}s]"

def sigma(X): return sum(X) % 2
def Bval(X): return sum(X) + len(X) - 1

def row_vals(X, w, ymax):
    return [(y, H(y+w, X, y)) for y in range(0, ymax+1) if y+w >= 0]

def threshold(X, w, ymax):
    """minimal Y with all cells y in [Y,ymax] equal sigma; None if none."""
    sig = sigma(X)
    Y = None
    for y, v in reversed(row_vals(X, w, ymax)):
        if v == sig: Y = y
        else: break
    return Y

PASS = FAIL = 0
def check(name, cond, detail=""):
    global PASS, FAIL
    if cond: PASS += 1; print(f"  PASS {name} {detail}")
    else:   FAIL += 1; print(f"  FAIL {name} {detail}")

print("X1: c-below rows, all comps s<=8, c=1..6, y<=50 -> eventual sigma")
bad = n = 0; maxY = 0
for c in range(1, 7):
    for s in range(1, 9):
        for X in partitions(s):
            w = Bval(X) - c
            Y = threshold(X, w, 50)
            n += 1
            if Y is None:
                bad += 1; print(f"  NOT EVENTUAL X={X} c={c} w={w}")
            else:
                maxY = max(maxY, Y)
        H.cache_clear()
check("X1-eventual", bad == 0, f"rows={n} notEventual={bad} maxThreshold={maxY} {el()}")

print("X2: general (X,w) spot checks (y<=70)")
spots = [((5,4,3),0),((5,4,3),3),((5,4,3),7),((3,2,1,1),-3),((3,2,1,1),0),
         ((4,4,2),1),((6,5,4,3,2,1),0),((6,5,4,3,2,1),8),((2,2,2),0),
         ((7,),2),((7,),0),((1,),0),((2,),1),((3,),2),((2,1),3),((1,1),2),
         ((8,7),5),((3,3,3),2),((5,5,5,5),0),((9,),4),((6,6,6,6,6,6),0)]
bad2 = 0
for X, w in spots:
    Y = threshold(X, w, 70)
    if Y is None:
        bad2 += 1; print(f"  NOT EVENTUAL X={X} w={w}")
    H.cache_clear()
check("X2-spots", bad2 == 0, f"spots={len(spots)} bad={bad2} {el()}")

print("X3: phi-dynamics census (c=0..4, s<=8)")
bad3 = n3 = 0
for c in range(0, 5):
    for s in range(1, 9):
        for X in partitions(s):
            w = Bval(X) - c
            Y = threshold(X, w, 50)
            if Y is None: continue
            sig = sigma(X)
            rv = dict(row_vals(X, w, 50)); H.cache_clear()
            for y in range(0, Y):
                if y in rv and rv[y] not in (0, 1, 2, sig):
                    bad3 += 1
                    print(f"  BADPRE X={X} c={c} y={y} v={rv[y]}")
            if Y >= 1 and (Y-1) in rv and rv[Y-1] not in (1-sig, 2, sig):
                bad3 += 1; print(f"  BADPRE X={X} c={c} Y={Y} pre={rv[Y-1]}")
            n3 += 1
check("X3-phidyn", bad3 == 0, f"rows={n3} bad={bad3} {el()}")

print("X4: independent engine cross-check (c-below rows s<=5, c=1..3, y<=25)")
memo = {}
bad4 = n4 = 0
for c in range(1, 4):
    for s in range(1, 6):
        for X in partitions(s):
            w = Bval(X) - c
            for y in range(0, 26):
                if y+w < 0: continue
                a = H(y+w, X, y); b = V(y+w, X, y, _memo=memo)
                n4 += 1
                if a != b:
                    bad4 += 1; print(f"  BAD indep X={X} c={c} y={y}: {a} vs {b}")
            H.cache_clear()
check("X4-indep", bad4 == 0, f"cells={n4} bad={bad4} {el()}")

print("X5: threshold table Y(X,c), s<=6, c=0..4 (empirical record)")
for s in range(1, 7):
    parts = []
    for X in partitions(s):
        ys = []
        for c in range(0, 5):
            w = Bval(X) - c
            Y = threshold(X, w, 50)
            ys.append(Y if Y is not None else -1)
        parts.append(f"{X}:{ys}")
        H.cache_clear()
    print(f"  s={s} " + " ".join(parts))

print("TAMPER: negative controls")
from functools import lru_cache
def tampered_H(mode):
    @lru_cache(maxsize=None)
    def Ht(R, X, y):
        if R == 0: return 0
        if mode == "flip" and y > 25:
            return 1 - (sum(X) % 2)
        opts = set()
        seen = set()
        for i, x in enumerate(X):
            if x in seen: continue
            seen.add(x)
            if x >= 2:
                Y2 = tuple(sorted(X[:i] + (x-1,) + X[i+1:], reverse=True))
                opts.add(Ht(R-1, Y2, y))
            else:
                Y2 = tuple(sorted(X[:i] + X[i+1:], reverse=True))
                opts.add(Ht(R-1, Y2, y+1))
        if y >= 1:
            opts.add(1 ^ Ht(R-1, X, y-1))
        if mode == "xor" and y > 25:
            opts = {o ^ 1 for o in opts}
        g = 0
        while g in opts: g += 1
        return g
    return Ht
det = 0
for mode in ("flip", "xor"):
    Ht = tampered_H(mode)
    found = False
    for X, w in [((4,),1),((3,2),2),((5,),2),((2,2),1)]:
        sig = sum(X) % 2
        ok = all(Ht(y+w, X, y) == sig for y in range(30, 41) if y+w >= 0)
        if not ok: found = True; break
    det += (1 if found else 0)
    print(f"  tamper[{mode}]: {'DETECTED' if found else 'NOT DETECTED'}")
    Ht.cache_clear()
check("TAMPER", det == 2, f"detected={det}/2")

print(f"\nTOTAL: PASS={PASS} FAIL={FAIL}")
sys.exit(1 if FAIL else 0)
