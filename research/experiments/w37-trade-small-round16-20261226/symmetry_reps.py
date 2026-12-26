#!/usr/bin/env python3
"""Exact symplectic symmetry reduction used to normalise a=16 nonpartial trades.

For a=16, n2>=1, choose a double point p and order its two A-lines (a1,a2).
Its two R-lines form an unordered pair {r1,r2}.  Thus the local configuration
is (p, a1, a2, {r1,r2}); there are 400*8*7*C(6,2)=336000 such configurations
in W(3,7).

We generate an explicit subgroup H=<8 symplectic transvections> from a fixed
seed, verify each generator is an automorphism of the tracked incidence
geometry, and compute H-orbits by BFS.  The output records:
  * point/line/flag/ordered-A-pair transitivity (orbit sizes 400,400,3200,22400);
  * the five H-orbits on the 336000 local configurations, each size 67200,
    with five unordered R-pair reps in the fibre (p=0,a1=line0,a2=line1):
      {2,3}, {2,4}, {2,6}, {2,7}, {4,6}.
Any trade can therefore be mapped by an incidence automorphism into exactly
one of these five normalised cases (with possibly different n2).  This is a
finite exhaustive symmetry argument, checked in output/symmetry_orbits.json.
"""
from __future__ import annotations
import itertools
import json
import random
import sys
import time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import get_geom, ROOT  # noqa: E402
import quotient as Q  # noqa: E402

OUT = HERE / "output"


def main():
    OUT.mkdir(exist_ok=True)
    pts, lines, through, _ = get_geom()
    pidx = {p: i for i, p in enumerate(pts)}
    lindex = {frozenset(L): i for i, L in enumerate(lines)}
    J = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [6, 0, 0, 0], [0, 6, 0, 0]], dtype=int)
    rng = random.Random(20261226)
    gens = []
    mats = []
    for _ in range(8):
        while True:
            v = tuple(rng.randrange(7) for _ in range(4))
            if any(v):
                break
        t = rng.randrange(1, 7)
        jv = [v[2], v[3], (-v[0]) % 7, (-v[1]) % 7]
        M = np.eye(4, dtype=int)
        for i in range(4):
            for j in range(4):
                M[i, j] = (M[i, j] + t * v[i] * jv[j]) % 7
        assert np.all((M.T @ J @ M) % 7 == J)
        flat = M.reshape(-1).tolist()
        pp = [pidx[Q.canon(Q.apply(flat, x, 7), 7)] for x in pts]
        lp = []
        for L in lines:
            img = frozenset(pp[i] for i in L)
            assert len(img) == 8 and img in lindex, "not an automorphism of tracked lines"
            lp.append(lindex[img])
        assert len(set(lp)) == 400
        gens.append((np.array(pp, dtype=np.int16), np.array(lp, dtype=np.int16)))
        mats.append(dict(v=list(v), t=t, matrix=M.tolist()))
    # Verify preservation of point-line incidence directly.
    for pp, lp in gens:
        for l in range(400):
            for p in range(400):
                if l in through[p]:
                    assert int(pp[p]) in lines[int(lp[l])]

    def orbit(seed, apply):
        seen = {seed}
        front = [seed]
        while front:
            new = []
            for x in front:
                for g in gens:
                    y = apply(g, x)
                    if y not in seen:
                        seen.add(y)
                        new.append(y)
            front = new
        return seen

    t0 = time.time()
    o_pts = orbit(0, lambda g, x: int(g[0][x]))
    o_lines = orbit(0, lambda g, x: int(g[1][x]))
    o_flags = orbit((0, 0), lambda g, x: (int(g[0][x[0]]), int(g[1][x[1]])))
    l2 = through[0][1]
    assert l2 != 0
    o_triples = orbit(
        (0, 0, l2),
        lambda g, x: (int(g[0][x[0]]), int(g[1][x[1]]), int(g[1][x[2]])),
    )

    def app(g, x):
        p, a1, a2, r1, r2 = x
        rr = sorted((int(g[1][r1]), int(g[1][r2])))
        return (int(g[0][p]), int(g[1][a1]), int(g[1][a2]), rr[0], rr[1])

    fiber_pairs = [list(q) for q in itertools.combinations(through[0][2:], 2)]
    remaining = [tuple(q) for q in fiber_pairs]
    reps = []
    all_orbit_sizes = []
    while remaining:
        pair = remaining[0]
        seed = (0, 0, l2, pair[0], pair[1])
        O = orbit(seed, app)
        covered = [list(q) for q in fiber_pairs if (0, 0, l2, q[0], q[1]) in O]
        reps.append(dict(Rpair=list(pair), covered_fiber_pairs=covered, orbit_size=len(O)))
        all_orbit_sizes.append(len(O))
        remaining = [q for q in remaining if list(q) not in covered]
        print("orbit rep", pair, "size", len(O), "covers", covered, flush=True)
    assert len(o_pts) == 400 and len(o_lines) == 400
    assert len(o_flags) == 3200 and len(o_triples) == 22400
    assert all_orbit_sizes == [67200] * 5 and len(reps) == 5
    assert sorted(sum([r["covered_fiber_pairs"] for r in reps], [])) == sorted(fiber_pairs)
    out = dict(
        seed=20261226,
        generators=mats,
        orbit_sizes=dict(points=len(o_pts), lines=len(o_lines), flags=len(o_flags),
                         ordered_A_pair=len(o_triples), local_config=sum(all_orbit_sizes)),
        expected_local_configs=400 * 8 * 7 * 15,
        reps=reps,
        wall_s=round(time.time() - t0, 3),
    )
    (OUT / "symmetry_orbits.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: out[k] for k in ("orbit_sizes", "expected_local_configs", "reps", "wall_s")}, indent=1))


if __name__ == "__main__":
    main()
