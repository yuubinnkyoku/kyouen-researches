#!/usr/bin/env python3
# xr_k2538_1815z.py — second-vantage third-party independent re-derivation of
# the circle-square-width-1745z kit (K2538). No code shared with the kit JS or
# with the 1720z xcheck's Python. Exact integer sqrt floors (isqrt) throughout.
#
# Conventions (matching the kit's published semantics, disclosed):
#   P_lo(k) = sum of floor(sqrt(m2)*1e12) over the k shortest primitive vectors
#   P_hi(k) = P_lo(k) + k            (kit convention: unconditional +1/term)
#   P_hiTight(k) = P_lo(k) + #nonsquares   (tighter valid upper bound, extra layer)
#   1e-18 duals for the threshold decision.
import math, json, sys
from math import gcd, isqrt, atan2
from decimal import Decimal, getcontext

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

def flo12(m2): return isqrt(m2 * S12 * S12)   # floor(sqrt(m2)*1e12), exact
def flo18(m2): return isqrt(m2 * S18 * S18)   # floor(sqrt(m2)*1e18), exact
def flo24(m2): return isqrt(m2 * 10**48)      # floor(sqrt(m2)*1e24), exact
def is_sq(m2):
    r = isqrt(m2); return r*r == m2

# ---------- vector enumerations (Euclidean disks) ----------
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

RS = 30
allv = []
for a in range(-RS, RS+1):
    a2 = a*a
    for b in range(-RS, RS+1):
        m2 = a2 + b*b
        if m2 == 0 or m2 > RS*RS: continue
        allv.append((m2, a, b))
allv.sort(key=lambda t: (t[0], t[1], t[2]))
NALL = len(allv)

# prefix arrays
Plo = [0]; Phi = [0]; PhiT = [0]; Plo18 = [0]; Plo24 = [0]; Pflt = [0.0]
s = 0; h = 0; s18 = 0; s24 = 0; sf = 0.0
for i, (m2, a, b) in enumerate(prim):
    lo = flo12(m2)
    s += lo; s18 += flo18(m2); s24 += flo24(m2)
    if not is_sq(m2): h += 1
    sf += math.sqrt(m2)
    Plo.append(s); Phi.append(s + (i+1)); PhiT.append(s + h)
    Plo18.append(s18); Plo24.append(s24); Pflt.append(sf)

Slo = [0]; Shi = [0]; Sflt = [0.0]
s = 0; sf = 0.0
for i, (m2, a, b) in enumerate(allv):
    lo = flo12(m2)
    s += lo; sf += math.sqrt(m2)
    Slo.append(s); Shi.append(s + (i+1)); Sflt.append(sf)

def dec(v, p=12):
    s = str(v)
    if len(s) <= p: s = "0"*(p-len(s)+1) + s
    return s[:-p] + "." + s[-p:]

def cap(arr, num, den, n, scale=S12):
    rhs = num * (n-1) * scale
    lo, hi = 0, len(arr)-1
    while lo < hi:
        mid = (lo+hi+1)//2
        if arr[mid]*den <= rhs: lo = mid
        else: hi = mid-1
    return lo
KP4  = lambda n: cap(Phi, 4, 1, n)          # kit convention
KP4T = lambda n: cap(PhiT, 4, 1, n)         # tight upper bound
KP4L = lambda n: cap(Plo, 4, 1, n)          # P_lo: CERTIFIED cap direction
KPB  = lambda n: cap(Phi, 204835, 46104, n)
KPBL = lambda n: cap(Plo, 204835, 46104, n)

# ============ XR-1 constants (rigorous Decimal Machin) ============
def xr1():
    getcontext().prec = 50
    def atan_inv(x):
        # atan(1/x) = sum (-1)^k (1/x)^{2k+1}/(2k+1); truncation error < next term
        xD = Decimal(x); x2 = Decimal(x*x)
        term = Decimal(1)/xD; s = term; k = 0
        while term > Decimal(10)**-40:
            k += 1
            term = term/x2
            t = term/(2*k+1)
            s += t if k % 2 == 0 else -t
        return s, term  # value, last-moved raw term (< 1e-40 after loop)
    a5, e5 = atan_inv(5); a239, e239 = atan_inv(239)
    pi = 16*a5 - 4*a239
    err = 16*e5 + 4*e239  # < 20 * 1e-40 = 2e-39
    lo = pi - Decimal(20)*Decimal(10)**-40
    hi = pi + Decimal(20)*Decimal(10)**-40
    # true pi = 3.141592653589793238462643383279502884197...
    assert Decimal("3.1415926535897932384626433832795028841") <= lo, lo
    assert hi <= Decimal("3.1415926535897932384626433832795028843"), hi
    # ERRATUM corroboration (1720z erratum 1, second vantage):
    # the kit's claimed pi_lo = 3.141592653589793240 EXCEEDS true pi.
    assert Decimal("3.141592653589793240") > hi, "kit pi_lo should exceed true pi"
    # kit's pi_hi = 3.141592653589793300 is a valid upper bound
    assert hi <= Decimal("3.141592653589793300")
    assert 577*577 == 2*408*408 + 1
    assert 8119*8119 == 2*5741*5741 - 1
    assert 204835*113*408 == 355*577*46104
    assert 4*46104 < 204835
    # dominance 4 < pi*sqrt2, exact integers with certified pi lower bound
    PI_LO = 3141592653589793238  # floor(pi*1e18), certified by the Decimal series
    assert PI_LO * 8119 > 4 * (10**18) * 5741
    # pi*sqrt2 <= B = (355/113)(577/408): pi <= 355/113 certified
    assert PI_LO < 355 * (10**18) // 113
    return {"pi_interval": "[3.1415926535897932384626433832795028841, ...843] (rigorous, width 4e-39)",
            "erratum1_corroborated": "kit pi_lo 3.141592653589793240 > true pi (second vantage)",
            "pi_hi_valid": True, "dominance_4_lt_pisqrt2": "exact-integer, certified pi_lo",
            "B_identity": True}
check("XR-1-CONSTS", xr1)

# ============ XR-2 primitive enumeration ============
def xr2():
    # Moebius cross over the Euclidean disk (own sieve)
    N = R
    mu = [0]*(N+1); mu[1] = 1
    for i in range(1, N+1):
        for j in range(2*i, N+1, i):
            mu[j] -= mu[i]
    def disk_cnt(rr):
        c = 0
        for a in range(-int(rr), int(rr)+1):
            a2 = a*a
            for b in range(-int(rr), int(rr)+1):
                if a2 + b*b <= rr*rr and not (a == 0 and b == 0):
                    c += 1
        return c
    moeb = sum(mu[d]*disk_cnt(R/d) for d in range(1, N+1))
    assert NPRIM == moeb, f"disk primitive count {NPRIM} != Moebius {moeb}"
    assert NPRIM >= 3001, NPRIM
    assert NALL >= 2001, NALL
    assert prim[0][0] == 1 and prim[3][0] == 1
    # sorted by length
    for i in range(1, NPRIM):
        assert prim[i][0] >= prim[i-1][0]
    return {"diskPrim": NPRIM, "moebiusCross": moeb, "diskAll": NALL,
            "note": "kit uses box 3920/3720; disk prefix identical on all used indices (max 3000)"}
check("XR-2-PRIM-ENUM", xr2)

# ============ XR-3 K2534 cross ============
def xr3():
    assert dec(Plo[89]) == "392.152126237741", dec(Plo[89])
    assert dec(Phi[88]) == "385.081058425964", dec(Phi[88])
    Bn, Bd = 204835, 46104
    t = next((n for n in range(3, 2001) if Plo[n]*Bd > Bn*(n-1)*S12), -1)
    assert t == 89, t
    t18 = next((n for n in range(3, 2001) if Plo18[n]*Bd > Bn*(n-1)*S18), -1)
    assert t18 == 89, t18
    m1 = (Plo[89]*Bd - Bn*88*S12)/Bd/S12
    assert abs(m1 - 1.1778073066734) < 1e-9, m1
    assert Phi[88]*Bd < Bn*87*S12
    m2v = (Bn*87*S12 - Phi[88]*Bd)/Bd/S12
    assert abs(m2v - 1.4503705173385) < 1e-9, m2v
    t1 = next((n for n in range(3, 2001) if Plo[n]*Bd > Bn*n*S12), -1)
    assert t1 == 91, t1
    return {"P_lo_89": dec(Plo[89]), "P_hi_88": dec(Phi[88]), "barbierThreshold": t,
            "barbierN1": t1, "margin": f"{m1:.10f}", "honesty": f"{m2v:.10f}", "dual18": t18}
check("XR-3-K2534-CROSS", xr3)

# ============ XR-4 square threshold ============
def xr4():
    t = next((n for n in range(3, 3001) if Plo18[n] > 4*(n-1)*S18), -1)
    assert t == 72, t
    t12 = next((n for n in range(3, 3001) if Plo[n] > 4*(n-1)*S12), -1)
    assert t12 == 72, t12
    margin = (Plo[72] - 4*71*S12)/S12
    assert abs(margin - 1.193964284036) < 5e-13, margin
    m18 = (Plo18[72] - 4*71*S18)/S18
    assert abs(m18 - margin) < 1e-9, (m18, margin)
    assert Phi[71] <= 4*70*S12 and PhiT[71] <= 4*70*S12 and Plo18[71] + 71 <= 4*70*S18
    honesty = (4*70*S12 - Phi[71])/S12
    assert abs(honesty - 0.636987610738) < 5e-13, honesty
    t1 = next((n for n in range(3, 3001) if Plo[n] > 4*n*S12), -1)
    assert t1 == 74, t1
    h1 = (4*73*S12 - Phi[73])/S12
    assert abs(h1 - 0.723273185593) < 5e-13, h1
    pub = {66:"250.208252914966",67:"256.039204809811",68:"261.870156704656",
           69:"267.701108599501",70:"273.532060494346",71:"279.363012389191",
           72:"285.193964284036",73:"291.276726814334",74:"297.359489344632",
           75:"303.442251874930",76:"309.525014405228",77:"315.607776935526",
           78:"321.690539465824"}
    for n, ps in pub.items():
        assert dec(Plo[n]) == ps, (n, dec(Plo[n]))
        assert (Plo[n] > 4*(n-1)*S12) == (n >= 72)
    for n in range(72, 2001):
        assert Plo18[n] > 4*(n-1)*S18, n
    for k in range(1, 3000):
        assert Plo18[k+1]*k >= Plo18[k]*(k+1), f"Lemma A k={k}"
    ratio = Plo[2000]/S12/2000
    assert ratio > 4
    return {"n0": t, "n0_dual18": t12, "n1": t1, "margin": f"{margin:.12f}",
            "honesty": f"{honesty:.12f}", "honesty1": f"{h1:.12f}",
            "transition": "13/13 exact strings", "range": "[72,2000] all pass at 1e-18",
            "lemmaA": "k<=3000 exact-integer monotone", "tailRatio": f"{ratio:.9f}"}
check("XR-4-THRESH-SQ", xr4)

# ============ XR-5 KP4 table + cap-direction ============
def xr5():
    spot = {17:27, 68:69, 69:69, 70:70, 71:71, 72:71, 90:83, 100:89, 116:98,
            136:109, 140:111, 181:131, 664:312, 1000:411, 10000:1902}
    for n, v in spot.items():
        assert KP4(n) == v, (n, KP4(n), v)
        assert KP4T(n) == v and KP4L(n) == v, (n, "conventions split")
    assert KP4(68) == 69
    # chain domain under the certified (P_lo) cap as well
    for n in range(69, 5001):
        assert KP4(n) <= n and KP4L(n) <= n, n
    for n in range(17, 10001):
        assert KP4(n) <= KPB(n), n
    # CAP-DIRECTION (new analysis): the certified cap is K_lo = max{k: P_lo(k) <= 4(n-1)}
    # (for k > K_lo: P_true(k) >= P_lo(k) > budget, so maxCircle(n) < k).
    # The kit's K_P^{(4)} uses P_hi, whose direction is NOT certified by that argument.
    # Empirically the two conventions coincide on [3,10000] for BOTH budgets —
    # and differ ONLY at n=2, where the kit value is falsified (erratum 2):
    #   K_P^{(4)}(2) = 3  <  4 = maxCircle(2)  (all 4 points of the 2x2 board
    #   lie on one circle), while the certified K_lo(2) = 4 = maxCircle(2).
    d1 = [n for n in range(3, 10001) if KP4(n) != KP4L(n)]
    d2 = [n for n in range(3, 10001) if KPB(n) != KPBL(n)]
    assert not d1 and not d2, (d1[:3], d2[:3])
    assert KP4(2) == 3 and KP4L(2) == 4, (KP4(2), KP4L(2))
    # small-n compatibility with the census (kit census n=3..12 maxM +
    # 1720z K2535 xcheck census n=13..16 maxM=16):
    censusMaxM = {3:4,4:8,5:8,6:8,7:8,8:12,9:12,10:12,11:12,12:16,13:16,14:16,15:16,16:16}
    for n, mm in censusMaxM.items():
        assert mm <= KP4(n), (n, mm, KP4(n))
        assert mm <= KP4L(n)
    # boundary margin: min over n of (P_lo24(KP4(n)+1) - 4(n-1)) — certified gap
    worst = None
    for n in range(17, 10001):
        k = KP4(n) + 1
        gap = Plo24[k] - 4*(n-1)*10**24
        if worst is None or gap < worst[0]: worst = (gap, n, k)
    assert worst[0] > 0, worst  # P_true(k) >= P_lo24(k) > budget: exclusion certified
    return {"spot": "15/15 exact (kit/tight/P_lo conventions all agree)",
            "chainDomain": "KP4(n)<=n and KP4L(n)<=n for n in [69,5000]",
            "kp4_le_kpb": "[17,10000]", "capDirection": {
                "finding": "certified cap is max{k: P_lo(k) <= budget}; kit defines with P_hi",
                "conventionCoincidence": "[3,10000] both budgets, zero splits",
                "erratum2": "n=2: kit K_P^{(4)}(2)=3 < 4 = maxCircle(2) (certified K_lo(2)=4)",
                "smallNCensus": "maxCircle(n) <= KP4(n) holds for n in [3,16] (census maxM)",
                "minBoundaryGap24": str(worst[0]), "at": {"n": worst[1], "k": worst[2]}}}
check("XR-5-KP4-CAPDIRECTION", xr5)

# ============ XR-6 S machinery ============
def xr6():
    lo, hi = Slo[182]/S12, Shi[182]/S12
    assert lo <= 930.5090602332745 <= hi, (lo, hi)
    def Kb(n):
        rhs = 122901*(n-1)*S12
        lo2, hi2 = 0, len(Shi)-1
        while lo2 < hi2:
            mid = (lo2+hi2+1)//2
            if Shi[mid]*23956 <= rhs: lo2 = mid
            else: hi2 = mid-1
        return lo2
    assert Kb(664) == 433 and Kb(4913) == 1648
    tB = next((n for n in range(3, 2001) if Slo[n]*46104 > 204835*(n-1)*S12), -1)
    assert tB == 135, tB
    t4 = next((n for n in range(3, 2001) if Slo[n] > 4*(n-1)*S12), -1)
    assert t4 == 109, t4
    margin = (Slo[109] - 4*108*S12)/S12
    assert abs(margin - 1.882740169456) < 5e-13, margin
    assert Shi[108] <= 4*107*S12
    honesty = (4*107*S12 - Shi[108])/S12
    assert abs(honesty - 0.117259830436) < 5e-13, honesty
    return {"S_lo_182_window": [f"{lo:.12f}", f"{hi:.12f}"], "K664": 433, "K4913": 1648,
            "sBarbier": tB, "sSquare": t4, "margin": f"{margin:.12f}", "honesty": f"{honesty:.12f}"}
check("XR-6-S-SQ", xr6)

# ============ XR-7 LB''' decision rows + up-set (LINEAR scan) ============
def Lmax(k): return (k*(k-1))//6
def C3(k): return k*(k-1)*(k-2)//6
def LBp(n):
    for k in range(4, 401):
        if n*n - k <= C3(k)*(n-3): return k
    return 401
def LBcap(n, kp):
    for k in range(4, 401):
        if n*n - k <= Lmax(k)*(n-3) + (C3(k)-Lmax(k))*(kp-3): return k
    return 401
def xr7():
    assert KP4(133) == 107 and KP4(132) == 107
    r11 = Lmax(11)*130 + (C3(11)-Lmax(11))*(KP4(133)-3)
    assert r11 == 17628 and r11 < 133*133 - 11
    r12 = Lmax(12)*130 + (C3(12)-Lmax(12))*(KP4(133)-3)
    assert r12 == 23452 and r12 >= 133*133 - 12
    r11b = Lmax(11)*129 + (C3(11)-Lmax(11))*(KP4(132)-3)
    assert r11b == 17610 and r11b >= 132*132 - 11
    pubNew = {12:133,13:167,14:204,15:246,16:292,17:342,18:396,19:455,20:518,
              21:587,22:659,23:736,24:818,25:906,26:998,27:1096,28:1198,29:1305,
              30:1414,31:1531,32:1654,33:1781,34:1913,35:2051,36:2193,37:2342,
              38:2495,39:2654,40:2819,41:2990,42:3165,43:3346,44:3533,45:3726,
              46:3923,47:4127,48:4338}
    pubOld = {12:140,13:175,14:215,15:258,16:307,17:359,18:416,19:478,20:545,
              21:615,22:692,23:774,24:860,25:952,26:1049,27:1151,28:1257,29:1369,
              30:1486,31:1609,32:1737,33:1870,34:2009,35:2153,36:2304,37:2459,
              38:2621,39:2788,40:2962,41:3140,42:3325,43:3516,44:3711,45:3915,
              46:4123,47:4337,48:4557}
    # LINEAR scan (LB3 is NOT monotone in n: KP4 jumps make LBcap drop;
    # binary search over n is invalid — own-bug disclosure, see README)
    def scan(kpfn, k):
        for n in range(17, 10001):
            if max(LBp(n), LBcap(n, kpfn(n))) >= k: return n
        return -1
    for k, v in pubNew.items():
        assert scan(KP4, k) == v, (k, scan(KP4, k), v)
    for k, v in pubOld.items():
        assert scan(KPB, k) == v, ("old", k, scan(KPB, k), v)
    # LB''' >= LB'' on [69,10000]
    for n in range(69, 10001):
        assert max(LBp(n), LBcap(n, KP4(n))) >= max(LBp(n), LBcap(n, KPB(n))), n
    asy = {n: f"{LBcap(n, KP4(n))/(n**(4/9)):.4f}" for n in (1000, 5000, 10000)}
    assert asy[1000] == "1.2068" and asy[5000] == "1.1350" and asy[10000] == "1.1343", asy
    # non-monotonicity witness for the record
    witness = None
    prev = max(LBp(17), LBcap(17, KP4(17)))
    for n in range(18, 400):
        cur = max(LBp(n), LBcap(n, KP4(n)))
        if cur < prev: witness = (n-1, prev, n, cur); break
        prev = cur
    return {"decision": {"KP4_133": 107, "R3_133_11": 17628, "R3_133_12": 23452, "R3_132_11": 17610},
            "upsetNew": "37/37 exact (linear scan)", "upsetOldK2535": "37/37 exact",
            "lb3_ge_lb2": "[69,10000]", "asymp": asy,
            "lb3NonMonotoneWitness": witness}
check("XR-7-LB3-UPSET", xr7)

# ============ XR-8 geometry ============
def xr8():
    for n in range(3, 201):
        a = n-1; M = 2*a*a; cnt = 0
        for x in range(n):
            u = 2*x-a; u2 = u*u
            for y in range(n):
                if u2 + (2*y-a)**2 == M: cnt += 1
        assert cnt == 4, (n, cnt)
    pts = [(x, y) for x in range(6) for y in range(6)]
    tri = 0; mx = 0.0
    for i in range(len(pts)):
        x1, y1 = pts[i]
        for j in range(i+1, len(pts)):
            x2, y2 = pts[j]
            d1 = (x2-x1)**2 + (y2-y1)**2
            for k in range(j+1, len(pts)):
                x3, y3 = pts[k]
                if (x2-x1)*(y3-y1) - (y2-y1)*(x3-x1) == 0: continue
                d2 = (x3-x1)**2 + (y3-y1)**2
                d3 = (x3-x2)**2 + (y3-y2)**2
                tri += 1
                p = math.sqrt(d1)+math.sqrt(d2)+math.sqrt(d3)
                if p > mx: mx = p
                assert p <= 20.0 + 1e-9, p
    assert tri == 6768, tri
    assert abs(mx - 17.071067811865) < 5e-12, mx
    for w in range(1, 10):
        for h in range(1, 10):
            assert 2*(w+h) <= 36
    return {"witnessCircles": 198, "triangles": tri, "maxTrianglePerim": f"{mx:.12f}"}
check("XR-8-GEO", xr8)

# ============ XR-9 census n=3..12 ============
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

def xr9():
    pubCounts = {3:34,4:223,5:997,6:3402,7:9141,8:21665,9:46390,10:90874,11:167539,12:293443}
    pubMaxM = {3:4,4:8,5:8,6:8,7:8,8:12,9:12,10:12,11:12,12:16}
    perN = {}; maxM = {}
    total = 0; lemmaVviol = 0; budgetViol = 0; budgetTight = 0
    barbViol = 0; tightEq = 0; pmViol = 0; prefixEq = 0; confirmedPM = 0; convexFail = 0
    for n in range(3, 13):
        pts = [(x, y) for x in range(n) for y in range(n)]
        q = [x*x+y*y for (x, y) in pts]
        N = len(pts)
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
        perN[n] = len(circles); total += len(circles)
        mx = 0
        for ck, idxs in circles.items():
            m = len(idxs)
            Dd, Ed, Fd, det = ck
            cx = -Dd/(2.0*det); cy = -Ed/(2.0*det)
            ring = sorted(idxs, key=lambda t: atan2(pts[t][1]-cy, pts[t][0]-cx))
            # convexity self-check (own sorter, independent of kit's integer sort)
            sign = 0; ok = True
            for r in range(m):
                p = pts[ring[r]]; q1_ = pts[ring[(r+1) % m]]; q2_ = pts[ring[(r+2) % m]]
                cr = (q1_[0]-p[0])*(q2_[1]-q1_[1]) - (q1_[1]-p[1])*(q2_[0]-q1_[0])
                if cr == 0: ok = False; break
                sg = 1 if cr > 0 else -1
                if sign == 0: sign = sg
                elif sg != sign: ok = False; break
            if not ok:
                convexFail += 1; continue
            dirs = set(); allPrim = True
            s18v = 0; s12v = 0; s12w = 0; sfv = 0.0; sfw = 0.0
            lemmaV = True
            for r in range(m):
                p = pts[ring[r]]; qq = pts[ring[(r+1) % m]]
                dx = qq[0]-p[0]; dy = qq[1]-p[1]
                g = gcd(abs(dx), abs(dy))
                dk = (dx//g, dy//g)
                if dk in dirs: lemmaV = False; break
                dirs.add(dk)
                if g != 1: allPrim = False
                d2 = dx*dx + dy*dy
                s18v += flo18(d2); s12v += flo12(d2)
                sfv += math.sqrt(d2)
                w2 = (dx//g)**2 + (dy//g)**2
                s12w += flo12(w2)
                sfw += math.sqrt(w2)
            if not lemmaV:
                lemmaVviol += 1; continue
            if m > mx: mx = m
            budget = 4*(n-1)*S18
            if s18v > budget: budgetViol += 1
            elif s18v == budget: budgetTight += 1
            if s18v*46104 > 204835*(n-1)*S18: barbViol += 1
            if Phi[m] <= s12w:
                confirmedPM += 1
            else:
                if abs(Pflt[m] - sfw) < 1e-9:
                    prefixEq += 1
                    if allPrim and abs(Pflt[m] - sfv) < 1e-9:
                        tightEq += 1
                else:
                    pmViol += 1
        maxM[n] = mx
    assert total == 633708, total
    assert lemmaVviol == 0 and budgetViol == 0 and barbViol == 0 and pmViol == 0
    assert budgetTight == 10, budgetTight
    assert tightEq == 790, tightEq
    assert prefixEq == 9298, prefixEq
    assert confirmedPM == 624410, confirmedPM
    assert convexFail == 0, convexFail
    assert maxM == pubMaxM, maxM
    return {"perN": perN, "maxM": maxM, "total": total, "budgetTight": budgetTight,
            "tightEq": tightEq, "prefixEq": prefixEq, "confirmedPM": confirmedPM,
            "violations": {"lemmaV": 0, "budget": 0, "barbier": 0, "pm": 0, "convex": 0}}
check("XR-9-CENSUS", xr9)

out = {"meta": {"impl": "xr_k2538_1815z.py (second-vantage third party, no shared code)"},
       "allPass": all(r["pass"] for r in RES), "checks": RES}
print(json.dumps(out, indent=1))
sys.exit(0 if out["allPass"] else 1)
