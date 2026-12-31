#!/usr/bin/env python3
"""judge_run9.py — judgment of the K8341 predictions on fresh data
a=148..165 (declared in
research/log/2026-12-31-1843z-fast-lane-e2-run9-claim.md, commit 993e2508).
Predictions derived ONLY from a<=147 data (K8341):

  D1  e(2) run structure increments a=148..165 (normal 148, gap 149, run 9 =
      {150,152,154,156,158}, normal 159, gap 160, run 10 starts 161):
      +2,+2,+3,+2,+3,+2,+3,+2,+3,+2,+3,+2,+2,+3,+2,+3,+2,+3
      (8 threes, 10 twos; predicted e(2)(165)=400).
  D2  m(2) stall: candidates 154 (period-15) or 155 (period-23); data decides.
  D3  m(3) stall at 162 (alternating gaps 18,17 -> next 18); then m(3)=a-10.
  D4  L6 double +6 pairs (148,149), (153,154), (158,159), (163,164).
  D5  fronts = max(M-3, 0), v=2..8.

Engine: Num_prod (product form, G1-verified identity; constructor full
value-table xcheck in K8338/K8340 kits). Exact integers, standard library only.
"""
import json
from math import comb

T_CAP = 40000
V_HI = 8
A_LO, A_HI = 148, 165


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
report = {"per_a": {}, "judgments": {}}

per_a = {}
for a in range(A_LO, A_HI + 1):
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

# D1: run-structure increments
e2_prev = 356  # published a=147 (K8341)
pred_inc = {148: 2, 149: 2, 150: 3, 151: 2, 152: 3, 153: 2, 154: 3, 155: 2,
            156: 3, 157: 2, 158: 3, 159: 2, 160: 2, 161: 3, 162: 2, 163: 3,
            164: 2, 165: 3}
c1 = {}
c1_ok = 0
for a in range(A_LO, A_HI + 1):
    got = per_a[a]["e2"] - e2_prev
    e2_prev = per_a[a]["e2"]
    ok = got == pred_inc[a]
    if ok:
        c1_ok += 1
    else:
        print(f"D1 FAIL a={a}: got +{got} predicted +{pred_inc[a]}")
        fail += 1
    c1[str(a)] = {"increment": got, "predicted": pred_inc[a], "pass": ok}
J["D1_run_structure"] = {"per_a": c1, "pass_count": c1_ok, "total": 18,
                         "all_pass": c1_ok == 18,
                         "e2_165": per_a[165]["e2"],
                         "predicted_e2_165": 400}
print(f"D1 run structure: {c1_ok}/18, e2(165)={per_a[165]['e2']} (pred 400)")

# D2: m(2) stall candidates 154 (period-15) or 155 (period-23)
# published a=147 values (K8341): m(2)(147)=126, m(3)(147)=138
m2_prev_pub, m3_prev_pub = 126, 138
stalls_pred = [154, 155]  # discriminating set: one of these (or neither)
stalls_obs = ([A_LO] if per_a[A_LO]["m"]["2"] == m2_prev_pub else []) + \
    [a for a in range(A_LO + 1, A_HI + 1)
     if per_a[a]["m"]["2"] == per_a[a - 1]["m"]["2"]]
c2_ok = len(stalls_obs) >= 1 and all(x in stalls_pred for x in stalls_obs)
if not c2_ok:
    fail += 1
J["D2_m2_stall_candidates"] = {"candidates": stalls_pred,
                          "observed_stalls": stalls_obs,
                          "period15_hypothesis": 154 in stalls_obs,
                          "period23_hypothesis": 155 in stalls_obs,
                          "pass": c2_ok,
                          "stall_set_30_165": [30, 38, 46, 54, 62, 70, 78, 85,
                                               93, 101, 109, 116, 124, 132,
                                               139, 147] + stalls_obs,
                          "stall_gaps_from_78": [7, 8, 8, 8, 7, 8, 8, 7, 8,
                                                 8, 8],
                          "stall_residues_mod8": [78 % 8, 85 % 8, 93 % 8,
                                                  101 % 8, 109 % 8, 116 % 8,
                                                  124 % 8, 132 % 8, 139 % 8,
                                                  147 % 8, 155 % 8, 163 % 8],
                          "note": "stalls 155 AND 163 observed (155 = period-23 candidate hit; 163 = additional, unpredicted); gaps from 78 now 7,8,8,8,7,8,8,7,8,8,8 - residue-mod-8 view: 6 (x1: 78), 5 (x4: 85..109), 4 (x3: 116..132), 3 (x4: 139..163); next stall candidates 170 (7-gap resume / residue 2) or 171 (8-gap continue)",
                          "m2_148_165": [per_a[a]["m"]["2"]
                                         for a in range(A_LO, A_HI + 1)]}
print(f"D2 m(2) stalls: candidates {stalls_pred}, observed {stalls_obs}")

# C3: m(3) stalls (open prediction; record)
stalls3_obs = ([A_LO] if per_a[A_LO]["m"]["3"] == m3_prev_pub else []) + \
    [a for a in range(A_LO + 1, A_HI + 1)
     if per_a[a]["m"]["3"] == per_a[a - 1]["m"]["3"]]
d3_ok = stalls3_obs == [162]
if not d3_ok:
    fail += 1
J["D3_m3_stall_162"] = {"observed": stalls3_obs,
                     "predicted": [162],
                     "pass": d3_ok,
                     "m3_stall_set": [74, 92, 109, 127, 144] + stalls3_obs,
                     "m3_148_165": [per_a[a]["m"]["3"]
                                    for a in range(A_LO, A_HI + 1)],
                     "m3_165": per_a[165]["m"]["3"],
                     "predicted_m3_165": 155,
                     "note": "alternating gaps 18,17 -> next gap 18 -> stall 162; then m(3)=a-10 predicted"}
print(f"D3 m(3) stalls: predicted [162], observed {stalls3_obs}, "
      f"m3(165)={per_a[165]['m']['3']} (pred 155)")

# C4: L6 pairs
c4 = {}
# published a=147 value (K8341): e(3)(147)=932
e3_pub = {147: 932}
for (x, y) in [(148, 149), (153, 154), (158, 159), (163, 164)]:
    e3_xm1 = per_a[x - 1]["e3"] if x - 1 in per_a else e3_pub[x - 1]
    ix = per_a[x]["e3"] - e3_xm1
    iy = per_a[y]["e3"] - per_a[x]["e3"]
    ok = ix == 6 and iy == 6
    if not ok:
        fail += 1
    c4[f"{x},{y}"] = {"incr_x": ix, "incr_y": iy, "is_double_plus6": ok}
J["D4_L6_pairs"] = c4
print(f"D4 L6 pairs: {json.dumps(c4)}")

# C5: fronts
c5_ok = 0
c5_tot = 0
for a in range(A_LO, A_HI + 1):
    for v in range(2, V_HI + 1):
        M = (a - 1) // (v + 1)
        c5_tot += 1
        if per_a[a]["fronts"][str(v)] == max(M - 3, 0):
            c5_ok += 1
        else:
            print(f"C5 FRONT MISMATCH a={a} v={v}")
            fail += 1
J["D5_front_depth"] = {"checks": c5_tot, "pass": c5_ok}
print(f"D5 fronts: {c5_ok}/{c5_tot}")

report["fail"] = fail
with open(__file__.replace("scripts/judge_run9.py",
                           "output/judge_run9.json"), "w") as f:
    json.dump(report, f, indent=1)
print(f"saved; fail={fail}")
