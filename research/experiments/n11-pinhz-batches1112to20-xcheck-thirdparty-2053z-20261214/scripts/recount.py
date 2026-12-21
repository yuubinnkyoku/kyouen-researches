#!/usr/bin/env python3
"""Independent obligation recount from the ledger walk + pinned worklist."""
import json, os

M = "/home/user/knowledge/kyouen-research"
wl_path = os.path.join(M, "_n11-215th-class23966-lane", "input", "probe-worklist.csv")
wl = {}
for line in open(wl_path).read().strip().split("\n")[1:]:
    f = line.split(",")
    wl[f[0]] = f
groups = {}
for rid, f in wl.items():
    groups.setdefault((f[2], f[3], f[4]), []).append(rid)

lw = json.load(open("ledger_walk.json"))
rows = lw["rows"]

def measured(rid):
    e = rows.get(rid)
    return e is not None and (e["done"] or e["esc"] or e["third"])

def complete_lane(rid):
    e = rows.get(rid)
    return (e is not None and e["done"] and e["pp"] >= 4 and e["third"] and e["thirdAB"] >= 2)

total_groups = len(groups)
dup_groups = sum(1 for g in groups.values() if len(g) > 1)
qualifying = 0; open_rows = []; open_groups = 0
for key, members in groups.items():
    if len(members) < 2: continue
    if not any(complete_lane(m) for m in members): continue
    qualifying += 1
    unmeasured = [m for m in members if not measured(m)]
    if unmeasured:
        open_groups += 1
        open_rows.extend(unmeasured)
print("dup groups (>=2 members):", dup_groups)
print("qualifying groups (>=1 complete-lane member):", qualifying)
print("open qualifying groups with unmeasured members:", open_groups)
print("open obligation rows (this walk, post-b22):", len(open_rows))
# host-era exclusion: rows with probe_order <= 544 are host-era (main ledger rows)
hostera = [r for r in open_rows if int(r) <= 544]
print("open rows that are host-era (row<=544):", len(hostera))
# breakdown by group size
from collections import Counter
print("open-row group sizes:", Counter(len(groups[(wl[r][2],wl[r][3],wl[r][4])]) for r in open_rows))
json.dump({"open_rows": sorted(open_rows, key=int), "open_groups": open_groups, "qualifying": qualifying},
          open("recount.json","w"), indent=1)
