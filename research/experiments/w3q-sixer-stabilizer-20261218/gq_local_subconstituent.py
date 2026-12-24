"""Local and distance-2 subconstituents of the tritangent-plane graph (K3132).

In the SRG(45,12,3,3) collinearity graph (GQ(4,2) point graph), fix the
Coxeter-fixed plane 41 (lines [9,14,15]; K3129) and analyze its subconstituents:

  * local graph on the 12 neighbours is 3 disjoint K4, one K4 for each of the
    three lines through plane 41 (each line has 5 planes: plane 41 + 4 others).
  * distance-2 set (32 nonneighbours): induced graph is connected, 9-regular,
    144 edges, 288 triangles; common-neighbour distribution varies {0,2,3}
    (so it is not strongly regular).

Writes output/gq_local_subconstituent.json.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
E6DIR = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for _p in (E6DIR, HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from tritangent_fixed_counts import tritangent_planes  # noqa: E402

OUT = os.path.join(HERE, "output")


def components(vertices, adj):
    seen = set()
    comps = []
    for v in sorted(vertices):
        if v in seen:
            continue
        stack = [v]
        seen.add(v)
        c = []
        while stack:
            x = stack.pop()
            c.append(x)
            for y in adj[x] & vertices:
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        comps.append(sorted(c))
    return comps


def main():
    P = [frozenset(p) for p in tritangent_planes()]
    n = len(P)
    adj = [set(j for j in range(n) if j != i and P[i] & P[j])
           for i in range(n)]
    i0 = 41
    N = adj[i0]
    M = set(range(n)) - N - {i0}
    local_comps = components(N, adj)
    line_groups = {}
    for line in sorted(P[i0]):
        grp = sorted(N & {j for j in range(n) if line in P[j]})
        line_groups[str(line)] = grp
    local_deg = sorted(len(adj[x] & N) for x in N)
    local_edges = sum(len(adj[x] & N) for x in N) // 2
    nn_deg = sorted(len(adj[x] & M) for x in M)
    nn_edges = sum(nn_deg) // 2
    nn_comps = components(M, adj)
    nn_tri = sum(len(adj[a] & adj[b] & M)
                 for idx, a in enumerate(sorted(M)) for b in sorted(M)[idx + 1:]
                 if b in adj[a])
    common = {}
    for a in sorted(M):
        for b in sorted(M):
            if a < b:
                c = len(adj[a] & adj[b] & M)
                common[str(c)] = common.get(str(c), 0) + 1
    checks = {
        "plane41_lines_9_14_15": sorted(P[i0]) == [9, 14, 15],
        "local_3_components_of_4_each": (
            len(local_comps) == 3
            and all(len(c) == 4 for c in local_comps)),
        "local_each_component_eq_line_group_K4": (
            sorted(local_comps) == sorted(line_groups.values())
            and all(len(g) == 4 for g in line_groups.values())
            and local_deg == [3] * 12
            and local_edges == 18),
        "distance2_32_vertices_9_regular_144_edges": (
            len(M) == 32 and set(nn_deg) == {9} and nn_edges == 144),
        "distance2_connected_triangles_288": (
            len(nn_comps) == 1 and nn_tri == 288),
        "distance2_common_neighbor_distribution": (
            common == {"0": 16, "2": 288, "3": 192}),
    }
    out = {
        "title": "Local and distance-2 subconstituents at Coxeter plane 41 of the tritangent graph",
        "plane": i0,
        "plane_lines": sorted(P[i0]),
        "local_components": local_comps,
        "line_groups": line_groups,
        "local_degrees": local_deg,
        "local_edges": local_edges,
        "distance2_size": len(M),
        "distance2_degrees": nn_deg,
        "distance2_edges": nn_edges,
        "distance2_connected": len(nn_comps) == 1,
        "distance2_triangles": nn_tri,
        "distance2_common_neighbor_distribution": common,
        "checks": checks,
    }
    with open(os.path.join(OUT, "gq_local_subconstituent.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("local comps", local_comps)
    print("line groups", line_groups)
    print("nn", len(M), set(nn_deg), nn_edges, nn_tri, "common", common)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
