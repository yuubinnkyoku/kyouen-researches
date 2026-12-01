"""Build W(3,q) from coordinates, the local graph H, and dump solver input.

Point set: canonical representatives of the 1-dimensional subspaces of F_q^4
totally isotropic for B(x,y) = x0y1 - x1y0 + x2y3 - x3y2.
Collinearity graph: srg((q+1)(q^2+1), q(q+1), q-1, q+1).
H = induced graph on the points not collinear with the fixed point p0 = point 0;
maximum clique of G = complement(H) equals alpha(H) = K(1) - 1 (Sp(4,q) is
transitive on points, re-verified in check_transitivity()).

Outputs (per q):
  H_q{q}.txt   "n m" then m edges (0-based, H indices)
  info_q{q}.json  parameters + checks + fibre/line structure of H
"""
from __future__ import annotations

import itertools
import json
import sys
import time


def canon(v, q):
    for x in v:
        if x % q:
            inv = pow(int(x), -1, q)
            return tuple((inv * y) % q for y in v)
    raise ValueError("zero vector")


def bform(x, y, q):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


def build(q):
    t0 = time.time()
    pts = sorted({canon(v, q) for v in itertools.product(range(q), repeat=4) if any(v)})
    n = len(pts)
    idx = {p: i for i, p in enumerate(pts)}

    # collinearity bitsets
    col = [0] * n
    npairs = 0
    for i in range(n):
        x = pts[i]
        for j in range(i + 1, n):
            if bform(x, pts[j], q) == 0:
                col[i] |= 1 << j
                col[j] |= 1 << i
                npairs += 1

    # lines: for a collinear pair (x,y), the q+1 1-spaces of span(x,y) are
    # x, y, and x + b*y (b in F_q^*)
    lines = set()
    for i in range(n):
        for j in range(i + 1, n):
            if not (col[i] >> j & 1):
                continue
            m = (1 << i) | (1 << j)
            for b in range(1, q):
                w = canon(tuple((pts[i][k] + b * pts[j][k]) % q for k in range(4)), q)
                m |= 1 << idx[w]
            lines.add(m)
    LINES = sorted(lines)
    info = {
        "q": q,
        "points": n,
        "lines": len(LINES),
        "seconds_build": round(time.time() - t0, 2),
        "collinear_pairs": npairs,
        "degrees": sorted({col[i].bit_count() for i in range(n)}),
    }
    return pts, idx, col, LINES, info


def check_srg(info, q):
    v = (q + 1) * (q * q + 1)
    assert info["points"] == v, (info["points"], v)
    assert info["lines"] == v, (info["lines"], v)
    assert info["degrees"] == [q * (q + 1)], info["degrees"]
    assert info["collinear_pairs"] == v * q * (q + 1) // 2
    return True


def local_graph(col, n):
    p0 = 0
    h = [j for j in range(n) if j != p0 and not (col[p0] >> j & 1)]
    perp = [p0] + [j for j in range(n) if col[p0] >> j & 1]
    hidx = {p: i for i, p in enumerate(h)}
    nh = len(h)
    hadj = [0] * nh
    edges = []
    for a in range(nh):
        for b in range(a + 1, nh):
            if col[h[a]] >> h[b] & 1:
                hadj[a] |= 1 << b
                hadj[b] |= 1 << a
                edges.append((a, b))
    return h, perp, hadj, edges


def check_h(h, perp, hadj, edges, q):
    nh = len(h)
    assert len(perp) == 1 + q * (q + 1), len(perp)
    deg = [hadj[i].bit_count() for i in range(nh)]
    assert set(deg) == {q * q - 1}, sorted(set(deg))
    assert len(edges) == nh * (q * q - 1) // 2
    return nh, deg[0], len(edges)


def heisenberg_structure(pts, h, q):
    """Verify H's chart structure: H index -> (t,u) in F_q x F_q^2, fibres of
    size q are independent, each pair of fibres is joined by a perfect matching
    (t -> t + w(u,v)), and the lines through no p0-direction are q-cliques."""
    # p0 = point 0 = (0,0,0,1).  B(p,p0) = p[2], so H = {p : x2 != 0} and the
    # chart is p = (a, b, 1, c) with t = c, u = (a,b):
    # B(p,p') = a b' - b a' + c - c' = t - t' + w(u,u'),  w = u1 u2' - u2 u1'.
    p0 = pts[0]
    assert p0 == (0, 0, 0, 1), p0
    chart = []
    for pi in h:
        x = pts[pi]
        if x[2] == 0:
            return {"chart": False, "reason": "x2 = 0 on H", "p0": p0}
        inv = pow(x[2], -1, q)
        t = (x[3] * inv) % q
        u = ((x[0] * inv) % q, (x[1] * inv) % q)
        chart.append((t, u))
    # adjacency formula t - s + w(u,v) = 0, w = u1 v2 - u2 v1
    def w(u, v):
        return (u[0] * v[1] - u[1] * v[0]) % q

    bad = 0
    for a in range(len(h)):
        ta, ua = chart[a]
        nb = set()
        for b in range(len(h)):
            if a == b:
                continue
            tb, ub = chart[b]
            if (ta - tb + w(ua, ub)) % q == 0:
                nb.add(b)
        if len(nb) != q * q - 1:
            bad += 1
    fibres = {}
    for i, (t, u) in enumerate(chart):
        fibres.setdefault(u, []).append(i)
    fib_sizes = sorted({len(v) for v in fibres.values()})
    # each pair of fibres: perfect matching
    match_ok = True
    keys = list(fibres)
    for a in range(len(keys)):
        for b in range(a + 1, len(keys)):
            u, v = keys[a], keys[b]
            shifts = set()
            for x in fibres[u]:
                tx = chart[x][0]
                cnt = 0
                for y in fibres[v]:
                    if (tx - chart[y][0] + w(u, v)) % q == 0:
                        cnt += 1
                shifts.add(cnt)
            if shifts != {1}:
                match_ok = False
    return {
        "chart": True,
        "p0": p0,
        "fibres": len(fibres),
        "fibre_sizes": fib_sizes,
        "perfect_matching_between_fibres": match_ok,
        "bad_degree_vertices": bad,
        "chart_example": chart[:3],
    }


def verify_transitivity(pts, idx, q):
    """Orbit of point 0 under the symplectic transvections x -> x + B(x,v) v."""
    p0 = pts[0]
    seen = {0}
    import numpy as np

    J = np.zeros((4, 4), dtype=np.int64)
    J[0, 1] = 1
    J[1, 0] = -1
    J[2, 3] = 1
    J[3, 2] = -1
    for v in pts:
        M = (np.eye(4, dtype=np.int64) + np.outer(np.array(v), (J @ np.array(v)) % q)) % q
        assert ((M.T @ J @ M - J) % q == 0).all()
    passes = 0
    while passes < 6:
        passes += 1
        new = set(seen)
        for v in pts:
            M = (np.eye(4, dtype=np.int64) + np.outer(np.array(v), (J @ np.array(v)) % q)) % q
            for x in seen:
                y = tuple(int(z) for z in (M @ np.array(pts[x])) % q)
                new.add(idx[canon(y, q)])
        if len(new) == len(seen):
            break
        seen = new
    return len(seen), len(pts), passes


def main(qs):
    out = {}
    for q in qs:
        info = {}
        pts, idx, col, LINES, info0 = build(q)
        info.update(info0)
        check_srg(info, q)
        h, perp, hadj, edges = local_graph(col, len(pts))
        nh, deg, ne = check_h(h, perp, hadj, edges, q)
        info.update({"H_vertices": nh, "H_degree": deg, "H_edges": ne, "perp_size": len(perp)})
        info["heisenberg"] = heisenberg_structure(pts, h, q)
        orb, tot, passes = verify_transitivity(pts, idx, q)
        info["orbit_of_point0"] = [orb, tot, passes]
        info["p0_coords"] = pts[0]
        info["H_first_coords"] = [pts[x] for x in h[:5]]
        with open(f"H_q{q}.txt", "w", encoding="utf-8") as f:
            f.write(f"{nh} {ne}\n")
            for a, b in edges:
                f.write(f"{a} {b}\n")
        with open(f"info_q{q}.json", "w", encoding="utf-8") as f:
            json.dump(info, f, indent=1, sort_keys=True)
        out[str(q)] = info
        print(q, json.dumps({k: info[k] for k in
                             ("points", "lines", "H_vertices", "H_degree", "H_edges",
                              "perp_size", "orbit_of_point0")}), flush=True)
        print("  heisenberg:", json.dumps(info["heisenberg"])[:400], flush=True)
        if q == 7:
            # compare with the board file
            board = open("../../tau-q7-and-w35-census-20261202/w37_board.txt", encoding="utf-8").read().split("\n")
            assert board[0].split() == ["400", "400"]
            blines = sorted(tuple(int(x) for x in ln.split()) for ln in board[1:] if ln.strip())
            mine = sorted(tuple(i for i in range(len(pts)) if m >> i & 1) for m in LINES)
            same = blines == mine
            info["board_lines_identical"] = same
            print("  board lines identical to coordinate lines:", same, flush=True)
            if not same:
                # find how many lines differ
                print("  board[0]:", blines[0], " mine[0]:", mine[0], flush=True)
    with open("info_all.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, sort_keys=True)


if __name__ == "__main__":
    qs = [int(a) for a in sys.argv[1:]] or [2, 3, 5, 7]
    main(qs)
