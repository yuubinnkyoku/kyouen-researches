from pathlib import Path
import json, itertools
base = Path("research/experiments/w37-k53-20261202")
toks = Path("research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt").read_text().split()
np_, nl = int(toks[0]), int(toks[1]); vals = list(map(int, toks[2:])); per = len(vals)//nl
LINES = [vals[i*per:(i+1)*per] for i in range(nl)]
parts = {}
for line in (base/"independent_m3_partitions"/"partition_2ovoids.txt").read_text().splitlines():
    if line.startswith("#"):
        cur = line.split()[1]; parts[cur] = []
    elif line.strip():
        parts[cur] += [int(x) for x in line.split()]
res, ex = {}, {}
for a, b in itertools.combinations(sorted(parts), 2):
    S = set(parts[a]) | set(parts[b]); h = {}
    for L in LINES:
        c = len(S & set(L)); h[c] = h.get(c, 0) + 1
    res[f"{a}+{b}"] = {"size": len(S), "hist": {str(k): v for k, v in h.items()}}
    ex[f"{a}+{b}"] = sorted(S)
out = {"construction": "union of two disjoint 2-ovoids (each line has 2+2 = 4 points)",
       "unions": res, "all_are_4ovoids": all(r["size"] == 200 and r["hist"] == {"4": 400} for r in res.values()),
       "example_points": ex["P1+P2"]}
(base/"m4_from_2ovoids.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
print("all 4-ovoids:", out["all_are_4ovoids"], "| example size:", len(out["example_points"]))
