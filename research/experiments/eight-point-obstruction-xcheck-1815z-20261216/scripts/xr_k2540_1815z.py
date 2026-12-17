# xr_k2540_1815z.py — third-party independent verification of the K2540
# eight-point-obstruction kit (eight-point-obstruction-1826z-20261216).
# Second vantage xcheck (1845z was the first). Own code: nothing shared with
# the kit JS or the 1845z xcheck implementation. Exact integer sqrt floors
# (isqrt) throughout; census chord floors at 1e-18.
#
# Verified claims (K2540 item + kit README):
#   EIGHT   all s>=3: circle center (s/2,s/2), r^2 = s^2/2 - s + 1 carries
#           exactly 8 board lattice points; corners not on it; s=2 collapses.
#   PERIM   octagon perim = 4(s-2)+4*sqrt2 = 4s - 4(2-sqrt2); cap window
#           4(2-sqrt2) in [239/102, 13452/5741] (tight Pell bounds).
#   OBSTRUCT closing n=70 needs d > 276 - P_lo(70) = 2.467939505654 but the
#           8-point circle forces d <= 4(2-sqrt2) <= 13452/5741 = 2.3431...
#           (gap 0.124793712238, dual precision 1e-12/1e-18).
#   ROBUST  threshold stays 71 at the maximal budget (cap); first pass at 71
#           for d = cap and d = 239/204 (exact integer scan n=3..3000).
#   BAND    *** erratum layer ***: the kit states the threshold-71 band as
#           (280-P_lo(71), 276-P_hi(70)] = (0.636987610809, 2.467939505584]
#           labeled "same convention as K2539". The OPERATIVE switching point
#           of the kit's own P_lo scan is 276-P_lo(70) = 2.467939505654
#           (K2539's published endpoint). Demonstrated below:
#           thr(2.467939505584+1u)=71, thr(2.4679395056)=71 (counterexample
#           to the "iff" claim), thr(2.467939505654)=71, thr(+1u)=70.
#           The kit's 584 value is the largest d for which threshold 71 is
#           CERTIFIED at 1e-12 working precision (true P(70) < P_hi(70) <=
#           276-d), a different defensible convention — but not K2539's and
#           not the operative switching point.
#   CENSUS  n=3..12: m>=5 circles 7,966; corner-class argmin deficits
#           2(3-sqrt5) (n=5,m=5) / 4(3-sqrt5) (n=7,m=8) / 4(2-sqrt2) (8-pt
#           circle on 9 boards); chord multisets exact; 2(3-sqrt5) >
#           2(2-sqrt2) by integer identities (9<10 and 512>441); all m>=5
#           circles satisfy the K2539 chop budget (exact rational, 1e-18).
#   CROSS   P_lo(71)/P_lo(70)/P_hi(70) string match K2539; cap window = 2x
#           K2539 chop-deficit window (integer identities).
import math, json, sys
from math import gcd, isqrt, atan2

S12 = 10**12
S18 = 10**18
RES = []
def check(name, fn):
    try:
        RES.append({"name": name, "pass": True, "data": fn()})
    except AssertionError as e:
        RES.append({"name": name, "pass": False, "data": None, "error": str(e)})
    except Exception as e:
        RES.append({"name": name, "pass": False, "data": None, "error": "EXC " + repr(e)})

def flo12(m2): return isqrt(m2 * S12 * S12)
def flo18(m2): return isqrt(m2 * S18 * S18)

# ---------- primitive vector enumeration (own sieve, same as K2539 XR) ----------
R = 40
prim = []
for a in range(-R, R+1):
    a2 = a*a
    for b in range(-R, R+1):
        m2 = a2 + b*b
        if m2 == 0 or m2 > R*R: continue
        if gcd(abs(a), abs(b)) == 1:
            prim.append((m2, a, b))
prim.sort(key=lambda t: (t[0], t[1], t[2]))
NPRIM = len(prim)

Plo = [0]; Phi = [0]; Plo18 = [0]
s = 0; s18 = 0
for i, (m2, a, b) in enumerate(prim):
    lo = flo12(m2)
    s += lo; s18 += flo18(m2)
    Plo.append(s); Phi.append(s + (i+1)); Plo18.append(s18)

def dec(v, p=12):
    t = str(v)
    if len(t) <= p: t = "0"*(p-len(t)+1) + t
    return t[:-p] + "." + t[-p:]

CAP_NUM, CAP_DEN = 13452, 5741     # 4(2-sqrt2) <= 13452/5741
CAP_LO_NUM, CAP_LO_DEN = 239, 102  # 4(2-sqrt2) >= 239/102
assert NPRIM >= 3001

# ============ K40-1 Lemma EIGHT algebra ============
def k401():
    # all s in 3..1000: exactly 8 board solutions (a=2x-s, b=2y-s with x,y in
    # [0,s]), all of shape (|a|,|b|) in {s, s-2}^2. Enumerate a by parity,
    # solve b^2 = R - a^2 by exact isqrt (no shape assumption).
    bad = []
    for sN in range(3, 1001):
        Rv = 2*sN*sN - 4*sN + 4
        sols = []
        for aa in range(-sN, sN+1):
            if (aa - sN) % 2 != 0: continue
            b2 = Rv - aa*aa
            if b2 < 0: continue
            r = isqrt(b2)
            if r*r != b2: continue
            for bb in ((r,) if r == 0 else (r, -r)):
                if (bb - sN) % 2 != 0: continue
                if abs(bb) > sN: continue
                sols.append((aa, bb))
        if len(sols) != 8:
            bad.append((sN, "count", len(sols))); break
        for (aa, bb) in sols:
            if abs(aa) not in (sN, sN-2) or abs(bb) not in (sN, sN-2):
                bad.append((sN, "shape", aa, bb)); break
            x = (aa + sN)//2; y = (bb + sN)//2
            if not (0 <= x <= sN and 0 <= y <= sN):
                bad.append((sN, "off-board", x, y)); break
        if bad: break
    assert not bad, bad[:3]
    # corners off the circle: a=b=-s gives 2s^2 > R iff s > 1
    for sN in range(2, 1001):
        assert 2*sN*sN > 2*sN*sN - 4*sN + 4, sN
    # s=2 collapse: R=4, even a,b in [-2,2]: (+-2,0),(0,+-2) -> 4 points
    sols2 = []
    Rv2 = 2*4 - 8 + 4
    for aa in range(-2, 3):
        for bb in range(-2, 3):
            if aa % 2 == 0 and bb % 2 == 0 and aa*aa + bb*bb == Rv2:
                sols2.append((aa, bb))
    assert len(sols2) == 4, sols2
    # spot: s=3 (board n=4), vertices = 8 points around the chopped corners
    sN = 3
    verts = {(1,0),(2,0),(3,1),(3,2),(2,3),(1,3),(0,2),(0,1)}
    got = set()
    Rv3 = 2*9 - 12 + 4
    for aa in range(-3, 4):
        if (aa - 3) % 2 != 0: continue
        b2 = Rv3 - aa*aa
        r = isqrt(b2)
        if r*r != b2: continue
        for bb in ((r,) if r == 0 else (r, -r)):
            if (bb - 3) % 2 != 0 or abs(bb) > 3: continue
            got.add(((aa+sN)//2, (bb+sN)//2))
    assert got == verts, (got, verts)
    return {"sRange": "3..1000 all: exactly 8 board solutions, (|a|,|b|) in {s, s-2}^2 (isqrt enumeration, no shape assumption)",
            "corners": "2s^2 > R for all s >= 2 (board corners off the circle)",
            "s2": "collapses to 4 points (domain s >= 3 confirmed)",
            "s3spot": "n=4 vertices match the 8 chopped-corner points"}
check("K40-1-EIGHT-ALGEBRA", k401)

# ============ K40-2 perimeter identity + cap window ============
def k402():
    # float identity s=3..60
    for sN in range(3, 61):
        pf = 4*(sN-2) + 4*math.sqrt(2)
        ff = 4*sN - 4*(2 - math.sqrt(2))
        assert abs(pf - ff) < 1e-9, sN
    # exact 1e-18: octagon chord floors sum to 4(s-2)*10^18 + 4*flo18(2)
    for sN in range(3, 61):
        verts = [(1,0),(sN-1,0),(sN,1),(sN,sN-1),(sN-1,sN),(1,sN),(0,sN-1),(0,1)]
        tot = 0
        for i in range(8):
            dx = verts[(i+1)%8][0]-verts[i][0]; dy = verts[(i+1)%8][1]-verts[i][1]
            tot += flo18(dx*dx + dy*dy)
        assert tot == 4*(sN-2)*S18 + 4*flo18(2), (sN, tot)
    # tight Pell bounds: 8119/5741 <= sqrt2 <= 577/408
    assert 577*577 == 2*408*408 + 1
    assert 8119*8119 == 2*5741*5741 - 1
    # 4(2 - 577/408) = 239/102  (integer identity: 8*408-4*577 = 956 = 4*239, 408 = 4*102)
    assert 8*408 - 4*577 == 956 and 956*102 == 239*408
    # 4(2 - 8119/5741) = 13452/5741
    assert 8*5741 - 4*8119 == 13452
    # window ordering: 239/102 < 13452/5741
    assert 239*5741 < 13452*102
    # float cap inside the window
    cap = 4*(2 - math.sqrt(2))
    assert 239/102 < cap < 13452/5741
    return {"perim": "4(s-2)+4*sqrt2 = 4s-4(2-sqrt2): s=3..60 float + exact 1e-18 chord floors",
            "capWindow": "4(2-sqrt2) in [239/102, 13452/5741] via sqrt2 <= 577/408, sqrt2 >= 8119/5741 (tight Pell)",
            "capFloat": f"{cap:.15f}"}
check("K40-2-EIGHT-PERIM", k402)

# ============ K40-3 obstruction at 70 ============
def k403():
    # P_lo(70)*5741 < 1571064*10^12 (= 276*5741 - 13452), dual precision
    assert 276*5741 - 13452 == 1571064
    lhs = Plo[70]*5741; rhs = 1571064*S12
    assert lhs < rhs
    lhs18 = Plo18[70]*5741; rhs18 = 1571064*S18
    assert lhs18 < rhs18
    margin = (rhs - lhs)/5741/S12
    margin18 = (rhs18 - lhs18)/5741/S18
    assert abs(margin - margin18) < 1e-9
    assert abs(margin - 0.124793712238) < 5e-13, margin
    # requirement: d(70) > 276 - P_lo(70) = 2.467939505654 (operative convention)
    reqNum = 276*S12 - Plo[70]
    assert dec(reqNum) == "2.467939505654", dec(reqNum)
    # cap < requirement (exact): 13452/5741 < reqNum/10^12
    assert CAP_NUM*S12 < reqNum*CAP_DEN
    gap = (reqNum*CAP_DEN - CAP_NUM*S12)/CAP_DEN/S12
    assert abs(gap - 0.124793712238) < 5e-13, gap
    # positive control: d=3 passes the arithmetic at 70 (P_lo(70) > 273) but cap < 3
    assert Plo[70] > 273*S12
    assert CAP_NUM < 3*CAP_DEN
    # P_lo(70) string (K2539 published)
    assert dec(Plo[70]) == "273.532060494346", dec(Plo[70])
    return {"obstruction": "P_lo(70)*5741 < 1571064*10^12 (dual 1e-12/1e-18)",
            "margin": f"{margin:.12f}", "requirement_d70": dec(reqNum),
            "cap": f"{CAP_NUM}/{CAP_DEN} = {CAP_NUM/CAP_DEN:.12f}", "gap": f"{gap:.12f}",
            "control": "d=3 passes arithmetic (P_lo(70)=273.532>273), cap 2.3431<3 falsifies"}
check("K40-3-OBSTRUCT-70", k403)

# ============ K40-4 threshold robustness + BAND ERRATUM LAYER ============
def thrFirst(num, den, nmax=3000):
    # first n with P_lo(n) > 4(n-1) - num/den  (exact integer scan)
    for n in range(3, nmax+1):
        if Plo[n]*den > (4*(n-1)*den - num)*S12:
            return n
    return -1

def k404():
    # (a) threshold at cap is 71; threshold at K2539 deficit 239/204 is 71
    tCap = thrFirst(CAP_NUM, CAP_DEN)
    tK = thrFirst(239, 204)
    assert tCap == 71 and tK == 71, (tCap, tK)
    # 71 closed at cap: P_lo(71)*5741 > (280*5741-13452)*10^12
    assert 280*5741 - 13452 == 1594028
    assert Plo[71]*5741 > 1594028*S12
    # 70 open at cap: P_lo(70)*5741 <= 1571064*10^12 (same as obstruction)
    assert Plo[70]*5741 <= 1571064*S12
    # (b) band endpoints, two candidates (units 1e-12)
    dLo = 280*S12 - Plo[71]          # 0.636987610809 (both conventions agree)
    dHiOp = 276*S12 - Plo[70]        # operative switching point (K2539 convention)
    dHiKit = 276*S12 - Phi[70]       # kit's displayed endpoint (certified band)
    assert dec(dLo) == "0.636987610809", dec(dLo)
    assert dec(dHiOp) == "2.467939505654", dec(dHiOp)
    assert dec(dHiKit) == "2.467939505584", dec(dHiKit)
    assert dHiKit < dHiOp and dHiOp - dHiKit == 70   # P_hi(70) = P_lo(70) + 70 units
    # (c) switching behavior (exact integer scans)
    assert thrFirst(dHiOp, S12) == 71, "at operative endpoint -> 71"
    assert thrFirst(dHiOp + 1, S12) == 70, "one unit above operative endpoint -> 70"
    assert thrFirst(dHiKit, S12) == 71, "at kit endpoint -> 71"
    assert thrFirst(dHiKit + 1, S12) == 71, "one unit above kit endpoint -> STILL 71 (not the switching point)"
    # (d) counterexample inside (dHiKit, dHiOp]: d = 2.467939505600
    dce = 2467939505600
    assert dHiKit < dce <= dHiOp
    assert thrFirst(dce, S12) == 71, "counterexample d=2.4679395056 -> threshold 71 (kit iff-band falsified)"
    assert thrFirst((dHiKit + dHiOp)//2, S12) == 71
    assert thrFirst(dHiOp - 1, S12) == 71
    # (e) certified-band reading of the kit value: for d <= dHiKit, threshold 71
    # is CERTIFIED at 1e-12 (true P(70) < P_hi(70) <= 276-d => 70 open for sure);
    # for d > dHiOp, 70 is certified closed (P(70) >= P_lo(70) > 276-d). In
    # (dHiKit, dHiOp] the 1e-12 certification is indeterminate but the
    # operative P_lo scan gives 71. The kit's 584 is thus the certified-band
    # upper endpoint — a convention different from K2539's (P_lo) band.
    # (f) cap and K2539 deficit strictly inside BOTH bands
    for (num, den, tag) in ((CAP_NUM, CAP_DEN, "cap"), (239, 204, "K2539deficit")):
        assert num*S12 > dLo*den, (tag, "below d_lo")
        assert num*S12 < dHiKit*den, (tag, "above kit d_hi")
        assert num*S12 < dHiOp*den, (tag, "above operative d_hi")
    return {"thresholdAtCap": tCap, "thresholdAtK2539": tK,
            "bandOperative": "(0.636987610809, 2.467939505654] (K2539 convention; operative P_lo-scan switching point)",
            "bandKitDisplayed": "(0.636987610809, 2.467939505584] (= 276-P_hi(70); certified-at-1e-12 band)",
            "erratum": "kit's 'threshold 71 iff d in (..., 2.467939505584]' is falsified at d=2.4679395056 "
                       "(still 71 by the kit's own P_lo scan); operative switching point is 2.467939505654; "
                       "'same convention as K2539' label incorrect. Main claims unaffected (cap 2.3431 < 2.4679 both ways).",
            "capInside": True, "k2539DeficitInside": True}
check("K40-4-THRESH-ROBUST-BAND", k404)

# ============ K40-5 census n=3..12: corner-class argmin deficits ============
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

def k405():
    pubCounts = {3:34,4:223,5:997,6:3402,7:9141,8:21665,9:46390,10:90874,11:167539,12:293443}
    total = 0; m5 = 0; m5chopViol = 0; threeCorners = 0
    best = {0: None, 1: None, 2: None}   # corner class -> [deficit18, n, m, chordsq, tieCount]
    eightBoards = set()
    for n in range(3, 13):
        sN = n - 1
        pts = [(x, y) for x in range(n) for y in range(n)]
        q = [x*x+y*y for (x, y) in pts]
        N = len(pts)
        cornerIdx = set()
        for (x, y) in ((0,0),(0,sN),(sN,0),(sN,sN)):
            cornerIdx.add(pts.index((x, y)))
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
                        ent = set(); circles[ck] = ent
                    ent.add(i); ent.add(j); ent.add(k)
        assert len(circles) == pubCounts[n], (n, len(circles))
        total += len(circles)
        for ck, idxs in circles.items():
            m = len(idxs)
            nC = len(cornerIdx & idxs)
            if nC == 3: threeCorners += 1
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
            # K2539 chop budget (exact rational, 1e-18): s18v*204 <= (816(n-1)-239)*10^18
            if s18v*204 > (816*(n-1)-239)*S18: m5chopViol += 1
            if nC >= 3: continue     # kit filter: corner classes 0/1/2 only
            deficit18 = 4*(n-1)*S18 - s18v
            cur = best[nC]
            if cur is None or deficit18 < cur[0]:
                best[nC] = [deficit18, n, m, tuple(sorted(chordsq)), 1]
            elif deficit18 == cur[0]:
                cur[4] += 1
            # 8-point circle identification: center (s/2,s/2) exact, m=8, 0 corners
            if nC == 0 and m == 8 and -Dd == sN*det and -Ed == sN*det:
                if deficit18 == 8*S18 - 4*flo18(2):
                    eightBoards.add(n)
    assert total == 633708, total
    assert m5 == 7966, m5
    assert m5chopViol == 0, m5chopViol
    assert threeCorners == 0, "circle with exactly 3 corners exists"
    assert eightBoards == set(range(4, 13)), sorted(eightBoards)
    # closed forms at 1e-18 (exact integer equalities)
    b2 = best[2]
    assert b2[1] == 5 and b2[2] == 5, b2
    assert b2[3] == (5, 5, 9, 9, 16), b2[3]
    assert b2[0] == 6*S18 - 2*flo18(5), (b2[0], 6*S18 - 2*flo18(5))
    b1 = best[1]
    assert b1[1] == 7 and b1[2] == 8, b1
    assert b1[3] == (1, 1, 5, 5, 5, 5, 25, 25), b1[3]
    assert b1[0] == 12*S18 - 4*flo18(5), (b1[0], 12*S18 - 4*flo18(5))
    b0 = best[0]
    assert b0[1] == 4 and b0[2] == 8, b0
    assert b0[0] == 8*S18 - 4*flo18(2), (b0[0], 8*S18 - 4*flo18(2))
    assert b0[3] == (1, 1, 1, 1, 2, 2, 2, 2), b0[3]  # s=3: (s-2)^2=1 x4, sqrt2^2=2 x4
    # 2(3-sqrt5) > 2(2-sqrt2): integer identities
    assert 9 < 10            # sqrt5-sqrt2 < 1 <=> 6 < 2*sqrt10 <=> 9 < 10
    assert 512 > 441         # (8+4*sqrt2)^2 > 180 <=> 64*sqrt2 > 84 <=> 512 > 441
    # direct 1e-18 floor comparison: 6-2sqrt5 > 4-2sqrt2
    assert (6*S18 - 2*flo18(5)) > (4*S18 - 2*flo18(2))
    # K2539 window ordering (positive width)
    assert 239*5741 < 6726*204
    return {"m5total": m5, "chopViolations": m5chopViol, "threeCornerCircles": threeCorners,
            "eightPointBoards": sorted(eightBoards),
            "argmin": {"corners2": {"n": b2[1], "m": b2[2], "deficit": "2(3-sqrt5) = 6-2sqrt5 (exact 1e-18)", "chordsq": list(b2[3])},
                       "corners1": {"n": b1[1], "m": b1[2], "deficit": "4(3-sqrt5) = 12-4sqrt5 (exact 1e-18)", "chordsq": list(b1[3])},
                       "corners0": {"n": b0[1], "m": b0[2], "deficit": "4(2-sqrt2) = 8-4sqrt2 (exact 1e-18)", "chordsq": list(b0[3])}},
            "identity": "2-corner class has the smallest min deficit (1.5278) of the three classes in n<=12; "
                        "it exceeds K2539's uniform deficit 2(2-sqrt2)=1.1716 (9<10), so a uniform budget "
                        "4(n-1)-2(3-sqrt5) would be admissible for n<=12; the universal cap stays 4(2-sqrt2) "
                        "via the 0-corner 8-point circle",
            "counts": "m>=5 circles 7,966 all satisfy the K2539 chop budget (exact rational, 1e-18)"}
check("K40-5-CENSUS-DEFICIT", k405)

# ============ K40-6 cross-K2539 ============
def k406():
    assert dec(Plo[71]) == "279.363012389191", dec(Plo[71])
    assert dec(Plo[70]) == "273.532060494346", dec(Plo[70])
    assert dec(Phi[70]) == "273.532060494416", dec(Phi[70])
    # cap window = 2x K2539 chop window
    assert CAP_NUM == 2*6726 and CAP_DEN == 5741
    assert CAP_LO_NUM*204 == 2*239*CAP_LO_DEN   # 239*204 = 2*239*102
    assert 239*5741 < 6726*204                  # K2539 window ordering
    assert 239*5741 < 13452*102                 # K2540 (doubled) window ordering
    assert 280*5741 - CAP_NUM == 1594028
    return {"P_lo_71": dec(Plo[71]), "P_lo_70": dec(Plo[70]), "P_hi_70": dec(Phi[70]),
            "capIsDoubledK2539Window": True}
check("K40-6-CROSS-K2539", k406)

out = {"meta": {"impl": "xr_k2540_1815z.py (third party second vantage, no kit/1845z code shared)",
                "target": "K2540 eight-point-obstruction-1826z-20261216"},
       "allPass": all(r["pass"] for r in RES), "checks": RES}
print(json.dumps(out, indent=1))
sys.exit(0 if out["allPass"] else 1)
