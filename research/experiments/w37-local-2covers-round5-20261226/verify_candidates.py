"""Independent verification/characterization of raw local-search candidates.

Reads raw 100-line lists, reconstructs W(3,7) from wplane.py, checks every
point load, and records overlaps with known seeds plus line-collinearity graph
invariants.  Saves JSON certificates under candidates/.
"""
import collections
import glob
import hashlib
import json
import os
import sys

import networkx as nx
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "research", "experiments",
                               "w37-3ovoid-plane-20261205"))
import wplane

geo = wplane.build(7)
lines = geo["iso_lines"]
through = geo["lines_through"]
lsets = [set(L) for L in lines]
seeds = json.load(open(os.path.join(HERE, "seeds.json")))


def read_candidate(path):
    meta = {}
    out = []
    for line in open(path):
        if line.startswith("#"):
            for tok in line[1:].split():
                if "=" in tok:
                    k, v = tok.split("=", 1)
                    meta[k] = v
        elif line.strip():
            out.append(int(line))
    return meta, sorted(out)


def characterize(S):
    S = sorted(S)
    assert len(S) == 100 and len(set(S)) == 100 and all(0 <= x < 400 for x in S)
    loads = [sum(1 for li in through[p] if li in set(S)) for p in range(400)]
    profile = {str(k): loads.count(k) for k in sorted(set(loads))}
    G = nx.Graph()
    G.add_nodes_from(S)
    for i, u in enumerate(S):
        for v in S[i + 1:]:
            if lsets[u] & lsets[v]:
                G.add_edge(u, v)
    degrees = [G.degree(x) for x in S]
    A = nx.to_numpy_array(G, nodelist=S)
    ev = np.linalg.eigvalsh(A)
    groups = []
    for x in ev:
        if groups and abs(x - groups[-1][0]) < 1e-7:
            groups[-1] = (groups[-1][0], groups[-1][1] + 1)
        else:
            groups.append((float(x), 1))
    h_adj = collections.Counter()
    h_non = collections.Counter()
    for i, u in enumerate(S):
        nu = set(G.neighbors(u))
        for v in S[i + 1:]:
            c = len(nu & set(G.neighbors(v)))
            (h_adj if v in nu else h_non)[c] += 1
    return {
        "size": len(S),
        "distinct": len(set(S)),
        "load_profile": profile,
        "all_loads_2": profile == {"2": 400},
        "solution": S,
        "sha256_sorted_csv": hashlib.sha256(
            ",".join(map(str, S)).encode()).hexdigest(),
        "overlap_with_seeds": {
            k: len(set(S) & set(v)) for k, v in seeds.items()
        },
        "intersection_graph": {
            "vertices": G.number_of_nodes(),
            "edges": G.number_of_edges(),
            "degree_histogram": dict(sorted(collections.Counter(degrees).items())),
            "adjacent_common_neighbor_hist": {str(k): v for k, v in sorted(h_adj.items())},
            "nonadjacent_common_neighbor_hist": {str(k): v for k, v in sorted(h_non.items())},
            "adjacency_spectrum": [
                {"eigenvalue": round(a, 8), "multiplicity": m} for a, m in groups
            ],
            "spectrum_all_multiplicity_one": all(m == 1 for _, m in groups),
            "numpy_eigenvalue_min_gap": float(np.min(np.diff(ev))),
        },
    }


if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "candidates"), exist_ok=True)
    raw_paths = sorted(glob.glob(os.path.join(HERE, "probe_*_candidate.txt")))
    raw_paths += sorted(glob.glob(os.path.join(HERE, "probe_*_best.txt")))
    raw_paths += sorted(glob.glob(os.path.join(HERE, "runs", "*_candidate.txt")))
    raw_paths += sorted(glob.glob(os.path.join(HERE, "runs", "*_best.txt")))
    # Also explicitly named raw files
    raw_paths += sorted(glob.glob(os.path.join(HERE, "raw", "*")))
    seen = set()
    for path in raw_paths:
        meta, S = read_candidate(path)
        if meta.get("I") != "400":
            continue
        rec = characterize(S)
        if not rec["all_loads_2"]:
            print("INVALID", path, rec["load_profile"])
            continue
        if tuple(S) in seen:
            continue
        seen.add(tuple(S))
        name = os.path.splitext(os.path.basename(path))[0]
        out = {
            "candidate_id": name,
            "source_raw": path,
            "search_meta": meta,
            "method": "C local search over line-intersection graph; I=400 iff 2-cover",
            **rec,
            "status": "verified 100 distinct isotropic lines, all 400 points load 2",
        }
        outpath = os.path.join(HERE, "candidates", name + ".json")
        with open(outpath, "w") as f:
            json.dump(out, f, indent=1)
        print("VERIFIED", name, "sha", rec["sha256_sorted_csv"][:16],
              "overlapY0", rec["overlap_with_seeds"]["Y0"],
              "spectrum_simple", rec["intersection_graph"]["spectrum_all_multiplicity_one"],
              "min_gap", "%.6g" % rec["intersection_graph"]["numpy_eigenvalue_min_gap"],
              "saved", outpath)
