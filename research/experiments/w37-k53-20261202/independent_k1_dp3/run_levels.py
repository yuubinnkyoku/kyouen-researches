"""Parallel exact maxima f(A) over value-level subsets + fractional cover bound.

f(A) = alpha( H'[ union_{t in A} L_t ] )  where L_t = {(t,u) : u in F_q^2}.

Bound (valid, not a clique cover of H'):
        alpha(H') <= min { sum_A lambda_A f(A) : lambda >= 0,
                           sum_{A ni t} lambda_A >= 1 for all levels t }.

Usage: python run_levels.py [maxsize] [tlim]
"""
from __future__ import annotations
import itertools, json, subprocess, sys, time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from levels import graph, write_graph, run_mis, orbits  # noqa: E402

Q = 7


def main():
    maxsize = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    tlim = float(sys.argv[2]) if len(sys.argv) > 2 else 120.0
    subs = [A_ for k in range(1, maxsize + 1) for A_ in itertools.combinations(range(1, Q), k)]
    reps = orbits(subs)
    print(f"{len(subs)} subsets, {len(reps)} orbits", flush=True)
    jobs = []
    for rep, orb in reps:
        pts, A, _ = graph(Q, keep_levels=rep)
        tag = "lev_" + "-".join(map(str, rep))
        path = HERE / f"g_{tag}.txt"
        write_graph(path, A)
        jobs.append((rep, orb, tag, path, len(pts)))

    res = {}

    def work(j):
        rep, orb, tag, path, npts = j
        t0 = time.time()
        out = subprocess.run([str(HERE / "mis.exe"), str(path), str(tlim)],
                             capture_output=True, text=True).stdout.strip()
        info = dict(a.split("=") for a in out.split())
        dt = time.time() - t0
        return rep, orb, npts, int(info["alpha"]), int(info["nodes"]), info["status"], round(dt, 1)

    with ThreadPoolExecutor(max_workers=6) as ex:
        for r in ex.map(work, jobs):
            rep, orb, npts, alpha, nodes, status, dt = r
            res[rep] = dict(alpha=alpha, nodes=nodes, status=status, time=dt,
                            points=npts, orbit=orb)
            print("F", rep, "n=%d alpha=%d nodes=%d %s %.1fs orbit=%d" %
                  (npts, alpha, nodes, status, dt, len(orb)), flush=True)

    from scipy.optimize import linprog
    keys = list(res)
    c = [res[k]["alpha"] for k in keys]
    Aub = [[-1.0 if t in k else 0.0 for k in keys] for t in range(1, Q)]
    bub = [-1.0] * (Q - 1)
    lp = linprog(c, A_ub=Aub, b_ub=bub, bounds=[(0, None)] * len(keys), method="highs")
    lam = {str(k): round(v, 6) for k, v in zip(keys, lp.x) if v > 1e-9}
    out = dict(maxsize=maxsize, tlim=tlim, fvals={str(k): v for k, v in res.items()},
               cover_lp_bound=round(float(lp.fun), 6), lambdas=lam)
    for k in (3, 4):
        grp = [kk for kk in keys if len(kk) == k]
        if len(grp) == len(list(itertools.combinations(range(1, Q), k))):
            cnt = len(grp)
            # each level lies in C(5,k-1) of the C(6,k) groups
            per = len(list(itertools.combinations(range(1, Q - 1), k - 1)))
            tot = sum(res[g]["alpha"] for g in grp)
            out[f"uniform_{k}"] = dict(sum=tot, groups=cnt, per_level=per,
                                       bound=round(tot / per, 6))
            print("UNIFORM-%d sum=%d bound=%.3f" % (k, tot, tot / per), flush=True)
    print("COVER_LP bound =", out["cover_lp_bound"], flush=True)
    Path(HERE / f"levels_out_{maxsize}.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
