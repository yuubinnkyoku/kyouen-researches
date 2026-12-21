#!/usr/bin/env python3
# census_octad_residual.py — W_24 s=7 octad-residual census (2026-11-28).
# For a fixed octad O and omitted point x, the caps not contained in any dodecad
# and containing O\{x} have the form (O\{x}) + S with S a subset of the
# 16-point complement. This script counts the safe S by size, the flavor
# multiplicity (# octads met in exactly 7 points), and the unsafe sets.
# Usage: python3 census_octad_residual.py <board_w24.txt> <out.json>
import itertools, json, sys
from collections import Counter

def main():
    board, outpath = sys.argv[1], sys.argv[2]
    octs = []
    with open(board) as f:
        f.readline()
        for line in f:
            t = line.split()
            if len(t) == 9 and t[0] == '8':
                octs.append(frozenset(int(v) for v in t[1:]))
    assert len(octs) == 759
    O = octs[0]
    outside = [p for p in range(24) if p not in O]
    inter_hist = Counter(len(O & O2) for O2 in octs)
    res = {"board": board, "octad_O": sorted(O), "outside": outside,
           "octad_intersection_hist": {str(k): v for k, v in sorted(inter_hist.items())},
           "per_x": {}}
    for x in sorted(O)[:2] + [sorted(O)[-1]]:
        sub7 = O - {x}
        per_e = {}
        for e in range(1, 6):
            safe = 0
            flavor = Counter()
            unsafe = []
            for S in itertools.combinations(outside, e):
                cap = sub7 | set(S)
                cs = [len(cap & O2) for O2 in octs]
                if max(cs) >= 8:
                    unsafe.append(sorted(S))
                else:
                    safe += 1
                    flavor[sum(1 for v in cs if v == 7)] += 1
            per_e[str(e)] = {"safe": safe, "total": len(list(itertools.combinations(outside, e))),
                             "flavor_hist": {str(k): v for k, v in sorted(flavor.items())},
                             "unsafe_count": len(unsafe)}
            if e == 4:
                per_e["4"]["unsafe_sets"] = sorted(unsafe)
        res["per_x"][str(x)] = per_e
    with open(outpath, "w") as f:
        json.dump(res, f, indent=1)
    print("written", outpath)

if __name__ == "__main__":
    main()
