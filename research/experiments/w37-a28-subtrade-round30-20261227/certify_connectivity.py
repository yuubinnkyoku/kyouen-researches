#!/usr/bin/env python3
"""Elementary structural certificate: the tracked a=28 trade has NO proper
nonempty subtrade at all.

For a point p with full-trade incidence (incA(p), incR(p)) = (1,1), let a(p)
be the unique line of A through p and r(p) the unique line of R through p.
For any subsets A' subset A, R' subset R with equal incidence vectors,
    1_{a(p) in A'} = inc_{A'}(p) = inc_{R'}(p) = 1_{r(p) in R'}.
Thus each such p gives an equality edge x_{a(p)} = y_{r(p)} on the 56 line
variables.  If the bipartite graph G1 of these edges is connected, all 56
variables have one common value z: z=0 gives the empty subtrade, z=1 gives the
whole 28-line trade.  Hence no nonempty proper subtrade of ANY size exists.

This script builds G1, prints a BFS spanning tree (55 edge witnesses), checks
the certificate assertions, and writes results/connectivity_certificate.json.
"""
from __future__ import annotations

import hashlib
import json
import sys
from collections import Counter, deque
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "results"
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(HERE))
import geom30

TRADE_PATH = ROOT / "research/experiments/w37-trades25-20261226/output/a28_trade.json"


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def incidence(line_ids, lines):
    v = [0] * 400
    for li in line_ids:
        for p in lines[li]:
            v[p] += 1
    return v


def vname(v):
    return f"A[{v}]" if v < 28 else f"R[{v - 28}]"


def main():
    geo = geom30.build()
    lines, through = geo["lines"], geo["through"]
    trade = json.loads(TRADE_PATH.read_text(encoding="utf-8"))
    A, R = sorted(trade["A"]), sorted(trade["R"])
    assert len(A) == len(R) == 28 and len(set(A)) == 28 and len(set(R)) == 28
    assert not (set(A) & set(R)) and all(0 <= x < 400 for x in A + R)
    incA = incidence(A, lines)
    incR = incidence(R, lines)
    assert incA == incR
    hist = dict(sorted(Counter(incA).items()))
    assert hist == {0: 192, 1: 192, 2: 16}
    Aidx = {li: i for i, li in enumerate(A)}
    Ridx = {li: j for j, li in enumerate(R)}

    adj = [[] for _ in range(56)]
    n_single = n_double = 0
    for p in range(400):
        al = [Aidx[li] for li in through[p] if li in Aidx]
        rl = [Ridx[li] for li in through[p] if li in Ridx]
        assert len(al) == incA[p] and len(rl) == incR[p]
        if incA[p] == 1:
            assert len(al) == 1 and len(rl) == 1
            a_i, r_j = al[0], rl[0]
            assert p in lines[A[a_i]] and p in lines[R[r_j]]
            # x_{a(p)} = y_{r(p)}
            adj[a_i].append((28 + r_j, p))
            adj[28 + r_j].append((a_i, p))
            n_single += 1
        elif incA[p] == 2:
            assert len(al) == 2 and len(rl) == 2
            n_double += 1
        else:
            assert incA[p] == incR[p] == 0 and not al and not rl
    assert n_single == 192 and n_double == 16
    edge_count = sum(len(x) for x in adj) // 2
    assert edge_count == 192
    for lst in adj:
        pts = [p for _, p in lst]
        assert len(pts) == len(set(pts))  # each point labels a unique edge

    # BFS spanning tree rooted at vertex 0 = A[0].
    root = 0
    parent = {root: None}
    order = [root]
    q = deque([root])
    while q:
        u = q.popleft()
        for v, p in sorted(adj[u]):
            if v not in parent:
                parent[v] = (u, p)
                order.append(v)
                q.append(v)
    assert len(parent) == 56, f"G1 not connected: reached {len(parent)}/56; components >1"
    tree = []
    for v in order[1:]:
        u, p = parent[v]
        # Recover the A/R line indices and the two endpoint variables of this
        # equality witness.
        a_i = v if v < 28 else u
        r_j = v - 28 if v >= 28 else u - 28
        assert 0 <= a_i < 28 and 0 <= r_j < 28
        assert p in lines[A[a_i]] and p in lines[R[r_j]]
        assert incA[p] == incR[p] == 1
        tree.append({
            "parent_var": u, "child_var": v,
            "parent": vname(u), "child": vname(v),
            "point": p,
            "A_line_index": a_i, "A_line": A[a_i],
            "R_line_index": r_j, "R_line": R[r_j],
            "equality": f"x_A[{a_i}](line {A[a_i]}) = y_R[{r_j}](line {R[r_j]})",
        })
    assert len(tree) == 55
    # Verify the recorded tree edges are genuinely edges of G1.
    edge_set = {(u, v, p) for u in range(56) for v, p in adj[u]}
    for e in tree:
        u, v, p = e["parent_var"], e["child_var"], e["point"]
        assert (u, v, p) in edge_set and (v, u, p) in edge_set

    # Logical closure of the certificate.
    implications = []
    for e in tree:
        u, v = e["parent_var"], e["child_var"]
        implications.append(f"x{vname(u)} = x{vname(v)}  [{e['point']}]")
    conclusion = (
        "All 56 line-selection bits x_A[0..27], y_R[0..27] are equal (connectivity "
        "through the 55 recorded equalities). Therefore the only subsets with equal "
        "incidence vectors are the empty pair (k=0) and the full pair (k=28). "
        "No nonempty proper subtrade exists for k=1..27."
    )
    out = {
        "generated_by": "certify_connectivity.py",
        "trade_path": str(TRADE_PATH.relative_to(ROOT)),
        "trade_sha256": sha256_file(TRADE_PATH),
        "geometry": "clean-room geom30.py; cross-checked equal to tracked common.get_geom()",
        "A": A, "R": R,
        "incidence_hist": {str(k): v for k, v in hist.items()},
        "single_points": n_single,
        "double_points": n_double,
        "G1_vertices": 56,
        "G1_edges": edge_count,
        "G1_degree_hist": {str(k): v for k, v in sorted(Counter(len(x) for x in adj).items())},
        "G1_components_reached_from_A0": len(parent),
        "G1_connected": len(parent) == 56,
        "spanning_tree_edges": len(tree),
        "bfs_order": [vname(v) for v in order],
        "spanning_tree": tree,
        "conclusion": conclusion,
    }
    (OUT / "connectivity_certificate.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("G1 vertices:", 56, "edges:", edge_count, "degree histogram:",
          dict(sorted(Counter(len(x) for x in adj).items())))
    print("BFS from A[0] reached", len(parent), "/ 56 vertices; spanning-tree edges:", len(tree))
    print("BFS order:", " ".join(vname(v) for v in order))
    print("Spanning tree equalities (child <- parent via unique single point p):")
    for e in tree:
        print(f"  {e['child']:6s} = {e['parent']:6s}  via p={e['point']:3d}  "
              f"(line A[{e['A_line_index']}]={e['A_line']} and R[{e['R_line_index']}]={e['R_line']})")
    print("CONCLUSION:", conclusion)
    print("wrote", OUT / "connectivity_certificate.json")


if __name__ == "__main__":
    main()
