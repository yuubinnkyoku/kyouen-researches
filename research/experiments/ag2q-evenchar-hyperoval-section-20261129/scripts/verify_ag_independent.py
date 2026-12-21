#!/usr/bin/env python3
"""Second, fully independent verification of the hyperoval-section AG witnesses.

Field arithmetic here is digit-wise polynomial arithmetic over GF(2)[t]/(mod):
multiplication by convolution + reduction, inverse by brute search — no
log/exp tables (independent of verify_hyperoval.py's implementation, which is
itself the K1418 verify_independent.py log/exp design).

Reads out/hyperoval_section_witnesses.json (produced by gen_witness.py),
and for every q = 2^e, e = 2..7 verifies the AG(2,q) point set S:
  (1) |S| = q+2 and no three points of S are collinear (cap);
  (2) every AG point off S lies on a secant of S (complete);
  (3) S determines all q+1 directions (D = q+1);
  (4) each direction carries exactly (q+2)/2 secants.
Deterministic; no randomness.
"""
import json, sys

POLYS = {2:0x7, 3:0xB, 4:0x13, 5:0x25, 6:0x43, 7:0x89}

def polymul(a, b, poly, q):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a & q: a ^= poly
    return r

def polyinv(a, poly, q):
    for b in range(1, q):
        if polymul(a, b, poly, q) == 1:
            return b
    raise RuntimeError("no inverse")

def check(e, pts):
    q = 1 << e; poly = POLYS[e]; N = q * q
    mul = lambda a, b: polymul(a, b, poly, q)
    inv = lambda a: polyinv(a, poly, q)
    k = len(pts)
    assert k == q + 2, "size"
    S = set(y * q + x for (x, y) in pts)
    assert len(S) == k, "duplicate affine points"
    P = list(pts)
    dirsec = {}
    covered = [False] * N
    for i in range(k):
        for j in range(i + 1, k):
            (x1, y1), (x2, y2) = P[i], P[j]
            dx, dy = x1 ^ x2, y1 ^ y2
            if dx == 0:
                d = -1  # vertical
            else:
                d = mul(dy, inv(dx))
            dirsec[d] = dirsec.get(d, 0) + 1
            if dx == 0:
                for yy in range(q):
                    covered[yy * q + x1] = True
            else:
                m = d
                bb = y1 ^ mul(m, x1)
                for xx in range(q):
                    yy = mul(m, xx) ^ bb
                    covered[yy * q + xx] = True
    # cap check: no S point collinear with any secant pair of the others
    for pi in range(k):
        (px, py) = P[pi]
        for i in range(k):
            if i == pi: continue
            (x1, y1) = P[i]
            for j in range(i + 1, k):
                if j == pi: continue
                (x2, y2) = P[j]
                d1x, d1y = px ^ x1, py ^ y1
                d2x, d2y = px ^ x2, py ^ y2
                if mul(d1x, d2y) == mul(d2x, d1y):
                    print("FAIL cap: 3 collinear", pi, i, j); return False
    # complete
    for p in range(N):
        if p in S: continue
        if not covered[p]:
            print("FAIL complete at id", p); return False
    # dirs
    if len(dirsec) != q + 1:
        print("FAIL dirs %d != %d" % (len(dirsec), q + 1)); return False
    if any(v != (q + 2) // 2 for v in dirsec.values()):
        print("FAIL per-direction secant count"); return False
    print("q=%d OK: k=%d cap+complete D=%d secants/dir=%d" % (q, k, len(dirsec), (q + 2) // 2))
    return True

def main():
    data = json.load(open("out/hyperoval_section_witnesses.json"))
    ok = True
    for r in data:
        ok = check(r["e"], [tuple(p) for p in r["points_xy"]]) and ok
    print("ALL:", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
