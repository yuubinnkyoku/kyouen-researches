#!/usr/bin/env python3
# fail-closed verifier for caps-bt-20261230 (K8118 session).
# stdlib only. Decimal precision raised 60 -> 100 (addendum 8) so the
# dps-80 T_grid is usable at full range; gates otherwise unchanged. Gates:
#   X0  MANIFEST.sha256 hashes
#   X1  t_d table integrity (d=3..3000, diffs {3,4}, anchors)
#   X2  exact integer boundary recheck (all d=3..600 + 18 spots in 601..3000)
#   X3  rational e-bounds + ConjBT-pure refutation (pair d=10/1279, exact)
#   X4  alpha-feasible interval edges (exact rationals 4361/1269, 5282/1537)
#   X5  beta-interval collapse scan at alpha=2e-2 (first empty at D=1279)
#   X6  K8111 midpoint-beta mismatch set {1011,1279,2012,2280,2548}
#   X7  3-term closed-form model: 0 mismatches on d=3..3000
#   X8  4-term closed-form model: 0 mismatches
#   X9  threshold-condition coefficient equations vanish at closed forms (alpha..eta)
#   X10 high-precision T(d) residuals <= 3/d^4 (5-term model, dps-80 grid
#      cross-checked against the shipped dps-50 grid within its noise law)
#   X11 zeta closed form: g_4 equation vanishes + 6-term model residuals <= 3/d^5
#   X12 theta closed form: g_5 equation vanishes (B = d g_5/d theta = -1 exact)
#       + 7-term model residuals <= 2/d^6 + R6*d^5 -> theta (<= 2/d), 13 pts
#   X13 kappa closed form: g_6 equation vanishes (B8 = d g_6/d kappa = -1 exact)
#       + 8-term model residuals <= 3/d^7 + R7*d^6 -> kappa (<= 3/d), 13 pts
#   X14 lambda closed form: g_7 equation vanishes (B9 = d g_7/d lambda = -1 exact)
#       + 9-term model residuals <= 3/d^8 + R8*d^7 -> lambda (<= 3/d), 13 pts
#   X15 mu closed form: g_8 equation vanishes (B10 = d g_8/d mu = -1 exact)
#       + 10-term model residuals <= 3/d^9 + R9*d^8 -> mu (<= 3/d), 13 pts
#   X16 nu closed form: g_9 equation vanishes (B11 = d g_9/d nu = -1 exact)
#       + 11-term model residuals <= 3/d^10 + R10*d^9 -> nu (<= 3/d), 13 pts
import sys, json, math, time, hashlib, os
from fractions import Fraction
from decimal import Decimal, getcontext, ROUND_CEILING, ROUND_FLOOR

sys.set_int_max_str_digits(0)
getcontext().prec = 100
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # kit root
T0 = time.time()
RESULTS = {"gates": [], "all_pass": True}

def gate(name, ok, detail=""):
    RESULTS["gates"].append({"gate": name, "pass": bool(ok), "detail": str(detail)[:2000]})
    if not ok:
        RESULTS["all_pass"] = False
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {str(detail)[:300]}")

def C(n, k):
    if k < 0 or k > n: return 0
    return math.comb(n, k)

def I_fast(d, t, w):
    # K8111 G closed form, exact integers
    N = t*(w-1); n = N - d + 1
    return 2*(C(N, t) - C(n, t)) - (t-1)*C(n, t-1) - 2*d - t + 3

def dceil(v): return int(v.to_integral_value(rounding=ROUND_CEILING))
def dfloor(v): return int(v.to_integral_value(rounding=ROUND_FLOOR))

# ---------- published t_d(d) d=3..600 (K8111 X16 expected tables) ----------
td_small = {3:7,4:11,5:14,6:18,7:21,8:25,9:28,10:31,11:35,12:38,13:42,14:45,
            15:49,16:52,17:56,18:59,19:62,20:66,21:69,22:73,23:76,24:80}
exp25_150 = [83,86,90,93,97,100,104,107,111,114,117,121,124,128,131,135,138,141,145,148,152,155,159,162,166,169,172,176,179,183,186,190,193,196,200,203,207,210,214,217,221,224,227,231,234,238,241,245,248,251,255,258,262,265,269,272,275,279,282,286,289,293,296,300,303,306,310,313,317,320,324,327,330,334,337,341,344,348,351,355,358,361,365,368,372,375,379,382,385,389,392,396,399,403,406,410,413,416,420,423,427,430,434,437,440,444,447,451,454,458,461,465,468,471,475,478,482,485,489,492,495,499,502,506,509,513]
exp151_600 = [516, 519, 523, 526, 530, 533, 537, 540, 544, 547, 550, 554, 557, 561, 564, 568, 571, 574, 578, 581, 585, 588, 592, 595, 599, 602, 605, 609, 612, 616, 619, 623, 626, 629, 633, 636, 640, 643, 647, 650, 654, 657, 660, 664, 667, 671, 674, 678, 681, 684, 688, 691, 695, 698, 702, 705, 709, 712, 715, 719, 722, 726, 729, 733, 736, 739, 743, 746, 750, 753, 757, 760, 763, 767, 770, 774, 777, 781, 784, 788, 791, 794, 798, 801, 805, 808, 812, 815, 818, 822, 825, 829, 832, 836, 839, 843, 846, 849, 853, 856, 860, 863, 867, 870, 873, 877, 880, 884, 887, 891, 894, 898, 901, 904, 908, 911, 915, 918, 922, 925, 928, 932, 935, 939, 942, 946, 949, 952, 956, 959, 963, 966, 970, 973, 977, 980, 983, 987, 990, 994, 997, 1001, 1004, 1007, 1011, 1014, 1018, 1021, 1025, 1028, 1032, 1035, 1038, 1042, 1045, 1049, 1052, 1056, 1059, 1062, 1066, 1069, 1073, 1076, 1080, 1083, 1087, 1090, 1093, 1097, 1100, 1104, 1107, 1111, 1114, 1117, 1121, 1124, 1128, 1131, 1135, 1138, 1142, 1145, 1148, 1152, 1155, 1159, 1162, 1166, 1169, 1172, 1176, 1179, 1183, 1186, 1190, 1193, 1196, 1200, 1203, 1207, 1210, 1214, 1217, 1221, 1224, 1227, 1231, 1234, 1238, 1241, 1245, 1248, 1251, 1255, 1258, 1262, 1265, 1269, 1272, 1276, 1279, 1282, 1286, 1289, 1293, 1296, 1300, 1303, 1306, 1310, 1313, 1317, 1320, 1324, 1327, 1331, 1334, 1337, 1341, 1344, 1348, 1351, 1355, 1358, 1361, 1365, 1368, 1372, 1375, 1379, 1382, 1386, 1389, 1392, 1396, 1399, 1403, 1406, 1410, 1413, 1416, 1420, 1423, 1427, 1430, 1434, 1437, 1440, 1444, 1447, 1451, 1454, 1458, 1461, 1465, 1468, 1471, 1475, 1478, 1482, 1485, 1489, 1492, 1495, 1499, 1502, 1506, 1509, 1513, 1516, 1520, 1523, 1526, 1530, 1533, 1537, 1540, 1544, 1547, 1550, 1554, 1557, 1561, 1564, 1568, 1571, 1575, 1578, 1581, 1585, 1588, 1592, 1595, 1599, 1602, 1605, 1609, 1612, 1616, 1619, 1623, 1626, 1630, 1633, 1636, 1640, 1643, 1647, 1650, 1654, 1657, 1660, 1664, 1667, 1671, 1674, 1678, 1681, 1684, 1688, 1691, 1695, 1698, 1702, 1705, 1709, 1712, 1715, 1719, 1722, 1726, 1729, 1733, 1736, 1739, 1743, 1746, 1750, 1753, 1757, 1760, 1764, 1767, 1770, 1774, 1777, 1781, 1784, 1788, 1791, 1794, 1798, 1801, 1805, 1808, 1812, 1815, 1819, 1822, 1825, 1829, 1832, 1836, 1839, 1843, 1846, 1849, 1853, 1856, 1860, 1863, 1867, 1870, 1873, 1877, 1880, 1884, 1887, 1891, 1894, 1898, 1901, 1904, 1908, 1911, 1915, 1918, 1922, 1925, 1928, 1932, 1935, 1939, 1942, 1946, 1949, 1953, 1956, 1959, 1963, 1966, 1970, 1973, 1977, 1980, 1983, 1987, 1990, 1994, 1997, 2001, 2004, 2008, 2011, 2014, 2018, 2021, 2025, 2028, 2032, 2035, 2038, 2042, 2045, 2049, 2052, 2056, 2059]
td_pub = dict(td_small)
for i, d in enumerate(range(25, 151)): td_pub[d] = exp25_150[i]
for i, d in enumerate(range(151, 601)): td_pub[d] = exp151_600[i]
assert len(td_pub) == 598 and td_pub[600] == 2059

# ---------- load kit table ----------
with open(os.path.join(HERE, "output", "td_d601_3000.json")) as f:
    td_ext_raw = json.load(f)
td_all = dict(td_pub)
for k, v in td_ext_raw.items():
    td_all[int(k)] = int(v)

# ---------- X0: manifest ----------
x0 = True; det = []
for rel in ["README.md", "scripts/verify_bt.py", "scripts/derive_closed_forms.py",
            "scripts/derive_order7.py", "scripts/derive_order8.py",
            "scripts/make_T_grid80.py",
            "output/td_d601_3000.json", "output/T_grid.json",
            "output/T_grid80.json"]:
    p = os.path.join(HERE, rel)
    h = hashlib.sha256(open(p, "rb").read()).hexdigest()
    mf = os.path.join(HERE, "MANIFEST.sha256")
    want = None
    for line in open(mf):
        w, r = line.split()
        if r == rel: want = w
    if want != h:
        x0 = False; det.append(rel)
gate("X0_manifest", x0, "mismatched: " + ",".join(det) if det else "9 files ok")

# ---------- X1: table integrity ----------
x1 = True
ks = sorted(td_ext_raw, key=int)
if ks != [str(d) for d in range(601, 3001)]:
    x1 = False; det = f"keys not 601..3000 ({len(ks)})"
else:
    diffs = sorted({td_all[d+1]-td_all[d] for d in range(3, 3000)})
    anchors = (td_all[10] == 31 and td_all[601] == 2063 and td_all[1279] == 4393
               and td_all[3000] == 10307 and td_all[2548] == 8754)
    x1 = (diffs == [3, 4]) and anchors
    det = f"diffs={diffs} anchors_ok={anchors} n={len(td_all)}"
gate("X1_table", x1, det)

# ---------- X2: exact boundary recheck ----------
x2 = True; bad = []
t_start = time.time()
for d in range(3, 601):
    t = td_all[d]
    if not (I_fast(d, t-1, d) > 0 and I_fast(d, t, d) < 0):
        bad.append(d)
spots = [601, 602, 700, 800, 900, 1000, 1011, 1100, 1279, 1280, 1547,
         2000, 2012, 2280, 2548, 2816, 2900, 3000]
for d in spots:
    t = td_all[d]
    if not (I_fast(d, t-1, d) > 0 and I_fast(d, t, d) < 0):
        bad.append(d)
gate("X2_exact_boundary", x2 and not bad,
      f"d=3..600 all + {len(spots)} spots, strict I(t-1)>0 & I(t)<0, bad={bad[:10]}, {time.time()-t_start:.1f}s")

# ---------- X3: rational e-bounds + refutation ----------
x3 = True
S = sum((Fraction(1, math.factorial(k)) for k in range(0, 41)), Fraction(0))
tail = Fraction(42, 41*math.factorial(41))   # R_40 < 42/(41*41!)
e_lo = S; e_hi = S + tail
# tail domination: 1/(k+1)! <= 1/(42*k!) for k >= 41
dom = all(k+1 >= 42 for k in range(41, 2000))
al_lo = 2*(e_lo - 1); al_hi = 2*(e_hi - 1)
# refutation: at alpha = 2e-2, pair (10,1279) beta-intervals disjoint since 1269*alpha < 4361
ref = 1269*al_hi < 4361
margin = 4361 - 1269*al_hi
# 2e-2 < 4361/1269 (alpha below the feasible lower edge)
below = al_hi < Fraction(4361, 1269)
gate("X3_refutation", x3 and dom and ref and below,
     f"1269*(2e_hi-2)={float(1269*al_hi):.9f} < 4361 (margin {float(margin):.6f}); "
     f"2e-2 < 4361/1269 = {float(Fraction(4361,1269)):.16f}; tail_domination={dom}")

# ---------- X4: alpha-feasible interval edges ----------
x4 = True; det = []
EDGE_LO = Fraction(4361, 1269)   # binding pair (10, 1279)
EDGE_HI = Fraction(5282, 1537)   # binding pair (1279, 2816)
def feasible(alpha, dmax=3000):
    lo = max(Fraction(td_all[d]-1) - alpha*d for d in range(3, dmax+1))
    hi = min(Fraction(td_all[d]) - alpha*d for d in range(3, dmax+1))
    return lo < hi, lo, hi
# pair infeasibility at/below EDGE_LO: intervals (30-10a, 31-10a], (4392-1279a, 4393-1279a]
a = EDGE_LO
pair_disjoint = (4392 - 1279*a >= 31 - 10*a)
f_in_lo, _, _ = feasible(EDGE_LO + Fraction(1, 10**9))
# at EDGE_HI: pair (1279, 2816) disjoint (d=1279 interval above d=2816's); just below: feasible
b = EDGE_HI
pair_disjoint_hi = (td_all[1279] - 1 - b*1279 >= td_all[2816] - b*2816)
f_in_hi, _, _ = feasible(EDGE_HI - Fraction(1, 10**9))
# scan 10 interior rational points
scan_ok = True
width = EDGE_HI - EDGE_LO
for k in range(1, 10):
    fk, _, _ = feasible(EDGE_LO + width*Fraction(k, 10))
    if not fk: scan_ok = False
x4 = pair_disjoint and f_in_lo and pair_disjoint_hi and f_in_hi and scan_ok
gate("X4_alpha_interval", x4,
     f"edges (4361/1269, 5282/1537) open both ends; pair(10,1279) disjoint at lo edge={pair_disjoint}; "
     f"feasible lo+1e-9={f_in_lo}; pair(1279,2816) disjoint at hi edge={pair_disjoint_hi}; "
     f"feasible hi-1e-9={f_in_hi}; interior scan 9pts={scan_ok}")

# ---------- X5: collapse scan at alpha = 2e-2 ----------
x5 = True; det = []
def empty_at_2em2(dmax):
    # sufficient for EMPTY: max_d(t-1-al_hi*d) >= min_d(t-al_lo*d)
    lo = max(Fraction(td_all[d]-1) - al_hi*d for d in range(3, dmax+1))
    hi = min(Fraction(td_all[d]) - al_lo*d for d in range(3, dmax+1))
    return lo >= hi
def nonempty_at_2em2(dmax):
    # sufficient for NONEMPTY: max_d(t-1-al_lo*d) < min_d(t-al_hi*d)
    lo = max(Fraction(td_all[d]-1) - al_lo*d for d in range(3, dmax+1))
    hi = min(Fraction(td_all[d]) - al_hi*d for d in range(3, dmax+1))
    return lo < hi
for D in [600, 1000, 1278, 1279, 1280, 1500, 2000, 2500, 3000]:
    if D <= 1278:
        ok = nonempty_at_2em2(D)
        det.append(f"D={D}:nonempty={ok}")
        if not ok: x5 = False
    else:
        ok = empty_at_2em2(D)
        det.append(f"D={D}:empty={ok}")
        if not ok: x5 = False
gate("X5_collapse", x5, "; ".join(det))

# ---------- closed forms (Decimal) ----------
E = (Decimal(S.numerator)/Decimal(S.denominator)
     + Decimal(tail.numerator)/Decimal(tail.denominator)/2)   # |E - e| < 1.6e-51
E_LO = Decimal(S.numerator)/Decimal(S.denominator)
E_HI = E_LO + Decimal(tail.numerator)/Decimal(tail.denominator)
def closed_forms(e):
    al = 2*(e-1)
    ta = (-15*e + 8 + 6*e**2)/(2 - 2*e)
    ga = e*(-4*e**3 + 12*e**2 - 19*e + 5)/(48*(e-1)**3)
    de = e*(-278*e**3 - 24*e**5 - 167*e + 27 + 334*e**2 + 120*e**4)/(
        192*(-5*e**4 - 10*e**2 - 1 + 5*e + e**5 + 10*e**3))
    ep = e*(-196408*e**5 - 8848*e**7 - 389773*e**3 - 66615*e + 6961 + 230747*e**2
            + 360200*e**4 + 61936*e**6)/(
        46080*(-7*e**6 - 35*e**4 - 21*e**2 - 1 + 7*e + 35*e**3 + e**7 + 21*e**5))
    ze = e*(-2035936*e**7 - 7630290*e**5 - 55584*e**9 - 4741637*e**3 - 284261*e
            + 13069 + 1676925*e**2 + 7648098*e**4 + 500256*e**8 + 4914400*e**6)/(
        184320*(-84*e**6 - 9*e**8 - 126*e**4 - 36*e**2 - 1 + 9*e + 84*e**3
                + e**9 + 126*e**5 + 36*e**7))
    return al, ta, ga, de, ep, ze

# ---------- X6: midpoint-beta mismatch set ----------
x6 = True
for name, e in [("lo", E_LO), ("hi", E_HI)]:
    al = 2*(e-1)
    lo600 = max(Decimal(td_all[d]-1) - al*d for d in range(3, 601))
    hi600 = min(Decimal(td_all[d]) - al*d for d in range(3, 601))
    bmid = (lo600 + hi600)/2
    mis = [d for d in range(3, 3001) if dceil(al*d + bmid) != td_all[d]]
    if mis != [1011, 1279, 2012, 2280, 2548]:
        x6 = False
gate("X6_midpoint_mismatches", x6,
     f"set {{1011,1279,2012,2280,2548}} stable at e_lo and e_hi (beta_mid={str(bmid)[:20]})")

# ---------- X7/X8: 3-term and 4-term closed-form models ----------
def model_mismatches(e, terms):
    al, ta, ga, de, _, _ = closed_forms(e)
    mis = []
    worst = (None, Decimal(99))
    for d in range(3, 3001):
        v = al*d + ta + ga/Decimal(d)
        if terms >= 4:
            v += de/Decimal(d*d)
        if dceil(v) != td_all[d]:
            mis.append(d)
        fr = v - dfloor(v)
        m = min(fr, 1-fr)
        if m < worst[1]: worst = (d, m)
    return mis, worst
mis3, worst3 = model_mismatches(E_LO, 3)
mis3b, _ = model_mismatches(E_HI, 3)
gate("X7_model3", not mis3 and not mis3b,
     f"0 mismatches d=3..3000 at e_lo and e_hi; min margin {float(worst3[1]):.3e} at d={worst3[0]}")
mis4, worst4 = model_mismatches(E_LO, 4)
mis4b, _ = model_mismatches(E_HI, 4)
gate("X8_model4", not mis4 and not mis4b,
     f"0 mismatches d=3..3000 at e_lo and e_hi; min margin {float(worst4[1]):.3e} at d={worst4[0]}")

# ---------- X9: coefficient equations vanish ----------
getcontext().prec = 80
def g_coeffs(e):
    al, ta, ga, de, ep, ze = closed_forms(e)
    g_m1 = -al - 2 + 2*e
    g0 = -(al*ta - 5*al + 3*e*al - 2 + e)/al
    g1 = -(12*al**2*ga + e*al**2 - 18*e*al + 48*al - 12*e*ta + 24*ta + e)/(12*al**2)
    g2 = -(24*al**3*de + 3*e*al**3 - e*al**2 - 24*e*al*ga + 48*al*ga - 96*al*ta
           + 36*e*al*ta - 3*e*al - 48*ta**2 + 24*e*ta**2 - 4*e*ta + e)/(24*al**3)
    g3 = -(2880*al**4*ep + 553*e*al**4 - 180*e*al**3 - 2880*e*al**2*de + 5760*al**2*de
           - 11520*al**2*ga + 4320*e*al**2*ga + 120*e*al**2*ta - 490*e*al**2
           - 11520*al*ga*ta + 5760*e*al*ga*ta - 480*e*al*ga - 4320*e*al*ta**2
           + 11520*al*ta**2 + 720*e*al*ta - 180*e*al - 2880*e*ta**3 + 5760*ta**3
           + 720*e*ta**2 - 360*e*ta + 73*e)/(2880*al**4)
    return [g_m1, g0, g1, g2, g3]
# addendum 8: e80 upgraded from the 41-term sum (e-error ~1.5e-50, invisible to
# the dps-50 grid but resolved by the dps-80 residuals as a ~3e-50*d model
# offset) to a 71-term midpoint with e-error <= 72/(142*71!) ~ 6e-101.
# The X3 rational bounds e_lo/e_hi above are unchanged.
S100 = sum((Fraction(1, math.factorial(k)) for k in range(0, 71)), Fraction(0))
tail100 = Fraction(72, 71*math.factorial(71))   # R_70 < 72/(71*71!)
e80 = (Decimal(S100.numerator)/Decimal(S100.denominator)
       + Decimal(tail100.numerator)/Decimal(tail100.denominator)/2)
gs = g_coeffs(e80)
mx = max(abs(g) for g in gs)
gate("X9_coeff_eqns", mx < Decimal("1e-50"),
     f"max |g_i| at closed forms = {float(mx):.2e} (threshold condition to O(d^-4))")

# ---------- X10: T_grid residuals (dps-80 grid) ----------
# output/T_grid80.json: 13 pts, 80 digits, recomputed from the exact threshold
# equation by scripts/make_T_grid80.py (bisection on F(t) = 0, the K8111 G
# closed form divided by C(n,t-1); integer brackets [t_d-1, t_d] for d <= 3000).
# Noise ~2e-73 at d=1e7 (dps-130 cross-check). The shipped dps-50 grid is kept
# as a provenance cross-check: |T80 - T50| <= 100 d^3 1e-50 (its noise law).
with open(os.path.join(HERE, "output", "T_grid.json")) as f:
    T_grid50 = json.load(f)
with open(os.path.join(HERE, "output", "T_grid80.json")) as f:
    T_grid = json.load(f)
al, ta, ga, de, ep, ze = closed_forms(e80)
x10 = True; det = []
for ks, vs in sorted(T_grid.items(), key=lambda kv: int(kv[0])):
    d = Decimal(ks); Tv = Decimal(vs)
    model = al*d + ta + ga/d + de/(d*d) + ep/(d*d*d)
    res = abs(Tv - model)
    bound = Decimal(3)/(d**4)
    det.append(f"d={ks}:|R|={float(res):.2e}")
    if res > bound: x10 = False
    if abs(Tv - Decimal(T_grid50[ks])) > Decimal(100)*d**3*Decimal("1e-50"):
        x10 = False
        det.append(f"d={ks}:T80-vs-T50 out of dps-50 noise law")
gate("X10_Tgrid_residuals", x10,
     "all 13 pts |T(d)-model5| <= 3/d^4 on the dps-80 grid "
     "(|T80-T50| <= 100 d^3 1e-50); " + "; ".join(det))

# ---------- X11: zeta closed form ----------
# g_4 (coefficient of x^5 in x*G) must vanish at the closed forms incl. zeta;
# then the 6-term model must track T(d) at O(d^-5) on the reliable grid points.
def g4_expr(e):
    al, ta, ga, de, ep, ze = closed_forms(e)
    return (-5760*al**5*ze - 1737*e*al**5 + 553*e*al**4 - 8640*e*al**3*de
            + 23040*al**3*de - 11520*al**3*ep + 5760*e*al**3*ep - 240*e*al**3*ga
            - 360*e*al**3*ta + 1470*e*al**3 - 11520*e*al**2*de*ta
            + 23040*al**2*de*ta + 960*e*al**2*de - 5760*e*al**2*ga**2
            + 11520*al**2*ga**2 - 46080*al**2*ga*ta + 17280*e*al**2*ga*ta
            - 1440*e*al**2*ga + 240*e*al**2*ta**2 - 1960*e*al**2*ta
            + 490*e*al**2 - 34560*al*ga*ta**2 + 17280*e*al*ga*ta**2
            - 2880*e*al*ga*ta + 720*e*al*ga - 8640*e*al*ta**3
            + 23040*al*ta**3 + 2160*e*al*ta**2 - 1080*e*al*ta + 219*e*al
            - 5760*e*ta**4 + 11520*ta**4 + 1920*e*ta**3 - 1440*e*ta**2
            + 584*e*ta - 99*e)/(5760*al**5)
g4v = g4_expr(e80)
x11 = abs(g4v) < Decimal("1e-50")
det11 = [f"max|g_4| at closed forms = {float(abs(g4v)):.2e}"]
# 6-term model residuals on the full 13-point dps-80 grid (the old dps-50
# floor ~1e-28 forced d <= 5e5)
r6 = []
worst6 = Decimal(0)
for ks, vs in sorted(T_grid.items(), key=lambda kv: int(kv[0])):
    dd = Decimal(ks)
    Tv = Decimal(vs)
    model6 = al*dd + ta + ga/dd + de/(dd*dd) + ep/(dd**3) + ze/(dd**4)
    res = abs(Tv - model6)
    r6.append(res)
    worst6 = max(worst6, res*dd**5)
    if res > Decimal(3)/(dd**5):
        x11 = False
det11.append(f"6-term |T-model6| <= 3/d^5 on all {len(r6)} pts d=1e3..1e7 "
             f"(worst res*d^5 = {float(worst6):.4f})")
gate("X11_zeta", x11, "; ".join(det11))


# ---------- X12: theta closed form ----------
# theta (d^-5 coefficient of T(d)) is fixed by the g_5 = 0 coefficient
# equation once the L EM model is extended to x^6 (new pieces u^7, S3-B2,
# S5 boundary, S7 integral; all contribute only at O(d^-6), so alpha..zeta
# are unaffected).  scripts/derive_order7.py re-derives the whole chain
# alpha..theta symbolically and proves B = d g_5 / d theta = -1 EXACTLY:
# theta enters g_5 only through the explicit -theta term (Lc[6] and q[6]
# are theta-free; theta reaches 1/t only at x^7), so the g_5 equation is
# linear in theta with constant slope -1.
# (a) g_5 vanishes at the full closed forms (Decimal, prec 60);
# (b) 7-term model residuals <= 2/d^6 on the reliable grid points d <= 2e5;
# (c) 6-term residual R6 satisfies |R6*d^5 - theta| <= 2/d on the same points.
def theta_cf(e):
    num = (-2465087504*e**10 - 14564858268*e**8 - 44899136*e**12
           - 18072925859*e**6 - 3722150894*e**4 - 23754167*e
           + 72490141*e**2 + 507017074*e**3 + 10758364321*e**5
           + 19692333108*e**7 + 493890496*e**11 + 7367675568*e**9)
    den = (-15328051200*e**8 - 1021870080*e**10 - 42918543360*e**6
           - 30656102400*e**4 - 5109350400*e**2 - 92897280
           + 1021870080*e + 15328051200*e**3 + 92897280*e**11
           + 42918543360*e**5 + 30656102400*e**7 + 5109350400*e**9)
    return num/den

def g5_num(al, ta, ga, de, ep, ze, th, e):
    return (
        -701549*al**6*e
        -1451520*al**6*th
        +1451520*ta**5*e
        -5806080*al*ta**3*ga*e
        +2177280*al*ta**4*e
        +4354560*al**2*ta*ga**2*e
        +4354560*al**2*ta**2*de*e
        -6531840*al**2*ta**2*ga*e
        -60480*al**2*ta**3*e
        -2903040*al**3*ga*de*e
        +2177280*al**3*ga**2*e
        -2903040*al**3*ta*ep*e
        +4354560*al**3*ta*de*e
        +120960*al**3*ta*ga*e
        +90720*al**3*ta**2*e
        +1451520*al**4*ze*e
        -2177280*al**4*ep*e
        -60480*al**4*de*e
        -90720*al**4*ga*e
        -139356*al**4*ta*e
        +218862*al**5*e
        -604800*ta**4*e
        -2903040*ta**5
        +1451520*al*ta**2*ga*e
        -725760*al*ta**3*e
        +11612160*al*ta**3*ga
        -5806080*al*ta**4
        -362880*al**2*ga**2*e
        -725760*al**2*ta*de*e
        +1088640*al**2*ta*ga*e
        -8709120*al**2*ta*ga**2
        +740880*al**2*ta**2*e
        -8709120*al**2*ta**2*de
        +17418240*al**2*ta**2*ga
        +241920*al**3*ep*e
        -362880*al**3*de*e
        -493920*al**3*ga*e
        +5806080*al**3*ga*de
        -5806080*al**3*ga**2
        -740880*al**3*ta*e
        +5806080*al**3*ta*ep
        -11612160*al**3*ta*de
        +606333*al**4*e
        -2903040*al**4*ze
        +5806080*al**4*ep
        +604800*ta**3*e
        -725760*al*ta*ga*e
        +544320*al*ta**2*e
        +181440*al**2*de*e
        -272160*al**2*ga*e
        -370440*al**2*ta*e
        +185220*al**3*e
        -367920*ta**2*e
        +147168*al*ga*e
        -220752*al*ta*e
        +112413*al**2*e
        +124740*ta*e
        +37422*al*e
        -18125*e
    )

th80 = theta_cf(e80)
g5v = g5_num(al, ta, ga, de, ep, ze, th80, e80)/(Decimal(1451520)*al**6)
x12 = abs(g5v) < Decimal("1e-50")
det12 = [f"|g_5| at closed forms = {float(abs(g5v)):.2e}"]
r7 = []
for ks, vs in sorted(T_grid.items(), key=lambda kv: int(kv[0])):
    dd = Decimal(ks)
    Tv = Decimal(vs)
    m7 = (al*dd + ta + ga/dd + de/(dd*dd) + ep/(dd**3) + ze/(dd**4)
          + th80/(dd**5))
    if abs(Tv - m7) > Decimal(2)/(dd**6):
        x12 = False
    m6 = al*dd + ta + ga/dd + de/(dd*dd) + ep/(dd**3) + ze/(dd**4)
    if abs((Tv - m6)*dd**5 - th80) > Decimal(2)/dd:
        x12 = False
    r7.append(ks)
det12.append(f"7-term |T-m7| <= 2/d^6 and |R6*d^5 - theta| <= 2/d on "
             f"all {len(r7)} pts (d={r7[0]}..{r7[-1]})")
gate("X12_theta", x12, "; ".join(det12))


# ---------- X13: kappa closed form ----------
# kappa (d^-6 coefficient of T(d)) from the g_6 = 0 equation with the L EM
# model extended to x^7 (pieces u^8, S4-B2 -(d-1)^4/12 D5, S6 boundary
# -(d-1)^6/12 D6, S8 integral -(d-1)^8/56 D7; all start at O(d^-7)).
# scripts/derive_order8.py re-derives the chain alpha..kappa symbolically
# (26 s) and proves B8 = d g_6 / d kappa = -1 EXACTLY (kappa enters g_6 only
# through the explicit -kappa term; Lc[7] and q[7] are kappa-free), plus the
# independent L-model check: the 7-term L-mismatch constant equals the
# series coefficient Lc[7] = 15.1007478... (observed 15.10).
# (a) the ka-free part of g_6 at the closed forms equals kappa (94-term
#     polynomial / (2903040*alpha^7), machine-generated, Decimal prec 60);
# (b) 8-term model residuals <= 3/d^7 on the reliable grid points d <= 5e4;
# (c) 7-term residual R7 satisfies |R7*d^6 - kappa| <= 3/d on the same points
#     (algebraically identical to (b): (R7*d^6-kappa)*d == R8*d^7).
def kappa_cf(e):
    num = (-192404777368*e**10 - 22587478048*e**12 - 374459275014*e**8
           - 293170560*e**14 - 140438800327*e**6 - 14906699596*e**3
           - 441379237*e + 4095002465*e**2 + 21628788644*e**4
           + 18462571979*e**5 + 296484514830*e**7 + 3811217280*e**13
           + 320424930744*e**9 + 80630541728*e**11)
    den = (-106274488320*e**10 - 478235197440*e**8 - 4830658560*e**12
           - 637646929920*e**6 - 265686220800*e**4 - 28983951360*e**2
           - 371589120 + 4830658560*e + 106274488320*e**3
           + 478235197440*e**5 + 371589120*e**13 + 637646929920*e**7
           + 28983951360*e**11 + 265686220800*e**9)
    return num/den

def g6_num(al, ta, ga, de, ep, ze, th, e):
    return (
        -2290395*al**7*e
        +701549*al**6*e
        -437724*al**5*ta*e
        -278712*al**5*ga*e
        -181440*al**5*de*e
        -120960*al**5*ep*e
        -4354560*al**5*ze*e
        +11612160*al**5*ze
        +2903040*al**5*th*e
        -5806080*al**5*th
        +2123037*al**5*e
        +278712*al**4*ta**2*e
        +362880*al**4*ta*ga*e
        +241920*al**4*ta*de*e
        +8709120*al**4*ta*ep*e
        -23224320*al**4*ta*ep
        -5806080*al**4*ta*ze*e
        +11612160*al**4*ta*ze
        -2425332*al**4*ta*e
        +120960*al**4*ga**2*e
        +8709120*al**4*ga*de*e
        -23224320*al**4*ga*de
        -5806080*al**4*ga*ep*e
        +11612160*al**4*ga*ep
        -1481760*al**4*ga*e
        -2903040*al**4*de**2*e
        +5806080*al**4*de**2
        -987840*al**4*de*e
        -725760*al**4*ep*e
        +483840*al**4*ze*e
        +606333*al**4*e
        -181440*al**3*ta**3*e
        -362880*al**3*ta**2*ga*e
        -13063680*al**3*ta**2*de*e
        +34836480*al**3*ta**2*de
        +8709120*al**3*ta**2*ep*e
        -17418240*al**3*ta**2*ep
        +2222640*al**3*ta**2*e
        -13063680*al**3*ta*ga**2*e
        +34836480*al**3*ta*ga**2
        +17418240*al**3*ta*ga*de*e
        -34836480*al**3*ta*ga*de
        +2963520*al**3*ta*ga*e
        +2177280*al**3*ta*de*e
        -1451520*al**3*ta*ep*e
        -1111320*al**3*ta*e
        +2903040*al**3*ga**3*e
        -5806080*al**3*ga**3
        +1088640*al**3*ga**2*e
        -1451520*al**3*ga*de*e
        -740880*al**3*ga*e
        -544320*al**3*de*e
        +362880*al**3*ep*e
        +337239*al**3*e
        +120960*al**2*ta**4*e
        +17418240*al**2*ta**3*ga*e
        -46448640*al**2*ta**3*ga
        -11612160*al**2*ta**3*de*e
        +23224320*al**2*ta**3*de
        -1975680*al**2*ta**3*e
        -17418240*al**2*ta**2*ga**2*e
        +34836480*al**2*ta**2*ga**2
        -4354560*al**2*ta**2*ga*e
        +2903040*al**2*ta**2*de*e
        +1481760*al**2*ta**2*e
        +2903040*al**2*ta*ga**2*e
        +2177280*al**2*ta*ga*e
        -1451520*al**2*ta*de*e
        -899304*al**2*ta*e
        -725760*al**2*ga**2*e
        -441504*al**2*ga*e
        +294336*al**2*de*e
        +213759*al**2*e
        -4354560*al*ta**5*e
        +11612160*al*ta**5
        +14515200*al*ta**4*ga*e
        -29030400*al*ta**4*ga
        +1814400*al*ta**4*e
        -4838400*al*ta**3*ga*e
        -1814400*al*ta**3*e
        +3628800*al*ta**2*ga*e
        +1103760*al*ta**2*e
        -1471680*al*ta*ga*e
        -374220*al*ta*e
        +249480*al*ga*e
        +54375*al*e
        -2903040*ta**6*e
        +5806080*ta**6
        +1451520*ta**5*e
        -1814400*ta**4*e
        +1471680*ta**3*e
        -748440*ta**2*e
        +217500*ta*e
        -27625*e
    )

ka80 = kappa_cf(e80)
g6v = g6_num(al, ta, ga, de, ep, ze, th80, e80)/(Decimal(2903040)*al**7)
x13 = abs(g6v - ka80) < Decimal("1e-50")
det13 = [f"|g_6 ka-free part - kappa| = {float(abs(g6v-ka80)):.2e}"]
r8 = []
for ks, vs in sorted(T_grid.items(), key=lambda kv: int(kv[0])):
    dd = Decimal(ks)
    Tv = Decimal(vs)
    m8 = (al*dd + ta + ga/dd + de/(dd*dd) + ep/(dd**3) + ze/(dd**4)
          + th80/(dd**5) + ka80/(dd**6))
    m7 = (al*dd + ta + ga/dd + de/(dd*dd) + ep/(dd**3) + ze/(dd**4)
          + th80/(dd**5))
    if abs(Tv - m8) > Decimal(3)/(dd**7):
        x13 = False
    if abs((Tv - m7)*dd**6 - ka80) > Decimal(3)/dd:
        x13 = False
    r8.append(ks)
det13.append(f"8-term |T-m8| <= 3/d^7 and |R7*d^6 - kappa| <= 3/d on "
             f"all {len(r8)} pts (d={r8[0]}..{r8[-1]})")
gate("X13_kappa", x13, "; ".join(det13))

# ---------- X14: lambda closed form ----------
# lambda (d^-7 coefficient of T(d)) from the g_7 = 0 equation with the L EM
# model extended to x^8: new pieces u^9, S5-B2 +(d-1)^5/12 D6, S7 boundary
# +(d-1)^7/14 D7, S9 integral +(d-1)^9/72 D8, and the first H (Stirling)
# piece +(d-1)(1/120)(1/Bm^4 - 1/(A0-1)^4) (all start at O(d^-8)).
# scripts/derive_order9.py re-derives the chain alpha..lambda symbolically
# (~60 s) and proves B9 = d g_7 / d lambda = -1 EXACTLY (third instance of
# the structural identity: the new coefficient enters its equation only
# through the explicit -lambda term; Lc[8] and q[8] are lambda-free), plus
# two independent numeric confirmations of the 1/120 H piece: the observed
# 8-term L-mismatch constants (27.4062/27.3912/27.3836 at d=2000/5000/20000)
# equal the series coefficient Lc[8] = 27.3811454... with a 1/d tail, and
# the 9-term L model tracks the exact gamma-form L at O(d^-9) only with the
# piece present (mismatch*D^8 proportional to 1/d, Lc[9] ~ 50).
# (a) the lambda-free part of g_7 at the closed forms equals lambda
#     (147-term polynomial / (696729600*alpha^8), machine-generated);
# (b) 9-term model residuals <= 3/d^8 on all 13 dps-80 grid points
#     (the old dps-50 noise floor forced d <= 2e4);
# (c) 8-term residual R8 satisfies |R8*d^7 - lambda| <= 3/d on the same
#     points (algebraically identical to (b)); the residual tail gives the
#     d^-8 coefficient observation mu ~ -2.55.
def lambda_cf(e):
    num = (-279718579851744*e**12 - 24069114534400*e**14
           - 761255921351280*e**10 - 233512806656*e**16
           - 365473064677873*e**8 - 55864891424993*e**7
           - 256906710755685*e**5 - 42434978210787*e**3
           - 628979079751*e + 7760302317097*e**2
           + 133351694107565*e**4 + 280161692211627*e**6
           + 712666463103120*e**9 + 3502692099840*e**15
           + 549045787470880*e**11 + 100094786250240*e**13)
    den = (-81155063808000*e**12 - 535623421132800*e**10
           - 1147764473856000*e**8 - 2675441664000*e**14
           - 892705701888000*e**6 - 243465191424000*e**4
           - 18728091648000*e**2 - 178362777600 + 2675441664000*e
           + 81155063808000*e**3 + 535623421132800*e**5
           + 178362777600*e**15 + 1147764473856000*e**7
           + 892705701888000*e**9 + 18728091648000*e**13
           + 243465191424000*e**11)
    return num/den

def g7_num(al, ta, ga, de, ep, ze, th, ka, e):
    return (
        -912159401*al**8*e
        +274847400*al**7*e
        -168371760*al**6*ta*e
        -105053760*al**6*ga*e
        -66890880*al**6*de*e
        -43545600*al**6*ep*e
        -29030400*al**6*ze*e
        -1045094400*al**6*th*e
        +2786918400*al**6*th
        +696729600*al**6*ka*e
        -1393459200*al**6*ka
        +934274500*al**6*e
        +105053760*al**5*ta**2*e
        +133781760*al**5*ta*ga*e
        +87091200*al**5*ta*de*e
        +58060800*al**5*ta*ep*e
        +2090188800*al**5*ta*ze*e
        -5573836800*al**5*ta*ze
        -1393459200*al**5*ta*th*e
        +2786918400*al**5*ta*th
        -1019057760*al**5*ta*e
        +43545600*al**5*ga**2*e
        +58060800*al**5*ga*de*e
        +2090188800*al**5*ga*ep*e
        -5573836800*al**5*ga*ep
        -1393459200*al**5*ga*ze*e
        +2786918400*al**5*ga*ze
        -582079680*al**5*ga*e
        +1045094400*al**5*de**2*e
        -2786918400*al**5*de**2
        -1393459200*al**5*de*ep*e
        +2786918400*al**5*de*ep
        -355622400*al**5*de*e
        -237081600*al**5*ep*e
        -174182400*al**5*ze*e
        +116121600*al**5*th*e
        +254764440*al**5*e
        -66890880*al**4*ta**3*e
        -130636800*al**4*ta**2*ga*e
        -87091200*al**4*ta**2*de*e
        -3135283200*al**4*ta**2*ep*e
        +8360755200*al**4*ta**2*ep
        +2090188800*al**4*ta**2*ze*e
        -4180377600*al**4*ta**2*ze
        +873119520*al**4*ta**2*e
        -87091200*al**4*ta*ga**2*e
        -6270566400*al**4*ta*ga*de*e
        +16721510400*al**4*ta*ga*de
        +4180377600*al**4*ta*ga*ep*e
        -8360755200*al**4*ta*ga*ep
        +1066867200*al**4*ta*ga*e
        +2090188800*al**4*ta*de**2*e
        -4180377600*al**4*ta*de**2
        +711244800*al**4*ta*de*e
        +522547200*al**4*ta*ep*e
        -348364800*al**4*ta*ze*e
        -436559760*al**4*ta*e
        -1045094400*al**4*ga**3*e
        +2786918400*al**4*ga**3
        +2090188800*al**4*ga**2*de*e
        -4180377600*al**4*ga**2*de
        +355622400*al**4*ga**2*e
        +522547200*al**4*ga*de*e
        -348364800*al**4*ga*ep*e
        -266716800*al**4*ga*e
        -174182400*al**4*de**2*e
        -177811200*al**4*de*e
        -130636800*al**4*ep*e
        +87091200*al**4*ze*e
        +102535818*al**4*e
        +43545600*al**3*ta**4*e
        +116121600*al**3*ta**3*ga*e
        +4180377600*al**3*ta**3*de*e
        -11147673600*al**3*ta**3*de
        -2786918400*al**3*ta**3*ep*e
        +5573836800*al**3*ta**3*ep
        -711244800*al**3*ta**3*e
        +6270566400*al**3*ta**2*ga**2*e
        -16721510400*al**3*ta**2*ga**2
        -8360755200*al**3*ta**2*ga*de*e
        +16721510400*al**3*ta**2*ga*de
        -1422489600*al**3*ta**2*ga*e
        -1045094400*al**3*ta**2*de*e
        +696729600*al**3*ta**2*ep*e
        +533433600*al**3*ta**2*e
        -2786918400*al**3*ta*ga**3*e
        +5573836800*al**3*ta*ga**3
        -1045094400*al**3*ta*ga**2*e
        +1393459200*al**3*ta*ga*de*e
        +711244800*al**3*ta*ga*e
        +522547200*al**3*ta*de*e
        -348364800*al**3*ta*ep*e
        -323749440*al**3*ta*e
        +232243200*al**3*ga**3*e
        +261273600*al**3*ga**2*e
        -348364800*al**3*ga*de*e
        -215832960*al**3*ga*e
        -105960960*al**3*de*e
        +70640640*al**3*ep*e
        +76953240*al**3*e
        -29030400*al**2*ta**5*e
        -5225472000*al**2*ta**4*ga*e
        +13934592000*al**2*ta**4*ga
        +3483648000*al**2*ta**4*de*e
        -6967296000*al**2*ta**4*de
        +592704000*al**2*ta**4*e
        +6967296000*al**2*ta**3*ga**2*e
        -13934592000*al**2*ta**3*ga**2
        +1741824000*al**2*ta**3*ga*e
        -1161216000*al**2*ta**3*de*e
        -592704000*al**2*ta**3*e
        -1741824000*al**2*ta**2*ga**2*e
        -1306368000*al**2*ta**2*ga*e
        +870912000*al**2*ta**2*de*e
        +539582400*al**2*ta**2*e
        +870912000*al**2*ta*ga**2*e
        +529804800*al**2*ta*ga*e
        -353203200*al**2*ta*de*e
        -256510800*al**2*ta*e
        -176601600*al**2*ga**2*e
        -89812800*al**2*ga*e
        +59875200*al**2*de*e
        +49694020*al**2*e
        +1045094400*al*ta**6*e
        -2786918400*al*ta**6
        -4180377600*al*ta**5*ga*e
        +8360755200*al*ta**5*ga
        -522547200*al*ta**5*e
        +1741824000*al*ta**4*ga*e
        +653184000*al*ta**4*e
        -1741824000*al*ta**3*ga*e
        -529804800*al*ta**3*e
        +1059609600*al*ta**2*ga*e
        +269438400*al*ta**2*e
        -359251200*al*ta*ga*e
        -78300000*al*ta*e
        +52200000*al*ga*e
        +9945000*al*e
        +696729600*ta**7*e
        -1393459200*ta**7
        -406425600*ta**6*e
        +609638400*ta**5*e
        -618105600*ta**4*e
        +419126400*ta**3*e
        -182700000*ta**2*e
        +46410000*ta*e
        -5233001*e
    )/(696729600*al**8)


def mu_cf(e):
    num = (
           -1572728166912*e**18
           +26736378837504*e**17
           -209174733579008*e**16
           +994698427126528*e**15
           -3190302865822400*e**14
           +7200976563035840*e**13
           -11436056320532992*e**12
           +11904717786102272*e**11
           -5311731225159962*e**10
           -6430590831701318*e**9
           +16343844530767231*e**8
           -18637877401842735*e**7
           +13925976023627511*e**6
           -7273598226525831*e**5
           +2652265061124173*e**4
           -647224608135709*e**3
           +95352810093143*e**2
           -6430855471335*e
    )
    den = (
           +713451110400*e**17
           -12128668876800*e**16
           +97029351014400*e**15
           -485146755072000*e**14
           +1698013642752000*e**13
           -4414835471155200*e**12
           +8829670942310400*e**11
           -13875197195059200*e**10
           +17343996493824000*e**9
           -17343996493824000*e**8
           +13875197195059200*e**7
           -8829670942310400*e**6
           +4414835471155200*e**5
           -1698013642752000*e**4
           +485146755072000*e**3
           -97029351014400*e**2
           +12128668876800*e
           -713451110400
    )
    return num/den


def g8_num(al, ta, ga, de, ep, ze, th, ka, lm, e):
    return (
        -3071734701*al**9*e
        +912159401*al**8*e
        -549694800*al**7*ta*e
        -336743520*al**7*ga*e
        -210107520*al**7*de*e
        -133781760*al**7*ep*e
        -87091200*al**7*ze*e
        -58060800*al**7*th*e
        -2090188800*al**7*ka*e
        +5573836800*al**7*ka
        +1393459200*al**7*lm*e
        -2786918400*al**7*lm
        +3529153500*al**7*e
        +336743520*al**6*ta**2*e
        +420215040*al**6*ta*ga*e
        +267563520*al**6*ta*de*e
        +174182400*al**6*ta*ep*e
        +116121600*al**6*ta*ze*e
        +4180377600*al**6*ta*th*e
        -11147673600*al**6*ta*th
        -2786918400*al**6*ta*ka*e
        +5573836800*al**6*ta*ka
        -3737098000*al**6*ta*e
        +133781760*al**6*ga**2*e
        +174182400*al**6*ga*de*e
        +116121600*al**6*ga*ep*e
        +4180377600*al**6*ga*ze*e
        -11147673600*al**6*ga*ze
        -2786918400*al**6*ga*th*e
        +5573836800*al**6*ga*th
        -2038115520*al**6*ga*e
        +58060800*al**6*de**2*e
        +4180377600*al**6*de*ep*e
        -11147673600*al**6*de*ep
        -2786918400*al**6*de*ze*e
        +5573836800*al**6*de*ze
        -1164159360*al**6*de*e
        -1393459200*al**6*ep**2*e
        +2786918400*al**6*ep**2
        -711244800*al**6*ep*e
        -474163200*al**6*ze*e
        -348364800*al**6*th*e
        +232243200*al**6*ka*e
        +934274500*al**6*e
        -210107520*al**5*ta**3*e
        -401345280*al**5*ta**2*ga*e
        -261273600*al**5*ta**2*de*e
        -174182400*al**5*ta**2*ep*e
        -6270566400*al**5*ta**2*ze*e
        +16721510400*al**5*ta**2*ze
        +4180377600*al**5*ta**2*th*e
        -8360755200*al**5*ta**2*th
        +3057173280*al**5*ta**2*e
        -261273600*al**5*ta*ga**2*e
        -348364800*al**5*ta*ga*de*e
        -12541132800*al**5*ta*ga*ep*e
        +33443020800*al**5*ta*ga*ep
        +8360755200*al**5*ta*ga*ze*e
        -16721510400*al**5*ta*ga*ze
        +3492478080*al**5*ta*ga*e
        -6270566400*al**5*ta*de**2*e
        +16721510400*al**5*ta*de**2
        +8360755200*al**5*ta*de*ep*e
        -16721510400*al**5*ta*de*ep
        +2133734400*al**5*ta*de*e
        +1422489600*al**5*ta*ep*e
        +1045094400*al**5*ta*ze*e
        -696729600*al**5*ta*th*e
        -1528586640*al**5*ta*e
        -58060800*al**5*ga**3*e
        -6270566400*al**5*ga**2*de*e
        +16721510400*al**5*ga**2*de
        +4180377600*al**5*ga**2*ep*e
        -8360755200*al**5*ga**2*ep
        +1066867200*al**5*ga**2*e
        +4180377600*al**5*ga*de**2*e
        -8360755200*al**5*ga*de**2
        +1422489600*al**5*ga*de*e
        +1045094400*al**5*ga*ep*e
        -696729600*al**5*ga*ze*e
        -873119520*al**5*ga*e
        +522547200*al**5*de**2*e
        -696729600*al**5*de*ep*e
        -533433600*al**5*de*e
        -355622400*al**5*ep*e
        -261273600*al**5*ze*e
        +174182400*al**5*th*e
        +194386122*al**5*e
        +133781760*al**4*ta**4*e
        +348364800*al**4*ta**3*ga*e
        +232243200*al**4*ta**3*de*e
        +8360755200*al**4*ta**3*ep*e
        -22295347200*al**4*ta**3*ep
        -5573836800*al**4*ta**3*ze*e
        +11147673600*al**4*ta**3*ze
        -2328318720*al**4*ta**3*e
        +348364800*al**4*ta**2*ga**2*e
        +25082265600*al**4*ta**2*ga*de*e
        -66886041600*al**4*ta**2*ga*de
        -16721510400*al**4*ta**2*ga*ep*e
        +33443020800*al**4*ta**2*ga*ep
        -4267468800*al**4*ta**2*ga*e
        -8360755200*al**4*ta**2*de**2*e
        +16721510400*al**4*ta**2*de**2
        -2844979200*al**4*ta**2*de*e
        -2090188800*al**4*ta**2*ep*e
        +1393459200*al**4*ta**2*ze*e
        +1746239040*al**4*ta**2*e
        +8360755200*al**4*ta*ga**3*e
        -22295347200*al**4*ta*ga**3
        -16721510400*al**4*ta*ga**2*de*e
        +33443020800*al**4*ta*ga**2*de
        -2844979200*al**4*ta*ga**2*e
        -4180377600*al**4*ta*ga*de*e
        +2786918400*al**4*ta*ga*ep*e
        +2133734400*al**4*ta*ga*e
        +1393459200*al**4*ta*de**2*e
        +1422489600*al**4*ta*de*e
        +1045094400*al**4*ta*ep*e
        -696729600*al**4*ta*ze*e
        -820286544*al**4*ta*e
        -1393459200*al**4*ga**4*e
        +2786918400*al**4*ga**4
        -696729600*al**4*ga**3*e
        +1393459200*al**4*ga**2*de*e
        +711244800*al**4*ga**2*e
        +1045094400*al**4*ga*de*e
        -696729600*al**4*ga*ep*e
        -647498880*al**4*ga*e
        -348364800*al**4*de**2*e
        -431665920*al**4*de*e
        -211921920*al**4*ep*e
        +141281280*al**4*ze*e
        +162087534*al**4*e
        -87091200*al**3*ta**5*e
        -290304000*al**3*ta**4*ga*e
        -10450944000*al**3*ta**4*de*e
        +27869184000*al**3*ta**4*de
        +6967296000*al**3*ta**4*ep*e
        -13934592000*al**3*ta**4*ep
        +1778112000*al**3*ta**4*e
        -20901888000*al**3*ta**3*ga**2*e
        +55738368000*al**3*ta**3*ga**2
        +27869184000*al**3*ta**3*ga*de*e
        -55738368000*al**3*ta**3*ga*de
        +4741632000*al**3*ta**3*ga*e
        +3483648000*al**3*ta**3*de*e
        -2322432000*al**3*ta**3*ep*e
        -1778112000*al**3*ta**3*e
        +13934592000*al**3*ta**2*ga**3*e
        -27869184000*al**3*ta**2*ga**3
        +5225472000*al**3*ta**2*ga**2*e
        -6967296000*al**3*ta**2*ga*de*e
        -3556224000*al**3*ta**2*ga*e
        -2612736000*al**3*ta**2*de*e
        +1741824000*al**3*ta**2*ep*e
        +1618747200*al**3*ta**2*e
        -2322432000*al**3*ta*ga**3*e
        -2612736000*al**3*ta*ga**2*e
        +3483648000*al**3*ta*ga*de*e
        +2158329600*al**3*ta*ga*e
        +1059609600*al**3*ta*de*e
        -706406400*al**3*ta*ep*e
        -769532400*al**3*ta*e
        +580608000*al**3*ga**3*e
        +529804800*al**3*ga**2*e
        -706406400*al**3*ga*de*e
        -513021600*al**3*ga*e
        -179625600*al**3*de*e
        +119750400*al**3*ep*e
        +149082060*al**3*e
        +58060800*al**2*ta**6*e
        +12541132800*al**2*ta**5*ga*e
        -33443020800*al**2*ta**5*ga
        -8360755200*al**2*ta**5*de*e
        +16721510400*al**2*ta**5*de
        -1422489600*al**2*ta**5*e
        -20901888000*al**2*ta**4*ga**2*e
        +41803776000*al**2*ta**4*ga**2
        -5225472000*al**2*ta**4*ga*e
        +3483648000*al**2*ta**4*de*e
        +1778112000*al**2*ta**4*e
        +6967296000*al**2*ta**3*ga**2*e
        +5225472000*al**2*ta**3*ga*e
        -3483648000*al**2*ta**3*de*e
        -2158329600*al**2*ta**3*e
        -5225472000*al**2*ta**2*ga**2*e
        -3178828800*al**2*ta**2*ga*e
        +2119219200*al**2*ta**2*de*e
        +1539064800*al**2*ta**2*e
        +2119219200*al**2*ta*ga**2*e
        +1077753600*al**2*ta*ga*e
        -718502400*al**2*ta*de*e
        -596328240*al**2*ta*e
        -359251200*al**2*ga**2*e
        -156600000*al**2*ga*e
        +104400000*al**2*de*e
        +97219700*al**2*e
        -2090188800*al*ta**7*e
        +5573836800*al*ta**7
        +9754214400*al*ta**6*ga*e
        -19508428800*al*ta**6*ga
        +1219276800*al*ta**6*e
        -4877107200*al*ta**5*ga*e
        -1828915200*al*ta**5*e
        +6096384000*al*ta**4*ga*e
        +1854316800*al*ta**4*e
        -4944844800*al*ta**3*ga*e
        -1257379200*al*ta**3*e
        +2514758400*al*ta**2*ga*e
        +548100000*al*ta**2*e
        -730800000*al*ta*ga*e
        -139230000*al*ta*e
        +92820000*al*ga*e
        +15699003*al*e
        -1393459200*ta**8*e
        +2786918400*ta**8
        +928972800*ta**7*e
        -1625702400*ta**6*e
        +1977937920*ta**5*e
        -1676505600*ta**4*e
        +974400000*ta**3*e
        -371280000*ta**2*e
        +83728016*ta*e
        -8485967*e
    )/(1393459200*al**9)

def nu_cf(e):
    num = (
           -708186493502464*e**20
           +13455543376546816*e**19
           -118150778397382400*e**18
           +633154540866327808*e**17
           -2296104029507550848*e**16
           +5866466575723916160*e**15
           -10480258751539116000*e**14
           +11795876521224055200*e**13
           -3371817026535928980*e**12
           -17091280031219582980*e**11
           +42161357786961070693*e**10
           -58143513367056532127*e**9
           +56480542977640061456*e**8
           -40858257509753512008*e**7
           +22284917516684987330*e**6
           -9082469624725686174*e**5
           +2690139210768049276*e**4
           -548174435577053116*e**3
           +68843890873198145*e**2
           -4022569991700187*e
    )
    den = (
           +188351093145600*e**19
           -3578670769766400*e**18
           +32208036927897600*e**17
           -182512209258086400*e**16
           +730048837032345600*e**15
           -2190146511097036800*e**14
           +5110341859226419200*e**13
           -9490634881420492800*e**12
           +14235952322130739200*e**11
           -17399497282604236800*e**10
           +17399497282604236800*e**9
           -14235952322130739200*e**8
           +9490634881420492800*e**7
           -5110341859226419200*e**6
           +2190146511097036800*e**5
           -730048837032345600*e**4
           +182512209258086400*e**3
           -32208036927897600*e**2
           +3578670769766400*e
           -188351093145600
    )
    return num/den


def g9_num(al, ta, ga, de, ep, ze, th, ka, lm, mu, e):
    return (
        -691588372561*al**10*e
        +202734490266*al**9*e
        -120405040932*al**8*ta*e
        -72559713600*al**8*ga*e
        -44450144640*al**8*de*e
        -27734192640*al**8*ep*e
        -17659192320*al**8*ze*e
        -11496038400*al**8*th*e
        -7664025600*al**8*ka*e
        -275904921600*al**8*lm*e
        +735746457600*al**8*lm
        +183936614400*al**8*mu*e
        -367873228800*al**8*mu
        +896141675011*al**8*e
        +72559713600*al**7*ta**2*e
        +88900289280*al**7*ta*ga*e
        +55468385280*al**7*ta*de*e
        +35318384640*al**7*ta*ep*e
        +22992076800*al**7*ta*ze*e
        +15328051200*al**7*ta*th*e
        +551809843200*al**7*ta*ka*e
        -1471492915200*al**7*ta*ka
        -367873228800*al**7*ta*lm*e
        +735746457600*al**7*ta*lm
        -931696524000*al**7*ta*e
        +27734192640*al**7*ga**2*e
        +35318384640*al**7*ga*de*e
        +22992076800*al**7*ga*ep*e
        +15328051200*al**7*ga*ze*e
        +551809843200*al**7*ga*th*e
        -1471492915200*al**7*ga*th
        -367873228800*al**7*ga*ka*e
        +735746457600*al**7*ga*ka
        -493296936000*al**7*ga*e
        +11496038400*al**7*de**2*e
        +15328051200*al**7*de*ep*e
        +551809843200*al**7*de*ze*e
        -1471492915200*al**7*de*ze
        -367873228800*al**7*de*th*e
        +735746457600*al**7*de*th
        -269031248640*al**7*de*e
        +275904921600*al**7*ep**2*e
        -735746457600*al**7*ep**2
        -367873228800*al**7*ep*ze*e
        +735746457600*al**7*ep*ze
        -153669035520*al**7*ep*e
        -93884313600*al**7*ze*e
        -62589542400*al**7*th*e
        -45984153600*al**7*ka*e
        +30656102400*al**7*lm*e
        +232924131000*al**7*e
        -44450144640*al**6*ta**3*e
        -83202577920*al**6*ta**2*ga*e
        -52977576960*al**6*ta**2*de*e
        -34488115200*al**6*ta**2*ep*e
        -22992076800*al**6*ta**2*ze*e
        -827714764800*al**6*ta**2*th*e
        +2207239372800*al**6*ta**2*th
        +551809843200*al**6*ta**2*ka*e
        -1103619686400*al**6*ta**2*ka
        +739945404000*al**6*ta**2*e
        -52977576960*al**6*ta*ga**2*e
        -68976230400*al**6*ta*ga*de*e
        -45984153600*al**6*ta*ga*ep*e
        -1655429529600*al**6*ta*ga*ze*e
        +4414478745600*al**6*ta*ga*ze
        +1103619686400*al**6*ta*ga*th*e
        -2207239372800*al**6*ta*ga*th
        +807093745920*al**6*ta*ga*e
        -22992076800*al**6*ta*de**2*e
        -1655429529600*al**6*ta*de*ep*e
        +4414478745600*al**6*ta*de*ep
        +1103619686400*al**6*ta*de*ze*e
        -2207239372800*al**6*ta*de*ze
        +461007106560*al**6*ta*de*e
        +551809843200*al**6*ta*ep**2*e
        -1103619686400*al**6*ta*ep**2
        +281652940800*al**6*ta*ep*e
        +187768627200*al**6*ta*ze*e
        +137952460800*al**6*ta*th*e
        -91968307200*al**6*ta*ka*e
        -369972702000*al**6*ta*e
        -11496038400*al**6*ga**3*e
        -22992076800*al**6*ga**2*de*e
        -827714764800*al**6*ga**2*ep*e
        +2207239372800*al**6*ga**2*ep
        +551809843200*al**6*ga**2*ze*e
        -1103619686400*al**6*ga**2*ze
        +230503553280*al**6*ga**2*e
        -827714764800*al**6*ga*de**2*e
        +2207239372800*al**6*ga*de**2
        +1103619686400*al**6*ga*de*ep*e
        -2207239372800*al**6*ga*de*ep
        +281652940800*al**6*ga*de*e
        +187768627200*al**6*ga*ep*e
        +137952460800*al**6*ga*ze*e
        -91968307200*al**6*ga*th*e
        -201773436480*al**6*ga*e
        +183936614400*al**6*de**3*e
        -367873228800*al**6*de**3
        +93884313600*al**6*de**2*e
        +137952460800*al**6*de*ep*e
        -91968307200*al**6*de*ze*e
        -115251776640*al**6*de*e
        -45984153600*al**6*ep**2*e
        -70413235200*al**6*ep*e
        -46942156800*al**6*ze*e
        -34488115200*al**6*th*e
        +22992076800*al**6*ka*e
        -1132381426*al**6*e
        +27734192640*al**5*ta**4*e
        +70636769280*al**5*ta**3*ga*e
        +45984153600*al**5*ta**3*de*e
        +30656102400*al**5*ta**3*ep*e
        +1103619686400*al**5*ta**3*ze*e
        -2942985830400*al**5*ta**3*ze
        -735746457600*al**5*ta**3*th*e
        +1471492915200*al**5*ta**3*th
        -538062497280*al**5*ta**3*e
        +68976230400*al**5*ta**2*ga**2*e
        +91968307200*al**5*ta**2*ga*de*e
        +3310859059200*al**5*ta**2*ga*ep*e
        -8828957491200*al**5*ta**2*ga*ep
        -2207239372800*al**5*ta**2*ga*ze*e
        +4414478745600*al**5*ta**2*ga*ze
        -922014213120*al**5*ta**2*ga*e
        +1655429529600*al**5*ta**2*de**2*e
        -4414478745600*al**5*ta**2*de**2
        -2207239372800*al**5*ta**2*de*ep*e
        +4414478745600*al**5*ta**2*de*ep
        -563305881600*al**5*ta**2*de*e
        -375537254400*al**5*ta**2*ep*e
        -275904921600*al**5*ta**2*ze*e
        +183936614400*al**5*ta**2*th*e
        +403546872960*al**5*ta**2*e
        +30656102400*al**5*ta*ga**3*e
        +3310859059200*al**5*ta*ga**2*de*e
        -8828957491200*al**5*ta*ga**2*de
        -2207239372800*al**5*ta*ga**2*ep*e
        +4414478745600*al**5*ta*ga**2*ep
        -563305881600*al**5*ta*ga**2*e
        -2207239372800*al**5*ta*ga*de**2*e
        +4414478745600*al**5*ta*ga*de**2
        -751074508800*al**5*ta*ga*de*e
        -551809843200*al**5*ta*ga*ep*e
        +367873228800*al**5*ta*ga*ze*e
        +461007106560*al**5*ta*ga*e
        -275904921600*al**5*ta*de**2*e
        +367873228800*al**5*ta*de*ep*e
        +281652940800*al**5*ta*de*e
        +187768627200*al**5*ta*ep*e
        +137952460800*al**5*ta*ze*e
        -91968307200*al**5*ta*th*e
        -102635872416*al**5*ta*e
        +275904921600*al**5*ga**4*e
        -735746457600*al**5*ga**4
        -735746457600*al**5*ga**3*de*e
        +1471492915200*al**5*ga**3*de
        -125179084800*al**5*ga**3*e
        -275904921600*al**5*ga**2*de*e
        +183936614400*al**5*ga**2*ep*e
        +140826470400*al**5*ga**2*e
        +183936614400*al**5*ga*de**2*e
        +187768627200*al**5*ga*de*e
        +137952460800*al**5*ga*ep*e
        -91968307200*al**5*ga*ze*e
        -108277823808*al**5*ga*e
        +68976230400*al**5*de**2*e
        -91968307200*al**5*de*ep*e
        -85469852160*al**5*de*e
        -56979901440*al**5*ep*e
        -27973693440*al**5*ze*e
        +18649128960*al**5*th*e
        +4859546076*al**5*e
        -17659192320*al**4*ta**5*e
        -57480192000*al**4*ta**4*ga*e
        -38320128000*al**4*ta**4*de*e
        -1379524608000*al**4*ta**4*ep*e
        +3678732288000*al**4*ta**4*ep
        +919683072000*al**4*ta**4*ze*e
        -1839366144000*al**4*ta**4*ze
        +384172588800*al**4*ta**4*e
        -76640256000*al**4*ta**3*ga**2*e
        -5518098432000*al**4*ta**3*ga*de*e
        +14714929152000*al**4*ta**3*ga*de
        +3678732288000*al**4*ta**3*ga*ep*e
        -7357464576000*al**4*ta**3*ga*ep
        +938843136000*al**4*ta**3*ga*e
        +1839366144000*al**4*ta**3*de**2*e
        -3678732288000*al**4*ta**3*de**2
        +625895424000*al**4*ta**3*de*e
        +459841536000*al**4*ta**3*ep*e
        -306561024000*al**4*ta**3*ze*e
        -384172588800*al**4*ta**3*e
        -2759049216000*al**4*ta**2*ga**3*e
        +7357464576000*al**4*ta**2*ga**3
        +5518098432000*al**4*ta**2*ga**2*de*e
        -11036196864000*al**4*ta**2*ga**2*de
        +938843136000*al**4*ta**2*ga**2*e
        +1379524608000*al**4*ta**2*ga*de*e
        -919683072000*al**4*ta**2*ga*ep*e
        -704132352000*al**4*ta**2*ga*e
        -459841536000*al**4*ta**2*de**2*e
        -469421568000*al**4*ta**2*de*e
        -344881152000*al**4*ta**2*ep*e
        +229920768000*al**4*ta**2*ze*e
        +270694559520*al**4*ta**2*e
        +919683072000*al**4*ta*ga**4*e
        -1839366144000*al**4*ta*ga**4
        +459841536000*al**4*ta*ga**3*e
        -919683072000*al**4*ta*ga**2*de*e
        -469421568000*al**4*ta*ga**2*e
        -689762304000*al**4*ta*ga*de*e
        +459841536000*al**4*ta*ga*ep*e
        +427349260800*al**4*ta*ga*e
        +229920768000*al**4*ta*de**2*e
        +284899507200*al**4*ta*de*e
        +139868467200*al**4*ta*ep*e
        -93245644800*al**4*ta*ze*e
        -106977772440*al**4*ta*e
        -76640256000*al**4*ga**4*e
        -114960384000*al**4*ga**3*e
        +229920768000*al**4*ga**2*de*e
        +142449753600*al**4*ga**2*e
        +139868467200*al**4*ga*de*e
        -93245644800*al**4*ga*ep*e
        -101578276800*al**4*ga*e
        -46622822400*al**4*de**2*e
        -67718851200*al**4*de*e
        -23710579200*al**4*ep*e
        +15807052800*al**4*ze*e
        +13662047630*al**4*e
        +11496038400*al**3*ta**6*e
        +45984153600*al**3*ta**5*ga*e
        +1655429529600*al**3*ta**5*de*e
        -4414478745600*al**3*ta**5*de
        -1103619686400*al**3*ta**5*ep*e
        +2207239372800*al**3*ta**5*ep
        -281652940800*al**3*ta**5*e
        +4138573824000*al**3*ta**4*ga**2*e
        -11036196864000*al**3*ta**4*ga**2
        -5518098432000*al**3*ta**4*ga*de*e
        +11036196864000*al**3*ta**4*ga*de
        -938843136000*al**3*ta**4*ga*e
        -689762304000*al**3*ta**4*de*e
        +459841536000*al**3*ta**4*ep*e
        +352066176000*al**3*ta**4*e
        -3678732288000*al**3*ta**3*ga**3*e
        +7357464576000*al**3*ta**3*ga**3
        -1379524608000*al**3*ta**3*ga**2*e
        +1839366144000*al**3*ta**3*ga*de*e
        +938843136000*al**3*ta**3*ga*e
        +689762304000*al**3*ta**3*de*e
        -459841536000*al**3*ta**3*ep*e
        -427349260800*al**3*ta**3*e
        +919683072000*al**3*ta**2*ga**3*e
        +1034643456000*al**3*ta**2*ga**2*e
        -1379524608000*al**3*ta**2*ga*de*e
        -854698521600*al**3*ta**2*ga*e
        -419605401600*al**3*ta**2*de*e
        +279736934400*al**3*ta**2*ep*e
        +304734830400*al**3*ta**2*e
        -459841536000*al**3*ta*ga**3*e
        -419605401600*al**3*ta*ga**2*e
        +559473868800*al**3*ta*ga*de*e
        +406313107200*al**3*ta*ga*e
        +142263475200*al**3*ta*de*e
        -94842316800*al**3*ta*ep*e
        -118072991520*al**3*ta*e
        +93245644800*al**3*ga**3*e
        +71131737600*al**3*ga**2*e
        -94842316800*al**3*ga*de*e
        -78715327680*al**3*ga*e
        -20671200000*al**3*de*e
        +13780800000*al**3*ep*e
        +19249500600*al**3*e
        -7664025600*al**2*ta**7*e
        -1931334451200*al**2*ta**6*ga*e
        +5150225203200*al**2*ta**6*ga
        +1287556300800*al**2*ta**6*de*e
        -2575112601600*al**2*ta**6*de
        +219063398400*al**2*ta**6*e
        +3862668902400*al**2*ta**5*ga**2*e
        -7725337804800*al**2*ta**5*ga**2
        +965667225600*al**2*ta**5*ga*e
        -643778150400*al**2*ta**5*de*e
        -328595097600*al**2*ta**5*e
        -1609445376000*al**2*ta**4*ga**2*e
        -1207084032000*al**2*ta**4*ga*e
        +804722688000*al**2*ta**4*de*e
        +498574137600*al**2*ta**4*e
        +1609445376000*al**2*ta**3*ga**2*e
        +979079270400*al**2*ta**3*ga*e
        -652719513600*al**2*ta**3*de*e
        -474031958400*al**2*ta**3*e
        -979079270400*al**2*ta**2*ga**2*e
        -497922163200*al**2*ta**2*ga*e
        +331948108800*al**2*ta**2*de*e
        +275503646880*al**2*ta**2*e
        +331948108800*al**2*ta*ga**2*e
        +144698400000*al**2*ta*ga*e
        -96465600000*al**2*ta*de*e
        -89831002800*al**2*ta*e
        -48232800000*al**2*ga**2*e
        -18378360000*al**2*ga*e
        +12252240000*al**2*de*e
        +12626233411*al**2*e
        +275904921600*al*ta**8*e
        -735746457600*al*ta**8
        -1471492915200*al*ta**7*ga*e
        +2942985830400*al*ta**7*ga
        -183936614400*al*ta**7*e
        +858370867200*al*ta**6*ga*e
        +321889075200*al*ta**6*e
        -1287556300800*al*ta**5*ga*e
        -391631708160*al*ta**5*e
        +1305439027200*al*ta**4*ga*e
        +331948108800*al*ta**4*e
        -885194956800*al*ta**3*ga*e
        -192931200000*al*ta**3*e
        +385862400000*al*ta**2*ga*e
        +73513440000*al*ta**2*e
        -98017920000*al*ta*ga*e
        -16578147168*al*ta*e
        +11052098112*al*ga*e
        +1680221466*al*e
        +183936614400*ta**9*e
        -367873228800*ta**9
        -137952460800*ta**8*e
        +275904921600*ta**7*e
        -391631708160*ta**6*e
        +398337730560*ta**5*e
        -289396800000*ta**4*e
        +147026880000*ta**3*e
        -49734441504*ta**2*e
        +10081328796*ta*e
        -927777937*e
    )/(183936614400*al**10)




lam80 = lambda_cf(e80)
g7v = g7_num(al, ta, ga, de, ep, ze, th80, ka80, e80)
x14 = abs(g7v - lam80) < Decimal("1e-50")
det14 = [f"|g_7 lambda-free part - lambda| = {float(abs(g7v-lam80)):.2e}"]
r9 = []
for ks, vs in sorted(T_grid.items(), key=lambda kv: int(kv[0])):
    dd = Decimal(ks)
    Tv = Decimal(vs)
    m9 = (al*dd + ta + ga/dd + de/(dd*dd) + ep/(dd**3) + ze/(dd**4)
          + th80/(dd**5) + ka80/(dd**6) + lam80/(dd**7))
    m8 = (al*dd + ta + ga/dd + de/(dd*dd) + ep/(dd**3) + ze/(dd**4)
          + th80/(dd**5) + ka80/(dd**6))
    if abs(Tv - m9) > Decimal(3)/(dd**8):
        x14 = False
    if abs((Tv - m8)*dd**7 - lam80) > Decimal(3)/dd:
        x14 = False
    r9.append(ks)
det14.append(f"9-term |T-m9| <= 3/d^8 and |R8*d^7 - lambda| <= 3/d on "
             f"all {len(r9)} pts (d={r9[0]}..{r9[-1]})")
gate("X14_lambda", x14, "; ".join(det14))

# ---------- X15: mu closed form ----------
# (a) the mu-free part of g_8 at the closed forms equals mu
#     (225-term polynomial / (1393459200*alpha^9), machine-generated);
# (b) 10-term model residuals <= 3/d^9 on all 13 dps-80 grid points
#     (the old dps-50 noise floor bent the R9*d^8 tail already at d = 1e4);
# (c) 9-term residual R9 satisfies |R9*d^8 - mu| <= 3/d on the same
#     points (algebraically identical to (b)); the residual tail gives
#     the d^-9 coefficient observation nu ~ -2.84.
mu80 = mu_cf(e80)
g8v = g8_num(al, ta, ga, de, ep, ze, th80, ka80, lam80, e80)
x15 = abs(g8v - mu80) < Decimal("1e-50")
det15 = [f"|g_8 mu-free part - mu| = {float(abs(g8v-mu80)):.2e}"]
r10 = []
for ks, vs in sorted(T_grid.items(), key=lambda kv: int(kv[0])):
    dd = Decimal(ks)
    Tv = Decimal(vs)
    m10 = (al*dd + ta + ga/dd + de/(dd*dd) + ep/(dd**3) + ze/(dd**4)
           + th80/(dd**5) + ka80/(dd**6) + lam80/(dd**7) + mu80/(dd**8))
    m9 = (al*dd + ta + ga/dd + de/(dd*dd) + ep/(dd**3) + ze/(dd**4)
          + th80/(dd**5) + ka80/(dd**6) + lam80/(dd**7))
    if abs(Tv - m10) > Decimal(3)/(dd**9):
        x15 = False
    if abs((Tv - m9)*dd**8 - mu80) > Decimal(3)/dd:
        x15 = False
    r10.append(ks)
det15.append(f"10-term |T-m10| <= 3/d^9 and |R9*d^8 - mu| <= 3/d on "
             f"all {len(r10)} pts (d={r10[0]}..{r10[-1]})")
gate("X15_mu", x15, "; ".join(det15))

# ---------- X16: nu closed form ----------
# (a) the nu-free part of g_9 at the closed forms equals nu
#     (machine-generated polynomial / (c*alpha^10));
# (b) 11-term model residuals <= 3/d^10 on all 13 dps-80 grid points
#     (the old dps-50 grid forced d <= 2e3);
# (c) 10-term residual R10 satisfies |R10*d^9 - nu| <= 3/d on the same
#     points; the residual tail gives the d^-10 coefficient observation
#     omega = -2.27346277869 (Richardson d=1e6/2e6 on the dps-80 grid;
#     psi (d^-11) ~ +0.6360 first observed).
nu80 = nu_cf(e80)
g9v = g9_num(al, ta, ga, de, ep, ze, th80, ka80, lam80, mu80, e80)
x16 = abs(g9v - nu80) < Decimal("1e-50")
det16 = [f"|g_9 nu-free part - nu| = {float(abs(g9v-nu80)):.2e}"]
r11 = []
for ks, vs in sorted(T_grid.items(), key=lambda kv: int(kv[0])):
    dd = Decimal(ks)
    Tv = Decimal(vs)
    m11 = (al*dd + ta + ga/dd + de/(dd*dd) + ep/(dd**3) + ze/(dd**4)
           + th80/(dd**5) + ka80/(dd**6) + lam80/(dd**7) + mu80/(dd**8)
           + nu80/(dd**9))
    m10 = (al*dd + ta + ga/dd + de/(dd*dd) + ep/(dd**3) + ze/(dd**4)
           + th80/(dd**5) + ka80/(dd**6) + lam80/(dd**7) + mu80/(dd**8))
    if abs(Tv - m11) > Decimal(3)/(dd**10):
        x16 = False
    if abs((Tv - m10)*dd**9 - nu80) > Decimal(3)/dd:
        x16 = False
    r11.append(ks)
det16.append(f"11-term |T-m11| <= 3/d^10 and |R10*d^9 - nu| <= 3/d on "
             f"all {len(r11)} pts (d={r11[0]}..{r11[-1]})")
gate("X16_nu", x16, "; ".join(det16))


# ---------- summary ----------
RESULTS["runtime_sec"] = round(time.time() - T0, 1)
RESULTS["td_anchors"] = {"10": 31, "601": 2063, "1279": 4393, "2548": 8754, "3000": 10307}
RESULTS["alpha_feasible_interval"] = "(4361/1269, 5282/1537)"
RESULTS["first_collapse_D"] = 1279
RESULTS["midpoint_mismatches"] = [1011, 1279, 2012, 2280, 2548]
RESULTS["zeta_num"] = "-0.8690851431925038415877803891028923757631"
RESULTS["theta_num"] = str(th80)
RESULTS["kappa_observed"] = "-1.5525 (R7*d^6 at d=1e5; superseded by X13)"
RESULTS["kappa_num"] = str(ka80)
RESULTS["lambda_num"] = str(lam80)
RESULTS["mu_num"] = str(mu80)
RESULTS["nu_num"] = str(nu80)
RESULTS["next_coeff_observed"] = ("-2.27346277869 (omega, Richardson d=1e6/2e6 "
    "on the dps-80 grid, pair spread 9e-11; psi (d^-11) ~ +0.6360 first observed)")
with open(os.path.join(HERE, "output", "bt_verification.json"), "w") as f:
    json.dump(RESULTS, f, indent=1)
print(f"\n{'ALL PASS' if RESULTS['all_pass'] else 'FAILURES PRESENT'} ({RESULTS['runtime_sec']}s)")
sys.exit(0 if RESULTS["all_pass"] else 1)
