#!/usr/bin/env python3
"""python_crosscheck.py — independent Python cross-validation of the witness-window criterion.

Independent re-implementation (from the mathematical definitions, not a port of the JS):
  - class enumeration (full type, M in (MMIN, MMAX], q0 odd 3..33; axis type, M = m^2 <= SMAX)
  - W(X) = min over 5-subsets of max(range_x, range_y); D(X) = same in (x-y, x+y)
  - witness criterion (Prop 2'): exists equal-y or equal-x pair with separation 2b = W(X)
    whose L1 window (radius b around chord midpoint) holds >= 5 points of X.
Checks:
  A) sub-range (1e6, 1.005e6] full-type: per class, brute-force W/D (C(n,5)) when n <= 24,
     fast independent algorithm otherwise (asserted equal on brute-forceable classes);
     criterion === (W == D) must hold for every class; class/failure counts compared to JS.
  B) every failure in the published hunt (1e6,2e6] failureList: rebuild, recompute, verify
     size/n/d and W == D and criterion.
  C) every failure in sqhunt outputs (1e7 and 4e7): same.
"""
import json, sys
from itertools import combinations
from math import isqrt

def sieve_fact(MMAX):
    SPF = [0] * (MMAX + 1)
    for i in range(2, MMAX + 1):
        if SPF[i] == 0:
            for j in range(i, MMAX + 1, i):
                if SPF[j] == 0:
                    SPF[j] = i
    return SPF

def r2(M, SPF):
    m, prod = M, 1
    while m > 1:
        p = SPF[m]; e = 0
        while m % p == 0:
            m //= p; e += 1
        if p % 4 == 3:
            if e % 2 == 1: return 0
        elif p % 4 == 1:
            prod *= (e + 1)
    return 4 * prod

def reps_of(M):
    out = set()
    x = 0
    while x * x <= M:
        y2 = M - x * x
        y = isqrt(y2)
        if y * y == y2:
            for sx in ((0,) if x == 0 else (1, -1)):
                for sy in ((0,) if y == 0 else (1, -1)):
                    out.add((x * sx, y * sy))
        x += 1
    return sorted(out)

def gcd(a, b):
    while b: a, b = b, a % b
    return a

def w0_classes(R, q0, w0s):
    res = []
    for w0 in w0s:
        wx, wy = (-w0[0]) % q0, (-w0[1]) % q0
        zs = [z for z in R if z[0] % q0 == wx and z[1] % q0 == wy]
        if len(zs) >= 5:
            pts = [((z[0] + w0[0]) // q0, (z[1] + w0[1]) // q0) for z in zs]
            res.append((w0, pts))
    return res

def w0_list(q0, M):
    res = M % q0
    out = []
    for a in range(q0):
        for b in range(q0):
            if gcd(gcd(a, b), q0) == 1 and (a * a + b * b) % q0 == res:
                out.append((a, b))
    return out

def brute_span5(pts):
    best = None
    n = len(pts)
    for comb in combinations(range(n), 5):
        xs = [pts[i][0] for i in comb]; ys = [pts[i][1] for i in comb]
        s = max(max(xs) - min(xs), max(ys) - min(ys))
        if best is None or s < best: best = s
    return best

def fast_span5(pts):
    # independent implementation: candidate widths = pairwise x-diffs and y-diffs
    n = len(pts)
    cands = sorted({abs(a[0] - b[0]) for a in pts for b in pts} |
                   {abs(a[1] - b[1]) for a in pts for b in pts})
    px = sorted(pts)
    def check(w):
        j = 0
        for i in range(n):
            if j < i: j = i
            while j + 1 < n and px[j + 1][0] <= px[i][0] + w: j += 1
            if j - i + 1 >= 5:
                ys = sorted(p[1] for p in px[i:j + 1])
                for t in range(len(ys) - 4):
                    if ys[t + 4] - ys[t] <= w: return True
        return False
    for w in cands:
        if check(w): return w
    return None

def WD(pts):
    rot = [(x - y, x + y) for (x, y) in pts]
    if len(pts) <= 24:
        W = brute_span5(pts); D = brute_span5(rot)
    else:
        W = fast_span5(pts); D = fast_span5(rot)
        assert W == brute_span5(pts), "fast W mismatch"
        assert D == brute_span5(rot), "fast D mismatch"
    return W, D

def witness_chords(pts, W):
    n = len(pts); chords = []
    byy = {}
    for i, p in enumerate(pts): byy.setdefault(p[1], []).append(i)
    for y, idxs in byy.items():
        for a, b in combinations(idxs, 2):
            w2 = abs(pts[a][0] - pts[b][0])
            if w2 != W: continue
            sx = pts[a][0] + pts[b][0]
            cnt = sum(1 for (x, yy) in pts if abs(2 * x - sx) + 2 * abs(yy - y) <= w2)
            if cnt >= 5: chords.append(('h', pts[a][0], pts[b][0], y, w2 // 2, cnt))
    byx = {}
    for i, p in enumerate(pts): byx.setdefault(p[0], []).append(i)
    for x, idxs in byx.items():
        for a, b in combinations(idxs, 2):
            w2 = abs(pts[a][1] - pts[b][1])
            if w2 != W: continue
            sy = pts[a][1] + pts[b][1]
            cnt = sum(1 for (xx, y) in pts if 2 * abs(xx - x) + abs(2 * y - sy) <= w2)
            if cnt >= 5: chords.append(('v', x, pts[a][1], pts[b][1], w2 // 2, cnt))
    return chords

def main():
    MMIN, MMAX = 1000000, 1005000
    SPF = sieve_fact(MMAX)
    Q0S = list(range(3, 34, 2))
    classes = 0; fails = 0; mismatches = 0; brute_ok = 0
    py_failures = []
    for M in range(MMIN + 1, MMAX + 1):
        if M % 4 == 3 or r2(M, SPF) == 0: continue
        R = reps_of(M)
        for q0 in Q0S:
            for w0, pts in w0_classes(R, q0, w0_list(q0, M)):
                classes += 1
                W, D = WD(pts)
                f = (W == D)
                crit = len(witness_chords(pts, W)) > 0
                if crit != f:
                    mismatches += 1
                    print("MISMATCH", q0, M, w0, W, D, crit, file=sys.stderr)
                if f:
                    fails += 1
                    py_failures.append({"q0": q0, "M": M, "w0": list(w0), "size": len(pts), "W": W, "D": D})
                if len(pts) <= 24: brute_ok += 1
    partA = {"classes": classes, "failures": fails, "criterion_mismatches": mismatches,
             "brute_force_classes": brute_ok, "py_failures": py_failures}

    # Part B: published hunt failures (1e6, 2e6]
    with open("../strict-two-offbyone-0945z-20261217/outputs/outputs-hunt-1000000-2000000.json") as fh:
        pub = json.load(fh)
    SPF2 = sieve_fact(2000000)
    partB = {"n": len(pub["failureList"]), "verified": 0, "errors": []}
    for F in pub["failureList"]:
        M, q0, w0 = F["M"], F["q0"], tuple(F["w0"])
        R = reps_of(M)
        cl = dict(w0_classes(R, q0, [w0]))
        pts = cl[w0]
        W, D = WD(pts)
        chords = witness_chords(pts, W)
        ok = (len(pts) == F["size"] and W + 1 == F["n"] and D == F["d"] and W == D and len(chords) > 0)
        if ok: partB["verified"] += 1
        else: partB["errors"].append({"q0": q0, "M": M, "w0": list(w0), "size": len(pts), "W": W, "D": D, "chords": chords, "F": F})

    # Part C: sqhunt failures (1e7 and 4e7), axis classes
    partC = {}
    for SMAX in (10000000, 40000000):
        with open(f"outputs/outputs-sqhunt-{SMAX}-99.json") as fh:
            sq = json.load(fh)
        SPFs = sieve_fact(SMAX)
        verified = 0; errors = []
        for F in sq["failureList"]:
            M, q0, w0 = F["M"], F["q0"], tuple(F["w0"])
            R = reps_of(M)
            cl = dict(w0_classes(R, q0, [w0]))
            pts = cl[w0]
            W, D = WD(pts)
            chords = witness_chords(pts, W)
            ok = (len(pts) == F["size"] and W + 1 == F["n"] and D == F["d"] and W == D and len(chords) > 0)
            if ok: verified += 1
            else: errors.append({"q0": q0, "M": M, "w0": list(w0)})
        partC[str(SMAX)] = {"n": len(sq["failureList"]), "verified": verified, "errors": errors}

    out = {"meta": {"script": "python_crosscheck.py", "MMIN": MMIN, "MMAX": MMAX},
           "partA_subrange": partA, "partB_hunt_failures": partB, "partC_sqhunt_failures": partC}
    with open("outputs/outputs-python-crosscheck.json", "w") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps({"partA": partA, "partB": {k: v for k, v in partB.items() if k != "errors"},
                      "partB_errors": len(partB["errors"]),
                      "partC": {k: {"n": v["n"], "verified": v["verified"], "errors": len(v["errors"])} for k, v in partC.items()}}))

if __name__ == "__main__":
    main()
