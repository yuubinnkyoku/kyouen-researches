"""Step 1: build H' and verify it against the definitions; compute level-subset orbits."""
import json
import time
from lvl4lib import (HGraph, verify_symmetry, orbit_reps, gl2_matrices, levels,
                     direction_table, which_direction)

t0 = time.time()
H = HGraph(7)
q = H.q
edges = H.edge_list()
deg = H.deg
degs = {}
for d in deg:
    degs[d] = degs.get(d, 0) + 1

# degrees split by u == 0 or not
deg_by_type = {}
for i, (t, u) in enumerate(H.vs):
    key = "u=0" if u == (0, 0) else "u!=0"
    deg_by_type.setdefault(key, set()).add(deg[i])

# fibres are independent 6-sets
fib = H.fibre_vertices()
fib_ok = True
for u, L in fib.items():
    for a in range(len(L)):
        for b in range(a + 1, len(L)):
            if (H.adj[L[a]] >> L[b]) & 1:
                fib_ok = False
fib_sizes = {len(v) for v in fib.values()}

# levels: alpha(L_t) = 8 ? (check one level exactly, and the within-level structure)
lev = H.level_vertices()
lv0 = lev[1]
within_edges = [(i, j) for i in lv0 for j in lv0
                if i < j and (H.adj[i] >> j) & 1]
# direction classes are cliques of size 6
dtab = direction_table(q)
clique_sizes = {}
for i in lv0:
    d = which_direction(H.vs[i][1], q) if H.vs[i][1] != (0, 0) else -1
    clique_sizes[d] = clique_sizes.get(d, 0) + 1

# symmetry sanity: a few automorphisms (sigma, A) with det A = sigma
sym_ok = []
for sig in levels(q):
    mats = gl2_matrices(q, sig)[:2]
    for A in mats:
        sym_ok.append(bool(verify_symmetry(H, sig, A)))

report = {
    "q": q,
    "n_vertices": H.n,
    "n_edges": len(edges),
    "degree_histogram": degs,
    "degree_by_type": {k: sorted(v) for k, v in deg_by_type.items()},
    "n_levels": len(H.levels),
    "level_sizes": sorted({len(v) for v in lev.values()}),
    "n_fibres": len(fib),
    "fibre_sizes": sorted(fib_sizes),
    "fibres_independent": fib_ok,
    "level_1_within_edges": len(within_edges),
    "level_1_direction_class_sizes": sorted(clique_sizes.values()),
    "symmetry_checks_passed": sym_ok,
    "n_GL27": len(gl2_matrices(q, 1)) * (q - 1),
    "seconds": round(time.time() - t0, 2),
}

# level-subset orbits under t -> sigma t
orbits = {}
for k in range(1, q):
    reps = orbit_reps(k, q)
    orbits[k] = {"count": len(reps),
                 "orbits": [{"rep": list(c), "size": len(v), "members": [list(x) for x in v]}
                            for c, v in reps.items()]}

print(json.dumps(report, indent=1))
for k in orbits:
    print(f"|A|={k}: {orbits[k]['count']} orbit(s), sizes "
          f"{[o['size'] for o in orbits[k]['orbits']]}, reps "
          f"{[o['rep'] for o in orbits[k]['orbits']]}")

with open("build_and_orbits.json", "w") as f:
    json.dump({"graph": report, "orbits": orbits}, f, indent=1)
