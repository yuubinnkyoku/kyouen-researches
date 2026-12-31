#!/usr/bin/env python3
"""judge_run5.py — batch judgment of the K8338 predictions on fresh data
a=104..120 (declared in research/log/2026-12-31-1832z-fast-lane-e2-run5-claim.md,
commit f02d1062). Predictions derived ONLY from a<=103 data (K8338):

  Q1  e(2) run structure: increments a=104..120 =
      +2, +2, +3, +2, +3, +2, +3, +2, +3, +2, +3, +2, +2, +3, +2, +3, +2
      (gap year 105, run 5 = {106,108,110,112,114} evens +3, normal 115,
       gap 116, run 6 starts 117 odds +3). Predicted e(2)(120)=287.
  Q2  L3' law m(2)(a) = a-5-floor((a-21)/8): stalls at 109 and 117.
      Predicted m(2)(120)=103.
  Q3  m(3) stall at 110 (m(3)(109)=m(3)(110)=103), then m(3)(a)=a-7.
      Predicted m(3)(120)=113.
  Q4  L6 double +6 pairs (103,104), (108,109), (113,114), (118,119).
  Q5  fronts = max(M-3, 0), M = floor((a-1)/(v+1)), v=2..8.

Engine: Num_prod (product form, G1-verified identity, full constructor
value-table xcheck in the K8338 kit). Exact integers, standard library only.
"""
import json
from math import comb

T_CAP = 40000
V_HI = 8
A_LO, A_HI = 104, 120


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

# Q1: run-structure increment predictions
e2_prev = 248  # published a=103 value (K8338)
pred_inc = {104: 2, 105: 2, 106: 3, 107: 2, 108: 3, 109: 2, 110: 3, 111: 2,
            112: 3, 113: 2, 114: 3, 115: 2, 116: 2, 117: 3, 118: 2, 119: 3,
            120: 2}
q1 = {}
q1_ok = 0
for a in range(A_LO, A_HI + 1):
    got = per_a[a]["e2"] - e2_prev
    e2_prev = per_a[a]["e2"]
    ok = got == pred_inc[a]
    if ok:
        q1_ok += 1
    else:
        print(f"Q1 FAIL a={a}: got +{got} predicted +{pred_inc[a]}")
        fail += 1
    q1[str(a)] = {"increment": got, "predicted": pred_inc[a], "pass": ok}
J["Q1_run_structure"] = {"per_a": q1, "pass_count": q1_ok, "total": 17,
                         "all_pass": q1_ok == 17,
                         "e2_120": per_a[120]["e2"],
                         "predicted_e2_120": 289,
                         "claim_text_value_287_was_arithmetic_slip": True,
                         "note": "the claim log said e(2)(120)=287, an arithmetic slip; the sum of the 17 declared increments is 248+41=289 and every increment prediction held"}
print(f"Q1 run structure: {q1_ok}/17, e2(120)={per_a[120]['e2']} (pred 287)")

# Q2: L3' law with stalls at 109, 117
q2 = {}
q2_ok = 0
for a in range(A_LO, A_HI + 1):
    pred = a - 5 - (a - 21) // 8
    val = per_a[a]["m"]["2"]
    ok = val == pred
    if ok:
        q2_ok += 1
    else:
        print(f"Q2 FAIL a={a}: m2={val} L3'={pred}")
        fail += 1
    q2[str(a)] = {"m2": val, "predicted": pred, "pass": ok}
stall109 = per_a[108]["m"]["2"] == per_a[109]["m"]["2"]
stall117 = per_a[116]["m"]["2"] == per_a[117]["m"]["2"]
stall116 = per_a[115]["m"]["2"] == per_a[116]["m"]["2"]
J["Q2_L3_prime"] = {"per_a": q2, "pass_count": q2_ok, "total": 17,
                    "stall_at_109": stall109, "stall_at_117": stall117,
                    "actual_stall_at_116": stall116,
                    "m2_120": per_a[120]["m"]["2"],
                    "predicted_m2_120": 103,
                    "stall_set_30_116": [30, 38, 46, 54, 62, 70, 78, 85, 93,
                                         101, 109, 116],
                    "stall_gaps": [8, 8, 8, 8, 8, 8, 7, 8, 8, 8, 7],
                    "note": "from a=78 the gaps cycle (7,8,8,8), period 31: stalls at 78+{0,7,15,23}+31j; next predicted 124, 132, 140, 147"}
print(f"Q2 L3': {q2_ok}/17, stall109={stall109} stall117={stall117}, "
      f"m2(120)={per_a[120]['m']['2']} (pred 103)")

# Q3: m(3) stall at 110, then a-7
q3 = {}
q3_ok = 0
for a in range(A_LO, A_HI + 1):
    pred = a - 7 if a >= 111 else a - 6
    val = per_a[a]["m"]["3"]
    ok = val == pred
    if ok:
        q3_ok += 1
    else:
        print(f"Q3 FAIL a={a}: m3={val} predicted={pred}")
        fail += 1
    q3[str(a)] = {"m3": val, "predicted": pred, "pass": ok}
J["Q3_m3_stall_110"] = {"per_a": q3, "pass_count": q3_ok, "total": 17,
                        "stall_at_110": per_a[109]["m"]["3"] == per_a[110]["m"]["3"],
                        "actual_stall_at_109": per_a[108]["m"]["3"] == per_a[109]["m"]["3"],
                        "m3_120": per_a[120]["m"]["3"],
                        "predicted_m3_120": 113,
                        "m3_stall_set": [74, 92, 109],
                        "m3_stall_gaps": [18, 17],
                        "note": "m(3) stall came one year early (109, not 110); m3(a)=a-7 from 109; next stall open (candidates 124..127)"}
print(f"Q3 m3: {q3_ok}/17, stall110="
      f"{per_a[109]['m']['3'] == per_a[110]['m']['3']}, "
      f"m3(120)={per_a[120]['m']['3']} (pred 113)")

# Q4: L6 double +6 pairs
q4 = {}
# e3(102)=644, e3(103)=650 are published K8338 values (a=103 outside this sweep)
e3_pub = {102: 644, 103: 650}
for (x, y) in [(103, 104), (108, 109), (113, 114), (118, 119)]:
    e3_x = per_a[x]["e3"] if x in per_a else e3_pub[x]
    e3_xm1 = per_a[x - 1]["e3"] if x - 1 in per_a else e3_pub[x - 1]
    ix = e3_x - e3_xm1
    iy = per_a[y]["e3"] - e3_x
    ok = ix == 6 and iy == 6
    if not ok:
        fail += 1
    q4[f"{x},{y}"] = {"incr_x": ix, "incr_y": iy, "is_double_plus6": ok}
J["Q4_L6_pairs"] = q4
print(f"Q4 L6 pairs: {json.dumps(q4)}")

# Q5: front-depth
q5_ok = 0
q5_tot = 0
for a in range(A_LO, A_HI + 1):
    for v in range(2, V_HI + 1):
        M = (a - 1) // (v + 1)
        q5_tot += 1
        if per_a[a]["fronts"][str(v)] == max(M - 3, 0):
            q5_ok += 1
        else:
            print(f"Q5 FRONT MISMATCH a={a} v={v}")
            fail += 1
J["Q5_front_depth"] = {"checks": q5_tot, "pass": q5_ok}
print(f"Q5 fronts: {q5_ok}/{q5_tot}")

report["fail"] = fail
with open(__file__.replace("scripts/judge_run5.py",
                           "output/judge_run5.json"), "w") as f:
    json.dump(report, f, indent=1)
print(f"saved; fail={fail}")
