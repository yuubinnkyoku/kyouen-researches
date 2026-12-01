import json
from collections import Counter
d = json.load(open("results_q3.json"))
sets = [frozenset(s) for s in d["sets_flat"]]
pts = d["points_list"]; n = len(pts)
per_point = Counter(p for C in sets for p in C)
print("per-point membership:", dict(Counter(per_point.values())), "sum", sum(per_point.values()), "= 360*11 =", 360*11)
# per-line intersection profile & membership per line (lines with 2 points)
import sys; sys.path.insert(0,'.')
from wq import W3
G = W3(3)
per_line1 = Counter(); per_line2 = Counter()
for L in G.lines:
    k1 = sum(1 for C in sets if len(L & C) == 1)
    k2 = sum(1 for C in sets if len(L & C) == 2)
    per_line1[k1] += 1; per_line2[k2] += 1
print("lines by #sets meeting them in 1 point:", dict(per_line1))
print("lines by #sets meeting them in 2 points:", dict(per_line2))
print("transversals per extra point:", sorted(set(d["spread_runs"][0]["transversals_per_extra_point"].values())),
      "total", d["spread_runs"][0]["total_transversals"])
