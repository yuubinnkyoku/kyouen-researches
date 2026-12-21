"""Aggregate every JSON produced by the experiment into results.json."""
from __future__ import annotations

import glob
import json
import os

OUT = __file__.rsplit("\\", 1)[0]


def load(name):
    p = os.path.join(OUT, name)
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as f:
        return json.load(f)


files = sorted(os.path.basename(p) for p in glob.glob(os.path.join(OUT, "*.json")))
res = {f[:-5]: load(f) for f in files}
res["_files"] = files
with open(os.path.join(OUT, "results.json"), "w", encoding="utf-8") as f:
    json.dump(res, f, indent=1, sort_keys=True)

print("files:", files)
for k in ("board_check", "cayley_check", "controls_q2_q3", "sanity_q5", "milp_h", "milp_h2", "milp_full"):
    v = res.get(k)
    if v:
        print(f"\n== {k} ==")
        print(json.dumps(v, sort_keys=True)[:2000])
