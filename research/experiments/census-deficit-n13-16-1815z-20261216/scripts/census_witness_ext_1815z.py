# census_witness_ext_1815z.py — identify explicit witness circles for the
# per-corner-class argmin deficits found by census_deficit_ext_1815z.py
# (n=13..16). For each board and class (2/1/0 corners) and the global min,
# enumerate ALL m>=5 circles attaining the recorded minimum deficit18 and
# report: count, and for each (up to 3): point coordinates, corner identities,
# exact circle (Dd,Ed,Fd,det), center, r^2, sorted chordsq.
# Own enumeration, identical arithmetic to the census script (1e-18 floors).
import json, sys
from math import gcd, isqrt, atan2

S18 = 10**18
def flo18(m2): return isqrt(m2 * S18 * S18)

def circle_key(x1, y1, x2, y2, x3, y3, q1, q2, q3):
    A11 = x2-x1; A12 = y2-y1; A21 = x3-x1; A22 = y3-y1
    det = A11*A22 - A12*A21
    if det == 0: return None
    b1 = q1-q2; b2 = q1-q3
    Dd = b1*A22 - A12*b2
    Ed = A11*b2 - b1*A21
    Fd = -(q1*det + Dd*x1 + Ed*y1)
    if det < 0:
        det = -det; Dd = -Dd; Ed = -Ed; Fd = -Fd
    g = gcd(gcd(abs(Dd), abs(Ed)), gcd(abs(Fd), det))
    if g > 1:
        Dd //= g; Ed //= g; Fd //= g; det //= g
    return (Dd, Ed, Fd, det)

CORNERS = lambda sN: ((0,0),(0,sN),(sN,0),(sN,sN))

def witnesses(n, targets):
    """targets: {class_key: deficit18} where class_key in {'c2','c1','c0','g'}.
    Returns dict class_key -> {count, list of witness dicts (<=3)}."""
    sN = n - 1
    pts = [(x, y) for x in range(n) for y in range(n)]
    q = [x*x + y*y for (x, y) in pts]
    N = len(pts)
    cornerMask = 0
    cornerIdx = {}
    for (x, y) in CORNERS(sN):
        ix = pts.index((x, y))
        cornerMask |= 1 << ix
        cornerIdx[ix] = (x, y)
    circles = {}
    for i in range(N):
        x1, y1 = pts[i]; q1 = q[i]
        for j in range(i+1, N):
            x2, y2 = pts[j]; q2 = q[j]
            for k in range(j+1, N):
                x3, y3 = pts[k]; q3 = q[k]
                ck = circle_key(x1, y1, x2, y2, x3, y3, q1, q2, q3)
                if ck is None: continue
                ent = circles.get(ck)
                if ent is None:
                    circles[ck] = (1 << i) | (1 << j) | (1 << k)
                else:
                    circles[ck] = ent | (1 << i) | (1 << j) | (1 << k)
    out = {key: {"count": 0, "witnesses": []} for key in targets}
    for ck, mask in circles.items():
        idxs = []
        mm = mask
        while mm:
            lb = mm & -mm
            idxs.append(lb.bit_length() - 1)
            mm ^= lb
        m = len(idxs)
        if m < 5: continue
        nC = bin(mask & cornerMask).count("1")
        Dd, Ed, Fd, det = ck
        cx = -Dd/(2.0*det); cy = -Ed/(2.0*det)
        ring = sorted(idxs, key=lambda t: atan2(pts[t][1]-cy, pts[t][0]-cx))
        s18v = 0; chordsq = []
        for r in range(m):
            p = pts[ring[r]]; qq = pts[ring[(r+1) % m]]
            dx = qq[0]-p[0]; dy = qq[1]-p[1]
            m2c = dx*dx + dy*dy
            s18v += flo18(m2c)
            chordsq.append(m2c)
        deficit18 = 4*(n-1)*S18 - s18v
        keys = []
        if nC <= 2: keys.append("c%d" % nC)
        keys.append("g")
        for key in keys:
            if key not in targets: continue
            if deficit18 != targets[key]: continue
            rec = out[key]
            rec["count"] += 1
            if len(rec["witnesses"]) < 3:
                r2n = Dd*Dd + Ed*Ed - 4*det*Fd   # r^2 = (Dd^2+Ed^2-4*det*Fd)/(4*det^2)
                rec["witnesses"].append({
                    "points": [list(pts[t]) for t in ring],
                    "cornersOnCircle": [list(cornerIdx[t]) for t in ring if t in cornerIdx],
                    "circle": {"D": Dd, "E": Ed, "F": Fd, "det": det},
                    "center": [(-Dd)/(2*det), (-Ed)/(2*det)],
                    "r2": {"num": r2n, "den": 4*det*det},
                    "chordsqRing": chordsq,
                })
    return out

def main():
    with open("ext-log.json") as f:
        log = json.load(f)
    RES = []
    for b in log["boards"]:
        n = b["n"]
        targets = {}
        for key, field in (("c2", "corners2"), ("c1", "corners1"), ("c0", "corners0")):
            md = b["minDeficit"][field]
            if md is not None: targets[key] = md["deficit18"]
        targets["g"] = b["globalMin"]["deficit18"]
        w = witnesses(n, targets)
        RES.append({"n": n, "targets": targets, "witnesses": w})
    print(json.dumps(RES, indent=1))

main()
