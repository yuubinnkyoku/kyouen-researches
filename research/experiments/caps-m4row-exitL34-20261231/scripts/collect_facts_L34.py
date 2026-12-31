"""Collect all L(34) facts needed for the publication (README / K item / log)."""
import json
from math import comb
import precheck_L34 as pc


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
    return (45 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 34) * C(N - 1, t - 1)
            - 2 * C(N - 34, t) - (t - 1) * C(N - 34, t - 1))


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


NUML = pc.NUML34_TPOLY
facts = {"e": {2: 78, 3: 208}, "m": {2: 28, 3: 32}}
facts["d_k_4_2"] = {k: pc.dNum(4, 2, k) for k in range(0, 9)}
facts["d_k_4_3"] = {k: pc.dNum(4, 3, k) for k in range(0, 6)}
facts["d_8_4_2"] = pc.dNum(4, 2, 8)
facts["d_5_4_3"] = pc.dNum(4, 3, 5)
facts["d_1_4_6"] = pc.dNum(4, 6, 1)
facts["d_0_4_7"] = pc.dNum(4, 7, 0)
facts["d_0_4_8"] = pc.dNum(4, 8, 0)
facts["d_1_4_7"] = pc.dNum(4, 7, 1)
facts["d_3_4_4"] = pc.dNum(4, 4, 3)
facts["d_2_4_5"] = pc.dNum(4, 5, 2)
facts["d_4_4_3"] = pc.dNum(4, 3, 4)
facts["d_5_4_3_b"] = pc.dNum(4, 3, 5)
facts["Num_7_4"] = pc.NumL34(7, 4)
facts["Num_6_5"] = pc.NumL34(6, 5)
facts["Num_5_6"] = pc.NumL34(5, 6)
facts["Num_4_7"] = pc.NumL34(4, 7)
facts["Num_5_7"] = pc.NumL34(5, 7)
facts["Num_4_8"] = pc.NumL34(4, 8)
facts["Num_5_8"] = pc.NumL34(5, 8)


def crossing(v, k, nb_num):
    cs = list(NUML)
    for _ in range(k):
        cs = tpoly_delta(cs)
    stk = [1 if tpoly_at(cs, t, v) >= 0 else 0 for t in range(4, min(nb_num, 4000) + 1)]
    trk = [i for i in range(1, len(stk)) if stk[i] != stk[i - 1]]
    assert len(trk) == 1 and stk[0] == 1
    return trk[0] + 4 - 1


facts["cross_v2"] = {k: crossing(2, k, 371) for k in range(0, 29)}
facts["cross_v3"] = {k: crossing(3, k, 449) for k in range(0, 33)}

pts = [(t, v) for t in range(4, 33) for v in range(2, 33) if t * v <= 32]
facts["degenerate_points"] = pts
facts["degenerate_legacy_count"] = len([(t, v) for (t, v) in pts if v in (2, 3, 4)])
facts["Vraw_degenerate"] = {"(%d,%d)" % (t, v): V_raw(t, v + 2) for (t, v) in pts}

ok = 0
for (t, v) in pts:
    w = v + 2
    rows = tuple([t - 1, t - 34] + [t] * (w - 2))
    below = B_of(rows, t) is not None and B_of(rows, t) < phi5(t, w)
    assert below, (t, v)
    ok += 1
facts["degenerate_below_all"] = ok

facts["A35_2"] = pc.A35(2)
facts["A35_3"] = pc.A35(3)
facts["A35_4"] = pc.A35(4)

print(json.dumps(facts, indent=1, default=str))
