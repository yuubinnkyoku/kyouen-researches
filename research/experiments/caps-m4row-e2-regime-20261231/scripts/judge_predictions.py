#!/usr/bin/env python3
"""judge_predictions.py — out-of-sample judgment of the structure discovered
in the a=73..88 sweep (extend_regime.py), on fresh data a=89..103, plus
completion of the m(3) map for a=65..72 (not in the published K8337 outputs).

Predictions judged (derived ONLY from a<=88 data):

  P1  e(2) run structure: +3 years come in runs of 5 alternating years with
      run starts 62, 73, 84 (arithmetic +11, parity alternating even/odd/
      even), each run followed by a normal year then a gap year (+2 at the
      "wrong" parity) at a = 72, 83, 94, ...
      => predicted increments a=89..95: +2, +3, +2, +3, +2, +2, +3
         (run 3 = 84, 86, 88, 90, 92 evens; gap year 94; run 4 starts at 95),
      => predicted increments a=96..103: +2, +3, +2, +3, +2, +3, +2, +3
         (run 4 = 95, 97, 99, 101, 103 odds).
  P2  L6 double +6 pair (88,89): predicted e(3) increment at 89 is +6
      (5-year periodicity: pairs (63,64), (68,69), (73,74), (78,79), (83,84)).
  P3  m(2) stall structure: stalls observed at 62, 70, 78, 85 (gaps 8, 8, 7).
      No prediction (L3 law refuted at a=85); a=89..95 recorded as data.
  P4  m(3) completion a=65..72 (published K8337 outputs lack m(3) there).

Engine: Num_prod (product form, G1-verified identity; constructor equality
re-verified on full value tables for 6 of the 16 years in
xcheck_constructor.py). Exact integers only.
"""
import json
from math import comb

T_CAP = 40000
V_HI = 8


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


def dk_numeric(a, v, deg):
    vals = [Num_prod(a, 4 + j, v) for j in range(deg + 1)]
    return [sum((-1) ** (k - j) * comb(k, j) * vals[j] for j in range(k + 1))
            for k in range(deg + 1)]


def e_scan(a, v):
    for t in range(4, T_CAP):
        if Num_prod(a, t, v) < 0:
            return t - 1
    return None


fail = 0
report = {"per_a": {}, "judgments": {}, "m3_completion": {}}

# ---- P4: complete m(3) (and m(2) re-check) for a=65..72 ----
for a in range(65, 73):
    deg = a - 1
    dk = dk_numeric(a, 3, deg)
    pos = [k for k in range(len(dk)) if dk[k] > 0]
    m3 = max(pos) if pos else None
    report["m3_completion"][str(a)] = m3
    print(f"a={a}: m3={m3} (a-4={a-4}, a-5={a-5})")

# ---- main sweep a=89..95 ----
per_a = {}
for a in range(89, 104):
    deg = a - 1
    fronts, ms = {}, {}
    for v in range(2, V_HI + 1):
        dk = dk_numeric(a, v, deg)
        f = 0
        while f < len(dk) and dk[f] == 0:
            f += 1
        fronts[v] = f
        pos = [k for k in range(len(dk)) if dk[k] > 0]
        ms[v] = max(pos) if pos else None
    e2 = e_scan(a, 2)
    e3 = e_scan(a, 3)
    per_a[a] = {"fronts": {str(v): fronts[v] for v in range(2, V_HI + 1)},
                "m": {str(v): ms[v] for v in range(2, V_HI + 1)},
                "e2": e2, "e3": e3}
    print(f"a={a}: e2={e2} e3={e3} m2={ms[2]} m3={ms[3]} front2={fronts[2]}")
report["per_a"] = {str(a): per_a[a] for a in per_a}

J = report["judgments"]

# P1: run-structure increment predictions
e2_prev = 211  # published a=88 value (extend_regime.py)
pred_inc = {89: 2, 90: 3, 91: 2, 92: 3, 93: 2, 94: 2, 95: 3,
            96: 2, 97: 3, 98: 2, 99: 3, 100: 2, 101: 3, 102: 2, 103: 3}
p1 = {}
p1_ok = 0
for a in range(89, 104):
    got = per_a[a]["e2"] - e2_prev
    e2_prev = per_a[a]["e2"]
    ok = got == pred_inc[a]
    if ok:
        p1_ok += 1
    p1[str(a)] = {"increment": got, "predicted": pred_inc[a], "pass": ok}
J["P1_run_structure"] = {"per_a": p1, "pass_count": p1_ok, "total": 15,
                         "all_pass": p1_ok == 15}
print(f"P1 run structure: {p1_ok}/15")

# P2: L6 pair (88,89)
inc89 = per_a[89]["e3"] - 554
J["P2_L6_pair_88_89"] = {"e3_88": 554, "e3_89": per_a[89]["e3"],
                         "increment": inc89, "predicted": 6,
                         "pass": inc89 == 6}
print(f"P2 pair (88,89): incr={inc89} (predicted +6)")

# P2b: L6 pairs (93,94) and (98,99) — 5-year periodicity continuation
inc_pairs = {}
for (x, y) in [(93, 94), (98, 99)]:
    ix = per_a[x]["e3"] - per_a[x - 1]["e3"]
    iy = per_a[y]["e3"] - per_a[x]["e3"]
    inc_pairs[f"{x},{y}"] = {"incr_x": ix, "incr_y": iy,
                             "is_double_plus6": ix == 6 and iy == 6}
    print(f"P2b pair ({x},{y}): +{ix},+{iy}")
J["P2b_L6_pairs_93_94_98_99"] = inc_pairs

# P3: m(2) stall data
m2_seq = {str(a): per_a[a]["m"]["2"] for a in per_a}
J["P3_m2_data_89_103"] = m2_seq

# front-depth re-check for a=89..103
r4_ok = 0
for a in range(89, 104):
    for v in range(2, V_HI + 1):
        M = (a - 1) // (v + 1)
        if per_a[a]["fronts"][str(v)] == max(M - 3, 0):
            r4_ok += 1
        else:
            print(f"FRONT MISMATCH a={a} v={v}")
            fail += 1
J["front_depth_89_103"] = {"checks": 15 * 7, "pass": r4_ok}

report["fail"] = fail
with open(__file__.replace("scripts/judge_predictions.py",
                           "output/judge_predictions.json"), "w") as f:
    json.dump(report, f, indent=1)
print(f"saved; fail={fail}")
