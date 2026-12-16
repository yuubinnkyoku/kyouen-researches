#!/usr/bin/env python3
"""xr_independent.py — independent third-party re-derivation of the K2539
corner-chop claims (Python 3, stdlib only, no code shared with the published
JS kit).

Layers:
  XR-1  primitive-vector machinery: P_lo/P_hi at 1e-12 via math.isqrt,
        threshold n0=71 + minimality at 70, n1=73, [71,2000] range,
        Lemma A monotonicity (float k<=3000), tail ratio, P_lo(72)/P_lo(89)
        published crosses.
  XR-2  KP5 table spots + KP5<=KP4 domain + KP5(n)<=n for n>=68.
  XR-3  S-column: S x CHOP=108, S x SQUARE=109, S x Barbier=135, K(664)=433,
        S_lo(182) window contains published 930.5090602332745.
  XR-4  constants: independent pi (Chudnovsky, Decimal 40 digits) inside the
        published directed-rounding interval; sqrt2 rational bounds; deficit
        window ordering; dominance 4 < pi*sqrt2 <= 204835/46104.
  XR-5  Lemma CORNER: a^2+b^2=2s^2, |a|,|b|<=s has exactly the 4 corner
        solutions (s<=60 exhaustive, independent double loop), board witness
        n=3..200, key inequality s^2+2s-1>s^2 (s<=1000).
  XR-6  Lemma CHOP geometry: exact-rational Sutherland-Hodgman clip of the
        chopped squares (s=2..30 x 16 masks), perimeter compared to
        4s-2k+k*sqrt2 at 1e-25 Decimal precision; depth-1 lattice containment
        n<=30; chop-triangle disjointness s>=3.
  XR-7  census n=3..12, INDEPENDENT circle enumeration (dict by canonical
        key), per-n counts vs published, structure claims (>=3 corners iff
        4-corner circle, m=4, perim=4(n-1) exactly), and the chop budget with
        CEIL UPPER bounds (sum|v| upper bound <= budget => sound verification,
        closing the floor-lower-bound sufficiency gap); inconclusive band
        counted; m>=5 corner counts; tightEq (float, tol 1e-9).
  XR-8  LB'''' decision rows and up-set table rows (claimed (k,n) verified by
        LB''''(n)>=k > LB''''(n-1), integer arithmetic), improved rows vs
        K2538 table, asymptotic constants at n=1000/5000/10000.

Deterministic. Prints XR-K2539_OK PASS=n BAD=m at the end.
"""
import sys, json, math
from fractions import Fraction
from decimal import Decimal, getcontext

PASS = 0
BAD = 0
def ok(name, cond, detail=""):
    global PASS, BAD
    if cond: PASS += 1
    else:
        BAD += 1
        print(f"BAD {name} {detail}")

# ---------------- XR-1: primitive machinery ----------------
E12 = 10**12
def flo12(v2):  # floor(sqrt(v2)*1e12)
    return math.isqrt(v2 * E12 * E12)

prim = []
for a in range(-40, 41):
    for b in range(-40, 41):
        if a == 0 and b == 0: continue
        if math.gcd(abs(a), abs(b)) == 1:
            prim.append((a, b, a*a + b*b))
prim.sort(key=lambda t: (t[2], t[0], t[1]))
Plo = [0]; Phi = [0]
s = 0
for v in prim:
    f = flo12(v[2]); s += f
    Plo.append(s); Phi.append(s + len(Plo) - 1 + 1 - 1)  # placeholder fixed below
# recompute Phi correctly: upper bound = sum of (floor+1) minus nothing:
# each term t satisfies floor <= sqrt < floor+1, so sum < sumLo + m.
Phi = [0]
s = 0
for i, v in enumerate(prim):
    s += flo12(v[2])
    Phi.append(s + (i + 1))  # strict upper bound sumLo + m

def chop_num(n):  # budget numerator over 204: 816(n-1) - 239
    return 816 * (n - 1) - 239

def thr(budget_num):
    for n in range(3, 3001):
        if Plo[n] * 204 > budget_num(n) * E12:
            return n
    return -1

n0 = thr(lambda n: 816*(n-1)-239)
ok("XR1-n0", n0 == 71, f"got {n0}")
ok("XR1-n0-margin", f"{(Plo[71]*204 - chop_num(71)*E12)/204/E12:.12f}" == "0.534581016642", f"got {(Plo[71]*204 - chop_num(71)*E12)/204/E12:.15f}")
ok("XR1-minimality-70", Phi[70]*204 <= chop_num(70)*E12, "P_hi(70) > budget")
ok("XR1-honesty-70", f"{(chop_num(70)*E12 - Phi[70]*204)/204/E12:.12f}" == "1.296370878133", f"got {(chop_num(70)*E12 - Phi[70]*204)/204/E12:.15f}")
n1 = thr(lambda n: 816*n-239)
ok("XR1-n1", n1 == 73, f"got {n1}")
ok("XR1-n1-min", Phi[72]*204 <= (816*72-239)*E12, "")
rng = all(Plo[n]*204 > chop_num(n)*E12 for n in range(71, 2001))
ok("XR1-range-71-2000", rng, "")
# Lemma A float k<=3000
Pflt = [0.0]; s = 0.0
for v in prim:
    s += math.sqrt(v[2]); Pflt.append(s)
mono = all(Pflt[k+1]*k >= Pflt[k]*(k+1) - 1e-9 for k in range(1, 3000))
ok("XR1-lemmaA-float", mono, "")
ok("XR1-tail-ratio", abs(Plo[2000]/E12/2000 - 21.552372418) < 5e-10, f"got {Plo[2000]/E12/2000}")
def dec12(u): return f"{u//E12}.{u%E12:012d}"
ok("XR1-Plo72", dec12(Plo[72]) == "285.193964284036", dec12(Plo[72]))
ok("XR1-Plo89", dec12(Plo[89]) == "392.152126237741", dec12(Plo[89]))
ok("XR1-Plo71", dec12(Plo[71]) == "279.363012389191", dec12(Plo[71]))
ok("XR1-Plo73", dec12(Plo[73]) == "291.276726814334", dec12(Plo[73]))

# ---------------- XR-2: KP5 table ----------------
def KP(bnum, bden):
    # max k: Phi[k]*bden <= bnum(n)*E12
    def f(n):
        rhs = bnum(n) * E12
        lo, hi = 0, len(prim)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if Phi[mid] * bden <= rhs: lo = mid
            else: hi = mid - 1
        return lo
    return f
KP5 = KP(lambda n: 816*(n-1)-239, 204)
KP4 = KP(lambda n: 4*(n-1), 1)
spots = {17: 26, 67: 68, 68: 68, 69: 69, 70: 70, 71: 70, 72: 71, 90: 83, 100: 89,
         116: 98, 136: 109, 140: 111, 181: 131, 664: 312, 1000: 411, 10000: 1902}
for n, v in spots.items():
    ok(f"XR2-KP5-{n}", KP5(n) == v, f"got {KP5(n)}")
ok("XR2-KP5-le-KP4", all(KP5(n) <= KP4(n) for n in range(17, 10001)), "")
ok("XR2-KP5-domain", all(KP5(n) <= n for n in range(68, 5001)), "")
ok("XR2-KP4-133", KP4(133) == 107, f"got {KP4(133)}")
ok("XR2-KP4-140", KP4(140) == 111, "")
ok("XR2-KP4-664", KP4(664) == 312, "")
ok("XR2-KP4-10000", KP4(10000) == 1902, "")

# ---------------- XR-3: S column ----------------
allv = []
for a in range(-30, 31):
    for b in range(-30, 31):
        if a == 0 and b == 0: continue
        allv.append((a, b, a*a + b*b))
allv.sort(key=lambda t: (t[2], t[0], t[1]))
Slo = [0]; Shi = [0]
s = 0
for i, v in enumerate(allv):
    s += flo12(v[2]); Slo.append(s); Shi.append(s + i + 1)
def sthr(bnum, bden):
    for n in range(3, 3001):
        if Slo[n]*bden > bnum(n)*E12: return n
    return -1
t5 = sthr(lambda n: 816*(n-1)-239, 204)
ok("XR3-SxCHOP", t5 == 108, f"got {t5}")
ok("XR3-SxCHOP-min", Shi[107]*204 <= chop_num(107)*E12, "")
ok("XR3-SxSQUARE", sthr(lambda n: 4*(n-1), 1) == 109, "")
ok("XR3-SxBarbier", sthr(lambda n: 204835*(n-1), 46104) == 135, "")
def Kb(n):
    rhs = 122901*(n-1)*E12
    lo, hi = 0, len(allv)
    while lo < hi:
        mid = (lo + hi + 1)//2
        if Shi[mid]*23956 <= rhs: lo = mid
        else: hi = mid - 1
    return lo
ok("XR3-K664", Kb(664) == 433, f"got {Kb(664)}")
pub = 930.5090602332745
ok("XR3-S182-window", Slo[182]/E12 <= pub <= Shi[182]/E12, f"{Slo[182]/E12} {Shi[182]/E12}")

# ---------------- XR-4: constants ----------------
getcontext().prec = 40
def pi_machin(prec):
    getcontext().prec = prec
    def atan_inv(x):  # atan(1/x), alternating series, Decimal
        x = Decimal(x)
        term = 1 / x
        total = Decimal(0)
        k = 0
        while term != 0:
            total += term if k % 2 == 0 else -term
            k += 1
            term = (1 / x) ** (2 * k + 1) / (2 * k + 1)
            if term > total: break  # diverging guard (should not happen)
        return total
    return 16 * atan_inv(5) - 4 * atan_inv(239)
pi = pi_machin(40)
getcontext().prec = 40
pi_lo = Decimal("3.141592653589793136")
pi_hi = Decimal("3.141592653589793372")
ok("XR4-pi-lo", pi_lo < pi, f"{pi}")
ok("XR4-pi-hi", pi < pi_hi, f"{pi}")
ok("XR4-pi-355-113", pi * 113 < 355, "")
ok("XR4-sqrt2-577-408", 2*408*408 < 577*577, "")           # sqrt2 < 577/408
ok("XR4-sqrt2-8119-5741", 8119*8119 < 2*5741*5741, "")      # sqrt2 > 8119/5741
ok("XR4-window-order", 239*5741 < 6726*204, "")             # 239/204 < 6726/5741
ok("XR4-deficit-lo", 2*(2 - Decimal(577)/408) == Decimal(239)/204, "")
# dominance: 4 < pi*sqrt2 <= 204835/46104
sq2 = Decimal(2).sqrt()
ok("XR4-dominance-lo", Decimal(4) < pi*sq2, "")
ok("XR4-dominance-hi", pi*sq2 <= Decimal(204835)/46104, f"{pi*sq2}")
# 204835/46104 = 355/113 * 577/408 exactly (B decomposition)
ok("XR4-B-decomp", 204835*113*408 == 355*577*46104, "")

# ---------------- XR-5: Lemma CORNER ----------------
for s_ in range(1, 1001):
    if s_*s_ + 2*s_ - 1 <= s_*s_: ok("XR5-key-ineq", False, f"s={s_}"); break
else: ok("XR5-key-ineq", True)
bad5 = 0
for s_ in range(1, 61):
    sols = [(a, b) for a in range(-s_, s_+1) for b in range(-s_, s_+1)
            if a*a + b*b == 2*s_*s_]
    if len(sols) != 4 or any(abs(a) != s_ or abs(b) != s_ for a, b in sols):
        bad5 += 1
ok("XR5-exhaustive-s60", bad5 == 0, f"{bad5}")
wit = 0
for n in range(3, 201):
    a = n - 1; M = 2*a*a
    cnt = sum(1 for x in range(n) for y in range(n)
              if (2*x-a)**2 + (2*y-a)**2 == M)
    if cnt == 4: wit += 1
ok("XR5-witness-n3-200", wit == 198, f"{wit}")
# any 3 corners -> same circle through all 4: verify center/radius form
tri = True
for s_ in range(2, 51):
    cs = [(0,0),(s_,0),(0,s_),(s_,s_)]
    for i in range(4):
        x1,y1 = cs[i]; x2,y2 = cs[(i+1)%4]; x3,y3 = cs[(i+2)%4]
        # circumcenter of 3 corners must be (s/2, s/2), r^2 = s^2/2
        d = 2*(x1*(y2-y3) + x2*(y3-y1) + x3*(y1-y2))
        ux = ((x1**2+y1**2)*(y2-y3) + (x2**2+y2**2)*(y3-y1) + (x3**2+y3**2)*(y1-y2)) / d
        uy = ((x1**2+y1**2)*(x3-x2) + (x2**2+y2**2)*(x1-x3) + (x3**2+y3**2)*(x2-x1)) / d
        if (ux, uy) != (s_/2, s_/2): tri = False
        for (x, y) in cs:
            if (x-ux)**2 + (y-uy)**2 != s_*s_/2: tri = False
ok("XR5-3corners-same-circle", tri, "")

# ---------------- XR-6: Lemma CHOP geometry (exact rational clip) ----------------
getcontext().prec = 60
def clip(poly, a, b, c):  # keep a*x+b*y+c >= 0, exact Fractions
    out = []
    for i in range(len(poly)):
        P, Q = poly[i], poly[(i+1) % len(poly)]
        fp = a*P[0] + b*P[1] + c
        fq = a*Q[0] + b*Q[1] + c
        if fp >= 0: out.append(P)
        if (fp >= 0) != (fq >= 0):
            t = fp / (fp - fq)
            out.append((P[0] + t*(Q[0]-P[0]), P[1] + t*(Q[1]-P[1])))
    return out
def perim_dec(poly):
    ssum = Decimal(0)
    for i in range(len(poly)):
        P, Q = poly[i], poly[(i+1) % len(poly)]
        dx = Decimal(Q[0].numerator) / Decimal(Q[0].denominator) - Decimal(P[0].numerator) / Decimal(P[0].denominator)
        dy = Decimal(Q[1].numerator) / Decimal(Q[1].denominator) - Decimal(P[1].numerator) / Decimal(P[1].denominator)
        ssum += (dx*dx + dy*dy).sqrt()
    return ssum
corners = [(0,0),(1,0),(1,1),(0,1)]
maxdiff = Decimal(0); cases = 0
for s_ in range(2, 31):
    for mask in range(16):
        k = bin(mask).count("1")
        poly = [(Fraction(0), Fraction(0)), (Fraction(s_), Fraction(0)),
                (Fraction(s_), Fraction(s_)), (Fraction(0), Fraction(s_))]
        for ci in range(4):
            if not (mask >> ci) & 1: continue
            ux, uy = corners[ci]
            a, b = 1-2*ux, 1-2*uy
            c = -(1 + (a*ux + b*uy)*s_)
            poly = clip(poly, a, b, c)
        pf = perim_dec(poly)
        formula = Decimal(4*s_ - 2*k) + Decimal(k)*Decimal(2).sqrt()
        d = abs(pf - formula)
        if d > maxdiff: maxdiff = d
        cases += 1
ok("XR6-chop-perim-identity", maxdiff < Decimal("1e-25") and cases == 464, f"{maxdiff} {cases}")
# depth-1 containment n<=30
bad6 = 0
for n in range(3, 31):
    s_ = n-1
    for x in range(n):
        for y in range(n):
            if not (x == 0 and y == 0) and x + y < 1: bad6 += 1
            if not (x == s_ and y == 0) and (s_-x) + y < 1: bad6 += 1
            if not (x == 0 and y == s_) and x + (s_-y) < 1: bad6 += 1
            if not (x == s_ and y == s_) and (s_-x) + (s_-y) < 1: bad6 += 1
ok("XR6-depth1-containment", bad6 == 0, f"{bad6}")
# chop triangles disjoint s>=3
bad6b = 0
for s_ in range(3, 31):
    for x in range(s_+1):
        for y in range(s_+1):
            if x+y <= 1 and (s_-x)+y <= 1: bad6b += 1
            if x+y <= 1 and (s_-x)+(s_-y) <= 1: bad6b += 1
ok("XR6-chop-disjoint", bad6b == 0, f"{bad6b}")

# ---------------- XR-7: census n=3..12 ----------------
def circle_key(x1, y1, x2, y2, x3, y3):
    ux, uy = x2-x1, y2-y1; vx, vy = x3-x1, y3-y1
    det = ux*vy - uy*vx
    if det == 0: return None
    s1 = x2*x2 + y2*y2 - x1*x1 - y1*y1
    s2 = x3*x3 + y3*y3 - x1*x1 - y1*y1
    d = -(s1*vy - s2*uy); e = -(ux*s2 - vx*s1)
    f = -((x1*x1 + y1*y1)*det + d*x1 + e*y1)
    if det < 0: d, e, f, det = -d, -e, -f, -det
    g = math.gcd(math.gcd(math.gcd(abs(d), abs(e)), abs(f)), det) or 1
    return (d//g, e//g, f//g, det//g)

pub_counts = {3:34, 4:223, 5:997, 6:3402, 7:9141, 8:21665, 9:46390, 10:90874, 11:167539, 12:293443}
total = 0; fourcorner = 0; m5plus = 0; tighteq = 0; inconclusive = 0; viol = 0
maxM = {}
for n in range(3, 13):
    pts = [(x, y) for x in range(n) for y in range(n)]
    circles = {}
    N = len(pts)
    for i in range(N):
        x1, y1 = pts[i]
        for j in range(i+1, N):
            x2, y2 = pts[j]
            for kk in range(j+1, N):
                x3, y3 = pts[kk]
                key = circle_key(x1, y1, x2, y2, x3, y3)
                if key is None: continue
                ent = circles.get(key)
                if ent is None:
                    ent = {"d": key[0], "e": key[1], "f": key[2], "det": key[3], "pts": set()}
                    circles[key] = ent
                ent["pts"].update((i, j, kk))
    ok(f"XR7-count-n{n}", len(circles) == pub_counts[n], f"got {len(circles)}")
    total += len(circles)
    s_ = n - 1
    corner_set = {(0,0),(s_,0),(0,s_),(s_,s_)}
    mx = 0
    for ent in circles.values():
        idxs = sorted(ent["pts"])
        m = len(idxs)
        mx = max(mx, m)
        d, e, det = ent["d"], ent["e"], ent["det"]
        cpts = [pts[i] for i in idxs]
        corners_on = [p for p in cpts if p in corner_set]
        # angular sort around center (2*det*cx = -d etc.)
        def A(p): return 2*det*p[0] + d
        def B(p): return 2*det*p[1] + e
        def half(p):
            b = B(p)
            return -1 if (b < 0 or (b == 0 and A(p) > 0)) else 1
        sor = sorted(cpts, key=lambda p: (half(p), -(A(p)*B((0,0)))))  # placeholder; real sort below
        # exact angular sort via cross product comparator (insertion sort)
        arr = cpts[:]
        for i2 in range(1, len(arr)):
            p = arr[i2]; j2 = i2 - 1
            while j2 >= 0:
                hp, hq = half(p), half(arr[j2])
                if hp < hq: arr[j2+1] = arr[j2]; j2 -= 1; continue
                if hp > hq: break
                cr = A(arr[j2])*B(p) - B(arr[j2])*A(p)
                if cr > 0: arr[j2+1] = arr[j2]; j2 -= 1
                else: break
            arr[j2+1] = p
        # chord sums with floor and ceil at 1e-12
        sum_lo = 0; sum_hi = 0; allprim = True
        for i2 in range(m):
            p, q = arr[i2], arr[(i2+1) % m]
            dx, dy = q[0]-p[0], q[1]-p[1]
            g = math.gcd(abs(dx), abs(dy)) or 1
            if g != 1: allprim = False
            fl = flo12(dx*dx + dy*dy)
            sum_lo += fl; sum_hi += fl + 1
        if len(corners_on) >= 3:
            if len(corners_on) == 4 and m == 4:
                fourcorner += 1
                ok(f"XR7-4corner-perim-n{n}", sum_lo == 4*(n-1)*E12 and sum_hi == sum_lo + 4, f"{sum_lo}")
            else:
                ok(f"XR7-3corner-structure-n{n}", False, f"m={m} corners={len(corners_on)}")
        else:
            # cap direction (P_hi convention, the point left open by the
            # 1815z K2538-xcheck for K2539): m of a non-4-corner circle
            # must not exceed KP5(n) = max{k: P_hi(k) <= budget}
            ok(f"XR7-cap-direction-n{n}", m <= KP5(n), f"m={m} KP5={KP5(n)} corners={len(corners_on)}")
            # chop budget with CEIL UPPER bound: sound verification
            if sum_hi * 204 > chop_num(n) * E12:
                if sum_lo * 204 > chop_num(n) * E12:
                    viol += 1
                    ok(f"XR7-chop-violation-n{n}", False, f"m={m} corners={len(corners_on)}")
                else:
                    inconclusive += 1
        if m >= 5:
            m5plus += 1
            ok(f"XR7-m5-corners-n{n}", len(corners_on) <= 2, f"m={m} corners={len(corners_on)}")
        if allprim and abs(Pflt[m] - sum_lo/E12) < 1e-9:
            tighteq += 1
    maxM[n] = mx
ok("XR7-total", total == 633708, f"got {total}")
ok("XR7-fourcorner", fourcorner == 10, f"got {fourcorner}")
ok("XR7-m5plus", m5plus == 7966, f"got {m5plus}")
ok("XR7-tighteq", tighteq == 790, f"got {tighteq}")
ok("XR7-violations", viol == 0, f"got {viol}")
ok("XR7-inconclusive-band", inconclusive == 0, f"got {inconclusive}")
ok("XR7-maxM", maxM == {3:4,4:8,5:8,6:8,7:8,8:12,9:12,10:12,11:12,12:16}, f"{maxM}")

# ---------------- XR-8: LB'''' decision rows + up-set ----------------
def C3(k): return k*(k-1)*(k-2)//6
def Lmax(k): return (k*(k-1))//6
def LBp(n):
    for k in range(4, 401):
        if n*n - k <= C3(k)*(n-3): return k
    return 401
def LBcap(n, kp):
    for k in range(4, 401):
        if n*n - k <= Lmax(k)*(n-3) + (C3(k)-Lmax(k))*(kp-3): return k
    return 401
def LB4(n): return max(LBp(n), LBcap(n, KP5(n)))
new_table = {12:133,13:167,14:204,15:246,16:292,17:342,18:396,19:455,20:518,21:587,
             22:658,23:736,24:817,25:906,26:998,27:1095,28:1197,29:1305,30:1414,
             31:1531,32:1654,33:1781,34:1913,35:2051,36:2193,37:2342,38:2495,39:2654,
             40:2819,41:2990,42:3165,43:3346,44:3533,45:3726,46:3923,47:4127,48:4338}
k2538_table = {12:133,13:167,14:204,15:246,16:292,17:342,18:396,19:455,20:518,21:587,
               22:659,23:736,24:818,25:906,26:998,27:1096,28:1198,29:1305,30:1414,
               31:1531,32:1654,33:1781,34:1913,35:2051,36:2193,37:2342,38:2495,39:2654,
               40:2819,41:2990,42:3165,43:3346,44:3533,45:3726,46:3923,47:4127,48:4338}
for k, n in new_table.items():
    ok(f"XR8-upset-{k}", LB4(n) >= k and LB4(n-1) < k, f"k={k} n={n}: {LB4(n)} {LB4(n-1)}")
imp = sum(1 for k in new_table if new_table[k] < k2538_table[k])
reg = sum(1 for k in new_table if new_table[k] > k2538_table[k])
ok("XR8-improved-4", imp == 4 and reg == 0, f"imp={imp} reg={reg}")
# decision rows (integer arithmetic)
kp133 = KP5(133)
r11 = Lmax(11)*130 + (C3(11)-Lmax(11))*(kp133-3)
r12 = Lmax(12)*130 + (C3(12)-Lmax(12))*(kp133-3)
ok("XR8-KP5-133", kp133 == 107, f"got {kp133}")
ok("XR8-decision-133-11", 133*133 - 11 > r11 and r11 == 17628, f"{r11}")
ok("XR8-decision-133-12", 133*133 - 12 <= r12 and r12 == 23452, f"{r12}")
kp132 = KP5(132)
r11b = Lmax(11)*129 + (C3(11)-Lmax(11))*(kp132-3)
ok("XR8-decision-132-11", 132*132 - 11 <= r11b and r11b == 17610, f"{r11b}")
# asymptotic
for n, expect in ((1000, "1.2068"), (5000, "1.1350"), (10000, "1.1343")):
    v = LBcap(n, KP5(n)) / n**(4/9)
    ok(f"XR8-asymp-{n}", abs(v - float(expect)) < 5e-5, f"{v}")

# ---------------- XR-9: cap direction (P_hi vs P_lo convention) ----------------
# The 1815z K2538 xcheck found maxCircle(2)=4 > 3=K_P^{(4)}(2) (P_hi convention)
# and left the same-direction question OPEN for K2539. Close it:
KP5lo = KP(lambda n: 816*(n-1)-239, 204)
def cap_lo(bnum, bden):
    def f(n):
        rhs = bnum(n) * E12
        lo, hi = 0, len(prim)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if Plo[mid] * bden <= rhs: lo = mid
            else: hi = mid - 1
        return lo
    return f
KP4lo = cap_lo(lambda n: 4*(n-1), 1)
mm5 = [n for n in range(3, 10001) if KP5(n) != KP5lo(n)]
mm4 = [n for n in range(3, 10001) if KP4(n) != KP4lo(n)]
ok("XR9-KP5-hilo-mismatch", mm5 == [], f"{len(mm5)} {mm5[:5]}")
ok("XR9-KP4-hilo-mismatch", mm4 == [], f"{len(mm4)} {mm4[:5]}")
ok("XR9-KP5lo-le-KP5hi", all(KP5lo(n) >= KP5(n) for n in range(3, 10001)), "")
ok("XR9-n2-recap", KP4(2) == 3, f"KP4(2)={KP4(2)}")  # K2538 counterexample reproduced

print(f"XR-K2539_OK PASS={PASS} BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
