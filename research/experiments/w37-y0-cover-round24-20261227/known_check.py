#!/usr/bin/env python3
"""Check tracked known 2-cover masks against fixed Y0 / free set."""
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from geom import Geom, NP, NL, NFREE

g = Geom()
y0 = set(g.y0)
free = set(g.free_to_orig)
ROOT = Path(__file__).resolve().parents[2]
path = ROOT / "research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json"
data = json.loads(path.read_text())
print("keys:", list(data.keys())[:20])
masks = data.get("mask_hex") or data.get("masks") or []
print("n masks", len(masks))
both_ok = 0
all_orig_ok = 0
disjoint_y0 = 0
inside_free = 0
load_hist_all = {}
for h in masks:
    v = int(h, 16)
    chosen = [i for i in range(NL) if (v >> i) & 1]
    # check as orig ids
    loads = [0] * NP
    for li in chosen:
        for p in g.orig_lines[li]:
            loads[p] += 1
    ok = all(x == 2 for x in loads) and len(chosen) == 100
    if ok:
        all_orig_ok += 1
    d = len(set(chosen) & y0)
    if ok and d == 0:
        disjoint_y0 += 1
    if d == 0:
        inside_free += 1
    k = (ok, d)
    load_hist_all[k] = load_hist_all.get(k, 0) + 1
print("orig-convention load2:", all_orig_ok, "of", len(masks))
print("disjoint from Y0:", disjoint_y0, "inside free:", inside_free)
print("(load2?, |S∩Y0|) histogram:", dict(sorted(load_hist_all.items(), key=lambda kv: (not kv[0][0], kv[0][1]))))

# Check Y0 itself: line ids orig
loads = [0] * NP
for li in g.y0:
    for p in g.orig_lines[li]:
        loads[p] += 1
print("Y0 loads set:", set(loads), "len", len(g.y0))
hY = format(sum(1 << li for li in g.y0), "0100x")
print("Y0 in known masks?", hY in set(masks), "hex", hY)
# overlaps of known covers with Y0 distribution summary
from collections import Counter
dist = Counter()
for h in masks:
    v = int(h, 16)
    d = sum(1 for li in g.y0 if (v >> li) & 1)
    dist[d] += 1
print("|S∩Y0| distribution all known masks:", dict(sorted(dist.items())))
# Does any known mask restricted to free lines give a partial candidate? Check whether any is free-only
# Also check if any known cover lies inside free set using XOR? Already inside_free.
