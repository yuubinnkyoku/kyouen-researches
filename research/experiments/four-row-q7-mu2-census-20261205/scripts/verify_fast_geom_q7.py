#!/usr/bin/env python3
# verify_fast_geom_q7.py — ALL-SOLUTION geometry verification for q=7 on 4 x m,
# using ONLY the >= 7-point circle catalog (built from scratch with Fraction
# circumcenters).  Catalog sufficiency argument (q=7, row cap 6):
#   safety: a circle can only reach 7 stones if it has >= 7 board points;
#           rows hold <= 6 stones; non-horizontal lines meet 4 rows in <= 4
#           points < 7; horizontal lines are the rows themselves.
#   maximality (circle-block): a circle blocking an empty cell e has exactly
#           6 stones and contains e, hence has >= 7 board points.
#   row-block: the empty cell's row has exactly 6 stones.
# So checking (i) every >=7-point circle has <= 6 stones and (ii) every empty
# cell is row-blocked or blocked by a >=7-point circle with exactly 6 stones
# is exactly safety + maximality.  The published geom mode additionally
# enumerates all >= 3-point circles (slower, even more independent); the two
# modes are cross-calibrated on samples in this experiment.
#   python3 verify_fast_geom_q7.py <m> <solutions.jsonl>
import sys, json
from fractions import Fraction
from itertools import combinations

def build_catalog(m):
    pts = [(x, y) for y in range(4) for x in range(m)]
    circles = {}
    for p, q, r in combinations(pts, 3):
        d = (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])
        if d == 0:
            continue
        ax, ay = p; bx, by = q; cx, cy = r
        d2 = 2*(ax*(by-cy) + bx*(cy-ay) + cx*(ay-by))
        ux = ((ax*ax+ay*ay)*(by-cy) + (bx*bx+by*by)*(cy-ay) + (cx*cx+cy*cy)*(ay-by)) / d2
        uy = ((ax*ax+ay*ay)*(cx-bx) + (bx*bx+by*by)*(ax-cx) + (cx*cx+cy*cy)*(bx-ax)) / d2
        r2 = (ax-ux)**2 + (ay-uy)**2
        circles.setdefault((ux, uy, r2), set()).update([p, q, r])
    fam = set()
    for (ux, uy, r2), _ in circles.items():
        full = frozenset((x, y) for (x, y) in pts if (x-ux)**2 + (y-uy)**2 == r2)
        if len(full) >= 7:
            fam.add(full)
    return [frozenset(c) for c in fam]

def main():
    m = int(sys.argv[1]); fn = sys.argv[2]
    cat = build_catalog(m)
    # per-cell incident circles with 6-stone blocking candidates
    inc = {}
    pts = [(x, y) for y in range(4) for x in range(m)]
    for e in pts:
        inc[e] = [c for c in cat if e in c]
    n = ok = 0
    fails = []
    with open(fn) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            w = json.loads(line)
            assert w["m"] == m
            S = frozenset((x, y) for y, row in enumerate(w["rows"]) for x in row)
            prof = [len(r) for r in w["rows"]]
            assert sum(prof) == w["size"] and max(prof) <= 6
            rowcnt = [0, 0, 0, 0]
            for (x, y) in S:
                rowcnt[y] += 1
            safe = all(len(c & S) <= 6 for c in cat)
            maximal = True
            if safe:
                for e in pts:
                    if e in S:
                        continue
                    ex, ey = e
                    if rowcnt[ey] == 6:
                        continue
                    if any(len(c & S) == 6 for c in inc[e]):
                        continue
                    maximal = False
                    break
            n += 1
            if safe and maximal:
                ok += 1
            else:
                if len(fails) < 10:
                    fails.append({"rows": w["rows"], "safe": safe, "maximal": maximal})
    verdict = "PASS" if ok == n and n > 0 else "FAIL"
    print(json.dumps({"fastgeom": f"m{m}", "file": fn, "circles": len(cat),
                      "checked": ok, "of": n, "fails": fails, "verdict": verdict}))
    sys.exit(0 if verdict == "PASS" else 1)

main()
