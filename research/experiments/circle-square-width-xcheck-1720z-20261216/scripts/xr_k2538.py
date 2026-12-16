#!/usr/bin/env python3
# xr_k2538.py — XR (independent reimplementation) for K2538 xcheck (1720z lane).
# Written from the README definitions only; no code shared with the published
# circle_square_width_cap.js. Python 3, fractions.Fraction + math.isqrt.
# Usage: xr_k2538.py fast|geo|census
import sys, json, math
from fractions import Fraction as F
from math import isqrt, gcd
from functools import cmp_to_key

E12 = 10**12
PASS = []; FAIL = []
def rep(name, ok, detail=''):
    (PASS if ok else FAIL).append((name, detail))
    print(('PASS ' if ok else 'FAIL ') + name + ('' if ok else '  :: ' + str(detail)))

def fmt(u, p=12):
    s = str(u)
    if len(s) <= p: s = '0'*(p - len(s) + 1) + s
    return s[:-p] + '.' + s[-p:]

# ================= Part 0: constants, pi (Machin, Fractions) =================
def atan_bounds(x, K=80):
    lo = hi = None; s = F(0); powx = F(1, x)
    for k in range(K):
        term = powx / (2*k + 1)
        s = s + term if k % 2 == 0 else s - term
        if k % 2 == 0: hi = s
        else: lo = s
        powx /= x*x
        if term < F(1, 10**40): break
    return lo, hi

def check_consts():
    a5lo, a5hi = atan_bounds(5)
    a239lo, a239hi = atan_bounds(239)
    pi_lo = 16*a5lo - 4*a239hi
    pi_hi = 16*a5hi - 4*a239lo
    w = pi_hi - pi_lo
    rep('PI interval width < 1e-30', w < F(1, 10**30), float(w))
    rep('PI 3.141592653589793240 <= pi', pi_lo >= F(3141592653589793240, 10**18), float(pi_lo))
    rep('PI pi <= 3.141592653589793300', pi_hi <= F(3141592653589793300, 10**18), float(pi_hi))
    rep('PI 355/113 upper bound', F(355,113) >= pi_hi)
    rep('PI 3.14 sanity', pi_lo >= F(314,100))
    rep('SQRT2 577^2 = 2*408^2+1', 577**2 == 2*408**2 + 1)
    rep('SQRT2 8119^2 = 2*5741^2-1 (strict lower bd 8119/5741)', 8119**2 == 2*5741**2 - 1)
    rep('DOMINANCE pi_lo * 8119/5741 > 4', pi_lo * F(8119,5741) > 4, float(pi_lo*F(8119,5741)))
    rep('B identity 204835*113*408 == 355*577*46104', 204835*113*408 == 355*577*46104)
    rep('B > 4', F(204835,46104) > 4)

# ================= Part 1: vector enumeration, prefix sums =================
def enum_prims(box):
    out = []
    for a in range(-box, box+1):
        for b in range(-box, box+1):
            if a == 0 and b == 0: continue
            if gcd(abs(a), abs(b)) == 1: out.append((a, b, a*a + b*b))
    return out

def moebius(n):
    mu = [0]*(n+1); mu[1] = 1
    for i in range(1, n+1):
        for j in range(2*i, n+1, i): mu[j] -= mu[i]
    return mu

PRIM = None; PLO = PLO18 = PHI = PHI18 = PF = None
SLO = SHI = ALLV = None
def build_tables():
    global PRIM, PLO, PLO18, PHI, PHI18, PF, SLO, SHI, ALLV
    prim_box = enum_prims(40)
    mu = moebius(40)
    mc = sum(mu[d]*((2*(40//d)+1)**2 - 1) for d in range(1, 41))
    rep('PRIM box |a|,|b|<=40 count 3920', len(prim_box) == 3920, len(prim_box))
    rep('PRIM moebius cross == 3920 == gcd count', mc == 3920 == len(prim_box), mc)
    rep('PRIM axis vectors present', all((a,b,1) in [(v[0],v[1],v[2]) for v in prim_box[:0]] or
        any(v[0]==a and v[1]==b for v in prim_box) for a,b in [(1,0),(-1,0),(0,1),(0,-1)]))
    # disk enumeration (norm <= 40) — independent order source; prefix identical
    PRIM = sorted([v for v in prim_box if v[2] <= 1600], key=lambda t: (t[2], t[0], t[1]))
    nd = len(PRIM)
    rep('PRIM disk(norm<=40) count >= 2001 (prefix validity)', nd >= 2001, nd)
    def pref(vecs, scale):
        lo = [0]; s = 0
        for v in vecs:
            s += isqrt(v[2] * 10**scale); lo.append(s)
        return lo
    PLO = pref(PRIM, 24); PLO18 = pref(PRIM, 36)
    PHI = [PLO[i] + i for i in range(len(PLO))]
    PHI18 = [PLO18[i] + i for i in range(len(PLO18))]
    pf = [0.0]; s = 0.0
    for v in PRIM: s += math.sqrt(v[2]); pf.append(s)
    PF = pf
    # all vectors (S machinery): box count 61^2-1, disk norm<=30 for prefixes
    nall_box = (2*30+1)**2 - 1
    rep('ALL box |a|,|b|<=30 count 3720', nall_box == 3720, nall_box)
    ALLV = sorted([(a,b,a*a+b*b) for a in range(-30,31) for b in range(-30,31)
                   if not (a==0 and b==0) and a*a+b*b <= 900], key=lambda t:(t[2],t[0],t[1]))
    rep('ALL disk(norm<=30) count >= 1649 (prefix validity)', len(ALLV) >= 1649, len(ALLV))
    SLO = pref(ALLV, 24)
    SHI = [SLO[i] + i for i in range(len(SLO))]

def kp_budget(n, num, den, Hi):
    rhs = num * (n-1) * E12
    lo_, hi_ = 0, len(Hi) - 1
    while lo_ < hi_:
        mid = (lo_ + hi_ + 1) // 2
        if Hi[mid] * den <= rhs: lo_ = mid
        else: hi_ = mid - 1
    return lo_

KP4 = None; KPB = None
def C3(k): return k*(k-1)*(k-2)//6
def Lmax(k): return k*(k-1)//6
def LBp(n):
    for k in range(4, 401):
        if n*n - k <= C3(k)*(n-3): return k
    return 401
def LBcap(n, kp):
    for k in range(4, 401):
        if n*n - k <= Lmax(k)*(n-3) + (C3(k)-Lmax(k))*(kp-3): return k
    return 401

def check_fast():
    build_tables()
    global KP4, KPB
    KP4 = lambda n: kp_budget(n, 4, 1, PHI)
    KPB = lambda n: kp_budget(n, 204835, 46104, PHI)
    # --- K2534 cross ---
    rep('K2534 P_lo(89) string', fmt(PLO[89]) == '392.152126237741', fmt(PLO[89]))
    rep('K2534 P_hi(88) string', fmt(PHI[88]) == '385.081058425964', fmt(PHI[88]))
    t = next((n for n in range(3, 2001) if PLO[n]*46104 > 204835*(n-1)*E12), -1)
    rep('K2534 Barbier threshold 89', t == 89, t)
    marg = (PLO[89]*46104 - 204835*88*E12) / (46104*E12)
    rep('K2534 margin 1.1778073066734', abs(marg - 1.1778073066734) < 1e-9, float(marg))
    rep('K2534 minimality P_hi(88) <= B*87', PHI[88]*46104 <= 204835*87*E12)
    hon = (204835*87*E12 - PHI[88]*46104) / (46104*E12)
    rep('K2534 honesty 1.4503705173385', abs(hon - 1.4503705173385) < 1e-9, float(hon))
    t1 = next((n for n in range(3, 2001) if PLO[n]*46104 > 204835*n*E12), -1)
    rep('K2534 Barbier n1 = 91', t1 == 91, t1)
    # --- SQUARE threshold ---
    t = next((n for n in range(3, 3001) if PLO[n] > 4*(n-1)*E12), -1)
    t18 = next((n for n in range(3, 3001) if PLO18[n] > 4*(n-1)*10**18), -1)
    rep('THRESH n0 = 72 (1e-12)', t == 72, t)
    rep('THRESH n0 = 72 (1e-18 dual)', t18 == 72, t18)
    marg = (PLO[72] - 284*E12) / E12
    marg18 = (PLO18[72] - 284*10**18) / 10**18
    rep('THRESH margin 1.193964284036', abs(marg - 1.193964284036) < 1e-11, float(marg))
    rep('THRESH dual-precision margin agree', abs(marg - marg18) < 1e-9, float(marg18))
    rep('THRESH P_lo(72) string 285.193964284036', fmt(PLO[72]) == '285.193964284036', fmt(PLO[72]))
    rep('THRESH minimality P_hi(71) = 279.363012389262 <= 280',
        PHI[71] <= 280*E12 and fmt(PHI[71]) == '279.363012389262', fmt(PHI[71]))
    hon = (280*E12 - PHI[71]) / E12
    rep('THRESH honesty 71 = 0.636987610738', abs(hon - 0.636987610738) < 1e-11, float(hon))
    t1 = next((n for n in range(3, 3001) if PLO[n] > 4*n*E12), -1)
    rep('THRESH n1 = 74 (b*n convention)', t1 == 74, t1)
    rep('THRESH P_lo(74) string 297.359489344632', fmt(PLO[74]) == '297.359489344632', fmt(PLO[74]))
    rep('THRESH n1 minimality P_hi(73) <= 292', PHI[73] <= 292*E12)
    hon1 = (292*E12 - PHI[73]) / E12
    rep('THRESH honesty1 0.723273185593', abs(hon1 - 0.723273185593) < 1e-11, float(hon1))
    pub_tr = {66:'250.208252914966',67:'256.039204809811',68:'261.870156704656',
              69:'267.701108599501',70:'273.532060494346',71:'279.363012389191',
              72:'285.193964284036',73:'291.276726814334',74:'297.359489344632',
              75:'303.442251874930',76:'309.525014405228',77:'315.607776935526',
              78:'321.690539465824'}
    rep('THRESH transition table 66..78 strings',
        all(fmt(PLO[n]) == pub_tr[n] for n in pub_tr),
        {n: fmt(PLO[n]) for n in pub_tr if fmt(PLO[n]) != pub_tr[n]})
    # --- range + lemma A + tail ---
    bad = next((n for n in range(72, 2001) if PLO[n] <= 4*(n-1)*E12), None)
    rep('RANGE [72,2000] all pass', bad is None, bad)
    badA = next((k for k in range(1, 3000)
                 if PF[k+1]*k < PF[k]*(k+1) - 1e-9), None)
    rep('LEMMA-A float monotone k<=3000', badA is None, badA)
    # XR rigor note: lemma A provable for ALL k (average <= max argument)
    badA18 = next((k for k in range(1, 3000)
                   if PLO18[k+1]*k < PLO18[k]*(k+1)), None)
    rep('LEMMA-A exact-int monotone k<=3000 (1e-18 lo bounds)', badA18 is None, badA18)
    ratio = PLO[2000] / E12 / 2000
    rep('TAIL P_lo(2000)/2000 = 21.552372418 > 4', f'{ratio:.9f}' == '21.552372418', f'{ratio:.9f}')
    rep('TAIL P_lo(2000) > 4*2000', PLO[2000] > 4*2000*E12)
    # --- KP4 / KPB tables ---
    spot = {n: KP4(n) for n in [17,68,69,70,71,72,90,100,116,136,140,181,664,1000,10000]}
    pub_spot = {17:27,68:69,69:69,70:70,71:71,72:71,90:83,100:89,116:98,136:109,
                140:111,181:131,664:312,1000:411,10000:1902}
    rep('KP4 spot 15 values', spot == pub_spot, {n:(spot[n],pub_spot[n]) for n in pub_spot if spot[n]!=pub_spot[n]})
    kpb_pub = {17:29,90:89,100:95,116:105,136:116,140:119,181:141,664:335,1000:441,10000:2040}
    kpb_mine = {n: KPB(n) for n in kpb_pub}
    rep('KPB spot (README parens) 10 values', kpb_mine == kpb_pub,
        {n:(kpb_mine[n],kpb_pub[n]) for n in kpb_pub if kpb_mine[n]!=kpb_pub[n]})
    bad = next((n for n in range(17, 10001) if KP4(n) > KPB(n)), None)
    rep('KP4 <= KPB all n in [17,10000]', bad is None, bad)
    bad = next((n for n in range(69, 5001) if KP4(n) > n), None)
    rep('KP4(n) <= n for n in [69,5000]', bad is None, bad)
    rep('KP4(68) = 69 > 68', KP4(68) == 69)
    # --- S machinery ---
    slo182 = SLO[182] / E12; shi182 = SHI[182] / E12
    rep('K2532 S_lo(182) window contains 930.5090602332745',
        slo182 <= 930.5090602332745 <= shi182, (f'{slo182:.12f}', f'{shi182:.12f}'))
    rep('K2532 S window strings',
        f'{slo182:.12f}' == '930.509060233190' and f'{shi182:.12f}' == '930.509060233372',
        (f'{slo182:.12f}', f'{shi182:.12f}'))
    def Kb(n):
        rhs = 122901*(n-1)*E12
        lo_, hi_ = 0, len(SHI)-1
        while lo_ < hi_:
            mid = (lo_+hi_+1)//2
            if SHI[mid]*23956 <= rhs: lo_ = mid
            else: hi_ = mid-1
        return lo_
    rep('K2532 K(664) = 433', Kb(664) == 433, Kb(664))
    rep('K2532 K(4913) = 1648', Kb(4913) == 1648, Kb(4913))
    tB = next((n for n in range(3, 2001) if SLO[n]*46104 > 204835*(n-1)*E12), -1)
    rep('S x Barbier threshold 135', tB == 135, tB)
    t4 = next((n for n in range(3, 2001) if SLO[n] > 4*(n-1)*E12), -1)
    rep('S x SQUARE threshold 109', t4 == 109, t4)
    rep('S_lo(109) string 433.882740169456', fmt(SLO[109]) == '433.882740169456', fmt(SLO[109]))
    marg = (SLO[109] - 432*E12) / E12
    rep('S margin 1.882740169456', abs(marg - 1.882740169456) < 1e-11, float(marg))
    rep('S minimality S_hi(108) <= 428', SHI[108] <= 428*E12)
    hon = (428*E12 - SHI[108]) / E12
    rep('S honesty 0.117259830436', abs(hon - 0.117259830436) < 1e-11, float(hon))
    # --- up-set tables ---
    def upset(kpfn):
        arr = {}
        for n in range(17, 10001):
            arr[n] = max(LBp(n), LBcap(n, kpfn(n)))
        return arr
    arr_old = upset(KPB); arr_new = upset(KP4)
    old_pub = {12:140,13:175,14:215,15:258,16:307,17:359,18:416,19:478,20:545,21:615,
               22:692,23:774,24:860,25:952,26:1049,27:1151,28:1257,29:1369,30:1486,
               31:1609,32:1737,33:1870,34:2009,35:2153,36:2304,37:2459,38:2621,39:2788,
               40:2962,41:3140,42:3325,43:3516,44:3711,45:3915,46:4123,47:4337,48:4557}
    new_pub = {12:133,13:167,14:204,15:246,16:292,17:342,18:396,19:455,20:518,21:587,
               22:659,23:736,24:818,25:906,26:998,27:1096,28:1198,29:1305,30:1414,
               31:1531,32:1654,33:1781,34:1913,35:2051,36:2193,37:2342,38:2495,39:2654,
               40:2819,41:2990,42:3165,43:3346,44:3533,45:3726,46:3923,47:4127,48:4338}
    def first_n(arr, k):
        for n in range(17, 10001):
            if arr[n] >= k: return n
        return -1
    old_tab = {k: first_n(arr_old, k) for k in range(12, 49)}
    new_tab = {k: first_n(arr_new, k) for k in range(12, 49)}
    rep('UPSET old (K2535/Barbier) 37 rows', old_tab == old_pub,
        {k:(old_tab[k],old_pub[k]) for k in old_pub if old_tab[k]!=old_pub[k]})
    rep('UPSET new (KP4) 37 rows', new_tab == new_pub,
        {k:(new_tab[k],new_pub[k]) for k in new_pub if new_tab[k]!=new_pub[k]})
    rep('UPSET all 37 rows improved', all(new_tab[k] < old_tab[k] for k in range(12,49)))
    bad = next((n for n in range(69, 10001) if LBcap(n,KP4(n)) < LBcap(n,KPB(n))), None)
    rep("LB''' >= LB'' all n in [69,10000]", bad is None, bad)
    bad = next((n for n in range(17, 69) if max(LBp(n), LBcap(n,KP4(n))) >= 12), None)
    rep('pre-domain [17,68] reach < 12', bad is None, bad)
    # --- decision rows ---
    rep('KP4(133) = 107', KP4(133) == 107, KP4(133))
    rep('KP4(132) = 107', KP4(132) == 107, KP4(132))
    r11 = Lmax(11)*130 + (C3(11)-Lmax(11))*(107-3)
    r12 = Lmax(12)*130 + (C3(12)-Lmax(12))*(107-3)
    r11b = Lmax(11)*129 + (C3(11)-Lmax(11))*(107-3)
    rep('R3(133,11) = 17628 < 17678 = 133^2-11 (size-11 excluded)',
        r11 == 17628 and 133*133-11 > r11, r11)
    rep('R3(133,12) = 23452 >= 17677 (size-12 not excluded)',
        r12 == 23452 and 133*133-12 <= r12, r12)
    rep('R3(132,11) = 17610 >= 17413 (11 not excluded at 132)',
        r11b == 17610 and 132*132-11 <= r11b, r11b)
    rep('N_12 = 133 (decision row)', new_tab[12] == 133)
    # --- asymptotics ---
    for n, pub in [(1000,'1.2068'),(5000,'1.1350'),(10000,'1.1343')]:
        v = LBcap(n, KP4(n)) / n**(4/9)
        rep(f'ASYMP LB''' f"'''(n)/n^(4/9) at {n} = {pub}", f'{v:.4f}' == pub, f'{v:.4f}')
    cst = (6/4.096)**(1/3)
    rep('ASYMP theoretical constant (6/4.096)^(1/3) ~ 1.1356', abs(cst-1.1356) < 5e-4, cst)
    rep('ASYMP KP4(10000)/10000^(2/3) ~ 4.096 (consistency)',
        abs(KP4(10000)/10000**(2/3) - 4.096) < 0.01, KP4(10000)/10000**(2/3))
    # --- S1 sanity: KP4 budget uses P_hi (conservative) ---
    rep('KP4(133) uses Phi: Phi[107] <= 4*132, Phi[108] > 4*132',
        PHI[107] <= 4*132*E12 and PHI[108] > 4*132*E12,
        (PHI[107] <= 4*132*E12, PHI[108] > 4*132*E12))

# ================= Part 2: geometry =================
def check_geo():
    # (a) 4-corner circumcircle: exactly 4 board lattice points, n=3..200
    wit = 0
    for n in range(3, 201):
        a = n-1; M = 2*a*a; cnt = 0; pts = []
        for x in range(n):
            for y in range(n):
                u, v = 2*x-a, 2*y-a
                if u*u + v*v == M:
                    cnt += 1; pts.append((x,y))
        if cnt != 4 or set(pts) != {(0,0),(a,0),(a,a),(0,a)}:
            rep(f'CORNER n={n} exactly 4 corners', False, pts); break
        # chord polygon = board square: perim exactly 4a
        s = sum(isqrt(dd*dd*10**24) for dd in [a,a,a,a])
        if s != 4*a*E12:
            rep(f'CORNER n={n} perim exact 4(n-1)', False); break
        wit += 1
    rep('CORNER witness circles n=3..200: 198, each exactly 4 pts, perim = 4(n-1)', wit == 198, wit)
    # (b) triangles in [0,5]^2
    pts = [(x,y) for x in range(6) for y in range(6)]
    tri = 0; maxlo = 0; maxhi = 0; barb_win = 0; barb_viol = 0; sq_viol = 0
    for i in range(len(pts)):
        x1,y1 = pts[i]
        for j in range(i+1, len(pts)):
            x2,y2 = pts[j]
            for k in range(j+1, len(pts)):
                x3,y3 = pts[k]
                cr = (x2-x1)*(y3-y1) - (y2-y1)*(x3-x1)
                if cr == 0: continue
                tri += 1
                d1 = (x2-x1)**2 + (y2-y1)**2
                d2 = (x3-x1)**2 + (y3-y1)**2
                d3 = (x3-x2)**2 + (y3-y2)**2
                l1, l2, l3 = isqrt(d1*10**24), isqrt(d2*10**24), isqrt(d3*10**24)
                plo = l1+l2+l3; phi = plo+3
                if plo > 20*E12: sq_viol += 1
                if phi > 20*E12: sq_viol += 1  # hi-bound violation (stronger, XR extra)
                dmax = max(d1,d2,d3); dl = isqrt(dmax*10**24)
                if (plo+3)*113 > 355*dl: barb_win += 1
                if plo*113 > 355*(dl+1): barb_viol += 1
                if plo > maxlo: maxlo = plo
                if phi > maxhi: maxhi = phi
    rep('TRI count [0,5]^2 = 6768', tri == 6768, tri)
    rep('TRI square budget: 0 violations (lo AND hi bounds)', sq_viol == 0, sq_viol)
    rep('TRI Barbier window count 0', barb_win == 0, barb_win)
    rep('TRI Barbier strict violations 0', barb_viol == 0, barb_viol)
    rep('TRI max perim lo = 17.071067811865', fmt(maxlo) == '17.071067811865', fmt(maxlo))
    rep('TRI max perim hi <= 20', maxhi <= 20*E12, fmt(maxhi))
    # (c) rects
    rep('RECT 2(w+h) <= 36 for w,h in [1,9]', all(2*(w+h) <= 36 for w in range(1,10) for h in range(1,10)))

# ================= Part 3: census n=3..12 =================
def census(n):
    pts = [(x,y) for x in range(n) for y in range(n)]
    p2 = [x*x+y*y for (x,y) in pts]
    N = len(pts)
    circles = {}
    for i in range(N):
        x1, y1 = pts[i]; p2i = p2[i]
        for j in range(i+1, N):
            x2, y2 = pts[j]; ux, uy = x2-x1, y2-y1
            s1 = p2[j] - p2i
            for k in range(j+1, N):
                x3, y3 = pts[k]; vx, vy = x3-x1, y3-y1
                det = ux*vy - uy*vx
                if det == 0: continue
                s2 = p2[k] - p2i
                d = s2*uy - s1*vy
                e = vx*s1 - ux*s2
                f = -(p2i*det + d*x1 + e*y1)
                if det < 0: d, e, f, det = -d, -e, -f, -det
                g = gcd(gcd(abs(d), abs(e)), gcd(abs(f), det)) or 1
                key = (d//g, e//g, f//g, det//g)
                ent = circles.get(key)
                if ent is None: circles[key] = ent = []
                if i not in ent: ent.append(i)
                if j not in ent: ent.append(j)
                if k not in ent: ent.append(k)
    return pts, circles

def check_census():
    build_tables()
    prim_norms = [v[2] for v in PRIM]  # sorted ascending
    pub_counts = {3:34,4:223,5:997,6:3402,7:9141,8:21665,9:46390,10:90874,11:167539,12:293443}
    pub_maxM = {3:4,4:8,5:8,6:8,7:8,8:12,9:12,10:12,11:12,12:16}
    total = 0; perN = {}; maxMtab = {}
    lemmaVviol = 0; budgetViol = 0; budgetTight = 0; barbierViol = 0
    tightEq = 0; prefixEq = 0; confirmedPM = 0; pmViol = 0; window_cases = []
    for n in range(3, 13):
        pts, circles = census(n)
        perN[n] = len(circles); total += len(circles)
        mx = 0
        budget = 4*(n-1)*E12
        for (d, e, f, dt), idxs in circles.items():
            m = len(idxs)
            # exact angular sort around center (-d/(2dt), -e/(2dt)) via A=2dt*x+d, B=2dt*y+e
            def cmp(p, q):
                Ap = 2*dt*p[0] + d; Bp = 2*dt*p[1] + e
                Aq = 2*dt*q[0] + d; Bq = 2*dt*q[1] + e
                hp = -1 if (Bp < 0 or (Bp == 0 and Ap > 0)) else 1
                hq = -1 if (Bq < 0 or (Bq == 0 and Aq > 0)) else 1
                if hp != hq: return hp - hq
                cr = Ap*Bq - Bp*Aq
                if cr == 0: return 0
                return -1 if cr > 0 else 1
            cs = sorted([pts[i] for i in idxs], key=cmp_to_key(cmp))
            sumLo = 0; sumWLo = 0
            dirset = set(); wnorms = []; allPrim = True
            for i in range(m):
                p = cs[i]; q = cs[(i+1) % m]
                dx = q[0]-p[0]; dy = q[1]-p[1]
                g = gcd(abs(dx), abs(dy)) or 1
                w = (dx//g, dy//g)
                if w in dirset:
                    lemmaVviol += 1; dirset = None; break
                dirset.add(w)
                if g != 1: allPrim = False
                n2 = dx*dx + dy*dy
                sumLo += isqrt(n2*10**24)
                sumWLo += isqrt((w[0]**2 + w[1]**2)*10**24)
                wnorms.append(w[0]**2 + w[1]**2)
            if dirset is None: continue
            if m > mx: mx = m
            if sumLo > budget: budgetViol += 1
            elif sumLo == budget: budgetTight += 1
            if sumLo*46104 > 204835*(n-1)*E12: barbierViol += 1
            # P(m) <= sum|w| classification (exact multiset comparison)
            if sorted(wnorms) == prim_norms[:m]:
                prefixEq += 1
                if allPrim: tightEq += 1
            else:
                if PHI[m] <= sumWLo:
                    confirmedPM += 1
                elif PLO[m] > sumWLo + m:
                    pmViol += 1
                else:
                    window_cases.append((n, m, key := (d,e,f,dt), sumWLo))
        maxMtab[n] = mx
        print(f'  census n={n}: circles={perN[n]} (pub {pub_counts[n]}) maxM={mx}')
    rep('CENSUS per-n counts 3..12', perN == pub_counts, {n:(perN[n],pub_counts[n]) for n in pub_counts if perN[n]!=pub_counts[n]})
    rep('CENSUS total 633708', total == 633708, total)
    rep('CENSUS maxM table', maxMtab == pub_maxM, maxMtab)
    rep('CENSUS Lemma V violations 0', lemmaVviol == 0, lemmaVviol)
    rep('CENSUS square budget violations 0', budgetViol == 0, budgetViol)
    rep('CENSUS budgetTight = 10', budgetTight == 10, budgetTight)
    rep('CENSUS Barbier violations 0', barbierViol == 0, barbierViol)
    rep('CENSUS prefixEq = 9298', prefixEq == 9298, prefixEq)
    rep('CENSUS tightEq = 790', tightEq == 790, tightEq)
    rep('CENSUS confirmedPM = 624410', confirmedPM == 624410, confirmedPM)
    rep('CENSUS pmViol = 0', pmViol == 0, pmViol)
    rep('CENSUS interval-window cases 0', len(window_cases) == 0, window_cases[:5])

def main():
    part = sys.argv[1] if len(sys.argv) > 1 else 'fast'
    if part == 'fast':
        check_consts(); check_fast()
    elif part == 'geo':
        check_geo()
    elif part == 'census':
        check_census()
    print(f'\nXR[{part}]: {len(PASS)} PASS, {len(FAIL)} FAIL')
    sys.exit(1 if FAIL else 0)

main()
