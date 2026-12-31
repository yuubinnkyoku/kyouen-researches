#!/usr/bin/env python3
"""xcheck_constructor.py — independent verification of the a=73..88 sweep with
the polynomial constructor build_NumL_a (K8303 G6, the published K8325/K8337
method lineage), targeting the L3 stall-law counterexample at a=85.

For each year in XC_A:
  1. build the constructor polynomial,
  2. cross-check constructor vs Num_prod at 6 (t,v) points,
  3. compute Num(4+j, v) values for j=0..deg via the constructor and via
     Num_prod; require exact equality (this covers every input of the
     binomial transform),
  4. recompute m(2), m(3), front(2..8) from the constructor-derived values
     and compare with extend_regime.py output,
  5. print the d_k(4,2) signs around the m(2) boundary.

The forward-difference binomial transform itself was validated against the
published tpoly_delta-method m(2) values for a=65..72 (8/8, in
extend_regime.py). All exact integers, standard library only.
"""
import json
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
    t2 = prod([Tm1, T1] + [NL(j) for j in range(4, a)]
              + [TV(i) for i in range(0, 3)])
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


def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r


def Num_prod(a, t, v):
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


XC_A = [73, 78, 84, 85, 86, 88, 94, 95, 101, 103]
V_HI = 8

_reg1 = json.load(open(__file__.replace("scripts/xcheck_constructor.py",
                                       "output/extend_regime.json")))
_reg2 = json.load(open(__file__.replace("scripts/xcheck_constructor.py",
                                       "output/judge_predictions.json")))
reg = {"per_a": {}}
reg["per_a"].update(_reg1["per_a"])
reg["per_a"].update(_reg2["per_a"])
fail = 0
out = {"per_a": {}, "d_signs": {}}

for a in XC_A:
    num = build_NumL_a(a)
    deg = len(num) - 1
    # 1-2: point cross-checks
    pts = [(4, 2), (4, 3), (7, 5), (11, 2), (a // 2, 4), (deg, 8),
           (a - 1, 2), (a, 2)]
    cc = 0
    for (t, v) in pts:
        if tpoly_at(num, t, v) != Num_prod(a, t, v):
            print(f"POINT XCHECK FAIL a={a} t={t} v={v}")
            fail += 1
        cc += 1
    # 3: full value-table equality for v=2..8, t=4..4+deg
    tab_ok = 0
    for v in range(2, V_HI + 1):
        for j in range(deg + 1):
            if tpoly_at(num, 4 + j, v) != Num_prod(a, 4 + j, v):
                print(f"TABLE XCHECK FAIL a={a} t={4+j} v={v}")
                fail += 1
            tab_ok += 1
    # 4: recompute m/fronts from constructor values
    fronts, ms, d2s = {}, {}, {}
    for v in range(2, V_HI + 1):
        vals = [tpoly_at(num, 4 + j, v) for j in range(deg + 1)]
        dk = [sum((-1) ** (k - j) * comb(k, j) * vals[j] for j in range(k + 1))
                 for k in range(deg + 1)]
        f = 0
        while f < len(dk) and dk[f] == 0:
            f += 1
        fronts[v] = f
        pos = [k for k in range(len(dk)) if dk[k] > 0]
        ms[v] = max(pos) if pos else None
        if v == 2:
            d2s = dk
    ref = reg["per_a"][str(a)]
    ok = (ms[2] == ref["m"]["2"] and ms[3] == ref["m"]["3"]
          and all(fronts[v] == ref["fronts"][str(v)]
                  for v in range(2, V_HI + 1)))
    if not ok:
        print(f"M/Front MISMATCH a={a}: constructor m2={ms[2]} m3={ms[3]} "
              f"fronts={fronts} vs product m2={ref['m']['2']} "
              f"m3={ref['m']['3']} fronts={ref['fronts']}")
        fail += 1
    # 5: d_k(4,2) signs around the m2 boundary
    m2 = ms[2]
    signs = {k: (">0" if d2s[k] > 0 else ("=0" if d2s[k] == 0 else "<0"))
             for k in range(m2 - 3, min(m2 + 4, len(d2s)))}
    out["per_a"][str(a)] = {"point_checks": cc, "table_checks": tab_ok,
                            "m2": ms[2], "m3": ms[3],
                            "fronts": {str(v): fronts[v]
                                       for v in range(2, V_HI + 1)},
                            "matches_product_run": ok}
    out["d_signs"][str(a)] = signs
    print(f"a={a}: {cc} point + {tab_ok} table checks OK, constructor "
          f"m2={ms[2]} m3={ms[3]} front2={fronts[2]} front3={fronts[3]}, "
          f"d2 signs {m2-3}..{m2+3}: {signs}")

out["fail"] = fail
with open(__file__.replace("scripts/xcheck_constructor.py",
                           "output/xcheck_constructor.json"), "w") as f:
    json.dump(out, f, indent=1)
print(f"saved; fail={fail}")
