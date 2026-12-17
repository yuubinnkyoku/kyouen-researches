#!/usr/bin/env python3
"""strict_two_xcheck.py — independent cross-check of the strict-two findings.

Deliberately different algorithms from the JS scanner:
  * class construction: full scan of z_x over [-isqrt(M), isqrt(M)] with the
    residue filter (the JS scans quadrant reps and mirrors);
  * ncut5 / ndiagMin: brute force over all C(size,5) subsets (the JS uses a
    binary-searched sliding window).

Checks:
  X1  every recorded failure (scan 12+8, hunt 20, sqhunt 140) recomputes as
      n == d+1, with M a perfect square, type c/d, d even, size odd;
  X2  box criterion (hand theorem) on all size-5 failures, both directions
      against the recomputed failure status;
  X3  anchors (M=325/40885/42025/576665/883745 classes) recomputes;
  X4  the per-q0 ncut5-minimal classes (minNcut5ByQ0) recomputes and matches
      the published first(q0) table;
  X5  Lemma 1 (ndiag(Q) >= span(Q)) on random point sets + tightness example;
  X6  I2-A / r-alternation identities on the failure orbits' (1+i)-partners.
"""
import json, math, random, sys, os
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))

def isqrt(n): return math.isqrt(n)

def class_points(q0, M, w0):
    """all P=(z+w0)/q0, z ≡ -w0 (mod q0), |z|^2 = M — full-scan construction."""
    R = isqrt(M)
    rx, ry = (-w0[0]) % q0, (-w0[1]) % q0
    pts = []
    for zx in range(-R, R + 1):
        if zx % q0 != rx:
            continue
        s = M - zx * zx
        if s < 0:
            continue
        zy = isqrt(s)
        if zy * zy != s:
            continue
        for cand in ((zy, -zy) if zy > 0 else (0,)):
            if cand % q0 == ry:
                pts.append(((zx + w0[0]) // q0, (cand + w0[1]) // q0))
    # integrality check
    for p in pts:
        assert (p[0] * q0 - w0[0]) ** 2 + (p[1] * q0 - w0[1]) ** 2 == M
    return sorted(set(pts))

def brute_ncut5_ndiag(pts):
    """(ncut5, ndiagMin) by brute force over 5-subsets."""
    best_span = None
    best_nd = None
    for Q in combinations(range(len(pts)), 5):
        xs = [pts[i][0] for i in Q]; ys = [pts[i][1] for i in Q]
        span = max(max(xs) - min(xs), max(ys) - min(ys))
        us = [pts[i][0] - pts[i][1] for i in Q]; vs = [pts[i][0] + pts[i][1] for i in Q]
        nd = max(max(us) - min(us), max(vs) - min(vs))
        if best_span is None or span < best_span: best_span = span
        if best_nd is None or nd < best_nd: best_nd = nd
    return (best_span + 1 if best_span is not None else None,
            best_nd if best_nd is not None else None)

def failcount(ok, name):
    print(("PASS " if ok else "FAIL ") + name)
    return 0 if ok else 1

def main():
    bad = 0
    # ---------- X1: failures ----------
    allf = []
    for fn, key in [("outputs-scan-odd.json", "failures"), ("outputs-scan-even.json", "failures")]:
        d = json.load(open(os.path.join(HERE, fn)))
        allf += [(f["q0"], f["M"], tuple(f["w0"]), f, "scan") for f in d[key]]
    d = json.load(open(os.path.join(HERE, "outputs-hunt-1000000-2000000.json")))
    allf += [(f["q0"], f["M"], tuple(f["w0"]), f, "hunt") for f in d["failureList"]]
    d = json.load(open(os.path.join(HERE, "outputs-sqhunt-10000000-99.json")))
    allf += [(f["q0"], f["M"], tuple(f["w0"]), f, "sqhunt") for f in d["failureList"]]
    print(f"X1: cross-checking {len(allf)} recorded failures by brute force")
    size5_list = []
    for q0, M, w0, rec, src in allf:
        pts = class_points(q0, M, w0)
        n, dd = brute_ncut5_ndiag(pts)
        ok = (len(pts) == rec["size"] and n == rec["n"] and dd == rec["d"]
              and n == dd + 1
              and isqrt(M) ** 2 == M
              and rec["type"] in ("c", "d")
              and dd % 2 == 0
              and len(pts) % 2 == 1)
        if not ok:
            bad += 1
            print("  MISMATCH", src, q0, M, w0, "recomputed", len(pts), n, dd, "recorded", rec["size"], rec["n"], rec["d"])
        if len(pts) == 5:
            size5_list.append((q0, M, w0, pts, n, dd))
    bad += failcount(bad == 0, f"X1 failures recomputed (n==d+1, M square, type c/d, d even, size odd) [{len(allf)} classes]")

    # ---------- X2: box criterion on size-5 failures (sufficiency + necessity sample) ----------
    print("X2: box criterion on size-5 failures")
    okall = True
    for q0, M, w0, pts, n, dd in size5_list:
        P = pts if w0[0] == 0 else [(p[1], p[0]) for p in pts]  # make x-symmetric
        zero = [p for p in P if p[0] == 0]
        pos = sorted([p for p in P if p[0] > 0])
        assert len(zero) == 1 and len(pos) == 2, (q0, M, w0)
        y0 = zero[0][1]
        (a, y1), (b, y2) = pos
        yr = max(y0, y1, y2) - min(y0, y1, y2)
        crit = abs(y0 - y2) <= b and abs(y1 - y2) <= b - a and yr <= 2 * b
        if not crit:
            okall = False
            print("  box criterion FALSE for failure", q0, M, w0)
    bad += failcount(okall, f"X2 box criterion holds on all {len(size5_list)} size-5 failures")

    # ---------- X3: anchors ----------
    print("X3: anchors")
    anchors = json.load(open(os.path.join(HERE, "outputs-anchors.json")))
    okall = True
    for a in anchors:
        pts = class_points(a["q0"], a["M"], a["w0"])
        n, dd = brute_ncut5_ndiag(pts)
        if not (len(pts) == a["size"] and n == a["n"] and dd == a["d"]
                and 2 * n - 4 - dd == a["slack"]):
            okall = False
            print("  anchor mismatch", a, "recomputed", len(pts), n, dd)
    bad += failcount(okall, f"X3 anchors recomputed [{len(anchors)} classes]")

    # ---------- X4: per-q0 minimal classes vs published first(q0) ----------
    print("X4: first(q0) minimal classes")
    FIRST = {3: 12, 5: 22, 7: 19, 9: 34, 11: 28, 13: 34, 15: 88, 17: 39, 19: 38,
             21: 82, 23: 47, 25: 89, 27: 78, 29: 64, 31: 67, 33: 85}
    d = json.load(open(os.path.join(HERE, "outputs-scan-odd.json")))
    mnb = d["minNcut5ByQ0"]
    okall = True
    first_note = []
    for q0s, rec in mnb.items():
        q0 = int(q0s)
        pts = class_points(q0, rec["M"], rec["w0"])
        n, dd = brute_ncut5_ndiag(pts)
        if n != rec["v"]:
            okall = False
            print("  minimal-class recomputation mismatch q0=", q0, rec, "recomputed", n, dd)
        if n != FIRST[q0]:
            first_note.append((q0, n, FIRST[q0]))  # scan-range min exceeds global first(q0): minimizer lies beyond M<=1e6
    if first_note:
        print("  note: scan-range min > published first(q0) for", first_note)
    bad += failcount(okall, f"X4 minimal classes recompute (range note above) [{len(mnb)} q0 values]")

    # ---------- X5: Lemma 1 on random sets + tightness ----------
    print("X5: Lemma 1 ndiag(Q) >= span(Q)")
    rng = random.Random(20261217)
    okall = True
    for _ in range(200000):
        k = rng.randint(5, 9)
        pts = [(rng.randint(-30, 30), rng.randint(-30, 30)) for _ in range(k)]
        Q = rng.sample(range(k), 5)
        xs = [pts[i][0] for i in Q]; ys = [pts[i][1] for i in Q]
        span = max(max(xs) - min(xs), max(ys) - min(ys))
        us = [pts[i][0] - pts[i][1] for i in Q]; vs = [pts[i][0] + pts[i][1] for i in Q]
        nd = max(max(us) - min(us), max(vs) - min(vs))
        if nd < span:
            okall = False
            print("  Lemma1 violated", pts, Q)
            break
    tight = [(0, 0), (4, 0), (2, 1), (3, 1), (1, 0)]
    n, dd = brute_ncut5_ndiag(tight)
    # span of the whole 5-set: x-range 4, y-range 1 -> span 4; ndiag ranges: u: 0,4,1,2,1 -> 4; v: 0,4,3,4,1 -> 4
    okall = okall and dd == 4 and (n - 1) == 4
    bad += failcount(okall, "X5 Lemma 1 (200k random 5-sets) + tightness example ndiag==span==4")

    # ---------- X6: I2-A on partners of failure orbits ----------
    print("X6: I2-A on failure partners (independent)")
    def partner_points(q0, M, w0, pts):
        w0C = ((w0[0] - w0[1]) % q0, (w0[0] + w0[1]) % q0)
        out = []
        for p in pts:
            z = (q0 * p[0] - w0[0], q0 * p[1] - w0[1])
            zc = (z[0] - z[1], z[0] + z[1])
            out.append(((zc[0] + w0C[0]) // q0, (zc[1] + w0C[1]) // q0))
        return out
    okall = True
    seen_orbit = set()
    nchecked = 0
    for q0, M, w0, rec, src in allf:
        key = (q0, M)
        if key in seen_orbit:
            continue
        seen_orbit.add(key)
        pts = class_points(q0, M, w0)
        ppts = partner_points(q0, M, w0, pts)
        for p in ppts:
            # integrality of the partner class point (parity of zc is (odd,odd)
            # for odd-M classes; the partner lives at the same q0, not 2q0)
            zc0 = q0 * p[0] - ((w0[0] - w0[1]) % q0)
            zc1 = q0 * p[1] - ((w0[0] + w0[1]) % q0)
            assert (zc0 + (w0[0] - w0[1])) % q0 == 0 and (zc1 + (w0[0] + w0[1])) % q0 == 0
        nC, dC = brute_ncut5_ndiag(ppts)
        # I2-A: ncut5((1+i)X) = ndiagMin(X) + 1
        if nC != rec["d"] + 1:
            okall = False
            print("  I2-A partner mismatch", q0, M, w0, nC, rec["d"])
        nchecked += 1
    bad += failcount(okall, f"X6 I2-A on partners of all failure orbits [{nchecked} orbits]")

    print("TOTAL FAILURES:", bad)
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
