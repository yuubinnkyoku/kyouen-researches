"""Collect all L(44) facts needed for the publication (README / K item / log).

Adapted from collect_facts_L43.py (a=43 -> a=44): constants 54->55,
N-43/N-44, t-43/t-44, NUML44_TPOLY/NumL44/A45, e/m tables {2:103,3:272}/
{2:37,3:41}, v=2 front 11-level KEPT (k_lo=11 second year — the witness
pair d_10 = 0 < d_11, the k_lo=12 dead branch stays), v=3 front 7-level
KEPT (k_lo=7 fourth year, witness d_7 > 0), v=5 front 4-point KEPT
(second year: Num(7,5) = 0 with Num(8,5) > 0, d_3(5) = 0 with d_4(5) > 0),
v=6 front 3-point KEPT (second year: Num(6,6) = 0 with Num(7,6) > 0,
d_2(6) = 0 with d_3(6) > 0), m(3)=41=a-3 witness pair d_40,d_41 > 0 >
d_42, degenerate region tv <= 42 (52 points, 4-POINT GROWTH
(21,2),(14,3),(7,6),(6,7) — composite a-2 = 42 = 2*3*7), kept seeds
Num(8,4) = 0 with Num(9,4) > 0, V seeds.
"""
import json
from math import comb
import precheck_L44 as pc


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
    return (55 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 44) * C(N - 1, t - 1)
            - 2 * C(N - 44, t) - (t - 1) * C(N - 44, t - 1))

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


NUML = pc.NUML44_TPOLY
facts = {"e": {2: 103, 3: 272}, "m": {2: 37, 3: 41}}
# v=2 front: 11-level {0..10} KEPT (k_lo=11 SECOND year) -> d_0..d_10 = 0, d_11 > 0
facts["d_k_4_2"] = {k: pc.dNum(4, 2, k) for k in range(0, 14)}
# v=3 front: 7-level {0..6} KEPT (k_lo=7 FOURTH year) -> d_0..d_6 = 0, d_7 > 0
facts["d_k_4_3"] = {k: pc.dNum(4, 3, k) for k in range(0, 9)}
facts["d_10_4_2"] = pc.dNum(4, 2, 10)
facts["d_11_4_2"] = pc.dNum(4, 2, 11)
facts["d_12_4_2"] = pc.dNum(4, 2, 12)
facts["d_7_4_3"] = pc.dNum(4, 3, 7)
facts["d_8_4_3"] = pc.dNum(4, 3, 8)
facts["d_1_4_6"] = pc.dNum(4, 6, 1)
facts["d_2_4_6"] = pc.dNum(4, 6, 2)
facts["d_3_4_6"] = pc.dNum(4, 6, 3)
facts["d_0_4_7"] = pc.dNum(4, 7, 0)
facts["d_0_4_8"] = pc.dNum(4, 8, 0)
facts["d_1_4_7"] = pc.dNum(4, 7, 1)
facts["d_1_4_8"] = pc.dNum(4, 8, 1)
facts["d_0_4_9"] = pc.dNum(4, 9, 0)
facts["d_1_4_9"] = pc.dNum(4, 9, 1)
facts["d_0_4_10"] = pc.dNum(4, 10, 0)
facts["d_1_4_10"] = pc.dNum(4, 10, 1)
facts["d_0_4_11"] = pc.dNum(4, 11, 0)
facts["d_1_4_11"] = pc.dNum(4, 11, 1)
facts["d_3_4_4"] = pc.dNum(4, 4, 3)
facts["d_4_4_4"] = pc.dNum(4, 4, 4)
facts["d_5_4_4"] = pc.dNum(4, 4, 5)
facts["d_2_4_5"] = pc.dNum(4, 5, 2)
facts["d_3_4_5"] = pc.dNum(4, 5, 3)
facts["d_4_4_5"] = pc.dNum(4, 5, 4)
facts["d_5_4_3"] = pc.dNum(4, 3, 5)
facts["d_6_4_3"] = pc.dNum(4, 3, 6)
# the m(2)=37 witnesses at a=44 (ALL THREE laws agree, 44 = 4 mod 8):
# d_36,d_37(4,2) > 0 (last positive is d_37) and d_38(4,2) < 0
facts["d_36_4_2"] = pc.dNum(4, 2, 36)
facts["d_37_4_2"] = pc.dNum(4, 2, 37)
facts["d_38_4_2"] = pc.dNum(4, 2, 38)
# the m(3)=41 a-3 line witnesses at a=44: d_40,d_41(4,3) > 0 (last
# positive is d_41) and d_42(4,3) < 0
facts["d_40_4_3"] = pc.dNum(4, 3, 40)
facts["d_41_4_3"] = pc.dNum(4, 3, 41)
facts["d_42_4_3"] = pc.dNum(4, 3, 42)
facts["Num_8_4"] = pc.NumL44(8, 4)
facts["Num_9_4"] = pc.NumL44(9, 4)
facts["Num_7_5"] = pc.NumL44(7, 5)
facts["Num_8_5"] = pc.NumL44(8, 5)
facts["Num_6_6"] = pc.NumL44(6, 6)
facts["Num_7_6"] = pc.NumL44(7, 6)
facts["Num_5_7"] = pc.NumL44(5, 7)
facts["Num_6_7"] = pc.NumL44(6, 7)
facts["Num_5_8"] = pc.NumL44(5, 8)
facts["Num_5_9"] = pc.NumL44(5, 9)
facts["Num_4_9"] = pc.NumL44(4, 9)
facts["Num_10_9"] = pc.NumL44(10, 9)
facts["Num_4_10"] = pc.NumL44(4, 10)
facts["Num_5_10"] = pc.NumL44(5, 10)
facts["Num_4_11"] = pc.NumL44(4, 11)
facts["Num_5_11"] = pc.NumL44(5, 11)
# the FOUR degenerate new points at a=44 (tv = 42 = 2*3*7)
facts["Num_21_2"] = pc.NumL44(21, 2)
facts["Num_14_3"] = pc.NumL44(14, 3)
facts["Num_7_6_new"] = pc.NumL44(7, 6)
facts["Num_6_7_new"] = pc.NumL44(6, 7)


def crossing(v, k, nb_num):
    cs = list(NUML)
    for _ in range(k):
        cs = tpoly_delta(cs)
    stk = [1 if tpoly_at(cs, t, v) >= 0 else 0 for t in range(4, min(nb_num, 4000) + 1)]
    trk = [i for i in range(1, len(stk)) if stk[i] != stk[i - 1]]
    assert len(trk) == 1 and stk[0] == 1
    return trk[0] + 4 - 1


nb2 = nb_per_term([pc.pval(NUML[k], 2) for k in range(46)], False)
nb3 = nb_per_term([pc.pval(NUML[k], 3) for k in range(46)], False)
facts["nbNum_2"] = nb2
facts["nbNum_3"] = nb3
facts["cross_v2"] = {k: crossing(2, k, nb2) for k in range(0, 38)}
facts["cross_v3"] = {k: crossing(3, k, nb3) for k in range(0, 42)}

pts = [(t, v) for t in range(4, 43) for v in range(2, 43) if t * v <= 42]
facts["degenerate_points"] = pts
facts["degenerate_new42"] = [(t, v) for (t, v) in pts if t * v == 42]
facts["degenerate_legacy_count"] = len([(t, v) for (t, v) in pts if v in (2, 3, 4)])
facts["Vraw_degenerate"] = {"(%d,%d)" % (t, v): V_raw(t, v + 2) for (t, v) in pts}

ok = 0
tmax = 0
for (t, v) in pts:
    w = v + 2
    rows = tuple([t - 1, t - 44] + [t] * (w - 2))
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
    # a=44 adds FOUR AT ONCE (a-2 = 42 = 2*3*7): (21,2),(14,3),(7,6),(6,7)
    #   exactly as the K8334 DEGEN-GROWTH law predicts;
    "V(21,2)": V_raw(21, 4), "V(14,3)": V_raw(14, 5),
    "V(7,6)": V_raw(7, 8), "V(6,7)": V_raw(6, 9),
}

facts["A45_2"] = pc.A45(2)
facts["A45_3"] = pc.A45(3)
facts["A45_4"] = pc.A45(4)

print(json.dumps(facts, indent=1, default=str))
