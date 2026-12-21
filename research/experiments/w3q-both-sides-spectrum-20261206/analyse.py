"""Structure of the m-covers found at q = 3, 5, and coordinates of every witness.

A 2-cover Y of W(3,q) is a set of 2(q^2+1) lines with every point on exactly two
of them.  Each point therefore joins exactly two lines of Y, so Y carries a graph

    H = H(Y):  vertices = the lines of Y,  edges = the points of W(3,q)

with each point contributing the edge between its two lines.  Then

  * H is (q+1)-regular: a line of Y has q+1 points, each contributing one edge;
  * H is simple: two lines of W meet in at most one point;
  * H is triangle-free: three pairwise meeting isotropic lines would span a
    plane, and in a plane of W(3,q) the isotropic lines are exactly the q+1 lines
    through the nucleus (the pole of the plane), so they all meet in one point
    and never in three;
  * H is bipartite iff Y is the disjoint union of two spreads -- colour a line by
    its side and each point then lies on one line of each colour.

So "is H bipartite" answers "is this 2-cover just two disjoint spreads".  That
matters at q = 7, where K1692 records the reading of Ball-Govaerts-Storme that a
prime q admits no two disjoint spreads of W_3(q): if that reading is right then
every 2-cover of W(3,7) must give a non-bipartite H.
"""

import json
from pathlib import Path

import numpy as np

import spectrum_mip as S

OUT = Path(__file__).parent / "output"


def h_graph(q, N, witness_lines, point_sets):
    """Adjacency of H: vertices = chosen lines, one edge per point."""
    chosen = list(witness_lines)
    pos = {l: i for i, l in enumerate(chosen)}
    edges = []
    deg = [0] * len(chosen)
    for p in range(N.shape[1]):
        through = [pos[l] for l in point_sets[p] if l in pos]
        assert len(through) == 2, (p, through)   # exactly two lines of Y at p
        a, b = through
        assert a != b
        edges.append((a, b))
        deg[a] += 1
        deg[b] += 1
    adj = [set() for _ in chosen]
    for a, b in edges:
        assert b not in adj[a], "duplicate edge: two lines meeting twice"
        adj[a].add(b)
        adj[b].add(a)
    return chosen, edges, deg, adj


def triangles(adj):
    n = len(adj)
    t = 0
    for a in range(n):
        for b in adj[a]:
            if b > a:
                t += len(adj[a] & adj[b])
    return t


def bipartition(adj):
    colour = {}
    for start in range(len(adj)):
        if start in colour:
            continue
        colour[start] = 0
        stack = [start]
        while stack:
            x = stack.pop()
            for y in adj[x]:
                if y in colour:
                    if colour[y] == colour[x]:
                        return None
                else:
                    colour[y] = 1 - colour[x]
                    stack.append(y)
    return colour


def analyse(q, ms):
    pts, lines, N = S.build(q)
    n = N.shape[0]
    point_sets = [set(np.nonzero(N[:, p])[0].tolist()) for p in range(n)]
    line_sets = [set(np.nonzero(N[l])[0].tolist()) for l in range(n)]
    idx_of_line = {frozenset(s): i for i, s in enumerate(lines)}

    out = {"q": q, "n": n, "cells": {}}
    for side in ("point", "line"):
        A = N if side == "point" else N.T
        other = line_sets if side == "point" else point_sets
        for m in ms:
            if not 0 <= m <= q + 1:
                continue
            name, msg, wit = S.feasible(A, m, 120.0, fix_first=True)
            rec = {"status": name, "size": None if wit is None else len(wit)}
            if wit is not None:
                chosen = set(wit)
                h = {}
                for s in other:
                    k = len(s & chosen)
                    h[str(k)] = h.get(str(k), 0) + 1
                rec["histogram"] = dict(sorted(h.items(), key=lambda kv: int(kv[0])))
                assert rec["histogram"] == {str(m): n}, (side, m, rec["histogram"])
                if side == "point":
                    rec["coordinates"] = [list(pts[p]) for p in sorted(chosen)]
                    continue
                rec["line_coordinates"] = [
                    [list(pts[p]) for p in sorted(lines[l])] for l in sorted(chosen)]
                if m != 2:
                    # H is defined for 2-covers only: it uses the fact that a
                    # point lies on exactly two lines of Y.
                    continue
                chosen_lines, edges, deg, adj = h_graph(q, N, wit, point_sets)
                assert set(deg) == {q + 1}, set(deg)
                assert triangles(adj) == 0, triangles(adj)
                colour = bipartition(adj)
                rec["H"] = {
                    "vertices": len(chosen_lines),
                    "edges": len(edges),
                    "regular_degree": q + 1,
                    "triangles": 0,
                    "bipartite": colour is not None,
                    "mu_max": max((len(adj[a] & adj[b]) for a in range(len(adj))
                                   for b in adj[a] if b > a), default=0),
                }
                if colour is not None:
                    part = [sorted(l for l in colour if colour[l] == c)
                            for c in (0, 1)]
                    rec["H"]["colour_class_sizes"] = [len(x) for x in part]
                    ok = True
                    for cls in part:
                        cover = {}
                        for vi in cls:
                            for p in chosen_lines[vi]:
                                cover[p] = cover.get(p, 0) + 1
                        ok = ok and len(cover) == n and set(cover.values()) == {1}
                    rec["H"]["classes_are_spreads"] = ok
                rec["witness"] = sorted(wit)
            out["cells"][f"{side}_m{m}"] = rec
            print(f"q={q} {side:5s} m={m}: {name:10s} "
                  f"size={rec['size']} "
                  f"H={rec.get('H')}", flush=True)
    return out


def main():
    OUT.mkdir(exist_ok=True)
    payload = {}
    for q, ms in ((3, [1, 2, 3]), (5, [1, 2, 3, 4, 5])):
        payload[f"q{q}"] = analyse(q, ms)
    (OUT / "objects_and_structure.json").write_text(json.dumps(payload, indent=1))
    print("wrote", OUT / "objects_and_structure.json")


if __name__ == "__main__":
    main()
