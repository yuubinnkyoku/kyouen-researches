# census_deficit_ext2_1815z.py — extend the certified corner-class deficit
# census from n=13..16 (ext-log.json, kit v2) to n=17..19.
# Memory-lean implementation: circle keys packed into single ints (the v2
# tuple-key version OOMs at n>=18 in this environment; n=20 OOMs even packed).
# Same two arithmetic layers as kit v2:
#   (A) 1e-18 chord floors for published statistics (deficit18, argmin).
#   (B) CERTIFIED EXACT threshold comparisons: 1e-30 rational perimeter
#       intervals, certified threshold upper bounds THU(t) >= t*1e30, and
#       exact surd-form attainment (chord^2 = sf*k^2 squarefree reduction;
#       distinct squarefree radicals are Q-linearly independent).
# Discovered closed forms for n=17..19 (from the argmin surd forms, then
# certified): 2-corner = 6-2*sqrt2 (H_n), 1-corner = 10-2*sqrt2 (the H_{n-1}
# hexagon inherited onto the larger board, where (n-2,0) is not a corner),
# 0-corner = global = 4(2-sqrt2) (8-point circle, Lemma EIGHT).
# Checks per board: EXT-1..4 (1e-18 convention) + CERT-1..4 (exact).
import json, sys
from math import gcd, isqrt, atan2

S18 = 10**18
S30 = 10**30
def flo18(m2): return isqrt(m2 * S18 * S18)
def flo30(m2): return isqrt(m2 * S30 * S30)

SQ2_18 = flo18(2)
SQ5_18 = flo18(5)
DEF_2C = 6*S18 - 2*SQ5_18
DEF_0C = 8*S18 - 4*SQ2_18

def thu(a, surds):
    t = a * S30
    for b, s in surds:
        t -= b * isqrt(s * S30 * S30)
    return t
THU_2C   = thu(6, [(2, 5)])            # >= (6-2*sqrt5)*S30
THU_2COR = thu(6, [(2, 2)])            # >= (6-2*sqrt2)*S30
THU_0C   = thu(8, [(4, 2)])            # >= (4*(2-sqrt2))*S30
THU_1C_10M2SQ2 = thu(10, [(2, 2)])     # >= (10-2*sqrt2)*S30  (n=17..19)

CF = {
    "c2": {0: 6, 2: -2},
    "c0": {0: 8, 2: -4},
    "g":  {0: 8, 2: -4},
    "c1": {0: 10, 2: -2},              # 10-2*sqrt2 for n=17..19
}

def squarefree_part(m2):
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
    d = {0: 4 * (n - 1)}
    for m2 in chordsq:
        sf, k = squarefree_part(m2)
        key = 1 if sf == 1 else sf
        d[key] = d.get(key, 0) - k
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

B20 = 1 << 20
B34 = 1 << 34
def pack(ck):
    Dd, Ed, Fd, det = ck
    assert -B20 < Dd < B20 and -B20 < Ed < B20 and -B34 < Fd < B34 and 0 <= det < 1024
    return ((Dd+B20) << 86) | ((Ed+B20) << 65) | ((Fd+B34) << 10) | det
def unpack(key):
    det = key & 1023; key >>= 10
    Fd = (key & ((1 << 55) - 1)) - B34; key >>= 55
    Ed = (key & ((1 << 21) - 1)) - B20; key >>= 21
    Dd = key - B20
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
                key = pack(ck)
                add = (1 << i) | (1 << j) | (1 << k)
                ent = circles.get(key)
                circles[key] = add if ent is None else (ent | add)
    total = len(circles)
    m5 = 0
    m5chopViol = 0
    threeC = 0; fourC = 0
    maxM = 0
    best = {0: None, 1: None, 2: None}
    bestGlobal = None
    eightPt = 0
    cert = {
        "nC2": 0, "nC1": 0, "nC0": 0,
        "c2_attain": 0, "c2_certGe": 0, "c2_straddle": 0,
        "c1_attain": 0, "c1_certGe": 0, "c1_straddle": 0,
        "c0_attain": 0, "c0_certGe": 0, "c0_straddle": 0,
        "g_attain": 0, "g_certGe": 0, "g_straddle": 0,
        "chop_certCompliant": 0, "chop_certViolation": 0, "chop_straddle": 0,
    }
    budget204 = (816*(n-1) - 239) * S30
    for key, mask in circles.items():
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
        Dd, Ed, Fd, det = unpack(key)
        # pack/unpack roundtrip assertion (memory-lean key soundness)
        assert pack((Dd, Ed, Fd, det)) == key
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
        if s18v*204 > (816*(n-1)-239)*S18: m5chopViol += 1
        if plo30*204 > budget204: cert["chop_certViolation"] += 1
        elif phi30*204 <= budget204: cert["chop_certCompliant"] += 1
        else: cert["chop_straddle"] += 1
        ds = deficit_surd(n, chordsq)
        if nC == 2:
            if ds == CF["c2"]: cert["c2_attain"] += 1
            elif dlo30 >= THU_2COR: cert["c2_certGe"] += 1
            else: cert["c2_straddle"] += 1
        elif nC == 1:
            if ds == CF["c1"]: cert["c1_attain"] += 1
            elif dlo30 >= THU_1C_10M2SQ2: cert["c1_certGe"] += 1
            else: cert["c1_straddle"] += 1
        elif nC == 0:
            if ds == CF["c0"]: cert["c0_attain"] += 1
            elif dlo30 >= THU_0C: cert["c0_certGe"] += 1
            else: cert["c0_straddle"] += 1
        if ds == CF["g"]: cert["g_attain"] += 1
        elif dlo30 >= THU_0C: cert["g_certGe"] += 1
        else: cert["g_straddle"] += 1
        deficit18 = 4*(n-1)*S18 - s18v
        if nC <= 2:
            cur = best[nC]
            if cur is None or deficit18 < cur[0]:
                best[nC] = [deficit18, m, tuple(sorted(chordsq))]
        if bestGlobal is None or deficit18 < bestGlobal[0]:
            bestGlobal = [deficit18, nC, m, tuple(sorted(chordsq))]
        if nC == 0 and m == 8 and -Dd == sN*det and -Ed == sN*det and deficit18 == DEF_0C:
            eightPt += 1
    return {"n": n, "total": total, "m5": m5, "maxM": maxM,
            "m5chopViol": m5chopViol, "threeC": threeC, "fourC": fourC,
            "eightPt": eightPt, "best": best, "bestGlobal": bestGlobal,
            "cert": cert}

def main():
    ns = [int(a) for a in sys.argv[1:]] or [17, 18, 19]
    RES = []
    allOk = True
    maxMTable = {}
    for n in ns:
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
                    "cert1c_1corner_min_exact_10m2sqrt2": cert1c,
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
    out = {"meta": {"impl": "census_deficit_ext2_1815z.py (packed-int circle keys for memory; 1e-18 chord floors for published stats; CERTIFIED EXACT class/global minima and chop budget via 1e-30 rational intervals + exact surd-form attainment, 0 straddles)",
                    "target": "K2540 open question 1: 2-corner min deficit for all n (finite extension n=17..19, certified exact; n=20 hits the memory wall of this environment)"},
           "allPass": allOk, "reference": {"def2c_2(3-sqrt5)_floor18": DEF_2C, "def0c_4(2-sqrt2)_floor18": DEF_0C},
           "maxMTable": maxMTable, "boards": RES}
    print(json.dumps(out, indent=1))
    sys.exit(0 if allOk else 1)

main()
