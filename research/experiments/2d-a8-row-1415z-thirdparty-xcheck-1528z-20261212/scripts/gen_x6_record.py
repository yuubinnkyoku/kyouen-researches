#!/usr/bin/env python3
# gen_x6_record.py — X6（(8,9)@17 SAT 再実行・決定性確認）の機械可読JSON記録。
import json
from datetime import datetime, timezone

now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
pub = json.load(open("/home/user/kit1415z/output/cp5_8x9_17.json"))
rr = json.load(open("/home/user/kit1415z-xcheck/output/cp5_8x9_17_rerun1.json"))
x6 = {
    "check": "X6_cp5_8x9_17_rerun_determinism",
    "ts": now,
    "command": "node scripts/colprof5.js 8 9 17 14400 output/cp5_8x9_17_rerun1.json (started 2026-12-12T15:13:54Z)",
    "fields": {},
}
allok = True
for f in ["status", "nodes", "sumPruned", "checks", "witness", "witnessVerified", "nCol", "nCirc", "maskWords"]:
    m = pub.get(f) == rr.get(f)
    x6["fields"][f] = {"published": pub.get(f), "rerun": rr.get(f), "match": m}
    if not m:
        allok = False
x6["wall_ms"] = {"published": pub.get("ms"), "rerun": rr.get("ms"),
                 "note": "wall time differs: shared 1-core cgroup with concurrent colfull6 job"}
x6["result"] = "PASS" if allok else "FAIL"
json.dump(x6, open("/home/user/kit1415z-xcheck/output/x6_cp5_8x9_17_rerun.json", "w"), indent=1)
print("X6:", x6["result"])
for k, v in x6["fields"].items():
    print(" ", k, v["match"])
