#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Canon-path extraction for the no-V chain member states.

Runs the published q20_extract.bfs (byte-exact) at each m of the
group A / group B no-V chains, extracts the canonical parent-tree
path of every member state, and checks lockstep (m-uniform canon)
across the chain.
"""
import json
import sys
from collections import defaultdict

sys.path.insert(0, ".")
from q20_extract import bfs, canon_of, W_blocks

d = json.load(open("nov-chains.json"))

# group A: sig (0,0,0,1/2,1/2,4,4,4); group B: (0,0,0,1/2,1/2,1/2,1/2,4)
from fractions import Fraction
groups = {"A": [], "B": []}
for c in d:
    sig = tuple(sorted(str(Fraction(x[0])) for x in c["endpoint_forms"]))
    if sig == ("0", "0", "0", "1/2", "1/2", "4", "4", "4"):
        groups["A"].append(c)
    elif sig == ("0", "0", "0", "1/2", "1/2", "1/2", "1/2", "4"):
        groups["B"].append(c)

print("group A:", len(groups["A"]), "group B:", len(groups["B"]))

# collect all ms needed
all_ms = sorted(set(m for g in ("A", "B") for c in groups[g] for m in c["ms"]))
print("ms range:", all_ms[0], "..", all_ms[-1], f"({len(all_ms)} values)")

# BFS at the largest m only first, to gauge cost; then all
bfs_cache = {}
for m in all_ms:
    seen, parent = bfs(m, 20 * m)
    bfs_cache[m] = (seen, parent)
    print(f"  m={m}: {len(seen)} states")

# canon paths for each member state
out = {"A": [], "B": []}
for g in ("A", "B"):
    for c in groups[g]:
        entry = {"ms": c["ms"], "endpoint_forms": c["endpoint_forms"],
                 "members": []}
        for m in c["ms"]:
            ep = [(Fraction(x[0]), Fraction(x[1])) for x in c["endpoint_forms"]]
            st = tuple(tuple(int(e[0] * m + e[1]) for e in
                             ep[2 * bidx:2 * bidx + 2])
                       for bidx in range(4))
            seen, parent = bfs_cache[m]
            assert st in seen, (g, m, st)
            path = canon_of(st, parent)
            entry["members"].append({
                "m": m, "state": [list(b) for b in st],
                "inc": seen[st], "canon": [list(p) for p in path],
            })
        # lockstep check: canon paths identical across m?
        paths = [tuple(tuple(p) for p in mm["canon"]) for mm in entry["members"]]
        entry["lockstep"] = len(set(paths)) == 1
        out[g].append(entry)

with open("nov-canon.json", "w") as f:
    json.dump(out, f, indent=1)

for g in ("A", "B"):
    for e in out[g]:
        print(f"{g} ms={e['ms']} lockstep={e['lockstep']} "
              f"canon_len={len(e['members'][0]['canon'])}")
