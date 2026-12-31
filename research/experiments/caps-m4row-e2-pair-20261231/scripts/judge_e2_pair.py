#!/usr/bin/env python3
"""judge_e2_pair.py — K8325 prediction judgments at a=61..64 (constructor-only,
exact integers, standalone).  Targets (declared in
research/log/2026-12-31-1755z-fast-lane-e2-pair-claim.md):

  J1  e(2)(60) independent recomputation (published K8325 value 142).
  J2  e(2)(61..64): glitch-pair (60,61) judgment (predicted e(2)(61)=144, +2)
      and the post-pair chain restart (odd years 63.. with +2 each).
  J3  m(2)(61..64): L3 stall law m(2)(a)=a-5-floor((a-22)/8) judgment,
      next predicted stall at a=62 (m(2)(61)=m(2)(62)=52).
  J4  e(3)(61..64) + m(3)(61..64): L6 double +6 pair (63,64) judgment.
  J5  zero fronts at a=60,61,62 (v=2..8) vs FRONT-DEPTH (K8331/K8333):
      front depth must equal max(M-3, 0), M = floor((a-1)/(v+1)).

Definitions (identical to scan_ladder_fronts.py, K8325 kit):
  e(a,v)  = (first t >= 4 with NumL_a(t,v) < 0) - 1   [sequential scan]
  m(a,v)  = largest k with d_k(4,v) > 0, d_k = Delta^k NumL_a(t,v) at t=4
  front   = #{k >= 0 : d_k(4,v) = 0, contiguous from k=0}
Constructor: build_NumL_a (K8303 G6, verifier-identical), cross-checked
against the independent 6-term product form Num_prod (FRONT-B kit G1).
"""
import json
import sys
from math import comb


def _vadd(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0)
            for i in range(n)]


def _vmul(p, q):
    new = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            new[i + j] += x * y
    return new


def build_NumL_a(a):
    def lin(c1, c0, j):
        return [[-j], [c1, c0]]
    NL = lambda j: lin(1, 1, j)
    TV = lambda i: lin(0, 1, i)
    T1 = [[0], [1]]
    Tm1 = [[-1], [1]]
    Tma = [[-a], [1]]

    def prod(factors):
        r = [[1]]
        for f in factors:
            new = [[0] for _ in range(len(r) + len(f) - 1)]
            for i, x in enumerate(r):
                for jj, y in enumerate(f):
                    new[i + jj] = _vadd(new[i + jj], _vmul(x, y))
            r = new
        return r

    t1 = prod([NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 4)])
    t2 = prod([Tm1, T1] + [NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 3)])
    t3 = prod([TV(0)] + [NL(j) for j in range(1, a)])
    t4 = prod([Tma, T1] + [NL(j) for j in range(1, a)])
    t5 = prod([TV(a - 1)] + [TV(i) for i in range(0, a - 1)])
    t6 = prod([Tm1, T1] + [TV(i) for i in range(0, a - 1)])

    def tadd(p, q):
        n = max(len(p), len(q))
        return [_vadd(p[i] if i < len(p) else [0],
                      q[i] if i < len(q) else [0]) for i in range(n)]

    def tscale(p, c):
        return [[c * x for x in row] for row in p]

    num = tadd(tadd(tscale(t1, 4), tscale(t2, 2)),
               tadd(tadd(tscale(t3, -2), tscale(t4, -1)),
                    tadd(tscale(t5, -2), tscale(t6, -1))))
    while len(num) > 1 and all(c == 0 for c in num[-1]):
        num.pop()
    return num


def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r


def tpoly_at(cs, t, v):
    r = 0
    for c in reversed(cs):
        r = r * t + pval(c, v)
    return r


def tpoly_delta(cs):
    out = [None] * len(cs)
    for j in range(len(cs)):
        acc = [0]
        for i in range(j + 1, len(cs)):
            if any(x != 0 for x in cs[i]):
                acc = _vadd(acc, [x * comb(i, j) for x in cs[i]])
        out[j] = acc
    return out


def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r


def Num_prod(a, t, v):
    """Independent 6-term product form (FRONT-B kit G1-verified)."""
    N = t * (v + 1)
    tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = ((t - 1) * t * prodr(N - j for j in range(4, a))
          * prodr(tv - i for i in range(0, 3)))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6


T_CAP = 40000
V_HI = 8
A_LIST = [60, 61, 62, 63, 64]

fail = 0
report = {"per_a": {}, "judgments": {}, "cross_checks": {}}

for a in A_LIST:
    num = build_NumL_a(a)
    deg = len(num) - 1
    # cross-check constructor vs product form
    cc = 0
    for (t, v) in [(4, 2), (4, 3), (7, 5), (11, 2), (a // 2 or 4, 4), (deg, 8)]:
        if tpoly_at(num, t, v) != Num_prod(a, t, v):
            print(f"CROSS-CHECK FAIL a={a} t={t} v={v}")
            fail += 1
        cc += 1
    report["cross_checks"][f"a={a}"] = cc
    # fronts + m via difference table
    cs = list(num)
    dtab = {v: [] for v in range(2, V_HI + 1)}
    for k in range(deg + 1):
        for v in range(2, V_HI + 1):
            dtab[v].append(sum(pval(cs[j], v) * 4 ** j for j in range(len(cs))))
        cs = tpoly_delta(cs)
    fronts = {}
    ms = {}
    for v in range(2, V_HI + 1):
        dk = dtab[v]
        f = 0
        while f < len(dk) and dk[f] == 0:
            f += 1
        fronts[v] = f
        ms[v] = max((k for k in range(len(dk)) if dk[k] > 0), default=None)
    # e values
    es = {}
    for v in (2, 3):
        e = None
        for t in range(4, T_CAP):
            if tpoly_at(num, t, v) < 0:
                e = t - 1
                break
        es[v] = e
        if e is None:
            print(f"e-SCAN HIT T_CAP a={a} v={v}")
            fail += 1
    report["per_a"][a] = {
        "fronts_v2_8": {str(v): fronts[v] for v in range(2, V_HI + 1)},
        "m_v2_8": {str(v): ms[v] for v in range(2, V_HI + 1)},
        "e2": es[2], "e3": es[3],
    }
    print(f"a={a}: e2={es[2]} e3={es[3]} m2={ms[2]} m3={ms[3]} "
          f"fronts={ {v: fronts[v] for v in range(2, 9)} }")

# ---- judgments ----
J = report["judgments"]
p60 = report["per_a"][60]
p61 = report["per_a"][61]
p62 = report["per_a"][62]
p63 = report["per_a"][63]
p64 = report["per_a"][64]

# J1: e(2)(60) == 142 (K8325 published)
J["J1_e2_60_reproduction"] = {"value": p60["e2"], "expected": 142,
                              "pass": p60["e2"] == 142}
# J2: pair (60,61): e(2)(61) - e(2)(60) == 2 and predicted 144
d61 = p61["e2"] - p60["e2"]
J["J2_pair_60_61"] = {"e2_60": p60["e2"], "e2_61": p61["e2"], "incr": d61,
                      "predicted_e2_61": 144,
                      "is_glitch_pair": d61 == 2,
                      "pass": (d61 == 2 and p61["e2"] == 144)}
# J2b: chain restart after pair: odd years 63, 64 increments
J["J2b_chain_after_pair"] = {
    "e2_62": p62["e2"], "e2_63": p63["e2"], "e2_64": p64["e2"],
    "incr_62": p62["e2"] - p61["e2"], "incr_63": p63["e2"] - p62["e2"],
    "incr_64": p64["e2"] - p63["e2"]}
# J3: L3 stall law m(2)(a) = a-5-floor((a-22)/8) at a=61..64
l3 = {}
for a in (61, 62, 63, 64):
    pred = a - 5 - (a - 22) // 8
    val = report["per_a"][a]["m_v2_8"]["2"]
    l3[str(a)] = {"value": val, "predicted": pred, "pass": val == pred}
J["J3_L3_stall_law"] = l3
J["J3_stall_at_62"] = {"m2_61": p61["m_v2_8"]["2"], "m2_62": p62["m_v2_8"]["2"],
                       "is_stall": p61["m_v2_8"]["2"] == p62["m_v2_8"]["2"],
                       "predicted_both": 52}
# J4: L6 e(3) increments + double +6 pair (63,64)
e3s = {a: report["per_a"][a]["e3"] for a in (60, 61, 62, 63, 64)}
inc3 = {a: e3s[a] - e3s[a - 1] for a in (61, 62, 63, 64)}
J["J4_L6_e3"] = {"e3": {str(k): v for k, v in e3s.items()},
                 "increments": {str(k): v for k, v in inc3.items()},
                 "pair_63_64_is_double_plus6": inc3[63] == 6 and inc3[64] == 6}
# J5: fronts vs FRONT-DEPTH at a=60,61,62
j5 = {}
for a in (60, 61, 62):
    row = {}
    for v in range(2, V_HI + 1):
        M = (a - 1) // (v + 1)
        expected = max(M - 3, 0)
        val = report["per_a"][a]["fronts_v2_8"][str(v)]
        row[str(v)] = {"front": val, "M": M, "expected_depth": expected,
                       "pass": val == expected}
    j5[str(a)] = row
J["J5_fronts_vs_FRONT_DEPTH"] = j5

for name, res in J.items():
    if isinstance(res, dict) and "pass" in res and not res["pass"]:
        fail += 1
        print(f"JUDGMENT FAIL: {name}")
    if name == "J3_L3_stall_law":
        for k, r in res.items():
            if not r["pass"]:
                fail += 1
                print(f"JUDGMENT FAIL: J3 at a={k}")
    if name == "J5_fronts_vs_FRONT_DEPTH":
        for a, row in res.items():
            for v, r in row.items():
                if not r["pass"]:
                    fail += 1
                    print(f"JUDGMENT FAIL: J5 a={a} v={v}")

report["total_cross_checks"] = sum(report["cross_checks"].values())
report["result"] = "ALL JUDGMENTS COMPUTED, 0 FAILURES" if fail == 0 else f"{fail} FAILURES"
print()
print(json.dumps(report["judgments"], indent=1)[:2000])
print()
print("RESULT:", report["result"])
with open(__file__.replace("scripts/judge_e2_pair.py", "output/e2_pair_judgment.json"), "w") as f:
    json.dump(report, f, indent=1)
sys.exit(0 if fail == 0 else 1)
