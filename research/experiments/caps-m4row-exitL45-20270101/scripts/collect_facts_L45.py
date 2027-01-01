"""Collect all L(45) facts needed for the publication (README / K item / log).

Adapted from collect_facts_L44.py (a=44 -> a=45): constants 55->56,
N-44/N-45, t-44/t-45, NUML45_TPOLY/NumL45/A46, e/m tables {2:105,3:279}/
{2:38,3:42}, v=2 front 11-level KEPT (k_lo=11 third year — the witness
pair d_10 = 0 < d_11, the k_lo=12 dead branch fires at a=46), v=3 front
8-LEVEL ADVANCE (k_lo=8 FIRST FIRING — the every-4 line 29,33,37,41,45;
witness d_7 = 0 with d_8 > 0), v=10 SOWING (d_0(4,10) = 0 with
Num(5,10) > 0, d_0(4,11) > 0 — the FIRST v=10 instance year), v=5 front
4-point KEPT (third year: Num(7,5) = 0 with Num(8,5) > 0, d_3(5) = 0
with d_4(5) > 0), v=6 front 3-point KEPT (third year: Num(6,6) = 0 with
Num(7,6) > 0, d_2(6) = 0 with d_3(6) > 0), m(2)=38 BRANCH-YEAR witnesses
d_37,d_38(4,2) > 0 > d_39 (the old law WINS, L3-PRIME first
counterexample), m(3)=42=a-3 witness pair d_41,d_42 > 0 > d_43,
degenerate region tv <= 43 (52 points, ZERO GROWTH — the PRIME a-2 = 43),
kept seeds Num(8,4) = 0 with Num(9,4) > 0, V seeds.
"""
import json
from math import comb
import precheck_L45 as pc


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
    return (56 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 45) * C(N - 1, t - 1)
            - 2 * C(N - 45, t) - (t - 1) * C(N - 45, t - 1))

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


NUML = pc.NUML45_TPOLY
facts = {"e": {2: 105, 3: 279}, "m": {2: 38, 3: 42}}
# v=2 front: 11-level {0..10} KEPT (k_lo=11 THIRD year) -> d_0..d_10 = 0, d_11 > 0
facts["d_k_4_2"] = {k: pc.dNum(4, 2, k) for k in range(0, 14)}
# v=3 front: 8-LEVEL {0..7} ADVANCE (k_lo=8 FIRST FIRING) -> d_0..d_7 = 0, d_8 > 0
facts["d_k_4_3"] = {k: pc.dNum(4, 3, k) for k in range(0, 10)}
facts["d_10_4_2"] = pc.dNum(4, 2, 10)
facts["d_11_4_2"] = pc.dNum(4, 2, 11)
facts["d_12_4_2"] = pc.dNum(4, 2, 12)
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
# the m(2)=38 BRANCH-YEAR witnesses at a=45 (45 = 5 mod 8: the old law
# 45-5-floor(23/8) = 38 WINS, the K8338 L3-PRIME = 37 takes its FIRST
# COUNTEREXAMPLE): d_37,d_38(4,2) > 0 (last positive is d_38) and
# d_39(4,2) < 0
facts["d_36_4_2"] = pc.dNum(4, 2, 36)
facts["d_37_4_2"] = pc.dNum(4, 2, 37)
facts["d_38_4_2"] = pc.dNum(4, 2, 38)
facts["d_39_4_2"] = pc.dNum(4, 2, 39)
# the m(3)=42 a-3 line witnesses at a=45: d_41,d_42(4,3) > 0 (last
# positive is d_42) and d_43(4,3) < 0
facts["d_40_4_3"] = pc.dNum(4, 3, 40)
facts["d_41_4_3"] = pc.dNum(4, 3, 41)
facts["d_42_4_3"] = pc.dNum(4, 3, 42)
facts["d_43_4_3"] = pc.dNum(4, 3, 43)
facts["Num_8_4"] = pc.NumL45(8, 4)
facts["Num_9_4"] = pc.NumL45(9, 4)
facts["Num_7_5"] = pc.NumL45(7, 5)
facts["Num_8_5"] = pc.NumL45(8, 5)
facts["Num_6_6"] = pc.NumL45(6, 6)
facts["Num_7_6"] = pc.NumL45(7, 6)
facts["Num_5_7"] = pc.NumL45(5, 7)
facts["Num_6_7"] = pc.NumL45(6, 7)
facts["Num_5_8"] = pc.NumL45(5, 8)
facts["Num_5_9"] = pc.NumL45(5, 9)
facts["Num_4_9"] = pc.NumL45(4, 9)
facts["Num_10_9"] = pc.NumL45(10, 9)
facts["Num_4_10"] = pc.NumL45(4, 10)
facts["Num_5_10"] = pc.NumL45(5, 10)
facts["Num_4_11"] = pc.NumL45(4, 11)
facts["Num_5_11"] = pc.NumL45(5, 11)
# the ZERO degenerate new points at a=45 (a-2 = 43 PRIME — no (t,v) with
# tv = 43 exists; the 52 points of a=44 are ALL KEPT)


def crossing(v, k, nb_num):
    cs = list(NUML)
    for _ in range(k):
        cs = tpoly_delta(cs)
    stk = [1 if tpoly_at(cs, t, v) >= 0 else 0 for t in range(4, min(nb_num, 4000) + 1)]
    trk = [i for i in range(1, len(stk)) if stk[i] != stk[i - 1]]
    assert len(trk) == 1 and stk[0] == 1
    return trk[0] + 4 - 1


nb2 = nb_per_term([pc.pval(NUML[k], 2) for k in range(47)], False)
nb3 = nb_per_term([pc.pval(NUML[k], 3) for k in range(47)], False)
facts["nbNum_2"] = nb2
facts["nbNum_3"] = nb3
facts["cross_v2"] = {k: crossing(2, k, nb2) for k in range(0, 39)}
facts["cross_v3"] = {k: crossing(3, k, nb3) for k in range(0, 43)}

pts = [(t, v) for t in range(4, 44) for v in range(2, 44) if t * v <= 43]
facts["degenerate_points"] = pts
facts["degenerate_new43"] = [(t, v) for (t, v) in pts if t * v == 43]
facts["degenerate_legacy_count"] = len([(t, v) for (t, v) in pts if v in (2, 3, 4)])
facts["Vraw_degenerate"] = {"(%d,%d)" % (t, v): V_raw(t, v + 2) for (t, v) in pts}

ok = 0
tmax = 0
for (t, v) in pts:
    w = v + 2
    rows = tuple([t - 1, t - 45] + [t] * (w - 2))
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
    # a=45 adds ZERO (a-2 = 43 PRIME) — the K8334 DEGEN-GROWTH prime-year
    #   law; the 52 points are ALL KEPT;
    "V(21,2)": V_raw(21, 4), "V(14,3)": V_raw(14, 5),
    "V(7,6)": V_raw(7, 8), "V(6,7)": V_raw(6, 9),
}

facts["A46_2"] = pc.A46(2)
facts["A46_3"] = pc.A46(3)
facts["A46_4"] = pc.A46(4)

print(json.dumps(facts, indent=1, default=str))
