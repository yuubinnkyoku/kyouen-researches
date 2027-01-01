#!/usr/bin/env python3
"""Assemble beatty_data.json (post-reset structure).

Sources:
  - rerun_results.jsonl: fresh post-reset scans (kind scan/recheck/mech).
    Deduped per (kind,j,v), keeping the LAST occurrence.
  - Session-record transcriptions (raw logs lost in the sandbox reset):
    runner1 pred scans + mech verdicts, runner2 extension results.
    Marked provenance "transcribed"; critical values re-verified fresh
    (kind recheck/mech in rerun_results.jsonl).
"""
import json

def unified(j, v):
    if v == 1: return (13*j + 2)//3 + 1
    if v == 2: return (47*j + 24)//7 + 1
    return (446*j + 380)//27 + 1

# ---- fresh rerun results (dedupe, last wins) ----
rerun = {}
for line in open("rerun_results.jsonl"):
    r = json.loads(line)
    rerun[(r["kind"], r["j"], r["v"])] = r
rerun = sorted(rerun.values(), key=lambda r: (r["v"], r["j"], r["kind"]))

# ---- transcribed session record (pre-reset) ----
pred_scans = [{"j": j, "v": 3, "k_frontier": k, "k_pred": unified(j, 3),
               "hit": True, "provenance": "transcribed"}
              for j, k in [(319, 5284), (320, 5301), (321, 5317), (346, 5730),
                           (347, 5747), (348, 5763), (374, 6193)]]
ext_v3 = [{"j": j, "v": 3, "k_frontier": k, "k_pred": unified(j, 3),
           "hit": True, "provenance": "transcribed"}
          for j, k in [(318, 5267), (345, 5713)]]
# v=2 [151,250]: hits at formula, dips (formula-1) at j = 5 mod 7 in [166,250]
ext_v2 = []
for j in range(151, 251):
    dip = (j % 7 == 5 and j >= 166)
    k = unified(j, 2) - (1 if dip else 0)
    ext_v2.append({"j": j, "v": 2, "k_frontier": k, "k_pred": unified(j, 2),
                   "hit": not dip, "dip": dip, "provenance": "transcribed"})
ext_v1 = [{"j": j, "v": 1, "k_frontier": unified(j, 1), "k_pred": unified(j, 1),
           "hit": True, "provenance": "transcribed"}
          for j in range(201, 301)]
mech_slip = {"tasks": [[3,141],[3,150],[3,158],[3,185],[3,200],[3,212],[3,239],
                       [3,266],[3,290],[3,293],[1,100],[1,150],[1,200],
                       [2,100],[2,125],[2,150]],
             "n": 16, "pflip_eq_frontier": 16, "reverts": 0,
             "all_absW_lt_absU": True, "provenance": "transcribed"}
bump_mech = {"points": [[3,48],[3,75],[3,102],[3,129],[2,16],[2,23],[2,30],
                        [2,37],[2,44],[2,51]],
             "n": 10, "pflip_eq_frontier": 10, "all_beatty_plus_1": True,
             "all_absW_lt_absU": True, "provenance": "transcribed"}
transient_mech = {"points": [[1,1,10],[1,4,18],[2,1,10]],
                 "pflip_eq_frontier": 3, "provenance": "transcribed"}

# ---- 1215z published tables (embedded from the parallel lane's publications) ----
t1215 = """141,2344 142,2360 143,2377 144,2393 145,2410 146,2426 147,2443 148,2459 149,2476 150,2492
151,2509 152,2525 153,2542 154,2558 155,2575 156,2591 157,2608 158,2625 159,2641 160,2658
161,2674 167,2773 173,2872 179,2971 181,3004 183,3037 185,3071 187,3104 189,3137 191,3170
180,2988 200,3318 210,3483 212,3517 213,3533 214,3550 215,3566 216,3583 218,3616 237,3929
239,3963 241,3996 243,4029 245,4062 264,4375 266,4409 268,4442 291,4821 293,4855"""
table_1215z = sorted(tuple(int(x) for x in c.split(",")) for c in t1215.split())
assert len(table_1215z) == 49 and len(set(j for j, _ in table_1215z)) == 49
table_1215z_followup = [(318, 5267), (320, 5301), (345, 5713), (347, 5747),
                        (372, 6159), (374, 6193)]

data = {
  "meta": {
    "session": "2027-01-01 1230z fast lane (post-reset rebuild)",
    "evaluator": "fastfront.py from caps-m4row-frontier-deep-20270101 "
                 "(sha256 e28ff84972281e035082a9491df661e53e4fdf4a50f83ac82f8a890445fe6ce0)",
    "arithmetic": "exact integers, no floats",
    "prereg": "predictions registered in PREREG.md before any sweep",
    "provenance_note": "fresh = post-reset raw scan output; transcribed = value "
                       "preserved in the session record (raw logs lost in the "
                       "sandbox reset); critical transcribed values re-verified "
                       "fresh (kind recheck / mech)"
  },
  "table_1215z": table_1215z,
  "table_1215z_followup": table_1215z_followup,
  "transcribed": {"pred_scans": pred_scans, "ext_v3": ext_v3, "ext_v2": ext_v2,
                  "ext_v1": ext_v1, "mech_slip": mech_slip,
                  "bump_mech": bump_mech, "transient_mech": transient_mech},
  "rerun": rerun,
}
json.dump(data, open("kit/output/beatty_data.json", "w"), indent=1)
print("rerun:", len(rerun), "transcribed pred:", len(pred_scans),
      "ext_v2:", len(ext_v2), "ext_v1:", len(ext_v1))
