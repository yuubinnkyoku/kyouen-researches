"""Run the double-pencil analysis on several generalized quadrangles."""
import itertools
import json
import sys
import time

import numpy as np

from gq import build_Q4q, build_H3q2, build_doily, build_W3q


def graph_components(nodes, edges):
    """connected components of the bipartite (U,W) collinearity graph."""
    adj = {u: set() for u in nodes}
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    seen = set()
    comps = []
    for v in nodes:
        if v in seen:
            continue
        stack = [v]
        seen.add(v)
        comp = []
        while stack:
            w = stack.pop()
            comp.append(w)
            for z in adj[w]:
                if z not in seen:
                    seen.add(z)
                    stack.append(z)
        comps.append(comp)
    return comps, adj


def analyse_double(gq, x, y, verbose=True):
    s, t = gq.s, gq.t
    res = {}
    L = None
    for j in gq.lines_at[x]:
        if y in gq.lines[j]:
            L = gq.lines[j]
    assert L is not None, "x,y not collinear"
    px, py = gq.perp(x), gq.perp(y)
    D = frozenset(px | py)
    res["q"] = s
    res["line"] = sorted(L)
    res["perp_size"] = len(px)
    res["inter_size"] = len(px & py)
    res["inter_is_line"] = (frozenset(px & py) == frozenset(L))
    res["D_size"] = len(D)
    res["D_formula_2q2_q_1"] = 2 * s * s + s + 1
    U = frozenset(px - L)
    W = frozenset(py - L)
    res["U_size"] = len(U)
    res["W_size"] = len(W)

    # forced points on the base line
    forced = []
    nonforced = []
    for z in sorted(L - {x, y}):
        ok = True
        for j in gq.lines_at[z]:
            M = gq.lines[j]
            if M == L:
                continue
            if len([p for p in M if p in D]) > 1:
                ok = False
                break
        (forced if ok else nonforced).append(z)
    res["base_line_points_forced"] = len(forced)
    res["base_line_points_not_forced"] = len(nonforced)
    res["expected_forced_q_minus_1"] = s - 1

    # U-W collinearity graph
    edges = []
    for a in U:
        per = gq.perp(a)
        for b in per:
            if b in W:
                edges.append((a, b))
    degU = {}
    degW = {}
    for a, b in edges:
        degU[a] = degU.get(a, 0) + 1
        degW[b] = degW.get(b, 0) + 1
    res["UW_edges"] = len(edges)
    res["UW_degU_set"] = sorted(set(degU.values()))
    res["UW_degW_set"] = sorted(set(degW.values()))
    res["UW_regular"] = (len(degU) == len(U) and len(degW) == len(W)
                         and len(set(degU.values())) == 1
                         and len(set(degW.values())) == 1
                         and set(degU.values()) == set(degW.values()))
    comps, adj = graph_components(list(U) + list(W), edges)
    sizes = sorted(len(c) for c in comps)
    res["UW_n_components"] = len(comps)
    res["UW_component_sizes"] = sizes
    res["UW_expected_q_components_of_2q"] = (s, 2 * s)
    # is each component complete bipartite with both sides of size s?
    kb = []
    for c in comps:
        cu = [v for v in c if v in U]
        cw = [v for v in c if v in W]
        e = sum(1 for a, b in edges if a in set(cu) and b in set(cw))
        kb.append((len(cu), len(cw), e, e == len(cu) * len(cw)))
    res["UW_components_as_Kab"] = kb
    res["UW_all_components_Kqq"] = all(nu == s and nw == s and full
                                       for (nu, nw, e, full) in kb)
    res["UW_is_disjoint_union_of_Kqq"] = bool(
        res["UW_all_components_Kqq"] and len(comps) == s)
    # matching existence (Hall) -> is there a perfect matching?
    res["UW_perfect_matching_exists"] = res["UW_regular"] and len(U) == len(W)
    cdeg = sorted(len(c) for c in comps)
    res["component_sizes"] = cdeg
    return res, D, px, U, W


def block_all_pairs(gq, time_limit=60, max_pairs=None, seed=0):
    pairs = []
    for L in gq.lines:
        for x, y in itertools.combinations(sorted(L), 2):
            pairs.append((x, y))
    pairs.sort()
    rng = np.random.default_rng(seed)
    if max_pairs is not None and len(pairs) > max_pairs:
        sel = rng.choice(len(pairs), size=max_pairs, replace=False)
        pairs = [pairs[i] for i in sorted(sel)]
    vals = []
    t0 = time.time()
    for (x, y) in pairs:
        D = gq.double_perp(x, y)
        r = gq.blocking_number(candidate=D, time_limit=time_limit)
        vals.append({"pair": [list(x), list(y)], "D_size": len(D),
                     "tau_D": r.get("tau"), "status": r.get("status")})
    return vals, time.time() - t0


def full_report(gq, do_all_pairs=False, max_pairs=None, global_time=120,
                tag=""):
    out = {"name": gq.name, "s": gq.s, "t": gq.t}
    out["verify"] = gq.verify()
    print(f"[{gq.name}] verify: {out['verify']}", flush=True)
    x = gq.points[0]
    # pick a collinear y
    y = None
    for j in gq.lines_at[x]:
        for p in sorted(gq.lines[j]):
            if p != x:
                y = p
                break
        if y is not None:
            break
    res, D, px, U, W = analyse_double(gq, x, y)
    out["double"] = res
    print(f"[{gq.name}] double-pencil summary: {json.dumps({k: v for k, v in res.items() if k != 'line'}, default=str)[:900]}", flush=True)

    # blocking numbers
    r_perp = gq.blocking_number(candidate=px, time_limit=60)
    out["tau_perp_x"] = {k: v for k, v in r_perp.items() if k != "solution"}
    out["tau_perp_x_sol"] = r_perp.get("solution")
    r_D = gq.blocking_number(candidate=D, time_limit=120)
    out["tau_D"] = {k: v for k, v in r_D.items() if k != "solution"}
    print(f"[{gq.name}] tau(perp(x))={r_perp.get('tau')}  tau(D)={r_D.get('tau')}  status={r_D.get('status')}", flush=True)

    # global
    t0 = time.time()
    r_glob = gq.blocking_number(candidate=None, time_limit=global_time)
    out["tau_global"] = {k: v for k, v in r_glob.items() if k != "solution"}
    out["tau_global"]["wall"] = time.time() - t0
    out["tau_global_sol"] = r_glob.get("solution")
    print(f"[{gq.name}] tau(global)={r_glob.get('tau')} bound={r_glob.get('dual_bound')} gap={r_glob.get('gap')} wall={time.time()-t0:.1f}s", flush=True)

    if do_all_pairs:
        vals, wall = block_all_pairs(gq, max_pairs=max_pairs)
        dist = {}
        for v in vals:
            dist[v["tau_D"]] = dist.get(v["tau_D"], 0) + 1
        out["all_pairs"] = {"n_pairs": len(vals), "tau_D_distribution": dist,
                            "wall": wall}
        out["all_pairs_samples"] = vals[:8]
        print(f"[{gq.name}] all collinear pairs: n={len(vals)} tau_D dist={dist} wall={wall:.1f}s", flush=True)
    return out


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "Q4_3"
    results = {}
    if which == "Q4_3":
        gq = build_Q4q(3)
        results = full_report(gq, do_all_pairs=True, global_time=60)
    elif which == "Q4_5":
        gq = build_Q4q(5)
        results = full_report(gq, do_all_pairs=True, max_pairs=200,
                              global_time=180)
    elif which == "H34":
        gq = build_H3q2(2)
        results = full_report(gq, do_all_pairs=True, max_pairs=200,
                              global_time=180)
    elif which == "H39":
        gq = build_H3q2(3)
        results = full_report(gq, do_all_pairs=False, global_time=300)
    elif which == "doily":
        gq = build_doily()
        results = full_report(gq, do_all_pairs=True, global_time=60)
    elif which == "GQ24":
        gq = build_H3q2(2).dual()          # GQ(2,4): 27 points, 45 lines
        results = full_report(gq, do_all_pairs=True, global_time=120)
    elif which == "W3_3":
        gq = build_W3q(3)
        results = full_report(gq, do_all_pairs=True, global_time=60)
    elif which == "W3_5":
        gq = build_W3q(5)
        results = full_report(gq, do_all_pairs=True, max_pairs=100,
                              global_time=180)
    else:
        raise SystemExit(f"unknown target {which}")
    with open(f"out_{which}.json", "w") as f:
        json.dump(results, f, indent=1, default=str)
    print("WROTE", f"out_{which}.json")


if __name__ == "__main__":
    main()
