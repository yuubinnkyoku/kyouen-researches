"""Build W(3,7) and dump the verified board + sanity report."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gq import Board

HERE = os.path.dirname(os.path.abspath(__file__))

b = Board(7)
rep = b.sanity()
# extra structural checks
assert rep["points"] == 400 and rep["lines"] == 400
assert rep["points_per_line"] == [8] and rep["lines_per_point"] == [8]
pairs = set()
for L in b.lines:
    for a in range(len(L)):
        for c in range(a + 1, len(L)):
            pairs.add((L[a], L[c]))
rep["pair_count"] = len(pairs)
rep["pair_count_expected"] = 400 * 399 // 2
rep["unique_line_per_pair"] = (len(pairs) == 400 * 399 // 2)
# every line has 8 points, every point 8 lines -> incidence count
rep["incidences"] = sum(len(L) for L in b.lines)

print(json.dumps(rep, indent=1))
with open(os.path.join(HERE, "board_w37.json"), "w") as f:
    json.dump({"points": [list(p) for p in b.pts], "lines": [list(L) for L in b.lines]}, f)
with open(os.path.join(HERE, "board_w37.txt"), "w") as f:
    f.write("400 400\n")
    for L in b.lines:
        f.write(" ".join(map(str, L)) + "\n")
print("board written")
