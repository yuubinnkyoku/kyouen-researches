"""Independent verifier: checks a witness using ONLY the input board file.

A set S of points of W(3,7) is a partial ovoid iff every line contains at most
one point of S (equivalently no two points of S are collinear).  This script
reads w37_board.txt (400 lines, 8 points each), reads witness JSON files, and
checks the line-intersection histogram of every witness.  It shares no code with
the search or the solver.
"""
from __future__ import annotations

import glob
import json
import os

OUT = __file__.rsplit("\\", 1)[0]
BOARD = os.path.join(OUT, "..", "..", "tau-q7-and-w35-census-20261202", "w37_board.txt")

with open(BOARD, encoding="utf-8") as f:
    raw = f.read().split("\n")
head = raw[0].split()
assert head == ["400", "400"], head
lines = [tuple(int(x) for x in ln.split()) for ln in raw[1:] if ln.strip()]
assert len(lines) == 400 and all(len(L) == 8 for L in lines)

# every point must lie on exactly 8 lines, and every 2-subset of a line is a
# collinear pair: build the collinear-pair set from the file alone
pairs = set()
for L in lines:
    for i in range(len(L)):
        for j in range(i + 1, len(L)):
            a, b = L[i], L[j]
            pairs.add((a, b) if a < b else (b, a))
assert len(pairs) == 400 * 56 // 2 == 11200, len(pairs)

report = {"board_file": os.path.basename(BOARD), "collinear_pairs": len(pairs), "witnesses": []}
for path in sorted(glob.glob(os.path.join(OUT, "witness*.json"))):
    d = json.load(open(path, encoding="utf-8"))
    if "witness_point_indices" not in d:
        continue
    S = sorted(d["witness_point_indices"])
    bad = [(a, b) for i, a in enumerate(S) for b in S[i + 1:] if ((a, b) if a < b else (b, a)) in pairs]
    hist = {}
    for L in lines:
        c = sum(1 for p in L if p in set(S))
        hist[c] = hist.get(c, 0) + 1
    report["witnesses"].append(
        {
            "file": os.path.basename(path),
            "size": len(S),
            "collinear_pairs": len(bad),
            "valid": len(bad) == 0,
            "line_histogram": {str(k): hist[k] for k in sorted(hist)},
        }
    )
    print(f"[verify] {os.path.basename(path)}: |S| = {len(S)}, collinear pairs = {len(bad)}, "
          f"line histogram = {dict(sorted(hist.items()))}", flush=True)

with open(os.path.join(OUT, "witness_verify.json"), "w", encoding="utf-8") as f:
    json.dump(report, f, indent=1, sort_keys=True)
print("[done]", flush=True)
