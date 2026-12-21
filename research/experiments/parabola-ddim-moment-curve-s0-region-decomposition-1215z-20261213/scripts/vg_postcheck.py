
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""VG 事後検査: マップ30ピースの完全性。
1) TSVのn_points総和 == box総点数 (989*1001)
2) box外ランダム点 (m<=1e6, j<=1e6) の signature が30ピースに全て入るか。
"""
import sys, os, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from region_check import S_cands

def signature(m, j):
    cands = S_cands(m, j)
    full = []
    for v in sorted(set(val for _, val in cands)):
        full.append("+".join(sorted(name for name, val2 in cands if val2 == v)))
    return "|".join(full)

def main():
    pieces = set()
    with open(os.path.join(HERE, "..", "out", "region_map_pieces.tsv")) as f:
        next(f)
        for line in f:
            pieces.add(line.rstrip("\n").split("\t")[0])
    s = 0
    with open(os.path.join(HERE, "..", "out", "region_map_pieces.tsv")) as f:
        next(f)
        for line in f:
            s += int(line.split("\t")[4])
    ok1 = (s == 989 * 1001)
    print(f"[partition] sum n_points = {s} (expect 989989): {'PASS' if ok1 else 'FAIL'}")
    random.seed(1215)
    bad = 0
    N = 3000
    for _ in range(N):
        m = random.randint(12, 10**6)
        j = random.randint(0, 10**6)
        if signature(m, j) not in pieces:
            bad += 1
            print(f"  NEW SIGNATURE at m={m} j={j}")
    print(f"[saturation] random {N} points (m,j up to 1e6): {N-bad}/{N} in pieces, new={bad}: "
          f"{'PASS' if bad == 0 else 'FAIL'}")
    sys.exit(0 if (ok1 and bad == 0) else 1)

if __name__ == "__main__":
    main()
