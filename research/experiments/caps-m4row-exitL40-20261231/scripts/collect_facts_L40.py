"""Collect all L(40) facts needed for the publication (README / K item / log)."""
import json
from math import comb
import precheck_L40 as pc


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
    return (51 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 40) * C(N - 1, t - 1)
            - 2 * C(N - 40, t) - (t - 1) * C(N - 40, t - 1))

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


NUML = pc.NUML40_TPOLY
facts = {"e": {2: 93, 3: 247}, "m": {2: 33, 3: 37}}
facts["d_k_4_2"] = {k: pc.dNum(4, 2, k) for k in range(0, 12)}
facts["d_k_4_3"] = {k: pc.dNum(4, 3, k) for k in range(0, 8)}
facts["d_9_4_2"] = pc.dNum(4, 2, 9)
facts["d_10_4_2"] = pc.dNum(4, 2, 10)
facts["d_6_4_3"] = pc.dNum(4, 3, 6)
facts["d_1_4_6"] = pc.dNum(4, 6, 1)
facts["d_2_4_6"] = pc.dNum(4, 6, 2)
facts["d_0_4_7"] = pc.dNum(4, 7, 0)
facts["d_0_4_8"] = pc.dNum(4, 8, 0)
facts["d_1_4_7"] = pc.dNum(4, 7, 1)
facts["d_1_4_8"] = pc.dNum(4, 8, 1)
facts["d_0_4_9"] = pc.dNum(4, 9, 0)
facts["d_3_4_4"] = pc.dNum(4, 4, 3)
facts["d_4_4_4"] = pc.dNum(4, 4, 4)
facts["d_2_4_5"] = pc.dNum(4, 5, 2)
facts["d_3_4_5"] = pc.dNum(4, 5, 3)
facts["d_5_4_3"] = pc.dNum(4, 3, 5)
# the m(3) a-3 line witnesses: d_37(4,3) > 0 (last positive) and d_38(4,3) < 0
facts["d_37_4_3"] = pc.dNum(4, 3, 37)
facts["d_38_4_3"] = pc.dNum(4, 3, 38)
facts["d_39_4_3"] = pc.dNum(4, 3, 39)
facts["Num_8_4"] = pc.NumL40(8, 4)
facts["Num_7_5"] = pc.NumL40(7, 5)
facts["Num_6_6"] = pc.NumL40(6, 6)
facts["Num_5_7"] = pc.NumL40(5, 7)
facts["Num_5_8"] = pc.NumL40(5, 8)


def crossing(v, k, nb_num):
    cs = list(NUML)
    for _ in range(k):
        cs = tpoly_delta(cs)
    stk = [1 if tpoly_at(cs, t, v) >= 0 else 0 for t in range(4, min(nb_num, 4000) + 1)]
    trk = [i for i in range(1, len(stk)) if stk[i] != stk[i - 1]]
    assert len(trk) == 1 and stk[0] == 1
    return trk[0] + 4 - 1


nb2 = nb_per_term([pc.pval(NUML[k], 2) for k in range(42)], False)
nb3 = nb_per_term([pc.pval(NUML[k], 3) for k in range(42)], False)
facts["nbNum_2"] = nb2
facts["nbNum_3"] = nb3
facts["cross_v2"] = {k: crossing(2, k, nb2) for k in range(0, 34)}
facts["cross_v3"] = {k: crossing(3, k, nb3) for k in range(0, 38)}

pts = [(t, v) for t in range(4, 39) for v in range(2, 39) if t * v <= 38]
facts["degenerate_points"] = pts
facts["degenerate_legacy_count"] = len([(t, v) for (t, v) in pts if v in (2, 3, 4)])
facts["Vraw_degenerate"] = {"(%d,%d)" % (t, v): V_raw(t, v + 2) for (t, v) in pts}

ok = 0
tmax = 0
for (t, v) in pts:
    w = v + 2
    rows = tuple([t - 1, t - 40] + [t] * (w - 2))
    below = B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w)
    assert below, (t, v)
    tmax = max(tmax, t)
    ok += 1
facts["degenerate_below_all"] = ok
facts["degenerate_tmax"] = tmax

facts["Vraw_seeds"] = {
    "V(4,4)": V_raw(4, 6), "V(5,4)": V_raw(5, 6), "V(6,4)": V_raw(6, 6),
    "V(7,4)": V_raw(7, 6), "V(4,5)": V_raw(4, 7), "V(5,5)": V_raw(5, 7),
    "V(6,5)": V_raw(6, 7), "V(4,6)": V_raw(4, 8), "V(5,6)": V_raw(5, 8),
    "V(4,7)": V_raw(4, 9), "V(4,8)": V_raw(4, 10), "V(5,8)": V_raw(5, 10),
    "V(5,7)": V_raw(5, 9), "V(7,5)": V_raw(7, 7),
    # a=38 new degenerate points (a-2 = 36 = 2^2*3^2, kept at a=39..40);
    # a=39 added ZERO new points (a-2 = 37 PRIME, K8334 DEGEN-GROWTH);
    # a=40 adds ONE new point (a-2 = 38 = 2*19 COMPOSITE): (19,2)
    "V(4,9)": V_raw(4, 11), "V(6,6)": V_raw(6, 8), "V(9,4)": V_raw(9, 6),
    "V(12,3)": V_raw(12, 5), "V(18,2)": V_raw(18, 4), "V(19,2)": V_raw(19, 4)}

facts["A41_2"] = pc.A41(2)
facts["A41_3"] = pc.A41(3)
facts["A41_4"] = pc.A41(4)

print(json.dumps(facts, indent=1, default=str))
