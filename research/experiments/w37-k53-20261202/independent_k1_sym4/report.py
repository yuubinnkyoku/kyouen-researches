"""Aggregate: certified bounds, calibration table, orbital-branch statistics.

Certified upper bounds produced here are *constructions*:
  (a) level bound    alpha(H') <= q * 8 = 48   (at most one point per projective
      class in each of the q-1 = 6 levels; PG(1,q) has q+1 = 8 points);
  (b) clique cover   a partition of V into cliques of H' gives alpha <= #cliques.
      Every clique of H' has at most omega(H') = 7 vertices, so no clique cover
      of the 252-vertex graph M can have fewer than 36 parts -- this is exactly
      why the colouring bound inside the branch and bound stalls at >= 36.
"""
from __future__ import annotations

import json
import subprocess


def read_graph(path):
    with open(path) as f:
        n, m = map(int, f.readline().split())
        adj = [set() for _ in range(n)]
        for _ in range(m):
            a, b = map(int, f.readline().split())
            adj[a].add(b)
            adj[b].add(a)
    return n, adj


def greedy_clique_cover(n, adj):
    """Partition V into cliques (in the graph whose adj this is)."""
    left = set(range(n))
    cover = []
    while left:
        v = max(left, key=lambda x: len(adj[x] & left))
        cl = [v]
        cand = adj[v] & left
        while cand:
            u = max(cand, key=lambda x: len(adj[x] & cand))
            cl.append(u)
            cand &= adj[u]
            cand.discard(v)
        for c in cl:
            left.discard(c)
        cover.append(cl)
    return cover


def omega(n, adj):
    """exact clique number via the external solver (small / easy here)."""
    edges = [(a, b) for a in range(n) for b in adj[a] if a < b]
    with open("_omega_tmp.txt", "w") as f:
        f.write(f"{n} {len(edges)}\n")
        for a, b in edges:
            f.write(f"{a} {b}\n")
    r = subprocess.run(["./mis.exe", "-f", "_omega_tmp.txt", "-s", "60", "--json"],
                       capture_output=True, text=True)
    return json.loads(r.stdout.strip().splitlines()[-1])


def main():
    out = {}
    # ---------- structure + certified bounds ------------------------------
    for q in (3, 5, 7):
        n, adj = read_graph(f"Hp_q{q}.txt")
        comp = json.load(open(f"comp_q{q}.json"))
        mn, madj = read_graph(f"Gc_q{q}_252.txt")
        # the file stores the COMPLEMENT of M; a clique of M is an independent
        # set of that file
        mtrue = [set(range(mn)) - madj[i] - {i} for i in range(mn)]
        cov = greedy_clique_cover(n, adj)
        covM = greedy_clique_cover(mn, mtrue)
        om = omega(n, adj)["best"]
        out[q] = {
            "n": n,
            "edges": sum(len(a) for a in adj) // 2,
            "degrees": sorted({len(a) for a in adj}),
            "omega_Hp": om,
            "level_bound_alpha": 8 * (q - 1),
            "greedy_clique_cover_Hp": len(cov),
            "greedy_clique_cover_M": len(covM),
            "min_possible_clique_cover_M": -(-mn // om),
            "v0": comp["v0"], "rest": mn,
        }
    # ---------- calibration (exact, symmetry-reduced vs full) --------------
    cal = {}
    for q in (3, 5):
        r_full = subprocess.run(["./mis.exe", "-f", f"Gc_q{q}.txt", "-s", "300", "--json"],
                                capture_output=True, text=True)
        r_red = subprocess.run(["./mis.exe", "-f", f"Gc_q{q}_252.txt", "-s", "300", "--json"],
                               capture_output=True, text=True)
        f = json.loads(r_full.stdout.strip().splitlines()[-1])
        m = json.loads(r_red.stdout.strip().splitlines()[-1])
        cal[q] = {"alpha_full": f["best"], "nodes_full": f["nodes"],
                  "alpha_M": m["best"], "nodes_M": m["nodes"],
                  "alpha_from_reduction": max(q - 1, 1 + m["best"]),
                  "agree": f["best"] == max(q - 1, 1 + m["best"])}
    out["calibration"] = cal
    # ---------- q = 7 branch run -----------------------------------------
    try:
        br = json.load(open("results_q7_branches.json"))
        out["q7_branches"] = {k: v for k, v in br.items() if k != "detail"}
        out["q7_branches"]["max_branch_best"] = max(d["best"] for d in br["detail"])
    except FileNotFoundError:
        out["q7_branches"] = "not finished"
    try:
        out["q7_witness"] = {k: v for k, v in
                             json.load(open("witness_q7.json")).items()
                             if "witness_" not in k}
    except FileNotFoundError:
        pass
    json.dump(out, open("results.json", "w"), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
