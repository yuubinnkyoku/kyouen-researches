#!/usr/bin/env python3
"""Read-only aggregate of a pback_general progress TSV (works on in-progress files)."""
import sys
from collections import Counter
from pathlib import Path

p = Path(sys.argv[1])
rows = []
for line in p.read_text().splitlines()[1:]:
    if not line.strip():
        continue
    f = line.split("\t")
    leaves = {}
    for kv in f[4].split(","):
        if kv:
            k, v = kv.split(":")
            leaves[int(k[1:])] = int(v)
    rows.append(dict(idx=int(f[0]), nodes=int(f[2]), capped=int(f[3]), leaves=leaves,
                     tried=int(f[5]), D=int(f[6]), calls=int(f[7]), enodes=int(f[8]), found=int(f[9])))
leaves = Counter()
for r in rows:
    leaves.update(r["leaves"])
print("rows", len(rows), "idx_min", min((r["idx"] for r in rows), default=None), "idx_max", max((r["idx"] for r in rows), default=None))
print("nodes", sum(r["nodes"] for r in rows), "tuples_capped", sum(r["capped"] for r in rows), "found", sum(r["found"] for r in rows))
print("leaves_by_k", dict(sorted(leaves.items())), "total_leaves", sum(leaves.values()))
print("completionsTried", sum(r["tried"] for r in rows), "Dleaves", sum(r["D"] for r in rows),
      "exactCalls", sum(r["calls"] for r in rows), "exactNodes", sum(r["enodes"] for r in rows))
print("rows_with_leaves", sum(1 for r in rows if r["leaves"]), "rows_with_Dleaves", sum(1 for r in rows if r["D"] > 0),
      "rows_with_exactCalls", sum(1 for r in rows if r["calls"] > 0))
print("max_nodes_tuple", max(((r["nodes"], r["idx"]) for r in rows), default=None),
      "min_nodes_tuple", min(((r["nodes"], r["idx"]) for r in rows), default=None))
