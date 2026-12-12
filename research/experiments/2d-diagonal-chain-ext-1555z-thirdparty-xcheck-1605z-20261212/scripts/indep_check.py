#!/usr/bin/env python3
# indep_check.py — 第三者独立検証 (1605z lane). Code shares nothing with the kit's
# ablib.js (Ptolemy BigInt + rational circumcenter) or verify_witness.py (4x4 det).
# Predicate: a 4-set is forbidden iff all 4 collinear, or (some non-collinear
# triple exists and) the 4th point lies on the Fraction circumcircle of that triple.
# Also checks: indices in board, no duplicates, T == a+7, and the chain-continuity
# structure: witness(a) minus one point is a dihedral-8 x translation image of
# witness(a-1) (phase1 "+1 point" structure).
import json, sys
from fractions import Fraction
from itertools import combinations

def cross(u, v):
    return (u[0]*v[1] - u[1]*v[0])

def collinear3(p, q, r):
    return cross((q[0]-p[0], q[1]-p[1]), (r[0]-p[0], r[1]-p[1])) == 0

def on_circle(p, q, r, s):
    # exact Fraction circumcircle of non-collinear p,q,r; is s on it?
    # center = solve 2*(c-p).((q-p)+(r-p)) relations via perpendicular bisectors
    ax, ay = p; bx, by = q; cx_, cy_ = r
    d = 2 * (ax*(by-cy_) + bx*(cy_-ay) + cx_*(ay-by))
    if d == 0:
        return None  # collinear triple
    ux = ((ax*ax+ay*ay)*(by-cy_) + (bx*bx+by*by)*(cy_-ay) + (cx_*cx_+cy_*cy_)*(ay-by))
    uy = ((ax*ax+ay*ay)*(cx_-bx) + (bx*bx+by*by)*(ax-cx_) + (cx_*cx_+cy_*cy_)*(bx-ax))
    ccx, ccy = Fraction(ux, d), Fraction(uy, d)
    r2 = (ccx-ax)**2 + (ccy-ay)**2
    return (ccx-s[0])**2 + (ccy-s[1])**2 == r2

def forbidden4(p, q, r, s):
    pts = [p, q, r, s]
    # find a non-collinear triple
    for tri in combinations(range(4), 3):
        a, b, c = (pts[i] for i in tri)
        if not collinear3(a, b, c):
            fourth = [pts[i] for i in range(4) if i not in tri][0]
            return on_circle(a, b, c, fourth)
    return True  # every triple collinear => all 4 on one line

def check_witness(a, b, T, w):
    assert len(w) == T, f"T mismatch {len(w)} != {T}"
    assert len(set(w)) == T, "duplicate indices"
    pts = []
    for idx in w:
        x, y = divmod(int(idx), b)
        assert 0 <= x < a and 0 <= y < b, f"idx {idx} off board"
        pts.append((x, y))
    bad = 0
    for quad in combinations(range(T), 4):
        if forbidden4(*(pts[i] for i in quad)):
            bad += 1
            if bad <= 3:
                print("  FORBIDDEN:", [pts[i] for i in quad], file=sys.stderr)
    return bad

def dihedral_transforms(pts, n):
    out = []
    for d in range(8):
        t = []
        for (x, y) in pts:
            u, v = x, y
            if d & 1: u, v = v, u
            if d & 2: u = (n-1) - u
            if d & 4: v = (n-1) - v
            t.append((u, v))
        out.append(t)
    return out

def is_translated_image(small, big):
    # is `small` (set of pts) a translate of some subset of `big` (set of pts)?
    big_set = set(big)
    bx = [p[0] for p in big]; by = [p[1] for p in big]
    sx = [p[0] for p in small]; sy = [p[1] for p in small]
    for ox in range(min(sx), max(bx) - min(sx) + 2):
        pass
    # simpler: try all translation offsets implied by first point
    first = small[0]
    for b in big:
        dx, dy = b[0] - first[0], b[1] - first[1]
        if all((p[0]+dx, p[1]+dy) in big_set for p in small):
            return True
    return False

def main():
    results = []
    prev_pts = None
    for A in range(18, 29):
        tag = f'extdiag_{A}x{A}_{A+7}'
        doc = json.load(open(f'kit/output/{tag}.json'))
        w = doc['witness']
        bad = check_witness(A, A, A+7, w)
        pts = [(x, y) for idx in w for x, y in [divmod(int(idx), A)]]
        # chain continuity vs previous published witness
        cont = None
        if prev_pts is not None:
            cont = False
            # witness(A) minus one point == dihedral x translation of prev
            for drop in range(len(pts)):
                rest = pts[:drop] + pts[drop+1:]
                rest_set = set(rest)
                for dform in dihedral_transforms(prev_pts, A-1):
                    if is_translated_image(dform, rest):
                        cont = True
                        break
                if cont: break
        verdict = 'OK' if bad == 0 else 'INVALID'
        print(f'{tag}: forbiddenQuads={bad} verdict=WITNESS-{verdict}' + (f' chainContinuity={cont}' if cont is not None else ''))
        results.append((tag, bad, cont))
        prev_pts = pts
    total_bad = sum(r[1] for r in results)
    conts = [r[2] for r in results[1:]]
    print(f'INDEP_CHAIN_XCHECK: witnesses=11 forbiddenTotal={total_bad} chainContinuityOK={conts.count(True)}/{len(conts)}')

if __name__ == '__main__':
    main()
