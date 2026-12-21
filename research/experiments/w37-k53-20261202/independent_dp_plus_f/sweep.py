"""Sweep: exact min blocking set inside D u Z for |Z| = f, random + structured Z.

usage: python sweep.py --q 7 --fmin 7 --fmax 10 --n 5000 --nforced 200 --seed 11 --tag A
writes results/q<q>_<tag>.json
"""
import argparse
import itertools
import json
import random
import time
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix

import dpz
from dpz import Board, load_board, build_board, double_plane, adj_of, is_blocking

HERE = Path(__file__).resolve().parent
RES = HERE / "results"
RES.mkdir(exist_ok=True)
Q7 = HERE.parents[1] / "tau-q7-and-w35-census-20261202" / "w37_board.txt"
Q5 = HERE.parents[1] / "w35-close-k1-tau-20261201" / "independent_tau" / "board.txt"


def get_board(q):
    if q == 7:
        return load_board(Q7)
    if q == 5:
        return load_board(Q5)
    return build_board(q)


def make_min(B, U):
    """Return (value, C) for min blocking set inside U."""
    return B.min_blocking(U)


def forced_min(B, U, Z, timelimit=60.0):
    """min |C|, C subset U, hitting all lines, and |C n Z| = |Z| (all of Z used)."""
    pos = np.full(B.npnt, -1, dtype=np.int64)
    Usort = np.array(sorted(U), dtype=np.int64)
    pos[Usort] = np.arange(len(Usort))
    rows, cols = [], []
    for li, L in enumerate(B.line_pts):
        m = pos[L] >= 0
        if not m.any():
            return None, None
        rows.append(np.full(int(m.sum()), li, dtype=np.int64))
        cols.append(pos[L[m]])
    rows = np.concatenate(rows)
    cols = np.concatenate(cols)
    A = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(B.nl, len(Usort)))
    zr = np.isin(Usort, np.array(sorted(Z), dtype=np.int64)).astype(float)
    A2 = csr_matrix(np.vstack([A.toarray(), zr[None, :]]))
    lo = np.concatenate([np.ones(B.nl), [len(Z)]])
    hi = np.concatenate([np.full(B.nl, np.inf), [len(Z)]])
    res = milp(c=np.ones(len(Usort)), constraints=LinearConstraint(A2, lo, hi),
               integrality=np.ones(len(Usort)), bounds=Bounds(0, 1),
               options={"time_limit": timelimit, "mip_rel_gap": 0.0})
    if res.fun is None or res.x is None or res.status != 0:
        return None, None
    x = np.round(res.x).astype(int)
    return int(round(res.fun)), set(Usort[x == 1].tolist())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, required=True)
    ap.add_argument("--fmin", type=int, required=True)
    ap.add_argument("--fmax", type=int, required=True)
    ap.add_argument("--n", type=int, default=5000)
    ap.add_argument("--nforced", type=int, default=200)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--tag", default="A")
    a = ap.parse_args()

    npnt, lines = get_board(a.q)
    B = Board(npnt, lines)
    D, x, y = double_plane(npnt, lines)
    adj = adj_of(npnt, lines)
    outside = [p for p in range(npnt) if p not in D]
    out_arr = np.array(outside)
    out_set = set(outside)
    rng = random.Random(a.seed)
    q = a.q
    # per-line: how many points of the line are outside D
    line_out = [np.array([p for p in L if p in out_set], dtype=np.int64) for L in lines]
    line_in = [np.array([p for p in L if p in D], dtype=np.int64) for L in lines]
    disjoint_from_D = [li for li in range(len(lines)) if len(line_out[li]) == len(lines[li])]
    print(f"q={q} |D|={len(D)} |outside|={len(outside)} lines disjoint from D: {len(disjoint_from_D)}", flush=True)

    out = {}
    for f in range(a.fmin, a.fmax + 1):
        if f > len(outside):
            break
        t0 = time.time()
        vals = []
        best = None            # (value, Z)
        worst = None
        infeas = 0
        fvals = []
        fbest = None
        for it in range(a.n):
            Z = rng.sample(outside, f)
            Zs = set(Z)
            v, C = B.min_blocking(D | Zs)
            if v is None:
                infeas += 1
                continue
            vals.append(v)
            if best is None or v < best[0]:
                best = (v, sorted(Z), sorted(C))
            if worst is None or v > worst[0]:
                worst = (v, sorted(Z))
            if it < a.nforced:
                fv, fC = forced_min(B, D | Zs, Zs)
                if fv is not None:
                    fvals.append(fv)
                    if fbest is None or fv < fbest[0]:
                        fbest = (fv, sorted(Z), sorted(fC))
        # structured families
        st = {}
        for L in lines:
            k = [p for p in L if p in out_set]
            if len(k) >= f:
                cand = ("line", sorted(rng.sample(k, f)))
                break
        else:
            cand = None
        fam = {}
        if cand:
            fam[cand[0]] = cand[1]
        # pencil of an outside point
        z0 = rng.choice(outside)
        pen = {p for L in lines if z0 in L for p in L} - {z0}
        pen = sorted(pen & out_set)
        if len(pen) >= f - 1:
            fam["pencil_of_outside_point"] = sorted([z0] + rng.sample(pen, f - 1))
        # partial ovoid (pairwise non-collinear)
        cap, used = [], set()
        order = outside[:]
        rng.shuffle(order)
        for p in order:
            ls = {li for li in range(len(lines)) if p in lines[li]}
            if ls & used:
                continue
            cap.append(p)
            used |= ls
            if len(cap) == f:
                break
        if len(cap) == f:
            fam["partial_ovoid"] = sorted(cap)
        # cap of a single plane perp(z) minus D
        z1 = rng.choice(outside)
        pl = sorted((({z1} | adj[z1]) & out_set))
        if len(pl) >= f:
            fam["plane_perp_z_trim"] = sorted(rng.sample(pl, f))
        for name, Z in fam.items():
            v, C = B.min_blocking(D | set(Z))
            st[name] = {"value": v,
                        "blocks": bool(C is not None and is_blocking(C, lines)),
                        "Z": Z,
                        "C": sorted(C) if C else None}
        c = Counter(vals)
        out[str(f)] = {
            "f": f,
            "samples": a.n,
            "infeasible_disjoint_line": infeas,
            "count": len(vals),
            "min": min(vals) if vals else None,
            "max": max(vals) if vals else None,
            "mean": round(float(np.mean(vals)), 4) if vals else None,
            "dist": {str(k): v for k, v in sorted(c.items())},
            "best_Z": best,
            "worst_Z": worst,
            "forced_samples": len(fvals),
            "forced_min": min(fvals) if fvals else None,
            "forced_max": max(fvals) if fvals else None,
            "forced_mean": round(float(np.mean(fvals)), 4) if fvals else None,
            "forced_dist": {str(k): v for k, v in sorted(Counter(fvals).items())},
            "forced_best": fbest,
            "structured": st,
        }
        print(f"  f={f:2d}: n={len(vals)} infeas={infeas} min={out[str(f)]['min']} "
              f"max={out[str(f)]['max']} dist={out[str(f)]['dist']} "
              f"forced_min={out[str(f)]['forced_min']} [{round(time.time()-t0,1)}s]", flush=True)
        path = RES / f"q{q}_{a.tag}.json"
        path.write_text(json.dumps({"q": q, "npnt": npnt, "nlines": len(lines),
                                    "D_size": len(D), "D": sorted(D), "x": x, "y": y,
                                    "n_outside": len(outside), "seed": a.seed,
                                    "results": out}, indent=1), encoding="utf-8")

    print("wrote", RES / f"q{q}_{a.tag}.json", flush=True)


if __name__ == "__main__":
    main()
