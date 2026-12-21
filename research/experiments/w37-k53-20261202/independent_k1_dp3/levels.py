"""Exact alpha(H'(q)) plus a value-level (not clique-cover) upper bound.

H'(q): points (t,u) with t in F_q^*, u in F_q^2; (t,u) ~ (s,v) iff
t - s + w(u,v) = 0, w(u,v) = u1 v2 - u2 v1.

Levels: for t in F_q^* let L_t = {(t,u)} (a transversal: one point per fibre).
Every independent set S splits as  S = union_t S_t with S_t = S cap L_t, and
f(A) := alpha(H'[union_{t in A} L_t]) is exact for the subsets A that were
computed.  For any fractional cover (lambda_A >= 0) of the level set
(sum_{A ni t} lambda_A >= 1 for every t) we get the valid bound

        alpha(H') <= sum_A lambda_A f(A).

That is a covering/counting argument over the six levels; it uses no clique
cover of H' (no colouring of the 294-vertex graph, no LP over its edges).
With all C(6,3) = 20 triples at equal weight 1/10 the bound is
(1/10) sum_{|A|=3} f(A).

Usage:  python levels.py [maxsize] [timelimit_per_subproblem]
"""
from __future__ import annotations
import itertools, json, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from model import level_points, edges, board_vec, board_points, board_lines  # noqa: E402

Q = 7


def graph(q, full=False, keep_levels=None):
    """returns (points, adjacency bitsets as python sets, index map)"""
    pts = level_points(q, full)
    if keep_levels is not None:
        keep = set(keep_levels)
        idx = [i for i, (t, a, b) in enumerate(pts) if t in keep]
        pts = [pts[i] for i in idx]
    E = edges(pts, q)
    A = [set() for _ in pts]
    for i, j in E:
        A[i].add(j); A[j].add(i)
    return pts, A, E


def write_graph(path, A):
    n = len(A)
    E = [(i, j) for i in range(n) for j in A[i] if i < j]
    with open(path, "w") as f:
        f.write(f"{n} {len(E)}\n")
        for i, j in E:
            f.write(f"{i} {j}\n")
    return n, len(E)


def run_mis(A, tag, tlim, keep_dir=None):
    path = (keep_dir or HERE) / f"g_{tag}.txt"
    n, m = write_graph(path, A)
    cmd = [str(HERE / "mis.exe"), str(path)] + ([str(tlim)] if tlim else [])
    out = subprocess.run(cmd, capture_output=True, text=True).stdout.strip()
    info = dict(arg.split("=") for arg in out.split())
    wit = [int(x) for x in (Path(str(path) + ".witness")).read_text().split()]
    if not keep_dir:
        path.unlink(missing_ok=True)
        Path(str(path) + ".witness").unlink(missing_ok=True)
    info["n"] = int(info["n"]); info["alpha"] = int(info["alpha"])
    info["nodes"] = int(info["nodes"])
    assert len(wit) == info["alpha"], (len(wit), info)
    assert all(j not in A[i] for i in wit for j in wit if i != j)
    return info, wit


def orbits(subsets):
    """orbits of subsets of F_7^* under multiplication by a unit"""
    seen, out = set(), []
    for A in subsets:
        key = tuple(sorted(A))
        if key in seen:
            continue
        orb = {tuple(sorted(((x * s) % Q) for x in A)) for s in range(1, Q)}
        seen |= orb
        out.append((key, sorted(orb)))
    return out


def main():
    maxsize = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    tlim = float(sys.argv[2]) if len(sys.argv) > 2 else 60.0
    log = {}

    # ---------------- calibration: exact alpha(H'(3)) and alpha(H'(5)) ------
    for q, want in ((3, 5), (5, 16)):
        pts, A, _ = graph(q)
        info, wit = run_mis(A, f"cal_q{q}", 0)
        log[f"cal_q{q}"] = dict(points=len(pts), alpha=info["alpha"], want=want,
                                ok=info["alpha"] == want, nodes=info["nodes"],
                                time=info["time"])
        print("CAL", q, json.dumps(log[f"cal_q{q}"]), flush=True)

    # ---------------- full H'(7) --------------------------------------------
    pts, A, E = graph(Q)
    info, wit = run_mis(A, "full_q7", 0)
    log["full_q7"] = dict(points=len(pts), alpha=info["alpha"], nodes=info["nodes"],
                          time=info["time"], status=info["status"])
    print("FULL", json.dumps(log["full_q7"]), flush=True)
    with open(HERE / "witness_q7_prime.txt", "w") as f:
        for i in wit:
            f.write("(%d,%d,%d)\n" % pts[i])
    json.dump({"alpha": info["alpha"], "nodes": info["nodes"], "points": pts,
               "witness_idx": wit}, open(HERE / "full_q7.json", "w"), indent=1)

    # ---------------- subset maxima f(A) -----------------------------------
    subs = [A_ for k in range(1, maxsize + 1) for A_ in itertools.combinations(range(1, Q), k)]
    fvals, detail = {}, {}
    t_start = time.time()
    for rep, orb in orbits(subs):
        p, AA, _ = graph(Q, keep_levels=rep)
        info, w = run_mis(AA, f"lev_{'-'.join(map(str, rep))}", tlim)
        fvals[rep] = info["alpha"]
        detail[rep] = dict(alpha=info["alpha"], nodes=info["nodes"], time=info["time"],
                           status=info["status"], orbit=orb, points=len(p))
        print("F", rep, json.dumps(detail[rep]), f"total={time.time()-t_start:.1f}s", flush=True)
        if info["status"] != "EXACT":
            print("WARNING: incomplete subproblem", rep, flush=True)

    # ---------------- fractional cover LP ----------------------------------
    from scipy.optimize import linprog
    keys = list(fvals)
    levels = list(range(1, Q))
    c = [fvals[k] for k in keys]
    Aub, bub = [], []
    for t in levels:                      # -sum_{A ni t} lambda_A <= -1
        Aub.append([-1.0 if t in k else 0.0 for k in keys])
        bub.append(-1.0)
    res = linprog(c, A_ub=Aub, b_ub=bub, bounds=[(0, None)] * len(keys), method="highs")
    lam = {k: round(v, 6) for k, v in zip(keys, res.x) if v > 1e-9}
    bound = float(res.fun)
    log["cover_lp"] = dict(maxsize=maxsize, bound=round(bound, 6), lambdas=lam,
                           fvals={str(k): v for k, v in fvals.items()}, detail=detail)
    print("COVER_LP bound = %.6f  lambdas=%s" % (bound, lam), flush=True)
    # equal-weight all-triples variant
    tri = [k for k in keys if len(k) == 3]
    if len(tri) == 20:
        tot = sum(fvals[k] for k in tri)
        log["triple_uniform"] = dict(sum=tot, bound=round(tot / 10.0, 6))
        print("TRIPLE_UNIFORM sum=%d bound=%.3f" % (tot, tot / 10.0), flush=True)
    json.dump(log, open(HERE / f"levels_out_{maxsize}.json", "w"), indent=1)


if __name__ == "__main__":
    main()
