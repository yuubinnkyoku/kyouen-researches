#!/usr/bin/env python3
"""verify_sharpness.py - SHARPNESS CONJECTURE for the grand stabilization
boundary (K3758/K3759 program). CONJECTURE (not proved; census only):

  For every composition X with s stones, k parts, B = s + k - 1 and
  largest part n = max(X):

    (C1)  X is SHARP (w0(X) = B, i.e. the row w = B - 1 contains a
          non-sigma cell)  <=>  2*n >= B.
    (C2)  Equivalently: the single corner cell g(X) = H(B-1, X, 0)
          satisfies g(X) != sigma(X)  <=>  2*n >= B.
          (So a non-sharp X has row B-1 all-sigma - the single y=0
          cell already decides the whole row; every sharp X fails
          at y=0: the witness is always the corner cell.)

  Known slices: 2-pile (n,b): sharp iff n > b (2n >= n+b+1 iff n>=b+1);
  tower (n,1^m): sharp iff n >= 2m (= K3757 X8 law, m = j+1).

Layers:
  X1  census s<=15: (C1) over all 683 compositions (y<=70, d-scan<=10)
  X2  census s<=15: (C2) g-cell equivalence + g-value census (g in
      {0,1,2,sigma}; never 3; g<=2 always)
  X3  witness position: first failing y on row B-1 is 0 for every
      sharp X (s<=15)
  X4  independent engine cross-check (g-cells and row B-1, s<=7, y<=20)
  X5  records: d(X) distribution s<=15; tower slice sharp iff n>=2m;
      2-pile slice sharp iff n>b
  X6  deep-y sample: 30 diverse non-sharp X, row B-1 all-sigma y<=300
  TAMPER  negative controls
"""
import sys
import time
from functools import lru_cache
from engine import H, partitions
from indep_engine import V

t0 = time.time()
def el(): return f"[{time.time()-t0:6.1f}s]"

def sigma(X): return sum(X) % 2
def Bval(X): return sum(X) + len(X) - 1

def row_first_fail(X, w, ymax):
    sig = sigma(X)
    for y in range(0, ymax + 1):
        if y + w < 0: continue
        if H(y + w, X, y) != sig: return y
    return None  # no failure in window

def w0_d(X, ymax=70, scan=10):
    B = Bval(X); d = 0
    while d < scan:
        if row_first_fail(X, B - d - 1, ymax) is None: d += 1
        else: return B - d, d
    return B - d, d

PASS = FAIL = 0
def check(name, cond, detail=""):
    global PASS, FAIL
    if cond: PASS += 1; print(f"  PASS {name} {detail}")
    else:   FAIL += 1; print(f"  FAIL {name} {detail}")

print("X1+X2+X3: census s<=15 (single pass)")
bad1 = bad2 = bad3 = n = 0
gcount = {}
ddist = {}
for s in range(1, 16):
    for X in partitions(s):
        B = Bval(X); sig = sigma(X)
        w0, d = w0_d(X)
        sharp = (d == 0)
        pred = (2 * X[0] >= B)
        n += 1
        if pred != sharp: bad1 += 1; print(f"  C1-MISMATCH {X} d={d} 2max={2*X[0]} B={B}")
        g = H(B - 1, X, 0)
        gns = (g != sig)
        if gns != sharp: bad2 += 1; print(f"  C2-MISMATCH {X} g={g} sig={sig} d={d}")
        if g > 2: bad2 += 1; print(f"  G-TOO-BIG {X} g={g}")
        key = g if gns else "SIG"
        gcount[key] = gcount.get(key, 0) + 1
        ddist[d] = ddist.get(d, 0) + 1
        if sharp:
            ff = row_first_fail(X, B - 1, 70)
            if ff != 0: bad3 += 1; print(f"  WITNESS {X} firstfail={ff}")
        H.cache_clear()
check("X1-sharp<=>2max>=B", bad1 == 0, f"comps={n} mismatches={bad1} {el()}")
check("X2-gcell", bad2 == 0, f"g-census={sorted(gcount.items(), key=lambda kv: str(kv[0]))} {el()}")
check("X3-witness-y0", bad3 == 0, f"bad={bad3}")

print("X4: independent engine cross-check (s<=7: g-cells + row B-1 y<=20)")
memo = {}
bad4 = n4 = 0
for s in range(1, 8):
    for X in partitions(s):
        B = Bval(X)
        for y in range(0, 21):
            if y + B - 1 < 0: continue
            a = H(y + B - 1, X, y); b = V(y + B - 1, X, y, _memo=memo)
            n4 += 1
            if a != b: bad4 += 1; print(f"  BAD indep {X} y={y}: {a} vs {b}")
        H.cache_clear()
check("X4-indep", bad4 == 0, f"cells={n4} bad={bad4} {el()}")

print("X5: records (d-distribution, tower slice, 2-pile slice)")
print(f"  d-distribution s<=15: {sorted(ddist.items())}")
tbad = 0; tn = 0
for s in range(1, 16):
    for X in partitions(s):
        if len(X) >= 2 and all(v == 1 for v in X[1:]) and X[0] >= 2:
            m = len(X) - 1
            w0, d = w0_d(X)
            tn += 1
            if (d == 0) != (X[0] >= 2 * m): tbad += 1; print(f"  TOWER-MISMATCH {X}")
        H.cache_clear()
check("X5-tower-slice (sharp iff n>=2m)", tbad == 0, f"towers={tn} bad={tbad}")
pbad = 0; pn = 0
for s in range(2, 16):
    for X in partitions(s):
        if len(X) == 2:
            w0, d = w0_d(X)
            pn += 1
            if (d == 0) != (X[0] > X[1]): pbad += 1; print(f"  PILE2-MISMATCH {X}")
        H.cache_clear()
check("X5-2pile-slice (sharp iff n>b)", pbad == 0, f"pairs={pn} bad={pbad} {el()}")

print("X6: deep-y sample (30 non-sharp X, row B-1 all-sigma y<=300)")
sample = [(2,2),(3,3),(1,1),(2,1,1),(3,1,1),(4,1,1,1),(5,1,1,1),(3,3,2),(4,4,2),
          (2,2,2),(5,5),(3,2,2),(4,3,2),(5,4,3),(2,2,2,2),(3,3,3),(6,6),(4,4,4),
          (5,5,2),(3,3,2,2),(4,2,2,2),(6,4,2),(5,3,3),(7,5,2),(4,4,3,2),(6,3,2,1),
          (5,5,5),(8,4,2),(6,6,2),(4,4,2,2)]
bad6 = 0
for X in sample:
    if 2 * X[0] >= Bval(X):
        print(f"  (skip sharp {X})"); continue
    ff = row_first_fail(X, Bval(X) - 1, 300)
    if ff is not None: bad6 += 1; print(f"  DEEP-FAIL {X} y={ff}")
    H.cache_clear()
check("X6-deep-y", bad6 == 0, f"sample={len(sample)} bad={bad6} {el()}")

print("TAMPER: negative controls")
def census_with(predicate_sharp):
    """re-run the C1 census with a corrupted sharpness predicate"""
    mism = 0
    for s in range(1, 9):
        for X in partitions(s):
            w0, d = w0_d(X, ymax=40)
            if predicate_sharp(X) != (d == 0): mism += 1
            H.cache_clear()
    return mism
# honest predicate: mism == 0; tampered predicates must produce mismatches
m1 = census_with(lambda X: 2 * X[0] >= Bval(X) + 1)   # off-by-one
m2 = census_with(lambda X: 2 * X[0] >= Bval(X) - 2)   # loose
det = (m1 > 0) + (m2 > 0)
print(f"  tamper[off-by-one]: {'DETECTED' if m1 > 0 else 'NOT DETECTED'} ({m1} mismatches)")
print(f"  tamper[loose]: {'DETECTED' if m2 > 0 else 'NOT DETECTED'} ({m2} mismatches)")
check("TAMPER", det == 2, f"detected={det}/2")

print(f"\nTOTAL: PASS={PASS} FAIL={FAIL}")
sys.exit(1 if FAIL else 0)
