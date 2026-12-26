"""Build compact W(3,7) line incidence instance for the m=4 local search.

Writes only under scratch/m4-local-round6.
Line indices are wplane.build(7) isotropic line indices (same as tracked).
Output instance.txt format:
  400 400
  400 rows: 8 point indices of each line
  400 rows: 56 adjacent line indices of each line (intersecting in one point)
"""
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "research", "experiments",
                               "w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402

t0 = time.time()
geo = wplane.build(7)
lines = [tuple(L) for L in geo["iso_lines"]]
assert len(lines) == 400 and all(len(L) == 8 for L in lines)
lsets = [set(L) for L in lines]
adj = [[j for j in range(400) if j != i and (lsets[i] & lsets[j])] for i in range(400)]
assert all(len(a) == 56 for a in adj)
assert all(len(set(a)) == 56 for a in adj)

with open(os.path.join(HERE, "instance.txt"), "w") as f:
    f.write("400 400\n")
    for i in range(400):
        f.write(" ".join(map(str, lines[i])) + "\n")
    for i in range(400):
        f.write(" ".join(map(str, adj[i])) + "\n")

# Also save geometry JSON (points of lines, lines through points) for verifier.
import json
with open(os.path.join(HERE, "geometry.json"), "w") as f:
    json.dump({"lines": lines, "lines_through": geo["lines_through"]}, f)
print("built instance", len(lines), "lines, deg", set(len(a) for a in adj),
      "elapsed", round(time.time() - t0, 2))
