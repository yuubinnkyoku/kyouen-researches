#!/usr/bin/env python3
"""Find point-semiregular order4 elements t in Sp(4,7) and save line orbit data."""
import json, random, sys, time
from collections import Counter
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "output"
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
sys.path.insert(0, str(ROOT / "research/experiments/w37-other-sym-round14-20261226"))
import symlib
geo = symlib.Geo()
J = symlib.J

def rand_transvection(rng):
    while True:
        v = [rng.randrange(7) for _ in range(4)]
        if any(v): break
    tt = rng.randrange(1, 7)
    jv = [v[2], v[3], (-v[0]) % 7, (-v[1]) % 7]
    M = np.eye(4, dtype=int)
    for i in range(4):
        for j in range(4):
            M[i, j] = (M[i, j] + tt * v[i] * jv[j]) % 7
    assert np.all((M.T @ J @ M) % 7 == J)
    return M

found = []
seed = 5000
while len(found) < 8 and seed < 200000:
    r = random.Random(seed)
    M = np.eye(4, dtype=int)
    for _ in range(r.randrange(3, 16)):
        M = (M @ rand_transvection(r)) % 7
    try:
        k, sc = symlib.matrix_order_projectively(M)
    except ValueError:
        seed += 1; continue
    if k != 4:
        seed += 1; continue
    perm, pmap = symlib.apply_matrix(geo, M)
    porbs = symlib.orbit_partition(pmap)
    if all(len(o) == 4 for o in porbs):
        lorbs = symlib.orbit_partition(perm)
        lt = Counter(len(o) for o in lorbs)
        rec = dict(seed=seed, M=M.tolist(), proj_order=4, scalar=sc,
                   point_orbits=[len(o) for o in porbs], line_cycle_type=dict(sorted(lt.items())),
                   line_orbits=lorbs)
        found.append(rec)
        print("order4 seed", seed, "line type", dict(sorted(lt.items())), flush=True)
    seed += 1
OUT.joinpath("order4_elements.json").write_text(json.dumps(found, indent=1) + "\n")
print("saved", len(found), flush=True)
