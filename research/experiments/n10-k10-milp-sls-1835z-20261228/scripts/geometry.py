"""10x10 grid geometry: lines and circles with >=4 lattice points (exact arithmetic).

Model: points (x,y), 0<=x,y<=9. Bad 4-set = 4 points on one line or 4 points
on one circle. Safe set = contains no bad 4-set.
Circumcenters computed with exact Fractions; point-on-circle tested by exact
squared-distance equality. Dedup by exact (cx, cy, r2) key.
"""
from fractions import Fraction
from itertools import combinations
import json, sys, math

N = 10
PTS = [(x, y) for y in range(N) for x in range(N)]
IDX = {p: i for i, p in enumerate(PTS)}

def circumcircle(p1, p2, p3):
    (x1, y1), (x2, y2), (x3, y3) = p1, p2, p3
    d = 2 * (x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2))
    if d == 0:
        return None
    dd = Fraction(d)
    cx = Fraction((x1*x1+y1*y1)*(y2-y3) + (x2*x2+y2*y2)*(y3-y1) + (x3*x3+y3*y3)*(y1-y2)) / dd
    cy = Fraction((x1*x1+y1*y1)*(x3-x2) + (x2*x2+y2*y2)*(x1-x3) + (x3*x3+y3*y3)*(x2-x1)) / dd
    r2 = (cx - x1) ** 2 + (cy - y1) ** 2
    return (cx, cy, r2)

def main():
    line_pts = {}
    for a, b in combinations(range(N * N), 2):
        p, q = PTS[a], PTS[b]
        dx, dy = q[0] - p[0], q[1] - p[1]
        g = math.gcd(abs(dx), abs(dy))
        dx, dy = dx // g, dy // g
        c = dy * p[0] - dx * p[1]
        key = (dx, dy, c)
        line_pts.setdefault(key, set()).update((p, q))
    lines4 = []
    for key, s in line_pts.items():
        if len(s) >= 4:
            lines4.append(sorted(s))

    circ_map = {}
    tr = 0
    for a, b, c in combinations(range(N * N), 3):
        cc = circumcircle(PTS[a], PTS[b], PTS[c])
        if cc is None:
            continue
        tr += 1
        circ_map.setdefault(cc, set()).update((PTS[a], PTS[b], PTS[c]))
    circles4 = []
    n_circ3 = 0
    for key, s in circ_map.items():
        cx, cy, r2 = key
        full = set()
        for p in PTS:
            if (Fraction(p[0]) - cx) ** 2 + (Fraction(p[1]) - cy) ** 2 == r2:
                full.add(p)
        assert full == set(s), "accumulated set incomplete"
        if len(full) >= 4:
            circles4.append((key, sorted(full)))
        else:
            n_circ3 += 1
    circles4.sort(key=lambda t: (t[0][0], t[0][1], t[0][2]))

    from math import comb
    n_line4 = sum(comb(len(s), 4) for s in lines4)
    n_circ4 = sum(comb(len(t[1]), 4) for t in circles4)
    hist_lines = {}
    for s in lines4:
        hist_lines[len(s)] = hist_lines.get(len(s), 0) + 1
    hist_circ = {}
    for t in circles4:
        hist_circ[len(t[1])] = hist_circ.get(len(t[1]), 0) + 1

    out = {
        "grid": "10x10",
        "n_lines_ge4": len(lines4),
        "line_size_hist": hist_lines,
        "n_circles_ge4": len(circles4),
        "circle_size_hist": hist_circ,
        "n_bad4_line": n_line4,
        "n_bad4_circle": n_circ4,
        "n_bad4_total": n_line4 + n_circ4,
        "n_triples_noncollinear": tr,
        "n_circles_exact3": n_circ3,
    }
    print(json.dumps(out, indent=1))

    wit = [9, 15, 16, 18, 20, 22, 30, 36, 44, 58, 62, 65, 67, 70, 71, 87, 91, 93, 97]
    S = set((v % 10, v // 10) for v in wit)
    bad = 0
    for s in lines4:
        if len(S & set(map(tuple, s))) >= 4:
            bad += 1
    for key, full in circles4:
        if len(S & set(map(tuple, full))) >= 4:
            bad += 1
    print("witness19 safe:", bad == 0, "violations:", bad)

    corners = {(0,0),(9,0),(0,9),(9,9)}
    found = any(corners <= set(map(tuple, full)) for _, full in circles4)
    print("corners-on-circle found:", found)

    with open("/home/user/work/kyouen-fast/output/supports.json", "w") as f:
        json.dump({
            "lines4": [[IDX[p] for p in s] for s in lines4],
            "circles4": [[[str(k[0]), str(k[1]), str(k[2])], [IDX[p] for p in full]] for k, full in circles4],
        }, f)

if __name__ == "__main__":
    main()
