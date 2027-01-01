"""Collect all L(47) facts needed for the publication (README / K item / log).

Adapted from collect_facts_L46.py (a=46 -> a=47): constants 57->58,
N-46/N-47, t-46/t-47, NUML47_TPOLY/NumL47/A48, e/m tables {2:110,3:292}/
{2:39,3:44}, v=2 front 12-LEVEL KEPT (k_lo=12 SECOND year — the
every-3 line 34,37,40,43,46; witness pair d_11 = 0 < d_12), v=3 front
8-level KEPT (third year: witness d_7 = 0 with d_8 > 0), v=4 front
6-POINT KEPT (SECOND year of the FIRST 6-point seed: d_5(4) = 0 with
d_6(4) > 0, Num(9,4) = 0 with Num(10,4) > 0), v=8 front TWO-POINT KEPT
(SECOND v=8 two-point year: d_1(4,8) = 0 with d_2(4,8) > 0, Num(5,8) =
0 with Num(6,8) > 0), m(2)=39 witnesses d_38,d_39(4,2) > 0 > d_40 (47 =
7 mod 8, OUTSIDE the L3 branch years — both L3 laws AGREE at 39, the
a-7 straight line 40 takes its SECOND CONSECUTIVE LOSS), m(3)=44=a-3
witness pair d_43,d_44 > 0 > d_45, degenerate region tv <= 45 (58
points, THREE-point growth — the COMPOSITE a-2 = 45 = 3^2*5: new points
(15,3),(9,5),(5,9); (3,15) has t = 3 < 4, outside the convention,
erratum 8bab5332), kept seeds Num(9,4) = 0 with Num(10,4) > 0, V seeds.
"""
import json
from math import comb
import precheck_L47 as pc


def C(n, k):
    if k < 0 or n < 0 or k > n:
        return 0
    return comb(n, k)

def vadd(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]

def vscale(a, c):
    return [c * x for x in a]

def tpoly_delta(cs):
    out = [None] * len(cs)
    for j in range(len(cs)):
        acc = [0]
        for i in range(j + 1, len(cs)):
            if any(x != 0 for x in cs[i]):
                acc = vadd(acc, vscale(cs[i], comb(i, j)))
        out[j] = acc
    while len(out) > 1 and all(x == 0 for x in out[-1]):
        out.pop()
    return out

def tpoly_at(cs, t, v):
    r = 0
    for j, c in enumerate(cs):
        r += pc.pval(c, v) * t ** j
    return r

def V_raw(t, w):
    N = t * (w - 1)
    return (58 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 47) * C(N - 1, t - 1)
            - 2 * C(N - 47, t) - (t - 1) * C(N - 47, t - 1))

def phi5(t, w):
    N = t * (w - 1)
    return 2 * C(N - 4, t) + (t - 1) * C(N - 4, t - 1) - 2 * (w - 5) + (t - 1)

def raw_S(rows, t):
    D = [r for r in rows if r <= t - 1]
    h = sum(1 for r in rows if r == t)
    d = len(D)
    if d == 0:
        return None
    k = sum(rows)
    total = 0
    for r in D:
        total += 2 * C(k - r, t) + r * C(k - r, t - 1) - 2 * h
    total += sum(D)
    return total

def B_of(rows, t):
    S = raw_S(rows, t)
    if S is None:
        return None
    d = sum(1 for r in rows if r <= t - 1)
    return S // d

def nb_per_term(cs, want_pos):
    cs = list(cs)
    while cs and cs[-1] == 0:
        cs.pop()
    lead = cs[-1]
    assert lead != 0 and ((lead > 0) == want_pos), ("nb_per_term lead", lead, want_pos)
    n = len(cs) - 1
    rest = [abs(c) for c in cs[:-1]]
    x = 1
    while True:
        lhs = abs(lead) * x ** n
        rhs = sum(c * x ** j for j, c in enumerate(rest))
        if lhs > rhs:
            return x
        x += 1


NUML = pc.NUML47_TPOLY
facts = {"e": {2: 110, 3: 292}, "m": {2: 39, 3: 44}}
# v=2 front: 12-LEVEL {0..11} KEPT (k_lo=12 SECOND year) -> d_0..d_11 = 0, d_12 > 0
facts["d_k_4_2"] = {k: pc.dNum(4, 2, k) for k in range(0, 14)}
# v=3 front: 8-level {0..7} KEPT (third year) -> d_0..d_7 = 0, d_8 > 0
facts["d_k_4_3"] = {k: pc.dNum(4, 3, k) for k in range(0, 10)}
facts["d_10_4_2"] = pc.dNum(4, 2, 10)
facts["d_11_4_2"] = pc.dNum(4, 2, 11)
facts["d_12_4_2"] = pc.dNum(4, 2, 12)
facts["d_13_4_2"] = pc.dNum(4, 2, 13)
facts["d_7_4_3"] = pc.dNum(4, 3, 7)
facts["d_8_4_3"] = pc.dNum(4, 3, 8)
facts["d_9_4_3"] = pc.dNum(4, 3, 9)
facts["d_1_4_6"] = pc.dNum(4, 6, 1)
facts["d_2_4_6"] = pc.dNum(4, 6, 2)
facts["d_3_4_6"] = pc.dNum(4, 6, 3)
facts["d_0_4_7"] = pc.dNum(4, 7, 0)
facts["d_0_4_8"] = pc.dNum(4, 8, 0)
facts["d_1_4_7"] = pc.dNum(4, 7, 1)
facts["d_1_4_8"] = pc.dNum(4, 8, 1)
facts["d_2_4_8"] = pc.dNum(4, 8, 2)
facts["d_0_4_9"] = pc.dNum(4, 9, 0)
facts["d_1_4_9"] = pc.dNum(4, 9, 1)
facts["d_0_4_10"] = pc.dNum(4, 10, 0)
facts["d_1_4_10"] = pc.dNum(4, 10, 1)
facts["d_0_4_11"] = pc.dNum(4, 11, 0)
facts["d_1_4_11"] = pc.dNum(4, 11, 1)
facts["d_3_4_4"] = pc.dNum(4, 4, 3)
facts["d_4_4_4"] = pc.dNum(4, 4, 4)
facts["d_5_4_4"] = pc.dNum(4, 4, 5)
facts["d_6_4_4"] = pc.dNum(4, 4, 6)
facts["d_2_4_5"] = pc.dNum(4, 5, 2)
facts["d_3_4_5"] = pc.dNum(4, 5, 3)
facts["d_4_4_5"] = pc.dNum(4, 5, 4)
facts["d_5_4_3"] = pc.dNum(4, 3, 5)
facts["d_6_4_3"] = pc.dNum(4, 3, 6)
# the m(2)=39 witnesses at a=47 (47 = 7 mod 8, OUTSIDE the L3 branch
# years: the old law 47-5-floor(25/8) = 39 and the K8338 L3-PRIME
# 47-5-floor(26/8) = 39 AGREE; the a-7 straight line 40 takes its
# SECOND CONSECUTIVE LOSS): d_38,d_39(4,2) > 0 (last positive is d_39)
# and d_40(4,2) < 0
facts["d_37_4_2"] = pc.dNum(4, 2, 37)
facts["d_38_4_2"] = pc.dNum(4, 2, 38)
facts["d_39_4_2"] = pc.dNum(4, 2, 39)
facts["d_40_4_2"] = pc.dNum(4, 2, 40)
# the m(3)=44 a-3 line witnesses at a=47: d_43,d_44(4,3) > 0 (last
# positive is d_44) and d_45(4,3) < 0
facts["d_42_4_3"] = pc.dNum(4, 3, 42)
facts["d_43_4_3"] = pc.dNum(4, 3, 43)
facts["d_44_4_3"] = pc.dNum(4, 3, 44)
facts["d_45_4_3"] = pc.dNum(4, 3, 45)
facts["Num_8_4"] = pc.NumL47(8, 4)
facts["Num_9_4"] = pc.NumL47(9, 4)
facts["Num_10_4"] = pc.NumL47(10, 4)
facts["Num_7_5"] = pc.NumL47(7, 5)
facts["Num_8_5"] = pc.NumL47(8, 5)
facts["Num_6_6"] = pc.NumL47(6, 6)
facts["Num_7_6"] = pc.NumL47(7, 6)
facts["Num_5_7"] = pc.NumL47(5, 7)
facts["Num_6_7"] = pc.NumL47(6, 7)
facts["Num_5_8"] = pc.NumL47(5, 8)
facts["Num_6_8"] = pc.NumL47(6, 8)
facts["Num_5_9"] = pc.NumL47(5, 9)
facts["Num_4_9"] = pc.NumL47(4, 9)
facts["Num_10_9"] = pc.NumL47(10, 9)
facts["Num_4_10"] = pc.NumL47(4, 10)
facts["Num_5_10"] = pc.NumL47(5, 10)
facts["Num_4_11"] = pc.NumL47(4, 11)
facts["Num_5_11"] = pc.NumL47(5, 11)


def crossing(v, k, nb_num):
    cs = list(NUML)
    for _ in range(k):
        cs = tpoly_delta(cs)
    stk = [1 if tpoly_at(cs, t, v) >= 0 else 0 for t in range(4, min(nb_num, 4000) + 1)]
    trk = [i for i in range(1, len(stk)) if stk[i] != stk[i - 1]]
    assert len(trk) == 1 and stk[0] == 1
    return trk[0] + 4 - 1


nb2 = nb_per_term([pc.pval(NUML[k], 2) for k in range(49)], False)
nb3 = nb_per_term([pc.pval(NUML[k], 3) for k in range(49)], False)
facts["nbNum_2"] = nb2
facts["nbNum_3"] = nb3
facts["cross_v2"] = {k: crossing(2, k, nb2) for k in range(0, 40)}
facts["cross_v3"] = {k: crossing(3, k, nb3) for k in range(0, 45)}

pts = [(t, v) for t in range(4, 46) for v in range(2, 46) if t * v <= 45]
facts["degenerate_points"] = pts
facts["degenerate_new45"] = [(t, v) for (t, v) in pts if t * v == 45]
facts["degenerate_legacy_count"] = len([(t, v) for (t, v) in pts if v in (2, 3, 4)])
facts["Vraw_degenerate"] = {"(%d,%d)" % (t, v): V_raw(t, v + 2) for (t, v) in pts}

ok = 0
tmax = 0
for (t, v) in pts:
    w = v + 2
    rows = tuple([t - 1, t - 47] + [t] * (w - 2))
    below = B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w)
    assert below, (t, v)
    tmax = max(tmax, t)
    ok += 1
facts["degenerate_below_all"] = ok
facts["degenerate_tmax"] = tmax

facts["Vraw_seeds"] = {
    "V(4,4)": V_raw(4, 6), "V(5,4)": V_raw(5, 6), "V(6,4)": V_raw(6, 6),
    "V(7,4)": V_raw(7, 6), "V(8,4)": V_raw(8, 6), "V(4,5)": V_raw(4, 7),
    "V(5,5)": V_raw(5, 7), "V(6,5)": V_raw(6, 7), "V(7,5)": V_raw(7, 7),
    "V(4,6)": V_raw(4, 8), "V(5,6)": V_raw(5, 8), "V(6,6)": V_raw(6, 8),
    "V(4,7)": V_raw(4, 9), "V(5,7)": V_raw(5, 9),
    "V(4,8)": V_raw(4, 10), "V(5,8)": V_raw(5, 10), "V(4,9)": V_raw(4, 11),
    "V(9,4)": V_raw(9, 6), "V(12,3)": V_raw(12, 5), "V(18,2)": V_raw(18, 4),
    "V(19,2)": V_raw(19, 4), "V(13,3)": V_raw(13, 5), "V(10,4)": V_raw(10, 6),
    "V(8,5)": V_raw(8, 7), "V(4,10)": V_raw(4, 12), "V(20,2)": V_raw(20, 4),
    # a=42 added FIVE AT ONCE (a-2 = 40 = 2^3*5): (4,10),(5,8),(8,5),
    #   (10,4),(20,2) — the largest growth ever;
    # a=43 added ZERO (a-2 = 41 PRIME);
    # a=44 added FOUR AT ONCE (a-2 = 42 = 2*3*7): (21,2),(14,3),(7,6),(6,7);
    # a=45 added ZERO (a-2 = 43 PRIME) — the K8334 DEGEN-GROWTH prime-year
    #   law; the 52 points were ALL KEPT;
    # a=46 added THREE (a-2 = 44 = 2^2*11 COMPOSITE): (4,11),(11,4),(22,2)
    #   — (2,22) has t = 2 < 4 and is OUTSIDE the t >= 4 convention
    #   (erratum 8bab5332); 52 -> 55 points;
    # a=47 adds THREE (a-2 = 45 = 3^2*5 COMPOSITE): (15,3),(9,5),(5,9)
    #   — (3,15) has t = 3 < 4 and is OUTSIDE the t >= 4 convention
    #   (erratum 8bab5332); 55 -> 58 points;
    "V(21,2)": V_raw(21, 4), "V(14,3)": V_raw(14, 5),
    "V(7,6)": V_raw(7, 8), "V(6,7)": V_raw(6, 9),
    "V(22,2)": V_raw(22, 4), "V(11,4)": V_raw(11, 6), "V(4,11)": V_raw(4, 13),
    "V(15,3)": V_raw(15, 5), "V(9,5)": V_raw(9, 7), "V(5,9)": V_raw(5, 11),
}

facts["A48_2"] = pc.A48(2)
facts["A48_3"] = pc.A48(3)
facts["A48_4"] = pc.A48(4)

print(json.dumps(facts, indent=1, default=str))
