"""Analyse the best 3-ovoid near-misses found by the sibling search
(independent_m3/sa*.json) against OUR 4-part 2-ovoid partition.

Question: does the near-miss sit at the obstruction site predicted by Prop 4.2,
i.e. is some part exactly "P_i minus one point" (t_i = 99, f_i = 392, h_i = 8)?
"""
import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from verify import load_board

np_, nl_, lines = load_board(os.path.join(HERE, "board_w37.txt"))
P = {int(k): v for k, v in json.load(open(os.path.join(HERE, "partition_2ovoids.json")))["parts"].items()}
color = {}
for i in P:
    for p in P[i]:
        color[p] = i

# candidate near-miss configurations: our own best-effort files + sibling runs
cands = []
for f in sorted(glob.glob(os.path.join(HERE, "..", "independent_m3", "sa*.json"))) + \
         sorted(glob.glob(os.path.join(HERE, "..", "independent_m3", "m4_*.json"))):
    try:
        d = json.load(open(f))
    except Exception:
        continue
    pts = d.get("points")
    if pts and len(pts) == 150:
        cands.append((os.path.basename(f), pts, d.get("best")))

print(f"{len(cands)} candidate 150-point near-misses")
rows = []
for name, pts, best in cands:
    S = set(pts)
    t = {i: len(S & set(P[i])) for i in P}
    a = {i: [0, 0, 0] for i in P}
    for L in lines:
        for i in P:
            a[i][sum(1 for p in L if color[p] == i and p in S)] += 1
    f = {i: a[i][2] for i in P}
    h = {i: a[i][1] for i in P}
    hist = {}
    for L in lines:
        c = sum(1 for p in L if p in S)
        hist[c] = hist.get(c, 0) + 1
    rows.append({"file": name, "sibling_best": best, "t": t, "f": f, "h": h,
                 "hist": hist, "sum_t": sum(t.values())})
    print(f"{name}: hist={hist} t={list(t.values())} f={list(f.values())} h={list(h.values())}")

json.dump(rows, open(os.path.join(HERE, "nearmiss_vs_partition.json"), "w"), indent=1)

# does any row hit the Prop 4.2 fingerprint (t_i=99, f_i=392, h_i=8) ?
hits = [r for r in rows for i in r["t"] if r["t"][i] == 99]
print("rows with some t_i = 99 (Prop 4.2 fingerprint):", len(hits))
# the universal inequality check: 2f_i+h_i = 8t_i must hold for ANY 3-ovoid;
# for near-misses with defective lines it need not, so we report it as a diagnostic.
print("\nFor a true 3-ovoid we PROVED 2f_i+h_i = 8t_i, f_i+h_i<=400, f_i<=t_i^2/4.")
for r in rows[:4]:
    print(r["file"], "2f+h =", [2 * r["f"][i] + r["h"][i] for i in r["t"]],
          "8t =", [8 * r["t"][i] for i in r["t"]])
