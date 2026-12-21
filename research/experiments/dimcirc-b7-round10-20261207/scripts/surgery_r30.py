#!/usr/bin/env python3
# surgery_r30.py — remove-1 add-2 complete scan: for each r in W, search pairs
# {p,q} with (W - r) + {p,q} safe (catalog-based). Finds |W|+1 sets sharing
# |W|-1 points with W. Usage:
#   python3 surgery_r30.py <witness.json> <target_m> <out.json> [max_found]
import json, sys
from itertools import combinations

src = json.load(open(sys.argv[1]))
tm = int(sys.argv[2]); outp = sys.argv[3]
maxf = int(sys.argv[4]) if len(sys.argv) > 4 else 10
a, b, m = src["box"]
assert a == 2 and m <= tm
W = sorted(src["witness"])
N = 2 * b * tm
cat = json.load(open(f"cat/cat_2_{b}_{tm}.json"))
quads = cat["quads"]
idx = {}
for qi, g in enumerate(quads):
    for p in g:
        idx.setdefault(p, []).append(qi)

found = []
scanned_r = 0
for r in W:
    base = set(W); base.discard(r)
    cands = [p for p in range(N) if p not in base]
    A = []
    for p in cands:
        ok = True
        for qi in idx.get(p, ()):
            g = quads[qi]
            good = False
            for x in g:
                if x != p and x not in base:
                    good = True; break
            if not good:
                ok = False; break
        if ok:
            A.append(p)
    Aset = set(A)
    # quads with exactly 2 non-base points (both k1-safe) are pair-blockers
    for p, q in combinations(sorted(A), 2):
        ok = True
        # check quads containing both p and q with other 2 in base
        for qi in idx.get(p, ()):
            g = quads[qi]
            if q in g:
                others = [x for x in g if x != p and x != q]
                if len(others) == 2 and others[0] in base and others[1] in base:
                    ok = False; break
        if ok:
            new = sorted(base | {p, q})
            found.append({"removed": r, "added": [p, q], "set": new})
            print("FOUND r=", r, "pair=", (p, q), "size", len(new))
            if len(found) >= maxf:
                break
    scanned_r += 1
    if len(found) >= maxf:
        break

report = {"source": sys.argv[1], "target_box": [2, b, tm], "witness_size": len(W),
          "catalog_quads": len(quads), "r_scanned": scanned_r,
          "n_found": len(found), "found": found,
          "note": "complete remove-1 add-2 scan over all r in W (up to max_found)"}
json.dump(report, open(outp, "w"), indent=1)
print(outp, "scanned_r", scanned_r, "found", len(found))