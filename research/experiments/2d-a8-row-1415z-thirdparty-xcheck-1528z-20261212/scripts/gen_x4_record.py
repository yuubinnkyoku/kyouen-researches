#!/usr/bin/env python3
# gen_x4_record.py — X4（較正再実行・node-exact比較）の機械可読JSON記録。
import json
from datetime import datetime, timezone

now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
pub = {
    "cal_77_14": {"status": "SAT", "nodes": 28074, "sumPruned": 975142, "checks": 95062414},
    "cal_77_15": {"status": "UNSAT", "nodes": 686004},
}
rerun_files = {"cal_77_14": "output/cal_77_14_rerun1.json",
               "cal_77_15": "output/cal_77_15_rerun1.json"}
pub_files = {"cal_77_14": "/home/user/kit1415z/output/cal_77_14.json",
             "cal_77_15": "/home/user/kit1415z/output/cal_77_15.json"}
x4 = {"check": "X4_calibration_rerun", "ts": now(), "boards": {}} if False else {"check": "X4_calibration_rerun", "ts": now, "boards": {}}
allok = True
for key, pf in rerun_files.items():
    rr = json.load(open(pf))
    p = pub[key]
    fields = {}
    for f in ["status", "nodes", "sumPruned", "checks"]:
        if f in p:
            fields[f] = {"published": p[f], "rerun": rr.get(f), "match": rr.get(f) == p[f]}
            if rr.get(f) != p[f]:
                allok = False
    wv = rr.get("witness") == json.load(open(pub_files[key])).get("witness")
    x4["boards"][key] = {"rerun_file": pf, "fields": fields, "witness_verbatim": wv}
    if not wv:
        allok = False
x4["result"] = "PASS" if allok else "FAIL"
json.dump(x4, open("output/x4_calibration_rerun.json", "w"), indent=1)
print("X4:", x4["result"])
print(json.dumps(x4["boards"], indent=1))
