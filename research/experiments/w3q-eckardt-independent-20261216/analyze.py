"""Eckardt-point analysis of the 27 lines of the Fermat cubic.

For a set of lines `lines` (indices into pg.lines) this computes

  A  degree of every line in the meeting graph + the multiset of degrees
  B  the 135 (or however many) meeting pairs grouped by their unique point,
     and m_P = (#lines through P) - 1
  C  the histogram of m_P over the meeting points, and T = #{P : m_P >= 2}
  D  for each line the sorted list of m_P over its q+1 points, and the sum
  E  edges and triangles (3-cliques) of the meeting graph, by brute force
  F  every plane of PG(3,q) containing >= 3 of the lines, the triple, and the
     comparison between plane triples and concurrent-at-a-point triples
  G  lambda and mu of the meeting graph, and the srg(27,10,1,5) test

Nothing here knows any expected answer; every expected value is checked in
run.py / test_all.py against these outputs.
"""

from __future__ import annotations

from collections import Counter, defaultdict

import cubic


def meeting_graph(pg, lines):
    """(adjacency sets, {(i,j) with i<j : meeting point index})."""
    n = len(lines)
    adj = [set() for _ in range(n)]
    meet = {}
    for i in range(n):
        for j in range(i + 1, n):
            p = pg.meet(lines[i], lines[j])
            if p is not None:
                adj[i].add(j)
                adj[j].add(i)
                meet[(i, j)] = p
    return adj, meet


def degree_multiset(adj):
    return Counter(len(a) for a in adj)


def points_to_lines(pg, lines, adj, meet):
    """point index -> sorted list of positions of lines through it."""
    d = defaultdict(list)
    for (i, j), p in meet.items():
        d[p].append((i, j))
    through = defaultdict(set)
    for (i, j), p in meet.items():
        through[p].add(i)
        through[p].add(j)
    return {p: sorted(v) for p, v in through.items()}


def part_A(adj, lines):
    degs = [len(a) for a in adj]
    return {
        "degrees": degs,
        "multiset": dict(sorted(Counter(degs).items())),
        "min": min(degs) if degs else None,
        "max": max(degs) if degs else None,
    }


def part_B(pg, lines, adj, meet):
    through = points_to_lines(pg, lines, adj, meet)
    m_of = {p: len(v) - 1 for p, v in through.items()}
    return {
        "through": through,
        "m_of": m_of,
        "npairs": len(meet),
        "nmeetpoints": len(through),
        "detail": [
            {
                "point": p,
                "coords": pg.show_point(p),
                "lines": v,
                "m": len(v) - 1,
            }
            for p, v in sorted(through.items(), key=lambda kv: (-len(kv[1]), kv[0]))
        ],
    }


def part_C(m_of):
    hist = Counter(m_of.values())
    return {
        "histogram": dict(sorted(hist.items())),
        "T": sum(1 for v in m_of.values() if v >= 2),
        "meetpoint_count": len(m_of),
        "pair_check": sum((v + 1) * v // 2 for v in m_of.values()),
    }


def part_D(pg, lines, m_of):
    """Per line: sorted list of m_P over its q+1 points.  `pos` is the position
    in `lines` (0..26), `line` is the index into pg.lines."""
    out = []
    for i, L in enumerate(lines):
        ms = sorted(m_of.get(p, 0) for p in pg.lines[L].points)
        out.append({"pos": i, "line": L, "m_list": ms, "sum": sum(ms),
                    "npoints": len(ms)})
    return out


def part_E(adj):
    n = len(adj)
    edges = sum(len(a) for a in adj) // 2
    tris = []
    for i in range(n):
        for j in range(i + 1, n):
            if j not in adj[i]:
                continue
            for k in range(j + 1, n):
                if k in adj[i] and k in adj[j]:
                    tris.append((i, j, k))
    return {"edges": edges, "triangles": tris, "count": len(tris)}


def triple_kind(pg, lines, tri, adj, meet):
    """Classify a 3-clique.

    'triangle'   : three distinct pairwise intersection points (the three lines
                   span a plane and cut out a triangle in it)
    'concurrent' : one point common to all three (then rank of the 3 lines is
                   3 if they are coplanar, 4 if not)
    """
    i, j, k = tri
    pij = meet.get((min(i, j), max(i, j)))
    pik = meet.get((min(i, k), max(i, k)))
    pjk = meet.get((min(j, k), max(j, k)))
    pts = {pij, pik, pjk}
    rows = list(pg.lines[lines[i]].rows) + list(pg.lines[lines[j]].rows) + \
        list(pg.lines[lines[k]].rows)
    rk = pg.rank(rows)
    if len(pts) == 1:
        kind = "concurrent"
    else:
        kind = "triangle"
    plane = None
    if rk == 3:
        plane = pg.plane_of_line_pair(lines[i], lines[j])
    return {"triple": tri, "kind": kind, "rank": rk, "points": sorted(pts),
            "plane": plane}


def part_F(pg, lines, adj, meet, tris):
    """All planes containing >= 3 of the lines, and the set comparison."""
    # positions (0..26) are used everywhere below; `lines[pos]` is the
    # corresponding index into pg.lines
    pos_of = {g: i for i, g in enumerate(lines)}
    plane_lines = defaultdict(list)
    for pl in range(pg.nplanes):
        inside = pg.lines_in_plane(pl, candidates=lines)
        if len(inside) >= 3:
            plane_lines[pl] = sorted(pos_of[x] for x in inside)
    plane_triples = set()
    plane_info = []
    surf = [p for p in range(pg.npoints) if cubic.point_on_surface(pg, p)]
    for pl, ls in sorted(plane_lines.items()):
        # every 3-subset of the lines inside the plane, with its kind
        # how many rational points of the surface lie in this plane?
        surf_in_plane = sum(1 for p in surf
                            if pg.dot(pg.planes[pl], pg.points[p]) == 0)
        info = {"plane": pl, "normal": pg.show_plane(pl), "lines": ls,
                "nlines": len(ls), "triples": [],
                "surface_points_in_plane": surf_in_plane}
        for a in range(len(ls)):
            for b in range(a + 1, len(ls)):
                for c in range(b + 1, len(ls)):
                    t = (ls[a], ls[b], ls[c])
                    plane_triples.add(t)
                    kind = triple_kind(pg, lines, t, adj, meet)
                    tangent = None
                    if kind["kind"] == "concurrent":
                        P = kind["points"][0]
                        x = pg.points[P]
                        tang = [pg.F.mul(c, c) for c in x]      # (P_0^2,...,P_3^2)
                        n = pg.planes[pl]
                        # proportional?
                        tangent = any(
                            all(pg.F.mul(sc, tang[i]) == n[i] for i in range(4))
                            for sc in range(1, pg.F.q))
                    info["triples"].append({"triple": t, "kind": kind["kind"],
                                            "rank": kind["rank"],
                                            "points": kind["points"],
                                            "tangent_plane": tangent})
        plane_info.append(info)
    # concurrent triples: all 3-subsets of the lines through a point with m>=2
    through = points_to_lines(pg, lines, adj, meet)
    concur = {}
    for p, ls in through.items():
        if len(ls) >= 3:
            for a in range(len(ls)):
                for b in range(a + 1, len(ls)):
                    for c in range(b + 1, len(ls)):
                        concur[(ls[a], ls[b], ls[c])] = p
    return {
        "plane_lines": plane_lines,
        "plane_triples": plane_triples,
        "plane_info": plane_info,
        "concurrent": concur,
        "concurrent_set": set(concur),
        "nplanes": len(plane_lines),
        "nplane_triples": len(plane_triples),
        "nconcurrent": len(concur),
        "intersection": len(plane_triples & set(concur)),
        "only_plane": sorted(plane_triples - set(concur)),
        "only_concurrent": sorted(set(concur) - plane_triples),
    }


def part_G(adj):
    n = len(adj)
    degs = {len(a) for a in adj}
    lam = Counter()
    mu = Counter()
    for i in range(n):
        for j in range(i + 1, n):
            common = len(adj[i] & adj[j])
            if j in adj[i]:
                lam[common] += 1
            else:
                mu[common] += 1
    out = {
        "degrees": sorted(degs),
        "lambda_multiset": dict(sorted(lam.items())),
        "mu_multiset": dict(sorted(mu.items())),
        "n": n,
    }
    out["is_srg_27_10_1_5"] = (
        n == 27 and degs == {10} and set(lam) == {1} and set(mu) == {5}
    )
    out["lambda_constant_1"] = set(lam) == {1}
    return out
