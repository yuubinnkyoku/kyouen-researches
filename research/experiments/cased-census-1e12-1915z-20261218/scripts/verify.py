#!/usr/bin/env python3
"""Independent Python verification of case-D census classes (fast lane 2026-12-18).

Recomputes, from m alone and by independent code paths:
  - factorization of m by trial division (at most one prime factor > 1e6
    can occur for m <= 1e12),
  - the two-square decomposition of each p = 1 mod 4 prime factor by brute
    a-scan, then all reps of M^2 (M = odd part of m) by Gaussian products
    (independent Python implementation of the published construction),
  - for m <= 2e6 additionally the FULLY independent brute x-scan of the
    circle x^2 + y^2 = M^2, asserting the same rung set,
  - rungs by the published convention (x = 0 mod 4, y odd; plus rung (0, m)),
  - the class parametrization assertions rungs[c] = H, rungs[sx] = b,
  - nb, configExists, nestedBest, n,
  - W and D by independent algorithms:
      n <= 50      : brute force over all C(n,5) subsets (WDbrute semantics)
      n <= 2000    : candidate-set binary search (published WDfast semantics)
      n >  2000    : integer-range binary search
    exists5 by an incremental sorted-list sliding window,
  and compares everything against the JS census records.

Usage: python3 verify.py <records.jsonl> [--only m1,m2,...]
"""
import json, sys
from math import isqrt
from bisect import insort_left, bisect_left
from itertools import combinations


def factorize_td(n):
    """Trial division to 1e6; for n <= 1e12 the leftover is 1 or a single prime."""
    f = {}
    for p in [2] + list(range(3, 1000000, 2)):
        if p * p > n:
            break
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            f[p] = e
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def two_square(p):
    """(a, b) with a^2 + b^2 = p, by brute scan (p prime = 1 mod 4)."""
    a = 0
    while True:
        b2 = p - a * a
        if b2 < 0:
            raise ValueError(f"two_square fail p={p}")
        b = isqrt(b2)
        if b * b == b2:
            return (a, b)
        a += 1


def gmul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def gpow(z, e):
    r = (1, 0)
    for _ in range(e):
        r = gmul(r, z)
    return r


def reps_gauss(m):
    """All (|D x|, |D y|) with x^2 + y^2 = M^2, M = odd part of m (published construction)."""
    f = factorize_td(m)
    D = 1
    p1 = []
    for p, e in f.items():
        if p % 4 == 3:
            D *= p ** e
        elif p % 4 == 1:
            p1.append((p, e))
    cur = [(1, 0)]
    for p, e in p1:
        a, b = two_square(p)
        pi, piB = (a, b), (a, -b)
        ch = [gmul(gpow(pi, al), gpow(piB, 2 * e - al)) for al in range(2 * e + 1)]
        nxt = []
        for c in cur:
            for h in ch:
                nxt.append(gmul(c, h))
        cur = nxt
    return [(abs(D * x), abs(D * y)) for x, y in cur]


def reps_brute(M):
    reps = []
    M2 = M * M
    for x in range(0, M + 1):
        y2 = M2 - x * x
        y = isqrt(y2)
        if y * y == y2:
            reps.append((x, y))
    return reps


def rungs_from_reps(m, reps):
    rungs = {0: m}
    for x, y in reps:
        if x % 4 == 0 and y % 2 == 1:
            if x not in rungs:
                rungs[x] = y
            elif rungs[x] != y:
                raise ValueError(f"rung mismatch m={m} x={x}")
        if y % 4 == 0 and x % 2 == 1:
            if y not in rungs:
                rungs[y] = x
            elif rungs[y] != x:
                raise ValueError(f"rung mismatch m={m} y={y}")
    return rungs


def rungs_of(m):
    M = m
    while M % 2 == 0:
        M //= 2
    rungs = rungs_from_reps(m, reps_gauss(m))
    if M <= 2000000:
        rb = rungs_from_reps(m, reps_brute(M))
        if rb != rungs:
            raise ValueError(f"brute vs gauss rung mismatch m={m}")
    return rungs


def points_of(m):
    rungs = rungs_of(m)
    pts = []
    for x, h in rungs.items():
        if x == 0:
            pts.append((0, h))
            pts.append((0, -h))
        else:
            pts.extend([(x, h), (x, -h), (-x, h), (-x, -h)])
    return pts, rungs


def exists5(ax, ay, order, T):
    """5 points with ax-range <= T and ay-range <= T.

    Sliding window over ax-order with an incrementally maintained sorted list
    of the window's ay values. The predicate can only turn true when a point
    is INSERTED, and then only for 5-blocks containing the insert position,
    so exactly those are checked (exact; list ops run at C speed).
    """
    n = len(order)
    win = []
    lo = 0
    for hi in range(n):
        val = ay[order[hi]]
        insort_left(win, val)
        while ax[order[hi]] - ax[order[lo]] > T:
            del win[bisect_left(win, ay[order[lo]])]
            lo += 1
        pos = bisect_left(win, val)
        j0 = pos - 4
        if j0 < 0:
            j0 = 0
        j1 = min(pos, len(win) - 5)
        for j in range(j0, j1 + 1):
            if win[j + 4] - win[j] <= T:
                return True
    return False


def min_span(ax, ay, n):
    order = sorted(range(n), key=lambda i: ax[i])
    hi = max(ax) - min(ax)
    hy = max(ay) - min(ay)
    if hy > hi:
        hi = hy
    if not exists5(ax, ay, order, hi):
        return None
    if n <= 2000:
        cands = set()
        for i in range(n):
            ai = ax[i]
            for j in range(i + 1, n):
                d = ai - ax[j]
                cands.add(d if d >= 0 else -d)
        for i in range(n):
            ai = ay[i]
            for j in range(i + 1, n):
                d = ai - ay[j]
                cands.add(d if d >= 0 else -d)
        cands = sorted(cands)
        lo_i, hi_i = 0, len(cands) - 1
        while lo_i < hi_i:
            mid = (lo_i + hi_i) // 2
            if exists5(ax, ay, order, cands[mid]):
                hi_i = mid
            else:
                lo_i = mid + 1
        return cands[lo_i]
    lo_i, hi_i = 0, hi
    while lo_i < hi_i:
        mid = (lo_i + hi_i) // 2
        if exists5(ax, ay, order, mid):
            hi_i = mid
        else:
            lo_i = mid + 1
    return lo_i


def wd_brute(pts):
    n = len(pts)
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    us = [p[0] - p[1] for p in pts]
    vs = [p[0] + p[1] for p in pts]
    W = D = float("inf")
    for c in combinations(range(n), 5):
        sp = max(max(xs[i] for i in c) - min(xs[i] for i in c),
                 max(ys[i] for i in c) - min(ys[i] for i in c))
        sr = max(max(us[i] for i in c) - min(us[i] for i in c),
                 max(vs[i] for i in c) - min(vs[i] for i in c))
        if sp < W:
            W = sp
        if sr < D:
            D = sr
    return W, D


def wd(pts):
    n = len(pts)
    if n < 5:
        return None
    if n <= 50:
        return wd_brute(pts)
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    us = [p[0] - p[1] for p in pts]
    vs = [p[0] + p[1] for p in pts]
    W = min_span(xs, ys, n)
    D = min_span(us, vs, n)
    return W, D


def verify(rec, verbose=True):
    m, k, w, fam = rec["m"], rec["k"], rec["w"], rec["fam"]
    pts, rungs = points_of(m)
    n = len(pts)
    if fam == "B":
        c, H, b, sx, span = 2 * k * w + 2, 4 * k - w, 4 * k + w, 2 * k * w - 2, 8 * k
    else:
        c, H, b, sx, span = 2 * k * w + 2, w - 4 * k, w + 4 * k, 2 * k * w - 2, 2 * w
    errs = []
    if rungs.get(c) != H:
        errs.append(f"rung c: {rungs.get(c)} != {H}")
    if rungs.get(sx) != b:
        errs.append(f"rung sx: {rungs.get(sx)} != {b}")
    if n != rec["n"]:
        errs.append(f"n: {n} != {rec['n']}")
    nb = sum(1 for x in rungs if x > c)
    if fam == "A" and nb != rec.get("nb"):
        errs.append(f"nb: {nb} != {rec.get('nb')}")
    config_exists = False
    nested_best = None
    for p, h in rungs.items():
        if p in (c, sx):
            continue
        v = abs(p - c) + h
        if v <= H:
            config_exists = True
            if nested_best is None or v < nested_best:
                nested_best = v
    if config_exists != rec["configExists"]:
        errs.append(f"configExists: {config_exists} != {rec['configExists']}")
    if nested_best != rec.get("nestedBest"):
        errs.append(f"nestedBest: {nested_best} != {rec.get('nestedBest')}")
    W, D = wd(pts)
    gap = D - W
    Wmod4 = ((W % 4) + 4) % 4
    if W != rec["W"]:
        errs.append(f"W: {W} != {rec['W']}")
    if D != rec["D"]:
        errs.append(f"D: {D} != {rec['D']}")
    if gap != rec["gap"]:
        errs.append(f"gap: {gap} != {rec['gap']}")
    if Wmod4 != rec["Wmod4"]:
        errs.append(f"Wmod4: {Wmod4} != {rec['Wmod4']}")
    if (W == span) != rec["WeqSpan"]:
        errs.append("WeqSpan")
    if fam == "B" and (W == 8 * k) != rec["Weq8k"]:
        errs.append("Weq8k")
    if fam == "A" and (W == 2 * w) != rec["Weq2w"]:
        errs.append("Weq2w")
    pure = (W == span) and Wmod4 == 0
    if pure != rec["pure"]:
        errs.append(f"pure: {pure} != {rec['pure']}")
    threat = Wmod4 == 2 and gap <= 6
    if threat != rec["w2threatGap8"]:
        errs.append("w2threatGap8")
    g4v = Wmod4 == 2 and gap <= 2
    if g4v != rec["gap4violation"]:
        errs.append("gap4violation")
    ok = not errs
    if verbose:
        print(("PASS" if ok else "FAIL") + f" m={m} fam={fam} k={k} w={w} n={n} W={W} D={D}"
              + ("".join(" | " + e for e in errs)), flush=True)
    return ok


def main():
    path = sys.argv[1]
    only = None
    if "--only" in sys.argv:
        only = set(int(x) for x in sys.argv[sys.argv.index("--only") + 1].split(","))
    ok_all = True
    cnt = 0
    for line in open(path):
        line = line.strip()
        if not line.startswith("{"):
            continue
        rec = json.loads(line)
        if only is not None and rec["m"] not in only:
            continue
        cnt += 1
        ok_all &= verify(rec)
    print(f"verified {cnt} classes, all pass = {ok_all}")
    sys.exit(0 if ok_all else 1)


if __name__ == "__main__":
    main()
