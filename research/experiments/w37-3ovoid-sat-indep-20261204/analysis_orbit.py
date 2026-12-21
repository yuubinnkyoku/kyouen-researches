"""Structure analysis of the 2-ovoids found in step2.

Only genuine collineations are used here: the symplectic transvections
    tau_v(x) = x + B(x,v) v,
which satisfy B(tau_v x, tau_v y) = B(x,y) exactly (verified numerically below)
and therefore map lines (totally isotropic 2-spaces) to lines.  An earlier draft
of the cross-check also used "homologies" diag(s,1,s,1); those do NOT preserve B
and are deliberately absent here.

Outputs:
  - orbit of solution 0 under <tau_v> (BFS, capped), a rigorous LOWER bound on
    the number of distinct 2-ovoids (each orbit element is a 2-ovoid);
  - whether each of the 9 SAT solutions lies in that orbit;
  - isomorphism invariants of the induced subgraph on each solution
    (triangle count, common-neighbour multiset) to see whether the 9 can be in
    one orbit.

Usage:
  uv run --no-project --with python-sat python analysis_orbit.py
"""
import json
import random
import time

import w37_geom as G

Q = 7
CAP = 20000


def B(u, v):
    return (u[0] * v[2] - u[2] * v[0] + u[1] * v[3] - u[3] * v[1]) % Q


def main():
    t0 = time.perf_counter()
    rep, (pts, pidx, lines) = G.validate(verbose=False)
    n = len(pts)

    gen_vecs = []
    for i in range(4):
        e = [0, 0, 0, 0]
        e[i] = 1
        gen_vecs.append(tuple(e))
    for i in range(4):
        for j in range(i + 1, 4):
            for s in (1, -1):
                e = [0, 0, 0, 0]
                e[i] = 1
                e[j] = s % Q
                gen_vecs.append(tuple(e))
    gen_vecs = sorted(set(gen_vecs))
    print("generators:", len(gen_vecs), gen_vecs, flush=True)

    # tau_v preserves B exactly?
    random.seed(0)
    sample = random.sample(pts, 120)
    bad = 0
    for v in gen_vecs:
        for x in sample:
            for y in sample:
                tx = tuple((x[t] + B(x, v) * v[t]) % Q for t in range(4))
                ty = tuple((y[t] + B(y, v) * v[t]) % Q for t in range(4))
                if B(tx, ty) != B(x, y):
                    bad += 1
    print("B-preservation failures on 120x120 sample x gens:", bad, flush=True)
    assert bad == 0

    perms = []
    for v in gen_vecs:
        img = []
        for p in pts:
            b = B(p, v)
            y = tuple((p[t] + b * v[t]) % Q for t in range(4))
            img.append(pidx[G.canon(y)])
        perms.append(tuple(img))

    d = json.load(open("out_step2_run1.json"))
    sols = [frozenset(s) for s in d["solutions_point_indices"]]

    # BFS from solution 0
    orbit = {sols[0]}
    frontier = {sols[0]}
    depth = 0
    while frontier and len(orbit) <= CAP:
        depth += 1
        new = set()
        for T in frontier:
            Tt = tuple(sorted(T))
            for g in perms:
                new.add(frozenset(g[i] for i in Tt))
        new -= orbit
        orbit |= new
        frontier = new
        print(f"  depth {depth}: |orbit| = {len(orbit)} (+{len(new)})", flush=True)
        if len(orbit) > CAP:
            break

    # spot-check that orbit members are genuine 2-ovoids (independent line list)
    import itertools

    sample_sets = random.sample(sorted(orbit, key=lambda s: sorted(s)), min(25, len(orbit)))
    ok = []
    for S in sample_sets:
        ok.append(all(len(S & set(L)) == 2 for L in lines))
    print("orbit members are 2-ovoids on 25-sample:", all(ok), flush=True)

    in_orbit = [s in orbit for s in sols]
    print("SAT solutions in orbit of solution 0:", in_orbit, flush=True)

    # isomorphism invariants of the induced subgraph
    coll = [set() for _ in range(n)]
    for L in lines:
        for a in L:
            for b in L:
                if a != b:
                    coll[a].add(b)
    inv = []
    for S in sols:
        adj = {p: (coll[p] & S) for p in S}
        tri = 0
        common = {}
        for p in S:
            for q in adj[p]:
                if p < q:
                    c = len(adj[p] & adj[q])
                    common[c] = common.get(c, 0) + 1
        for p in S:
            for q in adj[p]:
                if p < q:
                    tri += len(adj[p] & adj[q])
        inv.append(
            {
                "triangles_x3": tri,
                "edges": sum(len(a) for a in adj.values()) // 2,
                "common_neighbour_histogram": {str(k): v for k, v in sorted(common.items())},
            }
        )
    print("invariants:", json.dumps(inv, indent=1), flush=True)

    out = {
        "generators": gen_vecs,
        "orbit_size_reached": len(orbit),
        "orbit_capped": len(orbit) > CAP,
        "orbit_is_lower_bound_on_num_2ovoids": len(orbit),
        "all_orbit_members_sampled_are_2ovoids": all(ok),
        "sat_solutions_in_orbit0": in_orbit,
        "num_sat_solutions": len(sols),
        "invariants": inv,
        "wall_s": round(time.perf_counter() - t0, 1),
    }
    json.dump(out, open("out_orbit.json", "w"), indent=2)
    print("wrote out_orbit.json", flush=True)


if __name__ == "__main__":
    main()
