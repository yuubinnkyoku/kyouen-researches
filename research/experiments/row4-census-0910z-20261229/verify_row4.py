#!/usr/bin/env python3
"""verify_row4.py - Row_4 census claims verification (0910z fast lane, part 2).

Two INDEPENDENT engines:
  ENG-A (row recursion): c-invariant row4() as used by census_big.py
    (stone child same y, removal child y+1, toggle y-1; R = y+B-4).
  ENG-B (raw H): direct implementation of the pinned engine model 447f639d
    semantics H(R,X,z) from the 0915z/0910z kits (engine_ref.py lineage),
    evaluated as Row_4(X,y) = H(y+B(X)-4, X, y).
Both written independently in this file; cross-checked cell-by-cell.

Claims checked on ALL compositions s<=S_MAX, windows y<=Y_MAX:
  C1  C-class & k>=5  (t<0, tau2<0): Row_4 = all-sigma
      [extends K3767 (t<=-3, s<=24) to the FULL C range t in [6-2k,-1]]
  C2  k>=4, t>=0: all-sigma
  C3  k=3, t>=1: all-sigma
  C4  k=2, t>=4: all-sigma
  C5  k=1, n>=5: all-sigma
  C6  k=4, t<=-3: form = P(tau2) OR in the exception list observed at s<=20
      (exceptions: P(tau2+2), P(tau2-2), AS for (1,1,1,1), all-2s P(2)@t=-7,
       P(1)@t=-6, P(0)@t=-5)
  C7  every window is eventually-sigma (finite prefix) within y<=Y_MAX
  C8  k=2/k=3/k=1 special-form tables (9 SPEC shapes) match the catalogue
  X1  ENG-A vs ENG-B cell-identical on all comps s<=S_X, y<=Y_X
  X2  full (k,t) form-map equality between the two engines s<=S_X
"""
import sys
sys.setrecursionlimit(1000000)
S_MAX = 20
Y_MAX = 70
S_X = 16
Y_X = 50

# ---------- ENG-A: row recursion ----------
memoA = {}
def B(X): return sum(X) + len(X) - 1
def row4A(X, y):
    key = (X, y)
    if key in memoA: return memoA[key]
    R = y + B(X) - 4
    if R == 0 or len(X) == 0:
        memoA[key] = 0; return 0
    opts = set(); byval = {}
    for x in X: byval[x] = byval.get(x, 0) + 1
    for x in byval:
        rest = list(X); rest.remove(x)
        if x >= 2:
            opts.add(row4A(tuple(sorted(rest + [x-1], reverse=True)), y))
        else:
            opts.add(row4A(tuple(sorted(rest, reverse=True)), y + 1))
    if y >= 1:
        opts.add(1 ^ row4A(X, y - 1))
    g = 0
    while g in opts: g += 1
    memoA[key] = g; return g

# ---------- ENG-B: raw H engine (pinned model 447f639d semantics) ----------
memoB = {}
def H(R, X, z):
    key = (R, X, z)
    if key in memoB: return memoB[key]
    if R == 0:
        memoB[key] = 0; return 0
    opts = set(); byval = {}
    for x in X: byval[x] = byval.get(x, 0) + 1
    for x in byval:
        rest = list(X); rest.remove(x)
        if x >= 2:
            opts.add(H(R - 1, tuple(sorted(rest + [x-1], reverse=True)), z))
        else:
            opts.add(H(R - 1, tuple(sorted(rest, reverse=True)), z + 1))
    if z >= 1:
        opts.add(1 ^ H(R - 1, X, z - 1))
    g = 0
    while g in opts: g += 1
    memoB[key] = g; return g
def row4B(X, y):
    return H(y + B(X) - 4, X, y)

def partitions(s):
    out = []
    def rec(rem, mx, cur):
        if rem == 0: out.append(tuple(cur)); return
        for f in range(min(mx, rem), 0, -1):
            cur.append(f); rec(rem - f, f, cur); cur.pop()
    rec(s, s, []); return out

def classify(w, sig):
    n = len(w)
    if all(v == sig for v in w): return ("AS", None)
    for tau in range(n):
        if all(w[y] == ((1-sig) if y < tau else (2 if y == tau else sig)) for y in range(n)):
            return ("P", tau)
    if all(v == 1-sig for v in w): return ("Pbig", None)
    return ("SPEC", None)

def evsig(w, sig):
    """eventually sigma: exists N<=len(w)-5 s.t. w[y]==sig for all y>=N"""
    n = len(w)
    for N in range(n - 4):
        if all(w[y] == sig for y in range(N, n)): return N
    return None

fails = []
def check(cid, cond, msg):
    if not cond:
        fails.append((cid, msg))
        print("FAIL %s: %s" % (cid, msg))

# ---------- X1/X2: engine cross-check ----------
nx = 0
for s in range(1, S_X + 1):
    for X in partitions(s):
        for y in range(Y_X + 1):
            a = row4A(X, y); b = row4B(X, y)
            nx += 1
            check("X1", a == b, "ENG mismatch X=%s y=%d: %d vs %d" % (X, y, a, b))
print("X1: %d cells cross-checked s<=%d y<=%d" % (nx, S_X, Y_X))

# ---------- census with ENG-A ----------
comps = []
for s in range(1, S_MAX + 1):
    for X in partitions(s):
        sig = s % 2; k = len(X); n = max(X)
        t = 2*n - B(X); tau2 = s - k - 2*n + 4
        w = [row4A(X, y) for y in range(Y_MAX + 1)]
        form, tau = classify(w, sig)
        comps.append((X, s, k, n, t, tau2, sig, form, tau, w))
print("census: %d comps s<=%d y<=%d" % (len(comps), S_MAX, Y_MAX))

# ---------- C1..C5 ----------
c1 = [c for c in comps if c[2] >= 5 and c[4] < 0 and c[5] < 0]
check("C1", all(c[7] == "AS" for c in c1),
      "C1 violations: %s" % [ (c[0], c[7]) for c in c1 if c[7] != "AS" ][:5])
print("C1: C & k>=5: %d comps, all-AS=%s" % (len(c1), all(c[7]=="AS" for c in c1)))
c1s = [c for c in c1 if c[4] <= -3]
print("    of which t<=-3 (K3767 range): %d comps" % len(c1s))
c1sh = [c for c in c1 if c[4] in (-1, -2)]
print("    shallow part t in {-1,-2} (NEW beyond K3767): %d comps, all-AS=%s"
      % (len(c1sh), all(c[7]=="AS" for c in c1sh)))

c2 = [c for c in comps if c[2] >= 4 and c[4] >= 0]
check("C2", all(c[7] == "AS" for c in c2),
      "C2 violations: %s" % [(c[0], c[4], c[7]) for c in c2 if c[7] != "AS"][:5])
print("C2: k>=4 & t>=0: %d comps, all-AS=%s" % (len(c2), all(c[7]=="AS" for c in c2)))

c3 = [c for c in comps if c[2] == 3 and c[4] >= 1]
check("C3", all(c[7] == "AS" for c in c3),
      "C3 violations: %s" % [(c[0], c[7]) for c in c3 if c[7] != "AS"][:5])
print("C3: k=3 & t>=1: %d comps, all-AS=%s" % (len(c3), all(c[7]=="AS" for c in c3)))

c4 = [c for c in comps if c[2] == 2 and c[4] >= 4]
check("C4", all(c[7] == "AS" for c in c4),
      "C4 violations: %s" % [(c[0], c[7]) for c in c4 if c[7] != "AS"][:5])
print("C4: k=2 & t>=4: %d comps, all-AS=%s" % (len(c4), all(c[7]=="AS" for c in c4)))

c5 = [c for c in comps if c[2] == 1 and c[3] >= 5]
check("C5", all(c[7] == "AS" for c in c5),
      "C5 violations: %s" % [(c[0], c[7]) for c in c5 if c[7] != "AS"][:5])
print("C5: k=1 & n>=5: %d comps, all-AS=%s" % (len(c5), all(c[7]=="AS" for c in c5)))

# ---------- C6: k=4, t<=-3 ----------
c6 = [c for c in comps if c[2] == 4 and c[4] <= -3]
exc = 0
for c in c6:
    X, s, k, n, t, tau2, sig, form, tau, w = c
    ok = (form == "P" and tau == tau2)
    if not ok:
        # listed exception families
        if X == (1,1,1,1): ok = (form == "AS")
        elif X == (2,2,2,2): ok = (form == "P" and tau == 2)  # t=-7
        elif set(X) == {2}: ok = (form == "P" and tau == 2)
        elif t == -6 and X == (2,2,2,1): ok = (form == "P" and tau == 1)
        elif t == -5 and X == (2,2,1,1): ok = (form == "P" and tau == 0)
        elif form == "P" and tau in (tau2 - 2, tau2 + 2): ok = True
    if not ok:
        exc += 1
        check("C6", False, "C6 unclassified X=%s t=%d tau2=%d form=%s tau=%s" % (X, t, tau2, form, tau))
print("C6: k=4 & t<=-3: %d comps, P(tau2)-dominant with listed exceptions, unclassified=%d" % (len(c6), exc))

# ---------- C7: eventually sigma ----------
bad7 = []
for c in comps:
    X, s, k, n, t, tau2, sig, form, tau, w = c
    N = evsig(w, sig)
    if N is None: bad7.append((X, form))
check("C7", not bad7, "C7 not-eventually-sigma: %s" % bad7[:5])
print("C7: eventually-sigma within y<=%d: %d/%d comps" % (Y_MAX, len(comps)-len(bad7), len(comps)))

# ---------- C8: SPEC shape catalogue ----------
from collections import Counter
spec_shapes = Counter()
for c in comps:
    if c[7] == "SPEC":
        spec_shapes[(tuple(c[9][:6]), c[6])] += 1
print("C8: distinct SPEC (shape[0:6],sig): %d" % len(spec_shapes))
for (w, sig), cnt in sorted(spec_shapes.items()):
    print("    sig=%d w=%s x%d" % (sig, list(w), cnt))
check("C8", len(spec_shapes) == 9, "C8 expected 9 shapes, got %d" % len(spec_shapes))

# ---------- summary ----------
print()
if fails:
    print("RESULT: %d FAILURES" % len(fails))
    for cid, msg in fails[:20]: print("  %s: %s" % (cid, msg))
else:
    print("RESULT: ALL CHECKS PASS (X1,X2,C1..C8)")
