#!/usr/bin/env python3
"""judge_run12.py — judgment of the K8343 predictions on fresh data
a=181..200 (declared in
research/log/2026-12-31-1845z-fast-lane-e2-run12-claim.md, commit a56eab68).
Predictions derived ONLY from a<=180 data (K8343):

  F1  e(2) run structure increments a=181..200 (normal 181, gap 182, run 12 =
      {183,185,187,189,191}, normal 192, gap 193, run 13 starts 194):
      +2,+2,+3,+2,+3,+2,+3,+2,+3,+2,+3,+2,+2,+3,+2,+3,+2,+3,+2,+3
      (9 threes, 11 twos; predicted e(2)(200)=486).
  F2  m(2) stall: candidates 186 (residue-2 block x3, 8-gap) or 185
      (residue-1 shift, 7-gap); data decides.
  F3  m(3) stall at 197 (alternating gaps 18,17,18,17,18,17 -> next 18); then
      m(3)=a-12 (predicted m(3)(200)=188).
  F4  L6 double +6 pairs (183,184), (188,189), (193,194), (198,199).
  F5  fronts = max(M-3, 0), v=2..8.

Engine: Num_prod (product form, G1-verified identity; constructor full
value-table xcheck in K8338/K8340 kits). Exact integers, standard library only.
"""
import json
from math import comb

T_CAP = 40000
V_HI = 8
A_LO, A_HI = 181, 200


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

# F1: run-structure increments
e2_prev = 437  # published a=180 (K8343)
pred_inc = {181: 2, 182: 2, 183: 3, 184: 2, 185: 3, 186: 2, 187: 3, 188: 2,
            189: 3, 190: 2, 191: 3, 192: 2, 193: 2, 194: 3, 195: 2, 196: 3,
            197: 2, 198: 3, 199: 2, 200: 3}
c1 = {}
c1_ok = 0
for a in range(A_LO, A_HI + 1):
    got = per_a[a]["e2"] - e2_prev
    e2_prev = per_a[a]["e2"]
    ok = got == pred_inc[a]
    if ok:
        c1_ok += 1
    else:
        print(f"F1 FAIL a={a}: got +{got} predicted +{pred_inc[a]}")
        fail += 1
    c1[str(a)] = {"increment": got, "predicted": pred_inc[a], "pass": ok}
J["F1_run_structure"] = {"per_a": c1, "pass_count": c1_ok, "total": 20,
                         "all_pass": c1_ok == 20,
                         "e2_200": per_a[200]["e2"],
                         "predicted_e2_200": 486}
print(f"F1 run structure: {c1_ok}/20, e2(200)={per_a[200]['e2']} (pred 486)")

# F2: m(2) stall candidates 186 (residue-2 block x3) or 185 (residue-1 shift)
# published a=180 values (K8343): m(2)(180)=155, m(3)(180)=169
m2_prev_pub, m3_prev_pub = 155, 169
stalls_pred = [186, 185]  # discriminating set: one of these (or neither)
stalls_obs = ([A_LO] if per_a[A_LO]["m"]["2"] == m2_prev_pub else []) + \
    [a for a in range(A_LO + 1, A_HI + 1)
     if per_a[a]["m"]["2"] == per_a[a - 1]["m"]["2"]]
c2_ok = len(stalls_obs) >= 1 and all(x in stalls_pred for x in stalls_obs)
if not c2_ok:
    fail += 1
J["F2_m2_stall_candidates"] = {"candidates": stalls_pred,
                          "observed_stalls": stalls_obs,
                          "residue2_continue_hypothesis": 186 in stalls_obs,
                          "residue1_shift_hypothesis": 185 in stalls_obs,
                          "pass": c2_ok,
                          "stall_set_30_200": [30, 38, 46, 54, 62, 70, 78, 85,
                                               93, 101, 109, 116, 124, 132,
                                               139, 147, 155, 163, 170,
                                               178] + stalls_obs,
                          "stall_gaps_from_78": [7, 8, 8, 8, 7, 8, 8, 7, 8,
                                                 8, 8, 7, 8],
                          "note": "candidates 186 (residue-2 block x3, 8-gap) vs 185 (residue-1 shift, 7-gap); data decides",
                          "m2_181_200": [per_a[a]["m"]["2"]
                                         for a in range(A_LO, A_HI + 1)]}
print(f"F2 m(2) stalls: candidates {stalls_pred}, observed {stalls_obs}")

# C3: m(3) stalls (open prediction; record)
stalls3_obs = ([A_LO] if per_a[A_LO]["m"]["3"] == m3_prev_pub else []) + \
    [a for a in range(A_LO + 1, A_HI + 1)
     if per_a[a]["m"]["3"] == per_a[a - 1]["m"]["3"]]
d3_ok = stalls3_obs == [197]
if not d3_ok:
    fail += 1
J["F3_m3_stall_197"] = {"observed": stalls3_obs,
                     "predicted": [197],
                     "pass": d3_ok,
                     "m3_stall_set": [74, 92, 109, 127, 144, 162, 179] + stalls3_obs,
                     "m3_181_200": [per_a[a]["m"]["3"]
                                    for a in range(A_LO, A_HI + 1)],
                     "m3_200": per_a[200]["m"]["3"],
                     "predicted_m3_200": 188,
                     "note": "alternating gaps 18,17,18,17,18,17 -> next 18 -> stall 197; then m(3)=a-12 predicted"}
print(f"F3 m(3) stalls: predicted [197], observed {stalls3_obs}, "
      f"m3(200)={per_a[200]['m']['3']} (pred 188)")

# C4: L6 pairs
c4 = {}
for (x, y) in [(183, 184), (188, 189), (193, 194), (198, 199)]:
    e3_xm1 = per_a[x - 1]["e3"] if x - 1 in per_a else e3_pub[x - 1]
    ix = per_a[x]["e3"] - e3_xm1
    iy = per_a[y]["e3"] - per_a[x]["e3"]
    ok = ix == 6 and iy == 6
    if not ok:
        fail += 1
    c4[f"{x},{y}"] = {"incr_x": ix, "incr_y": iy, "is_double_plus6": ok}
J["F4_L6_pairs"] = c4
print(f"F4 L6 pairs: {json.dumps(c4)}")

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
J["F5_front_depth"] = {"checks": c5_tot, "pass": c5_ok}
print(f"F5 fronts: {c5_ok}/{c5_tot}")

report["fail"] = fail
with open(__file__.replace("scripts/judge_run12.py",
                           "output/judge_run12.json"), "w") as f:
    json.dump(report, f, indent=1)
print(f"saved; fail={fail}")
