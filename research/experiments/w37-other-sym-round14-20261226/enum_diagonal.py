"""Enumerate all diagonal symplectic elements D(a,b)=diag(a,b,a^-1,b^-1), a,b in F7*.
Dedup by projective matrix and by induced line-orbit partition. Output JSON summary.
"""
from __future__ import annotations
import json, sys
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from symlib import Geo, apply_matrix, orbit_partition, partition_key, matrix_order_projectively, matrix_order_linear, J, canon

geo = Geo()
inv = [0, 1, 4, 5, 2, 3, 6]
classes = {}
for a in range(1, 7):
    for b in range(1, 7):
        M = np.diag([a, b, inv[a], inv[b]]) % 7
        assert np.array_equal((M.T @ J @ M) % 7, J)
        perm, pmap = apply_matrix(geo, M)
        orbs = orbit_partition(perm)
        # projective normalized matrix
        nz = [x for x in M.ravel() if x % 7]
        scale = inv[int(nz[0])]
        Mproj = tuple(int((x * scale) % 7) for x in M.ravel())
        key = partition_key(orbs)
        rec = dict(a=a, b=b, M=M.tolist(), Mproj=list(Mproj),
                   lin_order=matrix_order_linear(M), proj_order=matrix_order_projectively(M),
                   n_orbits=len(orbs), orbit_sizes=dict(sorted(Counter(map(len, orbs)).items())),
                   fixed_lines=[o[0] for o in orbs if len(o) == 1])
        classes.setdefault(Mproj, dict(matrix=list(Mproj), lin_order=rec["lin_order"], proj_order=rec["proj_order"],
                                       params=[], partitions={}))
        classes[Mproj]["params"].append((a, b))
        classes[Mproj]["partitions"].setdefault(key, dict(order_from=rec, orbits=orbs))

print("projectively distinct diagonal elements:", len(classes))
summary = []
# dedup orbit partitions across classes
by_part = {}
for mp, c in classes.items():
    for key, p in c["partitions"].items():
        by_part.setdefault(key, dict(orbits=p["orbits"], params=[], mats=[], lin_orders=[], proj_orders=[]))
        by_part[key]["params"] += c["params"]
        by_part[key]["mats"].append(c["matrix"])
        by_part[key]["lin_orders"].append(c["lin_order"])
        by_part[key]["proj_orders"].append(c["proj_order"])
print("distinct line-orbit partitions:", len(by_part))
for i, (key, p) in enumerate(sorted(by_part.items(), key=lambda kv: (min(kv[1]["proj_orders"]), len(kv[1]["orbits"]), kv[1]["params"]))):
    sizes = Counter(map(len, p["orbits"]))
    rec = dict(id=i, n_orbits=len(p["orbits"]), orbit_sizes=dict(sorted(sizes.items())),
               proj_order=p["proj_orders"][0], lin_order=p["lin_orders"][0],
               params=sorted(set(p["params"])), matrices=p["mats"],
               fixed_line_count=sum(1 for o in p["orbits"] if len(o) == 1))
    summary.append(rec)
    print(i, "proj_ord", rec["proj_order"], "lin_ord", rec["lin_order"], "orbits", rec["n_orbits"], rec["orbit_sizes"],
          "params", rec["params"], "mats", rec["matrices"])

# full dump with partitions
out = []
for i, (key, p) in enumerate(sorted(by_part.items(), key=lambda kv: (min(kv[1]["proj_orders"]), len(kv[1]["orbits"]), kv[1]["params"]))):
    out.append(dict(id=i, summary=summary[i], orbits=p["orbits"]))
(HERE / "diagonal_partitions.json").write_text(json.dumps(out) + "\n")
print("wrote diagonal_partitions.json")
