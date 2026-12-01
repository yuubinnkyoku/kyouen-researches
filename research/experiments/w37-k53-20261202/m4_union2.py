from pathlib import Path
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
print({k: len(v) for k, v in parts.items()})
for k, v in parts.items():
    h = {}
    S = set(v)
    for L in LINES:
        c = len(S & set(L)); h[c] = h.get(c, 0) + 1
    print(k, "hist", h)
# unions
from itertools import combinations
res = {}
for a, b in combinations(sorted(parts), 2):
    S = set(parts[a]) | set(parts[b])
    h = {}
    for L in LINES:
        c = len(S & set(L)); h[c] = h.get(c, 0) + 1
    res[f"{a}+{b}"] = {"size": len(S), "hist": h}
    print(f"{a}+{b}: size={len(S)} hist={h}")
allok = all(r["size"] == 200 and r["hist"] == {4: 400} for r in res.values())
print("ALL UNIONS ARE 4-OVOIDS:", allok)
import json
(base/"m4_from_2ovoids.json").write_text(json.dumps({"unions": res, "all_are_4ovoids": allok,
  "points": {f"{a}+{b}": sorted(set(parts[a]) | set(parts[b])) for a, b in combinations(sorted(parts), 2)[:1]}}, indent=1), encoding="utf-8")
print("wrote m4_from_2ovoids.json")
