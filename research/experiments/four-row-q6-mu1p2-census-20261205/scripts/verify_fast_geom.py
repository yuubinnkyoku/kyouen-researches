#!/usr/bin/env python3
# verify_fast_geom.py — full-population safety+maximality check with a
# from-scratch Fraction catalog (>=6-point circles), equivalent to the
# published geom mode (verify_mu6_census.py) for q=6 safety+maximality:
#  * safety: 6 concyclic stones imply a >=6-point circle; 6 collinear on the
#    4xm board can only be horizontal (non-horizontal lines meet 4 rows in
#    <=4 points), which the row cap (<=5 per row) already excludes.
#  * maximality: a circle-block of an empty cell has exactly 5 stones plus
#    the empty cell -> >=6 board points -> in the catalog.
# Calibrated against the published geom mode on m=10 s17 / m=11 s18 / m=12 s18
# (full populations, identical verdicts) and on the head-2K sample of m=10 s18.
import sys, json, random
from fractions import Fraction
from itertools import combinations

def build_catalog(m):
    pts = [(x, y) for y in range(4) for x in range(m)]
    circles = {}
    for p, q, r in combinations(pts, 3):
        d = (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])
        if d == 0: continue
        ax, ay = p; bx, by = q; cx, cy = r
        d2 = 2*(ax*(by-cy) + bx*(cy-ay) + cx*(ay-by))
        ux = Fraction((ax*ax+ay*ay)*(by-cy) + (bx*bx+by*by)*(cy-ay) + (cx*cx+cy*cy)*(ay-by), d2)
        uy = Fraction((ax*ax+ay*ay)*(cx-bx) + (bx*bx+by*by)*(ax-cx) + (cx*cx+cy*cy)*(bx-ax), d2)
        r2 = (ax-ux)**2 + (ay-uy)**2
        circles.setdefault((ux, uy, r2), set()).update([p, q, r])
    fam = set()
    for (ux, uy, r2), _ in circles.items():
        full = frozenset((x, y) for (x, y) in pts if (x-ux)**2 + (y-uy)**2 == r2)
        if len(full) >= 6: fam.add(full)
    return fam

def main():
    m = int(sys.argv[1]); fn = sys.argv[2]
    sample = int(sys.argv[3]) if len(sys.argv) > 3 else 0  # 0 = all
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 12345
    fam = build_catalog(m)
    inc = {}
    for id, c in enumerate(fam):
        for pt in c: inc.setdefault(pt, []).append(id)
    famlist = [frozenset(c) for c in fam]
    # stream the file (the m=11 s=19 list is ~400 MB; do not slurp it)
    total = 0
    with open(fn) as f:
        for _ in f: total += 1
    idx = list(range(total))
    sampled = False
    if sample and sample < total:
        rng = random.Random(seed); idx = sorted(rng.sample(idx, sample)); sampled = True
    idxset = set(idx)
    n = checked = 0; fails = []
    with open(fn) as f:
      for k, line in enumerate(f):
        if k not in idxset: continue
        w = json.loads(line)
        assert w["m"] == m and w["q"] == 6
        S = frozenset((x, y) for y, row in enumerate(w["rows"]) for x in row)
        prof = [len(r) for r in w["rows"]]
        assert sum(prof) == w["size"] and max(prof) <= 5
        cnts = [len(c & S) for c in famlist]
        safe = all(c <= 5 for c in cnts)
        maximal = True
        for e in ((x, y) for y in range(4) for x in range(m)):
            if e in S: continue
            ex, ey = e
            row_blocked = prof[ey] == 5
            circ_blocked = any(cnts[id] == 5 for id in inc.get(e, ()))
            if not (row_blocked or circ_blocked): maximal = False; break
        n += 1
        if safe and maximal: checked += 1
        elif len(fails) < 10: fails.append({"line": k, "rows": w["rows"], "safe": safe, "maximal": maximal})
    print(json.dumps({"fastgeom": f"m{m}", "file": fn, "checked": checked, "of": n,
        "sampled": sampled, "seed": seed, "fails": fails[:10],
        "verdict": "PASS" if checked == n and n > 0 else "FAIL"}))
    sys.exit(0 if checked == n and n > 0 else 1)

main()
