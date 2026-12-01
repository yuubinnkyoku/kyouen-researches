"""Assemble the 4-part 2-ovoid partition (P4 = complement), verify it fully,
and dump the structural data used by the 3-ovoid analysis.

Verification performed (all against the raw board_w37.txt):
  V1 each part has 100 points, pairwise disjoint, union = all 400 points
  V2 every one of the 400 lines meets every part in exactly 2 points
  V3 line colour profile: every line carries each part exactly twice
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from verify import load_board, check_sets

np_, nl_, lines = load_board(os.path.join(HERE, "board_w37.txt"))
P = {}
for i, f in enumerate(["p1.txt", "p2.txt", "p3.txt"], start=1):
    P[i] = sorted(int(x) for x in open(os.path.join(HERE, f)).read().split())
used = set()
for i in P:
    assert not (used & set(P[i])), f"overlap in P{i}"
    used |= set(P[i])
assert len(used) == 300, len(used)
P[4] = sorted(set(range(np_)) - used)
assert len(P[4]) == 100

# V2 / V3 directly
profiles = {}
for i in P:
    Si = set(P[i])
    for li, L in enumerate(lines):
        c = sum(1 for p in L if p in Si)
        profiles.setdefault(li, {})[i] = c
all2 = all(all(v[i] == 2 for i in (1, 2, 3, 4)) for v in profiles.values())
print("V2/V3: every line meets every part in exactly 2 points:", all2)

res = check_sets({f"P{i}": P[i] for i in P}, 2, np_, nl_, lines, "partition")
res["line_profile_all_2"] = all2
print(json.dumps({k: v for k, v in res.items() if k.startswith("P")}, indent=1))
print("disjoint:", res["disjoint"], "union:", res["union_size"], "all_ok:", res["all_ok"])
assert all2 and res["all_ok"]

with open(os.path.join(HERE, "partition_2ovoids.json"), "w") as f:
    json.dump({"q": 7, "parts": {str(i): P[i] for i in P},
               "note": "4 disjoint 2-ovoids of W(3,7) partitioning all 400 points; "
                       "each line meets each part in exactly 2 points"}, f, indent=1)
with open(os.path.join(HERE, "partition_2ovoids.txt"), "w") as f:
    for i in P:
        f.write(f"# P{i}  (100 points)\n")
        f.write(" ".join(map(str, P[i])) + "\n")

# --- structural data: colour code per point, and the 4 "pair graphs" ---
color = {}
for i in P:
    for p in P[i]:
        color[p] = i
# each part induces an 8-regular graph on its 100 points (edges = line pairs)
edges = {i: [] for i in P}
for L in lines:
    for i in P:
        pts = [p for p in L if color[p] == i]
        assert len(pts) == 2
        edges[i].append(tuple(pts))
deg = {i: {} for i in P}
for i in P:
    for a, b in edges[i]:
        deg[i][a] = deg[i].get(a, 0) + 1
        deg[i][b] = deg[i].get(b, 0) + 1
    assert sorted(deg[i].values()) == [8] * 100, sorted(set(deg[i].values()))
print("each part induces an 8-regular graph on its 100 points: True")

# triangles inside a part (3 lines pairwise meeting inside the part)
tri = {}
for i in P:
    adj = {p: set() for p in P[i]}
    for a, b in edges[i]:
        adj[a].add(b); adj[b].add(a)
    t = sum(1 for p in P[i] for q in adj[p] for r in adj[p] & adj[q] if p < q < r)
    tri[i] = t
print("triangles per part:", tri)

info = {
    "line_profile_all_2": all2,
    "part_graph_8_regular": True,
    "triangles_per_part": tri,
    "edges_per_part": {i: len(edges[i]) for i in P},
}
json.dump(info, open(os.path.join(HERE, "partition_structure.json"), "w"), indent=1)
print("written partition_2ovoids.{json,txt}, partition_structure.json")
