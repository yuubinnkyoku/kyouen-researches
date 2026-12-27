#!/usr/bin/env python3
"""Enumerate color-preserving graph automorphisms of T2 P-N incidence graph (networkx)."""
import sys, json, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from core import *
import networkx as nx
qpts, lines, through, meet = load_geom()
hint, ver, known = load_inputs()
tr = ver[2]
P = tr["P_lines"]; N = tr["N_lines"]
G = nx.Graph()
G.add_nodes_from([("P", i) for i in range(25)], side="P")
G.add_nodes_from([("N", j) for j in range(25)], side="N")
for i, a in enumerate(P):
    for j, b in enumerate(N):
        if meet[a][b]: G.add_edge(("P", i), ("N", j))
gm = nx.algorithms.isomorphism.GraphMatcher(G, G, node_match=lambda a, b: a["side"] == b["side"])
autos = []
tt = time.time()
for iso in gm.isomorphisms_iter():
    autos.append({f"{u[0]}{u[1]}": f"{v[0]}{v[1]}" for u, v in iso.items()})
    if len(autos) > 5000: break
print("T2 graph aut", len(autos), "time", round(time.time()-tt, 2), flush=True)
(HERE / "results/aut_T2.json").write_text(json.dumps(autos))
