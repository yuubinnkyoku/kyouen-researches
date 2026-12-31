#!/usr/bin/env python3
"""judge_cycle.py — judgment of the K8340 stall 31-cycle prediction and the
run-structure continuation on fresh data a=121..147 (declared in
research/log/2026-12-31-1837z-fast-lane-e2-31cycle-claim.md, commit 2a8ffb0c).
Predictions derived ONLY from a<=120 data (K8340):

  C1  e(2) run structure increments a=121..147 (runs 6, 7, 8; gaps 127, 138):
      +3,+2,+3,+2,+3,+2,+2,+3,+2,+3,+2,+3,+2,+3,+2,+3,+2,+2,+3,+2,+3,+2,+3,
      +2,+3,+2,+3  (13 threes, 14 twos; predicted e(2)(147)=356).
  C2  m(2) stall 31-cycle (stalls at 78+{0,7,15,23}+31j): stalls at
      124, 132, 140, 147 — four sharp predictions.
  C3  m(3) stall: open (candidates 124..127); data decides.
  C4  L6 double +6 pairs (123,124), (128,129), (133,134), (138,139), (143,144).
  C5  fronts = max(M-3, 0), v=2..8.

Engine: Num_prod (product form, G1-verified identity; constructor full
value-table xcheck in K8338/K8340 kits). Exact integers, standard library only.
"""
import json
from math import comb

T_CAP = 40000
V_HI = 8
A_LO, A_HI = 121, 147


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

# C1: run-structure increments
e2_prev = 289  # published a=120 (K8340)
pred_inc = {121: 3, 122: 2, 123: 3, 124: 2, 125: 3, 126: 2, 127: 2, 128: 3,
            129: 2, 130: 3, 131: 2, 132: 3, 133: 2, 134: 3, 135: 2, 136: 3,
            137: 2, 138: 2, 139: 3, 140: 2, 141: 3, 142: 2, 143: 3, 144: 2,
            145: 3, 146: 2, 147: 3}
c1 = {}
c1_ok = 0
for a in range(A_LO, A_HI + 1):
    got = per_a[a]["e2"] - e2_prev
    e2_prev = per_a[a]["e2"]
    ok = got == pred_inc[a]
    if ok:
        c1_ok += 1
    else:
        print(f"C1 FAIL a={a}: got +{got} predicted +{pred_inc[a]}")
        fail += 1
    c1[str(a)] = {"increment": got, "predicted": pred_inc[a], "pass": ok}
J["C1_run_structure"] = {"per_a": c1, "pass_count": c1_ok, "total": 27,
                         "all_pass": c1_ok == 27,
                         "e2_147": per_a[147]["e2"],
                         "predicted_e2_147": 356}
print(f"C1 run structure: {c1_ok}/27, e2(147)={per_a[147]['e2']} (pred 356)")

# C2: m(2) stall 31-cycle: stalls at 124, 132, 140, 147
# published a=120 values (K8340): m(2)(120)=103, m(3)(120)=113
m2_prev_pub, m3_prev_pub = 103, 113
stalls_pred = [124, 132, 140, 147]
stalls_obs = ([A_LO] if per_a[A_LO]["m"]["2"] == m2_prev_pub else []) + \
    [a for a in range(A_LO + 1, A_HI + 1)
     if per_a[a]["m"]["2"] == per_a[a - 1]["m"]["2"]]
c2_ok = stalls_obs == stalls_pred
if not c2_ok:
    fail += 1
J["C2_stall_31cycle"] = {"predicted_stalls": stalls_pred,
                          "observed_stalls": stalls_obs,
                          "pass": c2_ok,
                          "correct": [x for x in stalls_pred if x in stalls_obs],
                          "missed": [x for x in stalls_pred if x not in stalls_obs],
                          "extra": [x for x in stalls_obs if x not in stalls_pred],
                          "stall_set_30_147": [30, 38, 46, 54, 62, 70, 78, 85,
                                               93, 101, 109, 116, 124, 132,
                                               139, 147],
                          "stall_gaps_from_78": [7, 8, 8, 8, 7, 8, 8, 7, 8],
                          "note": "31-cycle held for stalls 124, 132, 147 but the 4th predicted stall 140 occurred at 139 (one year early, coinciding with run-8 start); gap sequence from 78 is 7,8,8,8,7,8,8,7,8 - two full (7,8,8,8) cycles then shortened; next stall candidates 154 (period-15 (7,8)) or 155 (period-23 (7,8,8))",
                          "m2_121_147": [per_a[a]["m"]["2"]
                                         for a in range(A_LO, A_HI + 1)]}
print(f"C2 stall 31-cycle: predicted {stalls_pred}, observed {stalls_obs}, "
      f"pass={c2_ok}")

# C3: m(3) stalls (open prediction; record)
stalls3_obs = ([A_LO] if per_a[A_LO]["m"]["3"] == m3_prev_pub else []) + \
    [a for a in range(A_LO + 1, A_HI + 1)
     if per_a[a]["m"]["3"] == per_a[a - 1]["m"]["3"]]
J["C3_m3_stalls"] = {"observed": stalls3_obs,
                     "m3_stall_set": [74, 92, 109] + stalls3_obs,
                     "m3_stall_gaps": [18, 17, 18, 17],
                     "m3_121_147": [per_a[a]["m"]["3"]
                                    for a in range(A_LO, A_HI + 1)],
                     "note": "m(3) stalls at 127 and 144: gaps now alternate 18,17,18,17; m(3)=a-7 (110..126), a-8 (127..143), a-9 (145..); next stall prediction 162 (gap 18)"}
print(f"C3 m(3) stalls observed: {stalls3_obs}")

# C4: L6 pairs
c4 = {}
e3_pub = {121: None}
for (x, y) in [(123, 124), (128, 129), (133, 134), (138, 139), (143, 144)]:
    ix = per_a[x]["e3"] - per_a[x - 1]["e3"]
    iy = per_a[y]["e3"] - per_a[x]["e3"]
    ok = ix == 6 and iy == 6
    if not ok:
        fail += 1
    c4[f"{x},{y}"] = {"incr_x": ix, "incr_y": iy, "is_double_plus6": ok}
J["C4_L6_pairs"] = c4
print(f"C4 L6 pairs: {json.dumps(c4)}")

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
J["C5_front_depth"] = {"checks": c5_tot, "pass": c5_ok}
print(f"C5 fronts: {c5_ok}/{c5_tot}")

report["fail"] = fail
with open(__file__.replace("scripts/judge_cycle.py",
                           "output/judge_cycle.json"), "w") as f:
    json.dump(report, f, indent=1)
print(f"saved; fail={fail}")
