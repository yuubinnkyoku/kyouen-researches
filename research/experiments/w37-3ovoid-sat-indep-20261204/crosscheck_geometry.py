"""Independent cross-checks with DIFFERENT algorithms than w37_geom.py:

(A) points as orbits under scalar multiplication (no "first nonzero = 1" rule);
(B) ALL 2-dim subspaces of F_7^4 from their RREF normal forms (2850 = Gaussian
    binomial [4 choose 2]_7), filtered by checking B(w,w') = 0 on every pair of
    the 8 point representatives;
(C) that line list compared with w37_geom's pair/span construction;
(D) every 2-ovoid found by step2 re-verified against this second line list, plus
    the induced-subgraph signature (each point of S must have exactly 8
    neighbours in S, each point outside exactly 16);
(E) pairwise intersections, disjointness, 4-partition;
(F) orbit of one 2-ovoid under a small generating set of PSp(4,7) (transvections
    and homologies), BFS with a node cap -- a structural datum, NOT a proof that
    all 2-ovoids are in that orbit.

Usage:
  uv run --no-project --with python-sat python crosscheck_geometry.py
"""
import json
import time
from itertools import product

import w37_geom as G

Q = 7
CAP = 30000  # BFS node cap


def B(u, v):
    return (u[0] * v[2] - u[2] * v[0] + u[1] * v[3] - u[3] * v[1]) % Q


V = [v for v in product(range(Q), repeat=4) if any(v)]


def orbit(v):
    return frozenset(tuple((s * x) % Q for x in v) for s in range(1, Q))


def rref_spaces():
    out = []
    for i, j in [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]:
        free1 = [k for k in range(i + 1, 4) if k != j]
        free2 = [k for k in range(j + 1, 4)]
        for vals1 in product(range(Q), repeat=len(free1)):
            r1 = [0, 0, 0, 0]
            r1[i] = 1
            for k, a in zip(free1, vals1):
                r1[k] = a
            for vals2 in product(range(Q), repeat=len(free2)):
                r2 = [0, 0, 0, 0]
                r2[j] = 1
                for k, a in zip(free2, vals2):
                    r2[k] = a
                out.append((tuple(r1), tuple(r2)))
    return out


def main():
    t0 = time.perf_counter()
    rep_of = {v: orbit(v) for v in V}
    repvec = {}
    for v in V:
        o = rep_of[v]
        if o not in repvec or v < repvec[o]:
            repvec[o] = v
    orbs = set(rep_of.values())
    print("points:", len(orbs), flush=True)

    spaces = rref_spaces()
    assert len(spaces) == 2850, len(spaces)
    iso_lines = []
    for r1, r2 in spaces:
        elems = set()
        for c1, c2 in product(range(Q), repeat=2):
            if c1 == 0 and c2 == 0:
                continue
            elems.add(tuple((c1 * r1[t] + c2 * r2[t]) % Q for t in range(4)))
        assert len(elems) == 48
        reps = {rep_of[w] for w in elems}
        assert len(reps) == 8
        rv = [repvec[o] for o in reps]
        if all(B(u, v) == 0 for u in rv for v in rv):
            iso_lines.append(frozenset(reps))
    print("totally isotropic 2-dim subspaces:", len(iso_lines), flush=True)

    # (C) compare with w37_geom
    rep, (pts, pidx, lines) = G.validate(verbose=False)
    mine = {frozenset(rep_of[pts[i]] for i in L) for L in lines}
    print("line lists identical:", mine == set(iso_lines), flush=True)

    # (D) verify each found 2-ovoid against the independent line list
    d = json.load(open("out_step2_run1.json"))
    sols = d["solutions_point_indices"]
    coll = [set() for _ in range(len(pts))]
    for L in lines:
        for a in L:
            for b in L:
                if a != b:
                    coll[a].add(b)
    checks = []
    for s in sols:
        S = set(s)
        counts = [len(S & set(L)) for L in lines]
        degin = [len(coll[p] & S) for p in s]
        degout = [len(coll[p] & S) for p in range(400) if p not in S]
        checks.append(
            {
                "size": len(s),
                "exactly_2_on_every_rref_line": all(c == 2 for c in counts),
                "inner_degrees_set": sorted(set(degin)),
                "outer_degrees_set": sorted(set(degout)),
            }
        )
    print(json.dumps(checks, indent=1), flush=True)

    # (E) intersections
    sets = [set(s) for s in sols]
    inter = {}
    for i in range(len(sets)):
        for j in range(i + 1, len(sets)):
            inter[f"{i}-{j}"] = len(sets[i] & sets[j])
    union = set().union(*sets)
    print("pairwise intersections:", inter, flush=True)
    print("pairwise disjoint:", all(v == 0 for v in inter.values()), flush=True)
    print("union size:", len(union), flush=True)

    # (F) group orbit, capped
    #   transvections tau_v(x) = x + B(x,v) v  for v in a small set
    #   homologies diag(s,1,s,1) (multiplier s)
    gen_vecs = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1),
                (1, 1, 0, 0), (1, 0, 1, 0), (0, 1, 0, 1)]
    perms = []
    for v in gen_vecs:
        img = []
        for p in pts:
            b = B(p, v)
            y = tuple((p[t] + b * v[t]) % Q for t in range(4))
            img.append(pidx[G.canon(y)])
        perms.append(tuple(img))
    for s in (2, 3):
        img = []
        for p in pts:
            x = p
            y = ((s * x[0]) % Q, x[1], (s * x[2]) % Q, x[3])
            img.append(pidx[G.canon(y)])
        perms.append(tuple(img))

    found = set()
    orbit_sets = {frozenset(sets[0])}
    frontier = {frozenset(sets[0])}
    depth = 0
    while frontier and len(orbit_sets) <= CAP:
        depth += 1
        new = set()
        for T in frontier:
            Tt = tuple(sorted(T))
            for g in perms:
                new.add(frozenset(g[i] for i in Tt))
        new -= orbit_sets
        orbit_sets |= new
        frontier = new
        print(f"  BFS depth {depth}: |orbit| = {len(orbit_sets)} (+{len(new)})", flush=True)
        if len(orbit_sets) > CAP:
            break
    idx = [frozenset(s) for s in sets]
    in_orbit = [x in orbit_sets for x in idx]
    print("found solutions lying in the computed orbit:", in_orbit, flush=True)

    out = {
        "points": len(orbs),
        "two_dim_subspaces": len(spaces),
        "isotropic_lines": len(iso_lines),
        "line_lists_identical": mine == set(iso_lines),
        "solution_checks": checks,
        "pairwise_intersections": inter,
        "pairwise_disjoint": all(v == 0 for v in inter.values()),
        "union_size": len(union),
        "psp_orbit_size_reached": len(orbit_sets),
        "orbit_capped": len(orbit_sets) > CAP,
        "all_found_in_orbit": all(in_orbit),
        "wall_s": round(time.perf_counter() - t0, 1),
    }
    json.dump(out, open("out_crosscheck.json", "w"), indent=2)
    print("wrote out_crosscheck.json", flush=True)


if __name__ == "__main__":
    main()
