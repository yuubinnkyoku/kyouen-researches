# census_deficit_ext_1815z.py — extend the K2540 corner-class deficit census
# from n<=12 to n=13..16 (finite corroboration of the open question:
# "is the 2-corner-class min deficit >= 2(3-sqrt5) for all n?").
# Own enumeration (bitmask point sets for memory), exact 1e-18 chord floors.
#
# Per board n:
#   - total circles (new census counts), m>=5 count, maxM (extends K2539 table)
#   - corner-class (0/1/2) min deficit among m>=5 circles + argmin circle
#   - global min deficit among m>=5 circles (the uniform-budget binding row)
#   - anchors: 8-point circle present (Lemma EIGHT), exactly one 4-corner
#     circle (m=4), no 3-corner circles, all m>=5 satisfy the K2539 chop
#     budget (exact rational, 1e-18)
# Checks:
#   EXT-1  2-corner min deficit >= 2(3-sqrt5) = 6-2*sqrt5 for n=13..16
#   EXT-2  0-corner min deficit = 4(2-sqrt2) (8-point circle is the argmin)
#   EXT-3  global m>=5 min deficit >= 2(3-sqrt5) (no new worse class appears)
#   EXT-4  anchors (8-pt circle per board, 4-corner circle unique, no 3-corner,
#          chop budget violations 0, maxM table extension)
import json, sys
from math import gcd, isqrt, atan2

S18 = 10**18
def flo18(m2): return isqrt(m2 * S18 * S18)

SQ2_18 = flo18(2)   # floor(sqrt2 * 1e18)
SQ5_18 = flo18(5)   # floor(sqrt5 * 1e18)
DEF_2C = 6*S18 - 2*SQ5_18      # floor-window of 2(3-sqrt5) at 1e-18
DEF_0C = 8*S18 - 4*SQ2_18      # 4(2-sqrt2)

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

def census_stats(n):
    sN = n - 1
    pts = [(x, y) for x in range(n) for y in range(n)]
    q = [x*x + y*y for (x, y) in pts]
    N = len(pts)
    cornerMask = 0
    for (x, y) in ((0,0),(0,sN),(sN,0),(sN,sN)):
        cornerMask |= 1 << pts.index((x, y))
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
    total = len(circles)
    m5 = 0; m5chopViol = 0; threeC = 0; fourC = 0
    maxM = 0
    best = {0: None, 1: None, 2: None}   # class -> [deficit18, m, chordsq, ptmask]
    bestGlobal = None
    eightPt = 0
    for ck, mask in circles.items():
        idxs = []
        mm = mask
        while mm:
            lb = mm & -mm
            idxs.append(lb.bit_length() - 1)
            mm ^= lb
        m = len(idxs)
        if m > maxM: maxM = m
        nC = bin(mask & cornerMask).count("1")
        if nC == 3: threeC += 1
        if nC == 4: fourC += 1
        if m < 5: continue
        m5 += 1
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
        if s18v*204 > (816*(n-1)-239)*S18: m5chopViol += 1
        deficit18 = 4*(n-1)*S18 - s18v
        if nC <= 2:
            cur = best[nC]
            if cur is None or deficit18 < cur[0]:
                best[nC] = [deficit18, m, tuple(sorted(chordsq)), mask]
        if bestGlobal is None or deficit18 < bestGlobal[0]:
            bestGlobal = [deficit18, nC, m, tuple(sorted(chordsq))]
        if nC == 0 and m == 8 and -Dd == sN*det and -Ed == sN*det and deficit18 == DEF_0C:
            eightPt += 1
    return {"n": n, "total": total, "m5": m5, "maxM": maxM,
            "m5chopViol": m5chopViol, "threeC": threeC, "fourC": fourC,
            "eightPt": eightPt, "best": best, "bestGlobal": bestGlobal}

def main():
    RES = []
    allOk = True
    maxMTable = {}
    for n in range(13, 17):
        st = census_stats(n)
        maxMTable[n] = st["maxM"]
        # EXT-1: 2-corner min deficit >= 2(3-sqrt5)
        b2 = st["best"][2]
        ok1 = b2 is not None and b2[0] >= DEF_2C
        # EXT-2: 0-corner min deficit = 4(2-sqrt2) (8-pt circle argmin)
        b0 = st["best"][0]
        ok2 = b0 is not None and b0[0] == DEF_0C
        # EXT-3: global min >= 2(3-sqrt5)
        bg = st["bestGlobal"]
        ok3 = bg is not None and bg[0] >= DEF_2C
        # EXT-4 anchors
        ok4 = (st["eightPt"] == 1 and st["fourC"] == 1 and st["threeC"] == 0
               and st["m5chopViol"] == 0)
        ok = ok1 and ok2 and ok3 and ok4
        allOk = allOk and ok
        RES.append({"n": n, "ok": ok,
                    "ext1_2corner_min_ge_2c3ms5": ok1,
                    "ext2_0corner_min_is_8pt": ok2,
                    "ext3_global_min_ge_2c3ms5": ok3,
                    "ext4_anchors": ok4,
                    "total": st["total"], "m5": st["m5"], "maxM": st["maxM"],
                    "fourCornerCircles": st["fourC"], "eightPtCircles": st["eightPt"],
                    "chopViolations": st["m5chopViol"],
                    "minDeficit": {
                        "corners2": None if b2 is None else {"deficit18": b2[0], "m": b2[1], "chordsq": list(b2[2])},
                        "corners1": None if st["best"][1] is None else {"deficit18": st["best"][1][0], "m": st["best"][1][1], "chordsq": list(st["best"][1][2])},
                        "corners0": None if b0 is None else {"deficit18": b0[0], "m": b0[1], "chordsq": list(b0[2])}},
                    "globalMin": None if bg is None else {"deficit18": bg[0], "corners": bg[1], "m": bg[2], "chordsq": list(bg[3])}})
    out = {"meta": {"impl": "census_deficit_ext_1815z.py (own enumeration, bitmask sets, 1e-18 chord floors)",
                    "target": "K2540 open question 1: 2-corner min deficit for all n (finite extension n=13..16)"},
           "allPass": allOk, "reference": {"def2c_2(3-sqrt5)_floor18": DEF_2C, "def0c_4(2-sqrt2)_floor18": DEF_0C},
           "maxMTable": maxMTable, "boards": RES}
    print(json.dumps(out, indent=1))
    sys.exit(0 if allOk else 1)

main()
