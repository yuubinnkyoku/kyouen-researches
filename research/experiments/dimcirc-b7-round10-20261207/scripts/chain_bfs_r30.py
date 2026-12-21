#!/usr/bin/env python3
# chain_bfs_r30.py — BFS chain growth from a witness embedded in B(2,b,tm)
# toward target size T. Catalog-based complete safety (incremental: adding p
# only needs quads containing p). Breadth-capped BFS, dedup by frozenset.
# Usage: python3 chain_bfs_r30.py <witness.json> <target_m> <T> <max_breadth> <out.json>
import json, sys
from collections import deque

src = json.load(open(sys.argv[1]))
tm = int(sys.argv[2]); T = int(sys.argv[3]); MAXB = int(sys.argv[4]); outp = sys.argv[5]
a, b, m = src["box"]
assert a == 2 and m <= tm
W0 = frozenset(src["witness"])
N = 2 * b * tm
cat = json.load(open(f"cat/cat_2_{b}_{tm}.json"))
quads = cat["quads"]
idx = {}
for qi, g in enumerate(quads):
    for p in g:
        idx.setdefault(p, []).append(qi)

def addable(S):
    out = []
    for p in range(N):
        if p in S:
            continue
        ok = True
        for qi in idx.get(p, ()):
            g = quads[qi]
            good = False
            for x in g:
                if x != p and x not in S:
                    good = True; break
            if not good:
                ok = False; break
        if ok:
            out.append(p)
    return out

level = {W0}
seen = {W0}
report = {"source": sys.argv[1], "target_box": [2, b, tm], "T": T,
          "start_size": len(W0), "levels": [], "found": None}
for depth in range(T - len(W0)):
    nxt = {}
    for S in level:
        for p in addable(S):
            S2 = S | {p}
            if S2 in seen:
                continue
            seen.add(S2)
            nxt[S2] = None
    if not nxt:
        report["levels"].append({"depth": depth + 1, "sets": 0})
        break
    sets = sorted(nxt.keys(), key=lambda s: sorted(s))
    if len(sets) > MAXB:
        sets = sets[:MAXB]
    report["levels"].append({"depth": depth + 1, "sets": len(nxt), "capped_to": len(sets)})
    if len(sets[0]) == T:
        report["found"] = sorted(sets[0])
        break
    level = set(sets)
if report["found"]:
    wit = {"box": [2, b, tm], "target": T, "anneal_size": T,
           "witness": report["found"], "source": sys.argv[1], "mode": "chain_bfs"}
    json.dump(wit, open(outp.replace(".json", "_witness.json"), "w"), indent=1)
json.dump(report, open(outp, "w"), indent=1)
print(outp, "levels:", report["levels"], "found:", bool(report["found"]))