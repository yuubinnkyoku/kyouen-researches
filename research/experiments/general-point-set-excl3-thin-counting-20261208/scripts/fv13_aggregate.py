#!/usr/bin/env python3
"""fv13_aggregate.py --- aggregate T=13 full-verify subjob outputs.

- Sums blocks/matrices/verified/fails/witnesses over the 25 (R,S) subjobs.
- Cross-checks per-subjob matrices against js_T13_sample.json byRSmat
  (the independent sample run) and against the multiset DP byRS at T=13
  (ms_dp_T13_20.json) when available.
- Writes js_T13_fullverify.json (aggregate) and fv13_witnesses.json.
"""
import json
import glob
import sys

WORK = "/home/user/knowledge/kyouen-research/_thin-excl3c-20261208/work"

sub = {}
for path in sorted(glob.glob(WORK + "/output/fv13_sub_*_*.json")):
    # skip .done files; parse only json
    with open(path) as f:
        d = json.load(f)
    key = (d["R"], d["S"])
    sub[key] = d

print(f"subjobs parsed: {len(sub)}")

agg = {
    "T": 13, "m": 15, "MODE": "fullverify",
    "subjobs": len(sub), "blocks": 0, "matrices": 0, "verified": 0,
    "failByWhy": {}, "witnessCount": 0, "witnesses": [], "nodes": 0,
    "ms": 0, "byRS": {}, "byRSmat": {}, "subjobMs": {},
}
for (R, S), d in sorted(sub.items()):
    agg["blocks"] += d["blocks"]
    agg["matrices"] += d["matrices"]
    agg["verified"] += d["verified"]
    agg["nodes"] += d["nodes"]
    agg["ms"] += d["ms"]
    kk = f"{R+2},{S+2}"
    agg["byRS"][kk] = agg["byRS"].get(kk, 0) + d["blocks"]
    agg["byRSmat"][kk] = agg["byRSmat"].get(kk, 0) + d["matrices"]
    agg["subjobMs"][f"{R},{S}"] = d["ms"]
    for w, c in d.get("failByWhy", {}).items():
        agg["failByWhy"][w] = agg["failByWhy"].get(w, 0) + c
    agg["witnessCount"] += d.get("witnessCount", 0)
    agg["witnesses"].extend(d.get("witnesses", []))

# cross-checks
sample = json.load(open(WORK + "/output/js_T13_sample.json"))
xchk_sample = {"match": True, "cells": {}}
for kk, v in sample["byRSmat"].items():
    got = agg["byRSmat"].get(kk)
    ok = (got == v)
    xchk_sample["cells"][kk] = {"expect": v, "got": got, "ok": ok}
    if not ok:
        xchk_sample["match"] = False
agg["crossCheckSampleByRSmat"] = {
    "match": xchk_sample["match"],
    "cellsChecked": len(xchk_sample["cells"]),
    "totalExpect": sum(sample["byRSmat"].values()),
    "totalGot": agg["matrices"],
    "totalOk": sum(sample["byRSmat"].values()) == agg["matrices"],
}
ms = json.load(open(WORK + "/output/ms_dp_T13_20.json"))
if "13" in ms and "byRS" in ms.get("13", {}):
    by = ms["13"]["byRS"]
    # multiset DP byRS counts BLOCKS per (r,s) cell -> compare against the
    # census byRS (blocks), not byRSmat (matrices = 2x blocks).
    ok = all(agg["byRS"].get(k) == int(v) for k, v in by.items()) and \
        sum(int(v) for v in by.values()) == agg["blocks"]
    agg["crossCheckMultisetByRS"] = {
        "match": ok, "cells": len(by),
        "note": "multiset byRS counts blocks; compared against census byRS (blocks)",
    }
agg["N"] = 2 * agg["blocks"]

with open(WORK + "/output/js_T13_fullverify.json", "w") as f:
    json.dump(agg, f, indent=1)
wits = {"T": 13, "m": 15, "witnessCount": agg["witnessCount"],
        "failByWhy": agg["failByWhy"], "witnesses": agg["witnesses"]}
with open(WORK + "/output/fv13_witnesses.json", "w") as f:
    json.dump(wits, f, indent=1)

print(json.dumps({k: agg[k] for k in
      ["subjobs", "blocks", "matrices", "verified", "failByWhy",
       "witnessCount", "nodes", "N"]}, indent=1))
print("crossCheckSampleByRSmat:", json.dumps(agg["crossCheckSampleByRSmat"]))
if "crossCheckMultisetByRS" in agg:
    print("crossCheckMultisetByRS:", json.dumps(agg["crossCheckMultisetByRS"]))
