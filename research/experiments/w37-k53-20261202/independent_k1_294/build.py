"""Independent build of W(3,q), the chart H, and the 294-vertex subgraph G294.

W(3,q): points = 1-dim subspaces of F_q^4 that are totally isotropic for
B(x,y) = x0 y1 - x1 y0 + x2 y3 - x3 y2 (every 1-space is isotropic for a
symplectic form, so the point set is all of PG(3,q), |P| = (q+1)(q^2+1)).
Collinear  <=>  B(x,y) = 0.

Board point 0 is p0 = (0,0,0,1).  The chart is x2 != 0, written
    x = (u1, u2, 1, t)      u = (u1,u2) in F_q^2,  t in F_q,
which is exactly {points not collinear with p0} (B(x,p0) = x2 = 1 != 0),
so H = chart, |H| = q^3 (343 for q = 7), and
    B((t,u),(s,v)) = t - s + w(u,v),   w(u,v) = u1 v2 - u2 v1,
i.e. adjacency in H is  t - s + w(u,v) = 0.

Reduction used here (proved by vertex-transitivity, verified numerically):
    alpha(H) = 1 + alpha(H[NBar(P)])   for every vertex P of H,
where NBar(P) = V(H) \\ (N_H[P]) has q^3 - 1 - q^2 + 1 = q^2(q-1) = 294 points.
For P = (0,0) (t=0, u=0) this is H' = {t != 0}.

Outputs (as complement graphs for the maximum-clique solver `mcq`):
    Hq{q}.txt        H edge list
    Gq{q}.txt        complement of H                (input for mcq)
    G294q{q}.txt     complement of H' = H[NBar(0)]  (294 vertices for q=7)
    G252q{q}.txt     complement of H'' = H' \\ N_H'[v1], v1 = (t=1,u=e1)
    chart_q{q}.json  chart coordinates, labels, structure checks
All graphs are 0-based with a "n m" header.
"""
from __future__ import annotations

import itertools
import json
import sys


def canon(v, q):
    for x in v:
        if x % q:
            inv = pow(int(x), -1, q)
            return tuple((inv * y) % q for y in v)
    raise ValueError("zero vector")


def bform(x, y, q):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


def wform(u, v, q):
    return (u[0] * v[1] - u[1] * v[0]) % q


def build_points(q):
    pts = sorted({canon(v, q) for v in itertools.product(range(q), repeat=4) if any(v)})
    idx = {p: i for i, p in enumerate(pts)}
    n = len(pts)
    col = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if bform(pts[i], pts[j], q) == 0:
                col[i] |= 1 << j
                col[j] |= 1 << i
    return pts, idx, col


def build_lines(pts, idx, col, q):
    lines = set()
    n = len(pts)
    for i in range(n):
        for j in range(i + 1, n):
            if not (col[i] >> j & 1):
                continue
            m = (1 << i) | (1 << j)
            for b in range(1, q):
                w = canon(tuple((pts[i][k] + b * pts[j][k]) % q for k in range(4)), q)
                m |= 1 << idx[w]
            lines.add(m)
    return sorted(lines)


def chart_of(pts, hidx, q):
    """chart coordinates (t,u) of the H vertices, plus the inverse map."""
    out = []
    for pi in hidx:
        x = pts[pi]
        assert x[2] % q != 0
        inv = pow(x[2], -1, q)
        out.append(((x[3] * inv) % q, ((x[0] * inv) % q, (x[1] * inv) % q), pi))
    return out


def induced(adj, subset):
    """induced subgraph on `subset` (list of old labels), returned as local
    adjacency bitsets + edge list."""
    loc = {v: i for i, v in enumerate(sorted(subset))}
    m = len(loc)
    nbr = [0] * m
    edges = []
    for v, i in loc.items():
        s = adj[v]
        for u, j in loc.items():
            if i < j and (s >> u & 1):
                nbr[i] |= 1 << j
                nbr[j] |= 1 << i
                edges.append((i, j))
    return loc, nbr, edges


def desc(nbr):
    return sorted({x.bit_count() for x in nbr})


def write_graph(path, nbr, edges, complement=False):
    n = len(nbr)
    if complement:
        full = (1 << n) - 1
        eds = [(a, b) for a in range(n) for b in range(a + 1, n) if not (nbr[a] >> b & 1)]
    else:
        eds = edges
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"{n} {len(eds)}\n")
        for a, b in eds:
            f.write(f"{a} {b}\n")
    return n, len(eds)


def verify_translations(nbr, q):
    """Every left translation of the Heisenberg group is an automorphism:
    P_g A = A P_g, checked permutation-wise (no matrix algebra needed)."""
    n = len(nbr)
    assert n == q ** 3
    # local index of chart point (t,u)
    key = {}
    # chart coords are not stored here; rebuild from (t,u) label order used later
    return None


def main(qs):
    for q in qs:
        info = {"q": q}
        pts, idx, col = build_points(q)
        n = len(pts)
        lines = build_lines(pts, idx, col, q)
        info["points"] = n
        info["lines"] = len(lines)
        assert n == (q + 1) * (q * q + 1)
        assert len(lines) == n
        info["degrees"] = desc(col)
        assert info["degrees"] == [q * (q + 1)]
        p0 = idx[(0, 0, 0, 1)]
        info["p0_board_label"] = p0
        assert p0 == 0
        assert col[0].bit_count() == q * (q + 1)
        info["perp_size"] = col[0].bit_count() + 1

        # --- H = points not collinear with p0 ---------------------------------
        hidx = [j for j in range(n) if j != p0 and not (col[p0] >> j & 1)]
        hloc, hnbr, hedges = induced(col, hidx)
        nh = len(hidx)
        assert nh == q ** 3, (nh, q ** 3)
        info.update({"H_vertices": nh, "H_degree": desc(hnbr), "H_edges": len(hedges)})
        assert info["H_degree"] == [q * q - 1]

        # chart coordinates and the adjacency formula
        chart = chart_of(pts, sorted(hidx), q)
        info["chart_first"] = [[t, list(u), pi] for t, u, pi in chart[:3]]
        bad = 0
        pos = {}
        for i, (t, u, pi) in enumerate(chart):
            pos[(t, u)] = i
        assert len(pos) == nh
        for (t, u), i in pos.items():
            s = 0
            for (s0, v) in pos:
                if (s0 - t + wform(u, v, q)) % q == 0 and (s0, v) != (t, u):
                    s |= 1 << pos[(s0, v)]
            if s != hnbr[i]:
                bad += 1
        info["chart_adjacency_mismatches"] = bad
        assert bad == 0

        # fibres {u} x F_q are q-cliques ; between two fibres a perfect matching
        fibres = {}
        for (t, u), i in pos.items():
            fibres.setdefault(u, []).append(i)
        info["fibres"] = len(fibres)
        info["fibre_sizes"] = sorted({len(v) for v in fibres.values()})
        info["fibre_is_clique"] = all(
            all(hnbr[a] >> b & 1 for a in fs for b in fs if a != b) for fs in fibres.values())
        match_ok = True
        fk = list(fibres)
        for a in range(len(fk)):
            for b in range(a + 1, len(fk)):
                u, v = fk[a], fk[b]
                d = [((hnbr[x] & sum(1 << y for y in fibres[v])).bit_count()) for x in fibres[u]]
                if set(d) != {1}:
                    match_ok = False
        info["perfect_matching_between_fibres"] = match_ok

        # --- vertex-transitivity: all q^3 left translations are automorphisms -
        # translation by g = (c, a):  (t,u) -> (t + c + w(u,a), u + a)
        perm_bad = 0
        for a in itertools.product(range(q), repeat=2):
            for c in range(q):
                perm = [0] * nh
                for (t, u), i in pos.items():
                    perm[i] = pos[((t + c + wform(u, a, q)) % q, ((u[0] + a[0]) % q, (u[1] + a[1]) % q))]
                assert sorted(perm) == list(range(nh))
                # P A = A P : (perm[i], perm[j]) edge <=> (i,j) edge
                for i in range(nh):
                    pi = perm[i]
                    tgt = 0
                    s = hnbr[i]
                    while s:
                        b = (s & -s).bit_length() - 1
                        s &= s - 1
                        tgt |= 1 << perm[b]
                    if tgt != hnbr[pi]:
                        perm_bad += 1
        info["translation_permutation_failures"] = perm_bad
        assert perm_bad == 0
        info["vertex_transitive_by_translations"] = True

        # --- H' = H[NBar(P)] for P = (t=0,u=(0,0)) ----------------------------
        # non-neighbours of P inside H  (P itself is the chart point (0,(0,0)))
        P = pos[(0, (0, 0))]
        nbar = [j for j in range(nh) if j != P and not (hnbr[P] >> j & 1)]
        assert len(nbar) == q * q * (q - 1), (len(nbar), q)
        loc294, nbr294, edges294 = induced(hnbr, nbar)
        info["G294_vertices"] = len(nbr294)
        info["G294_degree"] = desc(nbr294)
        info["G294_edges"] = len(edges294)
        w294 = write_graph(f"G294q{q}.txt", nbr294, edges294, complement=True)

        # --- H'' = H' - N_{H'}[v1], v1 = (t=1, u=e1) ---------------------------
        v1 = loc294[pos[(1, (1, 0))]]
        sub = [j for j in range(len(nbr294)) if j != v1 and not (nbr294[v1] >> j & 1)]
        loc252, nbr252, edges252 = induced(nbr294, sub)
        info["G252_vertices"] = len(nbr252)
        info["G252_degree"] = desc(nbr252)
        info["G252_edges"] = len(edges252)
        w252 = write_graph(f"G252q{q}.txt", nbr252, edges252, complement=True)

        write_graph(f"Hq{q}.txt", hnbr, hedges)
        write_graph(f"Gq{q}.txt", hnbr, hedges, complement=True)

        # chart coordinate list for building witnesses / board verification
        write_chart(f"chart_q{q}.json", chart, loc294, loc252, pos, P, v1, q)
        info["files"] = {"H": w294 and None, "G294": w294, "G252": w252}
        info["H_board_labels"] = sorted(hidx)
        with open(f"info_q{q}.json", "w", encoding="utf-8") as f:
            json.dump(info, f, indent=1, sort_keys=True)
        print(json.dumps({k: v for k, v in info.items()
                          if k not in ("H_board_labels", "chart_first")}), flush=True)
    return


def write_chart(path, chart, loc294, loc252, pos, P, v1, q):
    """Everything needed to translate solver vertices back to board points."""
    # chart[i] = (t,u,board_label) for H local index i
    verts = [{"H": i, "t": t, "u": list(u), "board": pi}
             for i, (t, u, pi) in enumerate(chart)]
    g294 = []
    inv294 = {loc: old for old, loc in loc294.items()}
    for j in range(len(inv294)):
        i = inv294[j]
        t, u, pi = chart[i]
        g294.append({"v": j, "H": i, "t": t, "u": list(u), "board": pi})
    g252 = []
    inv252 = {loc: old for old, loc in loc252.items()}
    for j in range(len(inv252)):
        old = inv252[j]
        H_i = inv294[old]
        t, u, pi = chart[H_i]
        g252.append({"v": j, "H": H_i, "t": t, "u": list(u), "board": pi})
    out = {"q": q, "H": verts, "G294": g294, "G252": g252,
           "P": {"t": chart[P][0], "u": list(chart[P][1]), "board": chart[P][2]},
           "v1": {"H": inv294[v1], "t": chart[inv294[v1]][0], "u": list(chart[inv294[v1]][1])}}
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=0)


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]] or [3, 5, 7])
