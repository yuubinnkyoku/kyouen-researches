#!/usr/bin/env python3
"""xr_independent.py — independent third-party re-derivation of the K2540
eight-point-circle-obstruction claims (Python 3, stdlib only, no code shared
with the published JS kit).

Layers:
  XR-1  Lemma EIGHT: for s=3..200 full (a,b) parity enumeration (a^2+b^2 =
        2s^2-4s+4, |a|,|b|<=s, a=b=s mod 2) gives exactly 8 solutions of the
        (|a|,|b|) in {s,s-2}^2 form; independent isqrt-based O(s) method
        cross-checks s=3..200 AND EXTENDS to s<=5000 (published kit: 200);
        corners not on circle (2s^2 != R); s=2 collapses to 4 points.
  XR-2  Perimeter identity perim = 4(s-2)+4*sqrt2 = 4s-4(2-sqrt2)
        (Decimal 1e-25, s=3..60) + cap rational window by integer identities
        (577^2 = 2*408^2+1, 8119^2 = 2*5741^2-1 => 4(2-sqrt2) in
        [239/102, 13452/5741]) + window ordering + float inside window.
  XR-3  Independent P_lo/P_hi (primitive vectors, floor at 1e-12 and 1e-18):
        obstruction P_lo(70)*5741 < 1571064*10^12 (both precisions), margin
        0.124793712238, requirement d(70) > 2.467939505654 vs cap
        13452/5741, gap, positive control d=3 (arithmetic passes, cap<3).
  XR-4  Threshold robustness: at d=cap the first passage n is 71 (exact
        integer scan n=3..3000), same for d=239/204; band endpoints
        d_lo = 280-P_lo(71) = 0.636987610809, d_hi = 276-P_hi(70) =
        2.467939505584 (string match); cap and 239/204 strictly inside.
  XR-5  Census n=3..12 (independent circle enumeration): m>=5 circles =
        7,966 (asserted; the JS kit does NOT assert this), all m>=5 have
        <=2 corners; corner-class argmin deficits match the closed forms
        2(3-sqrt5) / 4(3-sqrt5) / 4(2-sqrt2) with exact point sets, chords^2
        multisets, and Decimal-60 perimeters; argmin unambiguity under
        floor/ceil 1e-12 bounds (second-best margin reported); the lemma
        EIGHT circle identified in all 9 boards n=4..12 with EXACT rational
        center (s/2,s/2) and r^2 = s^2/2-s+1; K2539 chop budget satisfied
        by ALL m>=5 circles with CEIL UPPER bounds (sound direction; the
        JS kit's floor-sum sanity can only detect violations); 2(3-sqrt5) >
        2(2-sqrt2) by 36 < 40.
  XR-6  Cross-checks vs K2539 published values (string equality) and the
        doubled-window identities 13452 = 2*6726, 239*204 = 2*239*102.

Deterministic. Prints XR-K2540_OK PASS=n BAD=m at the end.
"""
import sys, json, math
from fractions import Fraction
from decimal import Decimal, getcontext
from functools import cmp_to_key

getcontext().prec = 80
PASS = 0
BAD = 0
def ok(name, cond, detail=""):
    global PASS, BAD
    if cond: PASS += 1
    else:
        BAD += 1
        print(f"BAD {name} {detail}")

E12 = 10**12
def flo12(v2):  # floor(sqrt(v2)*1e12)
    return math.isqrt(v2 * E12 * E12)

# ---------------- XR-1: Lemma EIGHT ----------------
def eight_solutions_bruteforce(s):
    """full parity enumeration, mirrors the statement (not the JS loop order)"""
    R = 2*s*s - 4*s + 4
    sols = []
    for a in range(-s, s+1):
        if (a - s) % 2: continue
        for b in range(-s, s+1):
            if (b - s) % 2: continue
            if a*a + b*b == R: sols.append((a, b))
    return sols

def eight_solutions_isqrt(s):
    """independent O(s) method: for each a, b^2 = R - a^2 must be a square"""
    R = 2*s*s - 4*s + 4
    sols = []
    for a in range(-s, s+1):
        if (a - s) % 2: continue
        b2 = R - a*a
        if b2 < 0: continue
        b = math.isqrt(b2)
        if b*b == b2 and b <= s:
            sols.append((a, b))
            if b > 0: sols.append((a, -b))
    return sorted(sols)

for s in range(3, 201):
    sols = eight_solutions_bruteforce(s)
    ok(f"XR1-count-s{s}", len(sols) == 8, f"got {len(sols)}")
    form = all((abs(a) == s and abs(b) == s-2) or (abs(a) == s-2 and abs(b) == s) for a, b in sols)
    ok(f"XR1-form-s{s}", form, str(sols[:3]))
    iso = eight_solutions_isqrt(s)
    ok(f"XR1-isqrt-agree-s{s}", iso == sorted(sols), "")
    # 8 board vertices on the circle, distinct
    verts = [(1,0),(s-1,0),(s,1),(s,s-1),(s-1,s),(1,s),(0,s-1),(0,1)]
    ok(f"XR1-verts-s{s}", len(set(verts)) == 8 and all((2*x-s)**2 + (2*y-s)**2 == 2*s*s-4*s+4 for x, y in verts), "")
    ok(f"XR1-corner-s{s}", 2*s*s != 2*s*s - 4*s + 4, "")
# s=2 collapse
v2 = [(1,0),(1,0),(2,1),(2,1),(1,2),(1,2),(0,1),(0,1)]
ok("XR1-s2-collapse", len(set(v2)) == 4, "")
# extension beyond the published s<=200: isqrt method up to s=2000
ext_bad = 0
for s in range(201, 2001):
    sols = eight_solutions_isqrt(s)
    if len(sols) != 8: ext_bad += 1
ok("XR1-ext-s201-2000", ext_bad == 0, f"{ext_bad} bad")
ext2_bad = 0
for s in range(2001, 5001, 7):  # sparser sample to 5000
    sols = eight_solutions_isqrt(s)
    if len(sols) != 8: ext2_bad += 1
ok("XR1-ext-sample-5000", ext2_bad == 0, f"{ext2_bad} bad")

# ---------------- XR-2: perimeter identity + cap window ----------------
SQ2 = Decimal(2).sqrt()
for s in range(3, 61):
    pf = 4*Decimal(s-2) + 4*SQ2
    ff = 4*Decimal(s) - 4*(2 - SQ2)
    ok(f"XR2-perim-s{s}", abs(pf - ff) < Decimal("1e-50"), "")
# octagon edges: 4 of length s-2, 4 of length sqrt2 (exact integers)
for s in range(3, 61):
    verts = [(1,0),(s-1,0),(s,1),(s,s-1),(s-1,s),(1,s),(0,s-1),(0,1)]
    lens = []
    for i in range(8):
        p, q = verts[i], verts[(i+1) % 8]
        lens.append((q[0]-p[0])**2 + (q[1]-p[1])**2)
    ok(f"XR2-edges-s{s}", sorted(lens) == sorted([2]*4 + [(s-2)**2]*4), str(sorted(lens)))
# cap window integer identities
ok("XR2-577", 577**2 == 2*408**2 + 1, "")
ok("XR2-8119", 8119**2 == 2*5741**2 - 1, "")
# 4(2-sqrt2) >= 239/102  <=> sqrt2 <= 577/408 (true), value = 4*(2-577/408) = 239/102
ok("XR2-cap-lo", 4*(2 - Fraction(577, 408)) == Fraction(239, 102), "")
# 4(2-sqrt2) <= 13452/5741 <=> sqrt2 >= 8119/5741, value = 4*(2-8119/5741)
ok("XR2-cap-hi", 4*(2 - Fraction(8119, 5741)) == Fraction(13452, 5741), "")
ok("XR2-window-order", Fraction(239, 102) < Fraction(13452, 5741), "")
cap = 4*(2 - SQ2)
ok("XR2-cap-float-in-window", Decimal(239)/102 < cap < Decimal(13452)/5741, f"{cap}")
ok("XR2-cap-dec", str(cap)[:17] == "2.343145750507619", str(cap)[:20])

# ---------------- XR-3: independent P_lo/P_hi + obstruction ----------------
prim = []
for a in range(-40, 41):
    for b in range(-40, 41):
        if a == 0 and b == 0: continue
        if math.gcd(abs(a), abs(b)) == 1:
            prim.append((a, b, a*a + b*b))
prim.sort(key=lambda t: (t[2], t[0], t[1]))
Plo = [0]; Phi = [0]
s_ = 0
for v in prim:
    s_ += flo12(v[2])
    Plo.append(s_)
    Phi.append(s_ + len(Plo) - 1 + 1 - 1)
# Phi[k] = Plo[k] + k (strict upper bound: each term < floor+1)
Phi = [Plo[k] + k for k in range(len(Plo))]
E18 = 10**18
def flo18(v2): return math.isqrt(v2 * E18 * E18)
Plo18 = [0]; s_ = 0
for v in prim:
    s_ += flo18(v[2])
    Plo18.append(s_)

def dec12(u): return f"{u//E12}.{u%E12:012d}"
def dec18(u): return f"{u//E18}.{u%E18:018d}"

ok("XR3-Plo71", dec12(Plo[71]) == "279.363012389191", dec12(Plo[71]))
ok("XR3-Plo70", dec12(Plo[70]) == "273.532060494346", dec12(Plo[70]))
ok("XR3-Phi70", dec12(Phi[70]) == "273.532060494416", dec12(Phi[70]))
# per-term floor relation: floor(x*1e18) is in [floor(x*1e12)*1e6, (floor(x*1e12)+1)*1e6)
ok("XR3-Plo18-bounds", Plo[70]*10**6 <= Plo18[70] < (Plo[70]+70)*10**6, dec18(Plo18[70]))
ok("XR3-Plo18-true", dec18(Plo18[70]).startswith("273.532060494381"), dec18(Plo18[70]))

CAP_NUM, CAP_DEN = 13452, 5741
# obstruction: P_lo(70)*5741 < 1571064*10^12 (and 1571064 = 276*5741-13452)
ok("XR3-1571064", 276*5741 - 13452 == 1571064, "")
lhs = Plo[70] * CAP_DEN
rhs = 1571064 * E12
ok("XR3-obstruct12", lhs < rhs, f"{lhs} vs {rhs}")
lhs18 = Plo18[70] * CAP_DEN
rhs18 = 1571064 * E18
ok("XR3-obstruct18", lhs18 < rhs18, "")
margin = Fraction(rhs - lhs, E12 * CAP_DEN)
margin18 = Fraction(rhs18 - lhs18, E18 * CAP_DEN)
ok("XR3-margin", abs(margin - margin18) < Fraction(1, 10**9) and str(float(margin))[:14] == "0.124793712238", f"{float(margin)}")
# requirement: d(70) > 276 - P_lo(70); cap < requirement
req = 276*E12 - Plo[70]
ok("XR3-req", dec12(req) == "2.467939505654", dec12(req))
ok("XR3-cap-lt-req", CAP_NUM * E12 < req * CAP_DEN, "")
gap = Fraction(req * CAP_DEN - CAP_NUM * E12, E12 * CAP_DEN)
ok("XR3-gap", str(float(gap))[:14] == "0.124793712238", f"{float(gap)}")
# positive control: d=3 passes the chain arithmetic at 70 but cap < 3
ok("XR3-control-pass", Plo[70] > 273*E12, "")
ok("XR3-control-cap", CAP_NUM < 3*CAP_DEN, "")

# ---------------- XR-4: threshold robustness ----------------
b71 = 280*E12*CAP_DEN - CAP_NUM*E12
ok("XR4-Plo71-at-cap", Plo[71]*CAP_DEN > b71, "")
b70 = 276*E12*CAP_DEN - CAP_NUM*E12
ok("XR4-Plo70-at-cap", Plo[70]*CAP_DEN <= b70, "")
dLo = 280*E12 - Plo[71]
dHi = 276*E12 - Phi[70]
ok("XR4-dlo", dec12(dLo) == "0.636987610809", dec12(dLo))
ok("XR4-dhi", dec12(dHi) == "2.467939505584", dec12(dHi))
ok("XR4-cap-in-band", CAP_NUM*E12 > dLo*CAP_DEN and CAP_NUM*E12 < dHi*CAP_DEN, "")
ok("XR4-k2539-in-band", 239*E12*204 > dLo*204*204 and 239*E12*204 < dHi*204*204, "")
# first passage n with d = 239/204 and with d = cap (exact integer scan)
def first_pass(bnum, bden):
    for n in range(3, 3001):
        if Plo[n] * bden > (4*(n-1)*bden - bnum) * E12:
            return n
    return -1
t_k2539 = first_pass(239, 204)
t_cap = first_pass(13452, 5741)
ok("XR4-first-k2539", t_k2539 == 71, f"got {t_k2539}")
ok("XR4-first-cap", t_cap == 71, f"got {t_cap}")
# d=0 gives 72, d=3 gives 70 (honesty of the band)
t0 = first_pass(0, 1)
ok("XR4-d0-72", t0 == 72, f"got {t0}")
t3 = first_pass(3, 1)
ok("XR4-d3-70", t3 == 70, f"got {t3}")

# ---------------- XR-5: census n=3..12 ----------------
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

SQ5 = Decimal(5).sqrt()
recs = []   # (deficit, n, m, cc, pts tuple, sum_lo, sum_hi, isEight)
viol = 0
inconclusive = 0
for n in range(3, 13):
    pts = [(x, y) for x in range(n) for y in range(n)]
    N = len(pts)
    circles = {}
    for i in range(N):
        x1, y1 = pts[i]
        for j in range(i+1, N):
            x2, y2 = pts[j]
            for k3 in range(j+1, N):
                x3, y3 = pts[k3]
                key = circle_key(x1, y1, x2, y2, x3, y3)
                if key is None: continue
                ent = circles.get(key)
                if ent is None:
                    circles[key] = ent = {"pts": set()}
                ent["pts"].update((i, j, k3))
    s_ = n - 1
    corner_set = {(0,0),(s_,0),(0,s_),(s_,s_)}
    for key, ent in circles.items():
        d, e, f, det = key
        idxs = sorted(ent["pts"])
        m = len(idxs)
        if m < 5: continue
        cpts = [pts[i] for i in idxs]
        ncorn = sum(1 for p in cpts if p in corner_set)
        if ncorn >= 3: continue
        # exact angular sort (cross-product comparator; either cyclic
        # direction yields the same consecutive chord multiset)
        def A(p): return 2*det*p[0] + d
        def B(p): return 2*det*p[1] + e
        def half(p):
            b = B(p)
            return -1 if (b < 0 or (b == 0 and A(p) > 0)) else 1
        def cmp(p, q):
            hp, hq = half(p), half(q)
            if hp != hq: return hp - hq
            cr = A(p)*B(q) - B(p)*A(q)
            return -1 if cr > 0 else (1 if cr < 0 else 0)
        arr = sorted(cpts, key=cmp_to_key(cmp))
        sum_lo = 0; sum_hi = 0
        perim = Decimal(0)
        for i2 in range(m):
            p, q = arr[i2], arr[(i2+1) % m]
            c2 = (q[0]-p[0])**2 + (q[1]-p[1])**2
            fl = flo12(c2)
            sum_lo += fl; sum_hi += fl + 1
            perim += Decimal(c2).sqrt()
        deficit = 4*Decimal(s_) - perim
        # K2539 chop budget, CEIL-sound direction: ceil(perim) <= budget
        # => true perim <= budget (the JS kit's floor-sum sanity can only
        # detect violations; this closes the sufficiency gap)
        if sum_hi * 204 > (816*(n-1) - 239) * E12:
            if sum_lo * 204 > (816*(n-1) - 239) * E12:
                viol += 1
                ok(f"XR5-chop-viol-n{n}", False, f"m={m} c={ncorn}")
            else:
                inconclusive += 1
        # lemma EIGHT circle: 0 corners, m=8, EXACT rational center/r^2
        isEight = False
        if ncorn == 0 and m == 8:
            cx = Fraction(-d, 2*det); cy = Fraction(-e, 2*det)
            r2 = Fraction(d*d + e*e, 4*det*det) - Fraction(f, det)
            if cx == Fraction(s_, 2) and cy == Fraction(s_, 2) and r2 == Fraction(s_*s_, 2) - s_ + 1:
                isEight = True
        recs.append((deficit, n, m, ncorn, tuple(arr), sum_lo, sum_hi, isEight))

m5total = len(recs)
ok("XR5-m5total", m5total == 7966, f"got {m5total}")
ok("XR5-chop-viol", viol == 0, f"got {viol}")
ok("XR5-chop-inconclusive", inconclusive == 0, f"got {inconclusive}")
ok("XR5-m5-corners-all", all(r[3] <= 2 for r in recs), "")

# closed forms
cf2 = 6 - 2*SQ5          # 2(3-sqrt5)
cf1 = 12 - 4*SQ5          # 4(3-sqrt5)
cf0 = 4*(2 - SQ2)         # 4(2-sqrt2)
ok("XR5-cf2", str(cf2)[:17] == "1.527864045000420", str(cf2)[:20])
ok("XR5-cf1", str(cf1)[:17] == "3.055728090000841", str(cf1)[:20])
ok("XR5-cf0", str(cf0)[:17] == "2.343145750507619", str(cf0)[:20])

def dihedral_orbit(pts_set, s):
    maps = [lambda x, y: (x, y), lambda x, y: (s-y, x), lambda x, y: (s-x, s-y),
            lambda x, y: (y, s-x), lambda x, y: (y, x), lambda x, y: (x, s-y),
            lambda x, y: (s-y, s-x), lambda x, y: (s-x, y)]
    return [frozenset(mp(x, y) for x, y in pts_set) for mp in maps]

TOL = Decimal("1e-50")
for cc in (0, 1, 2):
    cls = sorted((r for r in recs if r[3] == cc), key=lambda r: r[0])
    mn = cls[0][0]
    achievers = [r for r in cls if (r[0] - mn) < TOL]
    rest = [r for r in cls if (r[0] - mn) >= TOL]
    nxt = rest[0][0] - mn if rest else None
    ok(f"XR5-arg{cc}-count", len(achievers) >= 1, "")
    ok(f"XR5-arg{cc}-next-gap", nxt is None or nxt > Decimal("1e-9"), f"next gap {nxt}")
    if cc == 2:
        ok("XR5-arg2-nm", all(a[1] == 5 and a[2] == 5 for a in achievers),
           f"n={[a[1] for a in achievers]} m={[a[2] for a in achievers]}")
        pub2 = {(0,0),(4,0),(4,3),(2,4),(0,3)}
        orbit2 = set(dihedral_orbit(pub2, 4))
        ok("XR5-arg2-unique-up-to-sym",
           {frozenset(a[4]) for a in achievers} <= orbit2 and frozenset(achievers[0][4]) in orbit2
           and len({frozenset(a[4]) for a in achievers}) == len(achievers),
           f"{len(achievers)} achievers")
        ok("XR5-arg2-pts", frozenset(achievers[0][4]) in orbit2, str(achievers[0][4]))
        ok("XR5-arg2-deficit", abs(mn - cf2) < TOL, f"{mn}")
        ch = sorted(((achievers[0][4][(i+1) % 5][0]-achievers[0][4][i][0])**2 +
                     (achievers[0][4][(i+1) % 5][1]-achievers[0][4][i][1])**2) for i in range(5))
        ok("XR5-arg2-chords", ch == [5, 5, 9, 9, 16], str(ch))
    if cc == 1:
        ok("XR5-arg1-nm", all(a[1] == 7 and a[2] == 8 for a in achievers),
           f"n={[a[1] for a in achievers]} m={[a[2] for a in achievers]}")
        pub1 = {(0,0),(5,0),(6,2),(6,3),(5,5),(3,6),(2,6),(0,5)}
        orbit1 = set(dihedral_orbit(pub1, 6))
        ok("XR5-arg1-unique-up-to-sym",
           {frozenset(a[4]) for a in achievers} <= orbit1 and frozenset(achievers[0][4]) in orbit1
           and len({frozenset(a[4]) for a in achievers}) == len(achievers),
           f"{len(achievers)} achievers")
        ok("XR5-arg1-pts", frozenset(achievers[0][4]) in orbit1, str(achievers[0][4]))
        ok("XR5-arg1-deficit", abs(mn - cf1) < TOL, f"{mn}")
        ch = sorted(((achievers[0][4][(i+1) % 8][0]-achievers[0][4][i][0])**2 +
                     (achievers[0][4][(i+1) % 8][1]-achievers[0][4][i][1])**2) for i in range(8))
        ok("XR5-arg1-chords", ch == [1, 1, 5, 5, 5, 5, 25, 25], str(ch))
    if cc == 0:
        # all achievers are lemma EIGHT circles, one per board n=4..12
        ok("XR5-arg0-achievers-eight", all(a[7] for a in achievers), f"{len(achievers)} achievers")
        ok("XR5-arg0-boards", sorted(a[1] for a in achievers) == list(range(4, 13)),
           str(sorted(a[1] for a in achievers)))
        ok("XR5-arg0-deficit", abs(mn - cf0) < TOL, f"{mn}")
        ok("XR5-arg0-m8", all(a[2] == 8 for a in achievers), "")

eight_all = [r for r in recs if r[7]]
ok("XR5-eight-total", len(eight_all) == 9, f"got {len(eight_all)}")
ok("XR5-eight-deficits", all(abs(r[0] - cf0) < TOL for r in eight_all), "")
other0m8 = sum(1 for r in recs if r[3] == 0 and r[2] == 8 and not r[7])
print(f"INFO other 0-corner m=8 non-EIGHT circles: {other0m8}")
# 2(3-sqrt5) > 2(2-sqrt2): 6-2sqrt5 > 4-2sqrt2 <=> 1 > sqrt5-sqrt2 <=> 36 < 40
ok("XR5-dom", (6-2*SQ5) > (4-2*SQ2) and 36 < 40, "")

# ---------------- XR-6: cross-checks vs K2539 ----------------
ok("XR6-cap-double", CAP_NUM == 2*6726 and CAP_DEN == 5741, "")
ok("XR6-caplo-double", 239*204 == 2*239*102, "")
ok("XR6-window-order-2539", Fraction(239, 204) < Fraction(6726, 5741), "")

print(f"XR-K2540_OK PASS={PASS} BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
