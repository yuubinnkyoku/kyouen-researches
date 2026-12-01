"""Two independent verifications for the K(1)(W(3,7)) work in this directory.

(1) from coordinates: rebuild W(3,7) = isotropic 1-spaces of F_7^4 under
    B(x,y) = x0y1-x1y0+x2y3-x3y2, lines = totally isotropic 2-spaces;
    a chart witness (t,u2,u3) is the projective point (1,t,u2,u3).
(2) from the board file only: parse w37_board.txt and check every line holds
    at most one witness point.

Also verifies the 13-point two-pencil independent set which refutes the
suggested "a+b <= 12" two-pencil inequality at q=7.
"""
from __future__ import annotations
import itertools, json, sys

Q = 7
B = lambda x, y: (x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2]) % Q

def canon(v):
    for c in v:
        if c % Q:
            inv = pow(c, Q-2, Q)
            return tuple((inv*d) % Q for d in v)
    return None

def build_board():
    pts = []
    for v in itertools.product(range(Q), repeat=4):
        if all(c == 0 for c in v) or B(v, v) % Q:
            continue
        c = canon(v)
        if c is not None and c not in pts:
            pts.append(c)
    pts.sort()
    idx = {p: i for i, p in enumerate(pts)}
    lines = set()
    for i, p in enumerate(pts):
        for j in range(i+1, len(pts)):
            q = pts[j]
            if B(p, q) % Q:
                continue
            on = set()
            for a in range(Q):
                for b in range(Q):
                    if a == 0 and b == 0:
                        continue
                    v = tuple((a*p[k]+b*q[k]) % Q for k in range(4))
                    on.add(idx[canon(v)])
            lines.add(tuple(sorted(on)))
    return pts, idx, sorted(lines)

def board_file_lines():
    path = "../../tau-q7-and-w35-census-20261202/w37_board.txt"
    rows = []
    with open(path) as f:
        head = f.readline().split()
        npt, nln = int(head[0]), int(head[1])
        for line in f:
            if line.strip():
                rows.append(tuple(sorted(int(x) for x in line.split())))
    assert len(rows) == nln, (len(rows), nln)
    return npt, nln, rows

def check_witness(wit, idx, lines):
    vecs = [(t, 1, a, b) for (t, a, b) in wit]
    ids = [idx[canon(v)] for v in vecs]
    bad = [(x, y) for x, y in itertools.combinations(vecs, 2) if B(x, y) % Q == 0]
    S = set(ids)
    hist = {}
    ok = True
    for L in lines:
        c = len(S.intersection(L))
        hist[c] = hist.get(c, 0) + 1
        ok &= c <= 1
    return dict(n=len(wit), distinct=len(S) == len(wit),
                isotropic=all(B(v, v) % Q == 0 for v in vecs),
                orthogonal_pairs=len(bad),
                coordinate_ok=(len(bad) == 0 and len(S) == len(wit)),
                line_hist={str(k): v for k, v in sorted(hist.items())},
                board_ok=ok)

def two_pencil_13():
    """explicit 13-point independent set inside two pencils (q=7).
    X_x = (t_x,1,x,0), Y_y = (t_y,1,0,y), C = (2,1,0,0), t = {1:0,2:1,3:5,4:6,5:3,6:4}"""
    t = {1: 0, 2: 1, 3: 5, 4: 6, 5: 3, 6: 4}
    S = [(t[x], x, 0) for x in t] + [(t[y], 0, y) for y in t] + [(2, 0, 0)]
    bad = []
    for (a, b) in itertools.combinations(S, 2):
        if (a[0]-b[0] + a[1]*b[2] - a[2]*b[1]) % Q == 0:
            bad.append((a, b))
    return dict(points=len(S), bad_pairs=len(bad), ok=len(bad) == 0)

if __name__ == "__main__":
    pts, idx, lines = build_board()
    npt, nln, brows = board_file_lines()
    board_same = (len(pts) == npt and set(lines) == set(brows))
    res = dict(structure=dict(points=len(pts), lines=len(lines),
                              board_file_same=board_same,
                              points_per_line=sorted({len(L) for L in lines}),
                              lines_per_point=sorted({sum(1 for L in lines if idx[p] in L) for p in pts})))
    res["two_pencil_13"] = two_pencil_13()
    if len(sys.argv) > 1:
        wit = []
        for line in open(sys.argv[1]):
            line = line.strip()
            if line.startswith("("):
                t, a, b = [int(x) for x in line.strip("()").split(",")]
                wit.append((t, a, b))
        res["witness"] = check_witness(wit, idx, lines)
    print(json.dumps(res, indent=1))
