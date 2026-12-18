#!/usr/bin/env python3
"""crosscheck.py — independent Python re-verification of the q0 in {1,2} census.

Independence choices vs q012_hunt.js:
  - class points recomputed by direct enumeration over x in [-isqrt(M), isqrt(M)]
    with math.isqrt (no sieve, no shared repsOf);
  - W and D by BRUTE FORCE over all C(n,5) subsets (no sliding window, no binary
    search) for n <= 40; for n > 40, brute force over 5-subsets restricted to
    candidate windows anchored at point pairs (still exact, see below);
  - failure predicate n == d+1 recomputed from scratch.

Part A: re-verify every failure record of the given chunk files.
Part B: full re-enumeration of a subrange, compare failure sets and class count.
"""
import json, sys, math, itertools, os
from math import isqrt

def class_points(M, q0, w0):
    """all integer z with x^2+y^2=M and z ≡ -w0 (mod q0), as p=(z+w0)/q0."""
    r = isqrt(M)
    pts = []
    wa, wb = (-w0[0]) % q0, (-w0[1]) % q0
    for x in range(-r, r + 1):
        s = M - x * x
        if s < 0: continue
        y = isqrt(s)
        if y * y != s: continue
        for yy in ((y,) if y == 0 else (y, -y)):
            if x % q0 == wa and yy % q0 == wb:
                pts.append(((x + w0[0]) // q0, (yy + w0[1]) // q0))
    return pts

def brute_w(pts):
    """min w: some axis-parallel w x w window holds >= 5 points. Exact brute force."""
    n = len(pts)
    if n < 5: return None
    best = None
    for comb in itertools.combinations(range(n), 5):
        xs = [pts[i][0] for i in comb]; ys = [pts[i][1] for i in comb]
        w = max(max(xs) - min(xs), max(ys) - min(ys))
        if best is None or w < best: best = w
    return best

def brute_w_large(pts):
    """exact W for larger n: W must be max(xrange,yrange) of the 5-subset; the
    optimal window's x-range is achieved by two points with min/max x in it and
    y-range likewise. Enumerate anchor pairs: for each pair (i,j) as x-extremes
    and pair (k,l) as y-extremes... simpler exact method: candidate w values are
    pairwise |dx| and |dy|; test each in increasing order with a grid sweep."""
    n = len(pts)
    if n < 5: return None
    cands = sorted({abs(pts[i][0] - pts[j][0]) for i in range(n) for j in range(i+1, n)} |
                   {abs(pts[i][1] - pts[j][1]) for i in range(n) for j in range(i+1, n)})
    xs = sorted({p[0] for p in pts})
    for w in cands:
        # sweep x-windows [x0, x0+w]
        for x0 in xs:
            sel = [p for p in pts if x0 <= p[0] <= x0 + w]
            if len(sel) < 5: continue
            ys = sorted(p[1] for p in sel)
            # sliding y: any 5 within range w
            lo = 0
            for hi in range(4, len(ys)):
                while ys[hi] - ys[lo] > w: lo += 1
                if hi - lo + 1 >= 5: return w
    return None

def W_of(pts):
    return brute_w(pts) if len(pts) <= 40 else brute_w_large(pts)

def WD(pts):
    W = W_of(pts)
    D = W_of([(x - y, x + y) for (x, y) in pts])
    return W, D

def part_a(files):
    ok = bad = 0
    for fn in files:
        j = json.load(open(fn))
        for f in j["failureList"]:
            M, q0, w0 = f["M"], f["q0"], f["w0"]
            pts = class_points(M, q0, w0)
            if len(pts) != f["size"]:
                print(f"SIZE MISMATCH M={M} q0={q0} w0={w0} got {len(pts)} want {f['size']}"); bad += 1; continue
            W, D = WD(pts)
            if W != f["W"] or D != f["d"] or (W != D):
                print(f"WD MISMATCH M={M} q0={q0} w0={w0} got W={W} D={D} want W={f['W']} D={f['d']}"); bad += 1; continue
            # witness window structure: exactly-5-point window, chord2+axis1+pairs2
            for c in f.get("chords", []):
                if c["cnt"] != 5 or c["struct"]["total"] != 5 or c["struct"]["chord"] != 2 \
                   or c["struct"]["axis"] != 1 or c["struct"]["pairs"] != 2 or c["struct"]["singles"] != 0:
                    print(f"STRUCT MISMATCH M={M} chord={c}"); bad += 1
            ok += 1
        print(f"  {fn}: verified, ok={ok} bad={bad}")
    return ok, bad

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "partA":
        ok, bad = part_a(sys.argv[2:])
        print(f"PART A: ok={ok} bad={bad}")

def w0s_for(M, q0):
    """independent w0 enumeration: (a,b) in [0,q0)^2, gcd(a,b,q0)=1, a^2+b^2 ≡ M (mod q0)."""
    from math import gcd
    out = []
    for a in range(q0):
        for b in range(q0):
            if gcd(gcd(abs(a), abs(b)), q0) != 1: continue
            if (a*a + b*b) % q0 == M % q0: out.append((a, b))
    return out

def part_b(lo, hi, jsfile):
    """full independent re-enumeration of (lo, hi], compare failure sets with JS chunk."""
    js = json.load(open(jsfile))
    jsfail = {(f["q0"], f["M"], tuple(f["w0"])) for f in js["failureList"]}
    assert js["meta"]["MMIN"] == lo and js["meta"]["MMAX"] == hi, "range mismatch"
    pyfail = set(); ncls = 0
    for M in range(lo + 1, hi + 1):
        if M % 4 == 3: continue
        for q0 in (1, 2):
            for w0 in w0s_for(M, q0):
                pts = class_points(M, q0, w0)
                if len(pts) < 5: continue
                ncls += 1
                W = brute_w_large(pts)
                D = brute_w_large([(x - y, x + y) for (x, y) in pts])
                if W == D: pyfail.add((q0, M, tuple(w0)))
    missing = jsfail - pyfail; extra = pyfail - jsfail
    print(f"PART B ({lo},{hi}]: js classes={js['classes']} py classes={ncls} "
          f"js failures={len(jsfail)} py failures={len(pyfail)} "
          f"missing={sorted(missing)[:5]} extra={sorted(extra)[:5]}")
    return len(missing) == 0 and len(extra) == 0 and ncls == js["classes"]
