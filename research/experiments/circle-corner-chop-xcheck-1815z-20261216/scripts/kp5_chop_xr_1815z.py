# kp5_chop_xr_1815z.py — third-party independent verification of the K2539
# corner-chop kit (circle-square-corner-chop-1815z-20261216) numeric claims.
# Same vantage as xr_k2538_1815z.py (second vantage, own code, nothing shared
# with the kit JS). Exact integer sqrt floors (isqrt) throughout.
#
# Verified claims (K2539 item + kit README):
#   THRESH  n0=71 (chop budget 4(n-1) - 239/204), minimality via P_hi(70),
#           n1=73 (b*n convention), [71,2000] all, tail ratio, sensitivity
#           endpoints d in (0.636987610809, 2.467939505584] -> 71.
#   KP5     K_P^{(5)}(n) = max{k: P_hi(k) <= 4(n-1) - 239/204} spot values,
#           KP5 <= KP4 [17,10000], chain domain n >= 68, cap-direction scan
#           (kit P_hi convention vs certified P_lo convention) on [3,10000],
#           small-n census compatibility [3,16].
#   S-CHOP  threshold 108, margin/honesty, crosses (S x SQUARE 109, S x Barbier 135).
#   LB4     decision row (133), LB'''' up-set 37 rows (4 improved),
#           convention robustness of the up-set, LB'''' >= LB''' [68,10000].
#   GEO     chop perimeter identity 4s - 2k + k*sqrt2 (Sutherland-Hodgman,
#           464 cases), lattice-depth-1 containment.
#   CENSUS  n=3..12: 4-corner circles exactly 10 (one per n, m=4, perim exact),
#           >=3-corner circles = only those, non-4-corner circles (633,698)
#           all satisfy the chop budget (exact rational), m>=5 circles 7,966
#           all with <= 2 corners.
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

def flo12(m2): return isqrt(m2 * S12 * S12)   # floor(sqrt(m2)*1e12), exact
def flo18(m2): return isqrt(m2 * S18 * S18)   # floor(sqrt(m2)*1e18), exact
def is_sq(m2):
    r = isqrt(m2); return r*r == m2

# ---------- vector enumerations (Euclidean disks, own sieve) ----------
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
Plo = [0]; Phi = [0]; Plo18 = [0]
s = 0; s18 = 0
for i, (m2, a, b) in enumerate(prim):
    lo = flo12(m2)
    s += lo; s18 += flo18(m2)
    Plo.append(s); Phi.append(s + (i+1)); Plo18.append(s18)

Slo = [0]; Shi = [0]
s = 0
for i, (m2, a, b) in enumerate(allv):
    lo = flo12(m2)
    s += lo
    Slo.append(s); Shi.append(s + (i+1))

def dec(v, p=12):
    t = str(v)
    if len(t) <= p: t = "0"*(p-len(t)+1) + t
    return t[:-p] + "." + t[-p:]

# chop budget: 4(n-1) - 239/204  ->  arr[k]*204 <= (816*(n-1)-239)*scale
def cap_chop(arr, n, scale=S12):
    rhs = (816*(n-1) - 239) * scale
    lo, hi = 0, len(arr)-1
    while lo < hi:
        mid = (lo+hi+1)//2
        if arr[mid]*204 <= rhs: lo = mid
        else: hi = mid-1
    return lo
KP5  = lambda n: cap_chop(Phi, n)     # kit convention (P_hi)
KP5L = lambda n: cap_chop(Plo, n)     # P_lo: CERTIFIED cap direction
def KP4(n):
    lo, hi = 0, len(Phi)-1
    rhs = 4*(n-1)*S12
    while lo < hi:
        mid = (lo+hi+1)//2
        if Phi[mid] <= rhs: lo = mid
        else: hi = mid-1
    return lo
assert NPRIM >= 3001 and NALL >= 2001, (NPRIM, NALL)

# ============ K39-1 constants + chop geometry ============
def k391():
    # sqrt2 rational bounds: 8119/5741 <= sqrt2 <= 577/408
    assert 577*577 == 2*408*408 + 1
    assert 8119*8119 == 2*5741*5741 - 1
    # chop deficit 2(2-sqrt2) in [239/204, 6726/5741]
    #   2(2-sqrt2) >= 4 - 2*(577/408) = 478/408 = 239/204
    #   2(2-sqrt2) <= 4 - 2*(8119/5741) = 6726/5741
    assert 4*408 - 2*577 == 478 and 478 == 2*239
    assert 4*5741 - 2*8119 == 6726
    assert 239*5741 < 6726*204           # interval ordered, non-degenerate
    # exact decimal displays (the kit's ORIGINAL display "[1.171568627...,
    # 1.171568638...]" mis-stated the upper end; the fast lane fixed it
    # in-place at 1826z — we confirm the corrected values independently)
    assert 239*(10**15)//204 == 1171568627450980, 239*(10**15)//204
    assert 6726*(10**15)//5741 == 1171572896707890, 6726*(10**15)//5741
    # 2(2-sqrt2) = 4-2*sqrt2 in the window: lower via sqrt2 <= 577/408,
    # upper via sqrt2 >= 8119/5741 (equality at the rational bound)
    assert 4*408*204 - 2*577*204 >= 239*408      # 4 - 2*(577/408) >= 239/204
    assert (4*5741 - 2*8119) == 6726             # 4 - 2*(8119/5741) = 6726/5741
    # lattice-depth-1 containment: every board lattice point except corner c
    # satisfies the chop inequality of c (n <= 30, all 4 corners)
    for n in range(2, 31):
        sN = n-1
        for (cx, cy, ineq) in ((0,0,lambda x,y: x+y>=1),
                               (sN,0,lambda x,y: (sN-x)+y>=1),
                               (0,sN,lambda x,y: x+(sN-y)>=1),
                               (sN,sN,lambda x,y: (sN-x)+(sN-y)>=1)):
            for x in range(n):
                for y in range(n):
                    if (x, y) == (cx, cy): continue
                    assert ineq(x, y), (n, cx, cy, x, y)
    # chop perimeter identity perim = 4s - 2k + k*sqrt2 via Sutherland-Hodgman
    # (half-planes alpha*x + beta*y >= gamma with alpha,beta in {+1,-1}: exact
    # segment-line intersection, no bisection)
    def clip(poly, alpha, beta, gamma):
        out = []
        m = len(poly)
        for i in range(m):
            cur = poly[i]; nxt = poly[(i+1) % m]
            fc = alpha*cur[0] + beta*cur[1] - gamma
            fn = alpha*nxt[0] + beta*nxt[1] - gamma
            if fc >= 0: out.append(cur)
            if (fc > 0 and fn < 0) or (fc < 0 and fn > 0):
                t = fc/(fc-fn)
                out.append((cur[0] + (nxt[0]-cur[0])*t, cur[1] + (nxt[1]-cur[1])*t))
        return out
    cases = 0; maxdiff = 0.0
    for sN in range(2, 31):
        base = [(0.0,0.0),(float(sN),0.0),(float(sN),float(sN)),(0.0,float(sN))]
        # corner (0,0): x+y>=1; (s,0): -x+y>=1-s; (0,s): x-y>=1-s; (s,s): -x-y>=1-2s
        lines = [(1,1,1.0), (-1,1,1.0-sN), (1,-1,1.0-sN), (-1,-1,1.0-2*sN)]
        for mask in range(0, 16):
            poly = base
            for b in range(4):
                if mask & (1 << b):
                    poly = clip(poly, *lines[b])
                    if not poly: break
            if not poly: continue
            cases += 1
            k = bin(mask).count("1")
            per = 0.0
            m = len(poly)
            for i in range(m):
                x1, y1 = poly[i]; x2, y2 = poly[(i+1) % m]
                per += math.hypot(x2-x1, y2-y1)
            want = 4.0*sN - 2.0*k + k*math.sqrt(2.0)
            maxdiff = max(maxdiff, abs(per - want))
            assert abs(per - want) < 1e-9, (sN, mask, per, want)
    assert cases == 464, cases
    return {"sqrt2Bounds": "8119/5741 <= sqrt2 <= 577/408 (both tight Pell)",
            "deficitInterval": "[239/204, 6726/5741] = [1.171568627451..., 1.171572896708...] "
                               "(kit original upper display 1.171568638 was wrong; fast-lane "
                               "1826z in-place fix confirmed by this re-derivation)",
            "depth1": "n in [2,30] all lattice points except the corner itself",
            "perimIdentity": f"464 cases, maxDiff {maxdiff:.3e} < 1e-9"}
check("K39-1-CONSTS-GEO", k391)

# ============ K39-2 threshold 71 ============
def k392():
    # n0 = 71: P_lo(71) > 4*70 - 239/204, dual precision
    assert dec(Plo[71]) == "279.363012389191", dec(Plo[71])
    assert Plo[71]*204 > (816*70 - 239)*S12
    assert Plo18[71]*204 > (816*70 - 239)*S18
    margin = (Plo[71]*204 - (816*70-239)*S12)/204/S12
    assert abs(margin - 0.534581016642) < 5e-13, margin
    # minimality: P_hi(70) <= 4*69 - 239/204 (70 not provable by this method)
    assert dec(Phi[70]) == "273.532060494416", dec(Phi[70])
    assert Phi[70]*204 <= (816*69 - 239)*S12
    honesty = ((816*69-239)*S12 - Phi[70]*204)/204/S12
    assert abs(honesty - 1.296370878133) < 5e-13, honesty
    # n1 = 73 (b*n convention: budget 4n - 239/204)
    assert dec(Plo[73]) == "291.276726814334", dec(Plo[73])
    assert Plo[73]*204 > (816*73 - 239)*S12
    assert Plo18[73]*204 > (816*73 - 239)*S18
    margin73 = (Plo[73]*204 - (816*73-239)*S12)/204/S12
    assert abs(margin73 - 0.448295441785) < 5e-13, margin73
    # ERRATUM (K2539 README/item display): "P_hi(72) = 285.193964284036" is the
    # string of P_lo(72); the kit-convention P_hi(72) = P_lo(72) + 72e-12 =
    # 285.193964284108. The kit's own honesty value 1.634467088441 matches the
    # CORRECT P_hi(72) (286.828431372549 - 285.193964284108), so the internal
    # arithmetic is right and only the displayed string is P_lo(72).
    assert dec(Plo[72]) == "285.193964284036", dec(Plo[72])
    assert dec(Phi[72]) == "285.193964284108", dec(Phi[72])
    assert Phi[72]*204 <= (816*72 - 239)*S12
    hon73 = ((816*72-239)*S12 - Phi[72]*204)/204/S12
    assert abs(hon73 - 1.634467088441) < 5e-13, hon73
    # [71,2000] all n: P_lo(n) > chop budget, dual precision
    bad12 = [n for n in range(71, 2001) if Plo[n]*204 <= (816*(n-1)-239)*S12]
    bad18 = [n for n in range(71, 2001) if Plo18[n]*204 <= (816*(n-1)-239)*S18]
    assert not bad12 and not bad18, (bad12[:5], bad18[:5])
    # tail: P(2000)/2000 = 21.552372418... > 4 closes all n > 2000
    ratio = Plo[2000]/2000/S12
    assert abs(ratio - 21.552372418) < 5e-10, ratio
    # elementary monotonicity of P(k)/k (own re-derivation, machine-checked sort)
    for i in range(1, NPRIM):
        assert prim[i][0] >= prim[i-1][0]
    # sensitivity endpoints: threshold 71 iff d in (d_lo, d_hi], d_lo = 280-P_lo(71),
    # d_hi = 276-P_lo(70); kit displays (0.637, 2.468)
    d_lo = 280*S12 - Plo[71]     # exact integer, units 1e-12
    d_hi = 276*S12 - Plo[70]
    def thr(num, den, nmax=3000):
        for n in range(3, nmax+1):
            if Plo[n]*den > (4*(n-1)*den - num)*S12: return n
        return -1
    assert thr(d_lo+1, S12) == 71, "just above d_lo -> 71"
    assert thr(d_lo-1, S12) == 72, "just below d_lo -> 72"
    assert thr(d_hi, S12) == 71, "at d_hi -> 71"
    assert thr(d_hi+1, S12) == 70, "just above d_hi -> 70"
    assert thr(0, 1) == 72, "d=0 -> 72 (K2538)"
    assert thr(293, 500) == 72, "d=0.586 -> 72"
    assert thr(3, 1) == 70, "d=3 -> 70"
    assert abs(d_lo/S12 - 0.636987610809) < 1e-12
    assert abs(d_hi/S12 - 2.467939505654) < 1e-12
    return {"n0": 71, "margin": f"{margin:.12f}", "honesty": f"{honesty:.12f}",
            "n1_bn": 73, "margin73": f"{margin73:.12f}", "honesty73": f"{hon73:.12f}",
            "range": "[71,2000] dual 1e-12/1e-18 all pass", "tailRatio": f"{ratio:.9f}",
            "sensitivity": f"d in ({d_lo/S12:.12f}, {d_hi/S12:.12f}] -> 71 (kit: (0.637, 2.468))",
            "erratumDisplay": "kit 'P_hi(72)=285.193964284036' is the P_lo(72) string; "
                              "correct P_hi(72)=285.193964284108; kit honesty 1.634467088441 "
                              "matches the correct P_hi (display-only erratum, claim unaffected)"}
check("K39-2-THRESH", k392)

# ============ K39-3 K_P^{(5)} table + cap direction ============
def k393():
    spots = {140:111, 664:312, 1000:411, 10000:1902, 71:70, 72:71, 68:68, 67:68, 17:26, 133:107, 132:107}
    for n, v in spots.items():
        assert KP5(n) == v, (n, KP5(n), v)
    # KP4 cross values used in the corollary (note: "K_P^{(5)}(72) = 71 < 72"
    # compares against n=72, not K_P^{(4)}(72); KP4(72) = 71 = KP5(72))
    for n, v in {71:71, 72:71, 68:69, 17:27, 140:111, 664:312, 1000:411, 10000:1902, 133:107}.items():
        assert KP4(n) == v, ("kp4", n, KP4(n), v)
    # KP5 <= KP4 on [17,10000]
    viol = [n for n in range(17, 10001) if KP5(n) > KP4(n)]
    assert not viol, viol[:5]
    # chain domain: KP5(n) <= n iff n >= 68 (check 67 fails, [68,5000] all pass)
    assert KP5(67) == 68 and KP5(67) > 67
    viol2 = [n for n in range(68, 5001) if KP5(n) > n]
    assert not viol2, viol2[:5]
    # cap-direction scan: kit (P_hi) vs certified (P_lo) on [3,10000]
    diffs = []
    for n in range(3, 10001):
        a, c = KP5(n), KP5L(n)
        if a != c: diffs.append((n, a, c))
    # n=2 record (outside the m>=5 corollary domain; maxCircle(2)=4 is the
    # 4-corner circle, which the chop cap does not bound)
    n2 = (KP5(2), KP5L(2))
    # small-n census compatibility [3,16]: maxCircle(n) <= cap, both conventions
    censusMaxM = {3:4,4:8,5:8,6:8,7:8,8:12,9:12,10:12,11:12,12:16,13:16,14:16,15:16,16:16}
    badK = [n for n, mm in censusMaxM.items() if mm > KP5(n)]
    badL = [n for n, mm in censusMaxM.items() if mm > KP5L(n)]
    assert not badK and not badL, (badK, badL)
    return {"spots": "11/11 exact", "kp5_le_kp4": "[17,10000] all",
            "chainDomain": "KP5(n)<=n for n in [68,5000]; KP5(67)=68>67",
            "capDirectionDiffs": {"count": len(diffs), "first20": diffs[:20]},
            "n2_record": {"KP5_kit(2)": n2[0], "KP5_lo(2)": n2[1],
                          "note": "outside m>=5 domain; maxCircle(2)=4 is the 4-corner circle"},
            "censusCompat": "[3,16] maxM <= cap under BOTH conventions"}
check("K39-3-KP5", k393)

# ============ K39-4 S x CHOP ============
def k394():
    assert dec(Slo[108]) == "427.882740169456", dec(Slo[108])
    assert Slo[108]*204 > (816*107 - 239)*S12
    margin = (Slo[108]*204 - (816*107-239)*S12)/204/S12
    assert abs(margin - 1.054308796907) < 5e-13, margin
    assert dec(Shi[107]) == "422.051788274718", dec(Shi[107])
    assert Shi[107]*204 <= (816*106 - 239)*S12
    honesty = ((816*106-239)*S12 - Shi[107]*204)/204/S12
    assert abs(honesty - 0.776643097831) < 5e-13, honesty
    t = next((n for n in range(3, 2001) if Slo[n]*204 > (816*(n-1)-239)*S12), -1)
    assert t == 108, t
    # crosses (K2538 S x SQUARE 109, S x Barbier 135)
    t4 = next((n for n in range(3, 2001) if Slo[n] > 4*(n-1)*S12), -1)
    assert t4 == 109, t4
    tB = next((n for n in range(3, 2001) if Slo[n]*46104 > 204835*(n-1)*S12), -1)
    assert tB == 135, tB
    return {"sChop": 108, "margin": f"{margin:.12f}", "honesty": f"{honesty:.12f}",
            "cross": {"sSquare": 109, "sBarbier": 135}}
check("K39-4-S-CHOP", k394)

# ============ K39-5 LB'''' decision row + up-set ============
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
def k395():
    # decision row N_12 = 133 (all-integer arithmetic)
    assert KP5(133) == 107 and KP5(132) == 107
    r11 = Lmax(11)*130 + (C3(11)-Lmax(11))*(KP5(133)-3)
    assert r11 == 17628 and r11 < 133*133 - 11
    r12 = Lmax(12)*130 + (C3(12)-Lmax(12))*(KP5(133)-3)
    assert r12 == 23452 and r12 >= 133*133 - 12
    r11b = Lmax(11)*129 + (C3(11)-Lmax(11))*(KP5(132)-3)
    assert r11b == 17610 and r11b >= 132*132 - 11
    # LB'''' up-set 37 rows: K2538 table with 4 rows improved
    pubNew = {12:133,13:167,14:204,15:246,16:292,17:342,18:396,19:455,20:518,
              21:587,22:658,23:736,24:817,25:906,26:998,27:1095,28:1197,29:1305,
              30:1414,31:1531,32:1654,33:1781,34:1913,35:2051,36:2193,37:2342,
              38:2495,39:2654,40:2819,41:2990,42:3165,43:3346,44:3533,45:3726,
              46:3923,47:4127,48:4338}
    # LINEAR scan (LB'''' is NOT monotone in n; binary search over n invalid)
    def scan(kpfn, k):
        for n in range(17, 10001):
            if max(LBp(n), LBcap(n, kpfn(n))) >= k: return n
        return -1
    for k, v in pubNew.items():
        assert scan(KP5, k) == v, (k, scan(KP5, k), v)
    # convention robustness: identical table under the certified P_lo cap
    mism = [k for k, v in pubNew.items() if scan(KP5L, k) != v]
    assert not mism, mism
    # LB'''' >= LB''' on [68,10000]
    for n in range(68, 10001):
        assert max(LBp(n), LBcap(n, KP5(n))) >= max(LBp(n), LBcap(n, KP4(n))), n
    # asymptotic constant at n=10000 (KP5(10000)=KP4(10000)=1902)
    assert KP5(10000) == 1902
    a = LBcap(10000, KP5(10000))/(10000**(4/9))
    assert f"{a:.4f}" == "1.1343", a
    return {"decision": {"KP5_133": 107, "R4_133_11": 17628, "R4_133_12": 23452,
                          "R4_132_11": 17610},
            "upset": "37/37 exact (linear scan, 4 improved rows 22/24/27/28)",
            "conventionRobust": "identical 37 rows under certified P_lo cap",
            "lb4_ge_lb3": "[68,10000]", "asymp10000": f"{a:.4f}"}
check("K39-5-LB4-UPSET", k395)

# ============ K39-6 census structure n=3..12 ============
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

def k396():
    pubCounts = {3:34,4:223,5:997,6:3402,7:9141,8:21665,9:46390,10:90874,11:167539,12:293443}
    pubMaxM = {3:4,4:8,5:8,6:8,7:8,8:12,9:12,10:12,11:12,12:16}
    total = 0; nonCorner = 0; chopViol = 0; m5 = 0; m5cornerViol = 0
    fourCorner = 0; threePlus = 0; fourCornerBad = []
    tightExact = 0
    perN = {}; maxM = {}
    for n in range(3, 13):
        pts = [(x, y) for x in range(n) for y in range(n)]
        q = [x*x+y*y for (x, y) in pts]
        N = len(pts)
        cornerIdx = set()
        for (x, y) in ((0,0),(0,n-1),(n-1,0),(n-1,n-1)):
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
        perN[n] = len(circles); total += len(circles)
        mx = 0
        for ck, idxs in circles.items():
            m = len(idxs)
            Dd, Ed, Fd, det = ck
            cx = -Dd/(2.0*det); cy = -Ed/(2.0*det)
            ring = sorted(idxs, key=lambda t: atan2(pts[t][1]-cy, pts[t][0]-cx))
            # convexity self-check
            sign = 0; ok = True
            for r in range(m):
                p = pts[ring[r]]; q1_ = pts[ring[(r+1) % m]]; q2_ = pts[ring[(r+2) % m]]
                cr = (q1_[0]-p[0])*(q2_[1]-q1_[1]) - (q1_[1]-p[1])*(q2_[0]-q1_[0])
                if cr == 0: ok = False; break
                sg = 1 if cr > 0 else -1
                if sign == 0: sign = sg
                elif sg != sign: ok = False; break
            assert ok, ("convexity", n, ck)
            dirs = set(); lemmaV = True
            s18v = 0
            for r in range(m):
                p = pts[ring[r]]; qq = pts[ring[(r+1) % m]]
                dx = qq[0]-p[0]; dy = qq[1]-p[1]
                g = gcd(abs(dx), abs(dy))
                dk = (dx//g, dy//g)
                if dk in dirs: lemmaV = False; break
                dirs.add(dk)
                s18v += flo18(dx*dx + dy*dy)
            assert lemmaV, ("lemmaV", n, ck)
            if m > mx: mx = m
            nC = len(cornerIdx & idxs)
            if nC >= 3:
                threePlus += 1
                if nC == 4 and m == 4 and idxs == cornerIdx:
                    fourCorner += 1
                    if s18v == 4*(n-1)*S18: tightExact += 1
                    else: fourCornerBad.append((n, "perim", s18v))
                else:
                    fourCornerBad.append((n, "shape", nC, m, sorted(idxs)))
            else:
                nonCorner += 1
                if s18v*204 > (816*(n-1)-239)*S18: chopViol += 1
            if m >= 5:
                m5 += 1
                if nC > 2: m5cornerViol += 1
        maxM[n] = mx
    assert total == 633708, total
    assert maxM == pubMaxM, maxM
    assert fourCorner == 10 and threePlus == 10, (fourCorner, threePlus)
    assert not fourCornerBad, fourCornerBad[:3]
    assert tightExact == 10, tightExact
    assert nonCorner == 633698, nonCorner
    assert chopViol == 0, chopViol
    assert m5 == 7966, m5
    assert m5cornerViol == 0, m5cornerViol
    return {"perN": perN, "maxM": maxM, "total": total,
            "fourCornerCircles": fourCorner, "allExactPerim": tightExact == 10,
            "threePlusCircles": threePlus, "nonFourCorner": nonCorner,
            "chopViolations": chopViol, "m5Circles": m5, "m5CornerViol": m5cornerViol}
check("K39-6-CENSUS-STRUCT", k396)

out = {"meta": {"impl": "kp5_chop_xr_1815z.py (third party, no kit code shared)",
                "target": "K2539 circle-square-corner-chop-1815z-20261216"},
       "allPass": all(r["pass"] for r in RES), "checks": RES}
print(json.dumps(out, indent=1))
sys.exit(0 if out["allPass"] else 1)
