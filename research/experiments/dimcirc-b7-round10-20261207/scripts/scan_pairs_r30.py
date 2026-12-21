#!/usr/bin/env python3
# scan_pairs_r30.py — efficient jointly-safe pair scan: witness W embedded in
# B(2,b,tm); find pairs {p,q} with W+{p,q} safe (catalog-based, complete).
# Pair (p,q) safe iff (a) p and q are each k1-safe wrt W, and (b) no catalog
# quad {p,q,x,y} with x,y in W. Usage:
#   python3 scan_pairs_r30.py <witness.json> <target_m> <out.json> [max_pairs]
import json, sys
from itertools import combinations

src = json.load(open(sys.argv[1]))
tm = int(sys.argv[2]); outp = sys.argv[3]
maxp = int(sys.argv[4]) if len(sys.argv) > 4 else 20
a, b, m = src["box"]
assert a == 2 and m <= tm
W = sorted(src["witness"]); Wset = set(W)
N = 2 * b * tm
cat = json.load(open(f"cat/cat_2_{b}_{tm}.json"))
quads = cat["quads"]
nq = len(quads)

# per-point quad index
idx = {}
for qi, g in enumerate(quads):
    for p in g:
        idx.setdefault(p, []).append(qi)

# k1-safe candidates
cands = [p for p in range(N) if p not in Wset]
A = []
for p in cands:
    ok = True
    for qi in idx.get(p, []):
        g = quads[qi]
        if all(x in Wset for x in g if x != p):
            ok = False; break
    if ok:
        A.append(p)
Aset = set(A)

# pair condition (b): quads containing 2 candidates and 2 W points
pair_bad = {}
for g in quads:
    outw = [x for x in g if x not in Wset]
    if len(outw) == 2 and outw[0] in Aset and outw[1] in Aset:
        key = (min(outw), max(outw))
        pair_bad[key] = pair_bad.get(key, 0) + 1

pairs = []
for p, q in combinations(sorted(A), 2):
    if (p, q) in pair_bad:
        continue
    pairs.append([p, q])
    if len(pairs) >= maxp:
        break

report = {
  "source": sys.argv[1], "box": [2, b, m], "target_box": [2, b, tm],
  "witness_size": len(W), "catalog_quads": nq,
  "candidates": len(cands), "k1_safe": len(A), "k2_pairs_found": len(pairs),
  "pairs": pairs, "complete_k1_scan": True,
  "note": "pair safe iff both k1-safe and no quad {p,q,x,y} x,y in W; scan complete (not sampled) up to max_pairs report cap"
}
json.dump(report, open(outp, "w"), indent=1)
print(outp, "W", len(W), "k1_safe", len(A), "pairs", len(pairs))
if pairs:
    print("FIRST PAIR:", pairs[0])