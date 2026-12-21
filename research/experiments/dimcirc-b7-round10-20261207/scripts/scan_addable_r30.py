#!/usr/bin/env python3
# scan_addable_r30.py — addable-point scan (k=1) and optional k=2 pair scan for a
# witness embedded in a target box B(2,b,m'). Safety = no catalog forbidden quad
# fully contained (catalog = complete forbidden-quad list of the target box,
# independently verified for 2_7_{14..17}). Usage:
#   python3 scan_addable_r30.py <witness.json> <target_m> <kmax> <out.json>
# witness box must share b with target (id-preserving embedding, z < m <= m').
import json, sys
from itertools import combinations

src = json.load(open(sys.argv[1]))
tm = int(sys.argv[2]); kmax = int(sys.argv[3]); outp = sys.argv[4]
a, b, m = src["box"]
assert a == 2 and b == b and m <= tm, "box mismatch"
W = sorted(src["witness"])
Wset = set(W)
N = 2 * b * tm
cat = json.load(open(f"cat/cat_2_{b}_{tm}.json"))
quads = [set(q) for q in cat["quads"]]
# index: point -> quads containing it
idx = {}
for qi, q in enumerate(quads):
    for p in q:
        idx.setdefault(p, []).append(qi)

def safe_with(extra):
    S = Wset | set(extra)
    for p in extra:
        for qi in idx.get(p, []):
            if quads[qi] <= S:
                return False
    # also quads fully inside W (none by assumption) — only new-point quads matter
    return True

cands = [p for p in range(N) if p not in Wset]
addable = [p for p in cands if safe_with([p])]
report = {
  "source": sys.argv[1], "box": [2, b, m], "target_box": [2, b, tm],
  "witness_size": len(W), "candidates": len(cands),
  "catalog_quads": len(quads), "addable_k1": addable, "n_addable_k1": len(addable),
}
if kmax >= 2 and not addable:
    pairs = []
    addset = set(addable)
    # k=2: pairs of candidates that are jointly safe (each individually safe not required)
    for p, q in combinations(cands, 2):
        if safe_with([p, q]):
            pairs.append([p, q])
            if len(pairs) >= 50:
                break
    report["addable_k2_sample"] = pairs
    report["n_addable_k2_found_capped"] = len(pairs)
json.dump(report, open(outp, "w"), indent=1)
print(outp, "size", len(W), "addable_k1", len(addable), report.get("n_addable_k2_found_capped"))