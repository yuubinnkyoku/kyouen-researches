#!/usr/bin/env python3
"""Circle census on 5-row and 6-row boards.

For each board width m (rows y=0..4 or y=0..5, columns x=0..m-1):
- enumerate all circles through >=3 non-collinear board lattice points
  (via all 3-point subsets, rational key normalized over integers)
- check the mod9 lemma claims:
  * 6-row board: NO circle with >=6 points occupies >=5 of the 6 rows
    (needed: blocker circle = p + 6 stones has 7 points -> <=4 rows occupied)
  * 5-row board: NO circle with >=6 points occupies all 5 rows (K0072 direct)
- histogram (n_pts, n_rows) for n_pts>=6 to confirm the <=4-row regime
- also record 5-point circles occupying all 5 rows on the 5-row board
  (each row exactly 1 point): these are NOT blockers for q=6 (blockers need
  6 points) but document why the chord-pair budget route differs at q=6.
Deterministic: pure integer arithmetic, no randomness."""
import sys, json
from math import gcd, comb

def circle_key(p1, p2, p3):
    (x1,y1),(x2,y2),(x3,y3) = p1,p2,p3
    s1 = x1*x1+y1*y1; s2 = x2*x2+y2*y2; s3 = x3*x3+y3*y3
    a1 = 2*(x2-x1); b1 = 2*(y2-y1); c1 = -(s2-s1)
    a2 = 2*(x3-x1); b2 = 2*(y3-y1); c2 = -(s3-s1)
    det = a1*b2 - a2*b1
    if det == 0:
        return None  # collinear
    Bn = c1*b2 - c2*b1
    Cn = a1*c2 - a2*c1
    Dn = -(s1*det + Bn*x1 + Cn*y1)
    # normalize (Bn,Cn,Dn,det) by gcd, det>0
    if det < 0:
        det, Bn, Cn, Dn = -det, -Bn, -Cn, -Dn
    g = gcd(gcd(abs(Bn), abs(Cn)), gcd(abs(Dn), det))
    if g > 1:
        Bn//=g; Cn//=g; Dn//=g; det//=g
    return (Bn, Cn, Dn, det)

def census(rows, m):
    pts = [(x,y) for y in range(rows) for x in range(m)]
    circles = {}  # key -> set of points on it
    n = len(pts)
    for i in range(n):
        x1,y1 = pts[i]; s1 = x1*x1+y1*y1
        for j in range(i+1, n):
            x2,y2 = pts[j]
            for k in range(j+1, n):
                key = circle_key(pts[i], pts[j], pts[k])
                if key is None:
                    continue
                if key in circles:
                    continue  # first 3-point hit already seeded; but we must
                    # still add points? No: membership is tested directly.
                # seed with full membership scan
                Bn, Cn, Dn, det = key
                mem = set()
                for (x,y) in pts:
                    if det*(x*x+y*y) + Bn*x + Cn*y + Dn == 0:
                        mem.add((x,y))
                circles[key] = mem
    return circles

def analyze(rows, m):
    circles = census(rows, m)
    viol6 = []   # >=6 points, >=5 rows
    hist = {}
    five_pt_allrows = 0
    for key, mem in circles.items():
        np_ = len(mem)
        if np_ < 3:
            continue
        rws = len(set(y for (_,y) in mem))
        if np_ >= 6:
            hk = (np_, rws)
            hist[hk] = hist.get(hk, 0) + 1
            if rws >= 5:
                viol6.append({"key": key, "n_pts": np_, "rows": rws,
                              "pts": sorted(mem)})
        if np_ == 5 and rows == 5 and rws == 5:
            five_pt_allrows += 1
    return {"rows": rows, "m": m, "n_circles": len(circles),
            "violations_ge6pt_ge5row": len(viol6), "viol_detail": viol6[:3],
            "hist_ge6pt": {str(k): v for k,v in sorted(hist.items())},
            "five_pt_allrows_5row_board": five_pt_allrows}

def main():
    out = []
    for m in (6, 8, 10, 12):
        out.append(analyze(6, m))
        print(json.dumps(out[-1]), flush=True)
    for m in (6, 8, 10, 12):
        out.append(analyze(5, m))
        print(json.dumps(out[-1]), flush=True)
    with open("output/circle_audit.json", "w") as f:
        json.dump(out, f, indent=1)

import os
os.makedirs("output", exist_ok=True)
main()
