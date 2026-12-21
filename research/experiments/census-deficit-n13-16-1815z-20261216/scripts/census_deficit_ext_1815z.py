# census_deficit_ext_1815z.py — extend the K2540 corner-class deficit census
# from n<=12 to n=13..16 (finite corroboration of the open question:
# "is the 2-corner-class min deficit >= 2(3-sqrt5) for all n?").
# Own enumeration (bitmask point sets). Two arithmetic layers:
#   (A) 1e-18 chord floors for the published statistics (K2539/K2540 census
#       convention: deficit18 values, argmin chordsq, continuity with the
#       published n=3..12 census).
#   (B) CERTIFIED EXACT comparisons for every threshold claim:
#       - each circle's perimeter is bounded in a rational interval
#         (plo30, phi30] of width m at 1e-30 (plo30 = sum isqrt(chord^2 * 1e60),
#         phi30 = plo30 + m), so dlo30 = 4(n-1)*1e30 - phi30 is a certified
#         LOWER bound of the true deficit * 1e30;
#       - each closed-form threshold t gets a certified UPPER bound
#         THU(t) >= t*1e30 (isqrt(x*S^2) <= sqrt(x)*S);
#       - a circle "attains" t exactly iff its deficit's surd form
#         (Q-combination of sqrt(squarefree), chord^2 = sf*k^2 reduced,
#         sf=1 folded into the rational part; distinct squarefree radicals
#         are Q-linearly independent) equals t's surd form exactly;
#       - class min = t is CERTIFIED iff (attainers >= 1) and (every
#         non-attainer circle of the class has dlo30 >= THU(t)) and
#         (no unexplained straddles). Zero straddles required for allPass.
# Checks:
#   EXT-1  2-corner min deficit >= 2(3-sqrt5) (1e-18 floor convention)
#   EXT-2  0-corner min deficit = 4(2-sqrt2) (8-pt circle argmin, 1e-18)
#   EXT-3  global m>=5 min deficit >= 2(3-sqrt5) (1e-18)
#   EXT-4  anchors (8-pt circle per board, 4-corner circle unique, no
#          3-corner circles, 1e-18 chop check 0 violations, maxM table ext)
#   CERT-1  2-corner min = 6-2*sqrt2 EXACTLY (attainers + certified bounds)
#           and hence >= 2(3-sqrt5) exactly (6-2*sqrt2 > 6-2*sqrt5, 5 > 2)
#   CERT-1c 1-corner min = per-n closed form EXACTLY
#   CERT-2  0-corner min = 4(2-sqrt2) EXACTLY
#   CERT-3  global m>=5 min = 4(2-sqrt2) EXACTLY (binding circle = 8-pt)
#   CERT-4  K2539 chop budget: every m>=5 circle CERTIFIED compliant
#           (phi30*204 <= (816(n-1)-239)*1e30), 0 violations, 0 straddles
import json, sys
from math import gcd, isqrt, atan2

S18 = 10**18
S30 = 10**30
def flo18(m2): return isqrt(m2 * S18 * S18)
def flo30(m2): return isqrt(m2 * S30 * S30)

SQ2_18 = flo18(2)
SQ5_18 = flo18(5)
DEF_2C = 6*S18 - 2*SQ5_18      # floor-window of 2(3-sqrt5) at 1e-18
DEF_0C = 8*S18 - 4*SQ2_18      # 4(2-sqrt2)

def thu(a, surds):
    """certified UPPER bound (>= t*S30) of a - sum(b*sqrt(s))."""
    t = a * S30
    for b, s in surds:
        t -= b * isqrt(s * S30 * S30)
    return t
THU_2C   = thu(6, [(2, 5)])            # >= (6-2*sqrt5)*S30  [= 2(3-sqrt5)]
THU_2COR = thu(6, [(2, 2)])            # >= (6-2*sqrt2)*S30
THU_0C   = thu(8, [(4, 2)])            # >= (4*(2-sqrt2))*S30
THU_1C = {
    13: thu(12, [(2, 13)]),            # 12-2*sqrt13
    14: thu(10, [(2, 2)]),             # 10-2*sqrt2
    15: thu(20, [(2, 2), (2, 29)]),    # 20-2*sqrt2-2*sqrt29
    16: thu(20, [(4, 13)]),            # 20-4*sqrt13
}
# closed-form surd representations (dict squarefree -> integer coeff;
# key 0 is the rational part; missing keys are 0)
CF = {
    "c2": {0: 6, 2: -2},
    "c0": {0: 8, 2: -4},
    "g":  {0: 8, 2: -4},
    ("c1", 13): {0: 12, 13: -2},
    ("c1", 14): {0: 10, 2: -2},
    ("c1", 15): {0: 20, 2: -2, 29: -2},
    ("c1", 16): {0: 20, 13: -4},
}

def squarefree_part(m2):
    """return (sf, k) with m2 = sf*k^2, sf squarefree."""
    # factor out squares via trial division on the square part
    k = 1
    s = m2
    p = 2
    while p * p <= s:
        if s % (p * p) == 0:
            while s % (p * p) == 0:
                s //= p * p
                k *= p
        p += 1
    return s, k

def deficit_surd(n, chordsq):
    """exact deficit as dict sf -> coeff: 4(n-1) - sum k*sqrt(sf)."""
    d = {0: 4 * (n - 1)}
    for m2 in chordsq:
        sf, k = squarefree_part(m2)
        key = 1 if sf == 1 else sf
        d[key] = d.get(key, 0) - k
    # fold sf=1 (rational chords) into key 0
    if 1 in d:
        d[0] = d.get(0, 0) + d.pop(1)
    return {kk: v for kk, v in d.items() if v != 0}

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
    m5 = 0
    m5chopViol = 0
    threeC = 0; fourC = 0
    maxM = 0
    best = {0: None, 1: None, 2: None}
    bestGlobal = None
    eightPt = 0
    # certified-exact accounting (per exact corner class)
    cert = {
        "nC2": 0, "nC1": 0, "nC0": 0,
        "c2_attain": 0, "c2_certGe": 0, "c2_straddle": 0,
        "c1_attain": 0, "c1_certGe": 0, "c1_straddle": 0,
        "c0_attain": 0, "c0_certGe": 0, "c0_straddle": 0,
        "g_attain": 0, "g_certGe": 0, "g_straddle": 0,
        "chop_certCompliant": 0, "chop_certViolation": 0, "chop_straddle": 0,
    }
    budget204 = (816*(n-1) - 239) * S30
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
        if nC == 2: cert["nC2"] += 1
        elif nC == 1: cert["nC1"] += 1
        elif nC == 0: cert["nC0"] += 1
        Dd, Ed, Fd, det = ck
        cx = -Dd/(2.0*det); cy = -Ed/(2.0*det)
        ring = sorted(idxs, key=lambda t: atan2(pts[t][1]-cy, pts[t][0]-cx))
        s18v = 0; chordsq = []
        plo30 = 0
        for r in range(m):
            p = pts[ring[r]]; qq = pts[ring[(r+1) % m]]
            dx = qq[0]-p[0]; dy = qq[1]-p[1]
            m2c = dx*dx + dy*dy
            s18v += flo18(m2c)
            plo30 += flo30(m2c)
            chordsq.append(m2c)
        phi30 = plo30 + m
        dlo30 = 4*(n-1)*S30 - phi30
        # (A) 1e-18 floor chop check (published convention, continuity)
        if s18v*204 > (816*(n-1)-239)*S18: m5chopViol += 1
        # (B) CERTIFIED chop check
        if plo30*204 > budget204: cert["chop_certViolation"] += 1
        elif phi30*204 <= budget204: cert["chop_certCompliant"] += 1
        else: cert["chop_straddle"] += 1
        # exact surd form of the deficit
        ds = deficit_surd(n, chordsq)
        # per-class certified comparisons (exact corner classes)
        if nC == 2:
            if ds == CF["c2"]: cert["c2_attain"] += 1
            elif dlo30 >= THU_2COR: cert["c2_certGe"] += 1
            else: cert["c2_straddle"] += 1
        elif nC == 1:
            if ds == CF[("c1", n)]: cert["c1_attain"] += 1
            elif dlo30 >= THU_1C[n]: cert["c1_certGe"] += 1
            else: cert["c1_straddle"] += 1
        elif nC == 0:
            if ds == CF["c0"]: cert["c0_attain"] += 1
            elif dlo30 >= THU_0C: cert["c0_certGe"] += 1
            else: cert["c0_straddle"] += 1
        # global (all m>=5 circles)
        if ds == CF["g"]: cert["g_attain"] += 1
        elif dlo30 >= THU_0C: cert["g_certGe"] += 1
        else: cert["g_straddle"] += 1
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
            "eightPt": eightPt, "best": best, "bestGlobal": bestGlobal,
            "cert": cert}

def main():
    RES = []
    allOk = True
    maxMTable = {}
    for n in range(13, 17):
        st = census_stats(n)
        maxMTable[n] = st["maxM"]
        b2 = st["best"][2]
        ok1 = b2 is not None and b2[0] >= DEF_2C
        b0 = st["best"][0]
        ok2 = b0 is not None and b0[0] == DEF_0C
        bg = st["bestGlobal"]
        ok3 = bg is not None and bg[0] >= DEF_2C
        ok4 = (st["eightPt"] == 1 and st["fourC"] == 1 and st["threeC"] == 0
               and st["m5chopViol"] == 0)
        c = st["cert"]
        # certified: min = closed form exactly (>=1 attainer, all non-attainers
        # certified >=, zero unexplained straddles)
        cert1 = (c["c2_straddle"] == 0 and c["c2_attain"] >= 1
                 and c["c2_attain"] + c["c2_certGe"] == c["nC2"])
        cert1c = (c["c1_straddle"] == 0 and c["c1_attain"] >= 1
                  and c["c1_attain"] + c["c1_certGe"] == c["nC1"])
        cert2 = (c["c0_straddle"] == 0 and c["c0_attain"] >= 1
                 and c["c0_attain"] + c["c0_certGe"] == c["nC0"])
        cert3 = (c["g_straddle"] == 0 and c["g_attain"] >= 1
                 and c["g_attain"] + c["g_certGe"] == st["m5"])
        cert4 = (c["chop_straddle"] == 0 and c["chop_certViolation"] == 0
                 and c["chop_certCompliant"] == st["m5"])
        ok = ok1 and ok2 and ok3 and ok4 and cert1 and cert1c and cert2 and cert3 and cert4
        allOk = allOk and ok
        RES.append({"n": n, "ok": ok,
                    "ext1_2corner_min_ge_2c3ms5": ok1,
                    "ext2_0corner_min_is_8pt": ok2,
                    "ext3_global_min_ge_2c3ms5": ok3,
                    "ext4_anchors": ok4,
                    "cert1_2corner_min_exact_6m2sqrt2": cert1,
                    "cert1c_1corner_min_exact_closed_form": cert1c,
                    "cert2_0corner_min_exact_4m2sqrt2": cert2,
                    "cert3_global_min_exact_4m2sqrt2": cert3,
                    "cert4_chop_certified_0viol_0straddle": cert4,
                    "total": st["total"], "m5": st["m5"], "maxM": st["maxM"],
                    "fourCornerCircles": st["fourC"], "eightPtCircles": st["eightPt"],
                    "chopViolations": st["m5chopViol"],
                    "certified": c,
                    "minDeficit": {
                        "corners2": None if b2 is None else {"deficit18": b2[0], "m": b2[1], "chordsq": list(b2[2])},
                        "corners1": None if st["best"][1] is None else {"deficit18": st["best"][1][0], "m": st["best"][1][1], "chordsq": list(st["best"][1][2])},
                        "corners0": None if b0 is None else {"deficit18": b0[0], "m": b0[1], "chordsq": list(b0[2])}},
                    "globalMin": None if bg is None else {"deficit18": bg[0], "corners": bg[1], "m": bg[2], "chordsq": list(bg[3])}})
    out = {"meta": {"impl": "census_deficit_ext_1815z.py (own enumeration, bitmask sets; 1e-18 chord floors for published stats; CERTIFIED EXACT class/global minima and chop budget via 1e-30 rational intervals + exact surd-form attainment, 0 straddles)",
                    "target": "K2540 open question 1: 2-corner min deficit for all n (finite extension n=13..16, now certified exact)"},
           "allPass": allOk, "reference": {"def2c_2(3-sqrt5)_floor18": DEF_2C, "def0c_4(2-sqrt2)_floor18": DEF_0C},
           "maxMTable": maxMTable, "boards": RES}
    print(json.dumps(out, indent=1))
    sys.exit(0 if allOk else 1)

main()
