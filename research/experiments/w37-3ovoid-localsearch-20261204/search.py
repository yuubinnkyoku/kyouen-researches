"""Stochastic local search (tabu / simulated annealing) for m-ovoids of W(3,q).

Objective
---------
For a point set S of size m*(q^2+1) let k_L = |S cap L| over the isotropic
lines L.  The line-load defect is

    phi(S) = sum_L (k_L - m)^2 .

Every point lies on q+1 isotropic lines, every collinear pair lies on exactly
one line, and sum_L k_L = (q+1)|S|, hence the exact identities

    sum_L C(k_L,2) = e(S)                       (# collinear pairs inside S)
    phi(S) = 2 e(S) + (q+1)|S| - 2m(q+1)|S| + m^2 #lines
           = 2 e(S) - m(m-1) #lines             [for |S| = m(q^2+1)]

so for (q,m) = (7,3): phi(S) = 2 e(S) - 2400, and phi(S) = 0 <=> e(S) = 1200
<=> every isotropic line carries exactly 3 points of S <=> S is a 3-ovoid.
phi is a QUBO in the 400 point indicators under a cardinality constraint, and
a swap move (drop x from S, add y outside) is the natural neighbourhood.

Incremental evaluation (exact, O(1) per candidate)
--------------------------------------------------
A swap only touches the q+1 lines through x and the q+1 lines through y, and
those two families meet in a unique line iff x ~ y (x,y orthogonal), else in
no line.  With s_z := sum of k_L over the q+1 lines through z,

    delta(x,y) = 2(q+1) + 2 (s_y - s_x) - 2 [x ~ y]          (for phi)

and for a general tabulated f, delta = sum_{L ni x}[f(k_L-1)-f(k_L)]
+ sum_{L ni y}[f(k_L+1)-f(k_L)] - (shared-line term).

Because the leading term is 2(s_y - s_x), a rank-one expression, the best
improving move is essentially (max s_x, min s_y).  The kernel therefore
evaluates *exactly* the moves between the `topk` points of S with the largest
s_x and the `topk` points outside S with the smallest s_y, instead of all
|S|*(n-|S|) pairs.  The correction can change a delta by at most 2, so with
topk = 48 (and random tie-breaking) the selected move is the true best move
except when many points tie on s; the objective values that are *reported*
are always recomputed exactly from the load vector, so this approximation can
never fake a witness.

Variants
--------
obj = "defect" : f(k) = (k-m)^2                 the QUBO above
obj = "heavy"  : f(k) = (k-m)^2 (1 + lam k)     K1643 local penalty, see below
obj = "viol"   : f(k) = [k != m]                number of bad lines

The "heavy" objective is the K1643 repair heuristic.  K1643 (local clique
theorem) says: for x in S the q+1 isotropic lines through x must each carry
exactly m-1 further points of S (the induced subgraph on S cap x^perp is
(q+1)K_{m-1}).  Penalising every deviation locally and summing over x gives

    Lambda(S) = sum_{x in S} sum_{L ni x} (k_L - m)^2 = sum_L k_L (k_L - m)^2

so the local condition collapses to a function of the load vector alone and
"defect + lam*Lambda" is just the reweighted load objective above.  The local
structure therefore carries no information beyond the load histogram; the
variant only tests whether the reweighting helps the search escape.
"""

from __future__ import annotations

import argparse
import json
import math
import multiprocessing as mp
import os
import random
import time

import numpy as np

from geometry import W

_W_CACHE: dict[int, W] = {}


def get_W(q: int) -> W:
    if q not in _W_CACHE:
        _W_CACHE[q] = W(q)
    return _W_CACHE[q]


# ----------------------------------------------------------------------------
# problem instance
# ----------------------------------------------------------------------------
class Problem:
    def __init__(self, q: int, m: int, obj: str = "defect", lam: float = 0.0):
        self.q, self.m, self.obj, self.lam = q, m, obj, lam
        Wq = get_W(q)
        self.W = Wq
        self.n, self.nlines = Wq.n, Wq.nlines
        self.q1 = q + 1
        self.size = m * (q * q + 1)
        self.line_points = np.ascontiguousarray(Wq.line_points, dtype=np.int64)
        self.pt_lines = np.ascontiguousarray(Wq.pt_lines, dtype=np.int64)
        self.col = Wq.col
        # M[z] has q+1 at z and 1 at every collinear partner of z: this is the
        # decrease of s_w when one S-point leaves the lines through z.
        M = np.ascontiguousarray(Wq.col, dtype=np.int64) + self.q1 * np.eye(
            self.n, dtype=np.int64)
        self.M = M

        # pair_line[i, j] = id of the unique line through i and j, -1 if none
        pl = np.full((self.n, self.n), -1, dtype=np.int32)
        for li in range(self.nlines):
            pts = self.line_points[li]
            pl[np.ix_(pts, pts)] = li
        np.fill_diagonal(pl, -1)
        self.pair_line = pl

        ks = np.arange(self.q1 + 2, dtype=np.float64)     # 0 .. q+2
        if obj == "defect":
            phi = (ks - m) ** 2
        elif obj == "heavy":
            phi = (ks - m) ** 2 * (1.0 + lam * ks)
        elif obj == "viol":
            phi = (ks != m).astype(np.float64)
        else:
            raise ValueError(obj)
        self.phi_tab = phi
        a = np.zeros_like(phi)
        a[1:] = phi[:-1] - phi[1:]                        # a(k) = f(k-1) - f(k)
        b = np.zeros_like(phi)
        b[:-1] = phi[1:] - phi[:-1]                       # b(k) = f(k+1) - f(k)
        self.a_tab, self.b_tab = a, b
        self.linear_f = obj == "defect"                   # a(k)+b(k) == 2

    # -- exact quantities, always recomputed from the load vector ----------
    def loads(self, S) -> np.ndarray:
        return np.asarray(S, dtype=np.int64)[self.line_points].sum(axis=1)

    def mask_of(self, idx) -> np.ndarray:
        S = np.zeros(self.n, dtype=bool)
        S[np.asarray(list(idx), dtype=np.int64)] = True
        return S

    def s_of(self, loads) -> np.ndarray:
        return loads[self.pt_lines].sum(axis=1)

    def defect(self, loads) -> int:
        return int(((np.asarray(loads) - self.m) ** 2).sum())

    def violated(self, loads) -> int:
        return int((np.asarray(loads) != self.m).sum())

    def histogram(self, loads) -> dict:
        vals, cnt = np.unique(np.asarray(loads), return_counts=True)
        return {int(v): int(c) for v, c in zip(vals, cnt)}

    def verify(self, idx) -> dict:
        """Exact check that idx is an m-ovoid; no search involved."""
        idx = [int(v) for v in idx]
        loads = self.loads(self.mask_of(idx))
        return {
            "size": len(idx),
            "expected_size": self.size,
            "size_ok": len(idx) == self.size,
            "load_histogram": self.histogram(loads),
            "defect": self.defect(loads),
            "violated_lines": self.violated(loads),
            "e_collinear_pairs": collinear_pairs(loads),
            "is_m_ovoid": bool(self.violated(loads) == 0) and len(idx) == self.size,
        }


def collinear_pairs(loads) -> int:
    """e(S) = sum_L C(k_L,2), from the load vector alone."""
    k = np.asarray(loads, dtype=np.int64)
    return int((k * (k - 1) // 2).sum())


def identity_report(prob: "Problem", S) -> dict:
    """Check phi(S) = 2e(S) - m(m-1)#lines and the size-dependent form."""
    loads = prob.loads(S)
    e = collinear_pairs(loads)
    size = int(np.asarray(S).sum())
    general = 2 * e + (prob.q + 1) * size * (1 - 2 * prob.m) + prob.m ** 2 * prob.nlines
    specialised = 2 * e - prob.m * (prob.m - 1) * prob.nlines
    return {
        "defect": prob.defect(loads),
        "e_collinear_pairs": e,
        "size": size,
        "identity_general": int(general),
        "identity_general_ok": int(general) == prob.defect(loads),
        "identity_specialised": int(specialised),
        "identity_specialised_ok": int(specialised) == prob.defect(loads)
        and size == prob.size,
    }


# ----------------------------------------------------------------------------
# tabu search kernel
# ----------------------------------------------------------------------------
def run_tabu(prob: Problem, seed: int, *, iters: int, stall: int,
             tenure=(8, 20), topk=48, jitter=0.5, init=None, kick=0,
             allowed=None) -> dict:
    """One run of tabu search with swap moves.

    * best move among the topk x topk extremal candidate pairs (see module doc)
    * a point that just moved is tabu for a random tenure, which lets the
      search walk across plateaus instead of cycling
    * `kick > 0` turns the run into an iterated tabu search: after `stall`
      iterations without improvement the incumbent is restored, `kick` random
      swaps are applied and the search continues in the same iteration budget
    * `allowed` restricts both S and its complement to a subset of the points
      (used for the disjoint-partition control)
    """
    rng = np.random.default_rng(seed)
    n, m, q1 = prob.n, prob.m, prob.q1
    S = np.zeros(n, dtype=bool)
    if allowed is None:
        avail = np.arange(n)
    else:
        allowed = np.asarray(allowed, dtype=bool)
        avail = np.flatnonzero(allowed)
        assert avail.size >= prob.size, (avail.size, prob.size)
    if init is None:
        S[rng.choice(avail, size=prob.size, replace=False)] = True
    else:
        S[prob.mask_of(init)] = True
    if allowed is not None:
        assert not (S & ~allowed).any(), "init outside allowed set"
    loads = prob.loads(S)
    s = prob.s_of(loads)
    best_defect = prob.defect(loads)
    best_set = np.flatnonzero(S).tolist()
    best_viol = prob.violated(loads)
    best_hist = prob.histogram(loads)
    iters_to_best = 0

    tabu = np.zeros(n, dtype=np.int64)
    ptl, pair_line, M = prob.pt_lines, prob.pair_line, prob.M
    a_tab, b_tab, linear = prob.a_tab, prob.b_tab, prob.linear_f
    k = min(topk, prob.size, n - prob.size)

    since_best = 0
    it = 0
    nkicks = 0
    for it in range(1, iters + 1):
        if since_best >= stall:
            if kick:
                nkicks += 1
                S[:] = False
                S[best_set] = True
                for _ in range(kick):
                    # pools must be recomputed: a swap changes both of them
                    pool_in = np.flatnonzero(S)
                    pool_out = (np.flatnonzero(~S) if allowed is None
                                else np.flatnonzero(~S & allowed))
                    x = int(rng.choice(pool_in))
                    y = int(rng.choice(pool_out))
                    S[x] = False
                    S[y] = True
                loads = prob.loads(S)
                s = prob.s_of(loads)
                tabu[:] = 0
                since_best = 0
                continue
            break

        xs = np.flatnonzero(S)
        ys = np.flatnonzero(~S) if allowed is None else np.flatnonzero(~S & allowed)
        # extremal candidates, with random tie-breaking inside equal s values
        rx = s[xs] + 0.5 * rng.random(xs.size)
        ry = s[ys] + 0.5 * rng.random(ys.size)
        pick = np.argpartition(-rx, k - 1)[:k] if xs.size > k else np.arange(xs.size)
        pick2 = np.argpartition(ry, k - 1)[:k] if ys.size > k else np.arange(ys.size)
        tx, ty = xs[pick], ys[pick2]

        if linear:
            D = 2.0 * (s[ty][None, :] - s[tx][:, None]) + 2.0 * q1
            sub = pair_line[np.ix_(tx, ty)]
            D -= 2.0 * (sub >= 0)
        else:
            ktx = loads[ptl[tx]]
            kty = loads[ptl[ty]]
            A = a_tab[ktx].sum(axis=1)
            B = b_tab[kty].sum(axis=1)
            D = A[:, None] + B[None, :]
            sub = pair_line[np.ix_(tx, ty)]
            xg, yg = np.nonzero(sub >= 0)
            if xg.size:
                kk = loads[sub[xg, yg]]
                D[xg, yg] -= a_tab[kk] + b_tab[kk]
        tabu_ok = (tabu[tx][:, None] <= it) & (tabu[ty][None, :] <= it)
        if not tabu_ok.any():
            tabu_ok = np.ones_like(tabu_ok)
        D = np.where(tabu_ok, D, np.inf)
        if jitter:
            D = D + jitter * rng.random(D.shape)
        i, j = np.unravel_index(int(np.argmin(D)), D.shape)
        x, y = int(tx[i]), int(ty[j])

        # -- apply the swap --------------------------------------------------
        S[x] = False
        S[y] = True
        loads[ptl[x]] -= 1
        loads[ptl[y]] += 1
        s -= M[x]
        s += M[y]
        tabu[x] = it + int(rng.integers(tenure[0], tenure[1] + 1))
        tabu[y] = it + int(rng.integers(tenure[0], tenure[1] + 1))

        d = prob.defect(loads)
        assert d & 1 == 0, d        # defect = 2e - m(m-1)*#lines is even
        if d < best_defect:
            best_defect = d
            best_set = np.flatnonzero(S).tolist()
            best_viol = prob.violated(loads)
            best_hist = prob.histogram(loads)
            iters_to_best = it
            since_best = 0
            if d == 0:
                break
        else:
            since_best += 1

    return {
        "seed": seed,
        "best_defect": int(best_defect),
        "best_viol": int(best_viol),
        "histogram": best_hist,
        "iters": int(it),
        "iters_to_best": int(iters_to_best),
        "best_set": [int(v) for v in best_set],
        "final_defect": int(prob.defect(loads)),
        "kicks": nkicks,
    }


# ----------------------------------------------------------------------------
# simulated annealing kernel (pure python, random moves)
# ----------------------------------------------------------------------------
def run_anneal(prob: Problem, seed: int, *, steps: int, T0=1.5, T1=0.02,
               reheats=0) -> dict:
    """Random-move Metropolis annealing with geometric cooling and reheats.

    Same exact delta, one random (x in S, y outside) proposal per step, pure
    Python lists so that a step costs ~1.5 microseconds.
    """
    n, nl, m = prob.n, prob.nlines, prob.m
    LL = [tuple(int(L) for L in row) for row in prob.pt_lines]
    ROW = [prob.col[i].astype(np.uint8).tobytes() for i in range(n)]
    rng = random.Random(seed)
    rnd = rng.random
    inside = list(rng.sample(range(n), prob.size))
    ins = bytearray(n)
    for p in inside:
        ins[p] = 1
    outside = [p for p in range(n) if not ins[p]]
    loads = [0] * nl
    for p in inside:
        for L in LL[p]:
            loads[L] += 1
    pos_in = [-1] * n
    pos_out = [-1] * n
    for i, p in enumerate(inside):
        pos_in[p] = i
    for i, p in enumerate(outside):
        pos_out[p] = i
    ni, no = len(inside), len(outside)
    cur = sum((k - m) ** 2 for k in loads)
    best = cur
    best_set = inside[:]
    exp = math.exp
    seg = max(1, steps)
    ratio = (T1 / T0) ** (1.0 / seg)
    step = 0
    for _cycle in range(reheats + 1):
        T = T0
        for _ in range(seg):
            step += 1
            x = inside[int(rnd() * ni)]
            y = outside[int(rnd() * no)]
            sx = 0
            for L in LL[x]:
                sx += loads[L]
            sy = 0
            for L in LL[y]:
                sy += loads[L]
            d = 2 * prob.q1 + 2 * (sy - sx) - 2 * ROW[x][y]
            if d <= 0 or rnd() < exp(-d / T):
                for L in LL[x]:
                    loads[L] -= 1
                for L in LL[y]:
                    loads[L] += 1
                xi = pos_in[x]
                yi = pos_out[y]
                inside[xi] = y
                pos_in[y] = xi
                pos_in[x] = -1
                outside[yi] = x
                pos_out[x] = yi
                pos_out[y] = -1
                cur += d
                if cur < best:
                    best = cur
                    best_set = inside[:]
                    if best == 0:
                        break
            T *= ratio
        if best == 0:
            break
    loads_np = np.zeros(nl, dtype=np.int64)
    for p in best_set:
        loads_np[prob.pt_lines[p]] += 1
    return {
        "seed": seed,
        "best_defect": int(best),
        "best_viol": int((loads_np != m).sum()),
        "histogram": prob.histogram(loads_np),
        "iters": int(step),
        "iters_to_best": 0,
        "best_set": [int(v) for v in best_set],
        "final_defect": int(cur),
        "kicks": 0,
    }


# ----------------------------------------------------------------------------
# campaigns
# ----------------------------------------------------------------------------
def _worker(job):
    job = dict(job)
    kind = job.pop("kind")
    prob = Problem(job["q"], job["m"], obj=job["obj"], lam=job["lam"])
    t0 = time.time()
    if kind == "tabu":
        r = run_tabu(prob, job["seed"], iters=job["iters"], stall=job["stall"],
                     tenure=tuple(job["tenure"]), topk=job["topk"],
                     jitter=job["jitter"], init=job.get("init"),
                     kick=job.get("kick", 0), allowed=job.get("allowed"))
    else:
        r = run_anneal(prob, job["seed"], steps=job["iters"],
                       T0=job["T0"], T1=job["T1"], reheats=job["reheats"])
    r["seconds"] = round(time.time() - t0, 3)
    chk = prob.verify(r["best_set"])          # exact, independent of the kernel
    r["verified_defect"] = chk["defect"]
    r["verified_viol"] = chk["violated_lines"]
    assert chk["size_ok"], (chk["size"], chk["expected_size"])
    assert chk["defect"] == r["best_defect"], (chk["defect"], r["best_defect"])
    return r


def campaign(q: int, m: int, *, restarts: int, iters: int, stall: int,
             seed0: int = 0, obj: str = "defect", lam: float = 0.0,
             tenure=(8, 20), topk=48, jitter=0.5, mode="tabu",
             T0=None, T1=None, reheats=0, procs=None, init_sets=None,
             kick=0, allowed=None, verbose=True) -> dict:
    jobs = []
    for r in range(restarts):
        init = None if init_sets is None else init_sets[r % len(init_sets)]
        jobs.append({
            "kind": mode, "q": q, "m": m, "obj": obj, "lam": lam,
            "seed": seed0 + r, "iters": iters, "stall": stall,
            "tenure": tuple(tenure), "topk": topk, "jitter": jitter,
            "T0": T0, "T1": T1, "reheats": reheats, "init": init, "kick": kick,
            "allowed": allowed,
        })
    procs = procs or min(len(jobs), os.cpu_count() or 1)
    t0 = time.time()
    if procs <= 1:
        results = [_worker(j) for j in jobs]
    else:
        with mp.Pool(procs) as pool:
            results = pool.map(_worker, jobs)
    wall = time.time() - t0
    ranked = sorted(results, key=lambda r: (r["best_defect"], r["best_viol"]))
    best = ranked[0]
    defects = sorted(r["best_defect"] for r in results)
    hist: dict[str, int] = {}
    for d in defects:
        hist[str(d)] = hist.get(str(d), 0) + 1
    out = {
        "q": q, "m": m, "obj": obj, "lam": lam, "mode": mode,
        "topk": topk, "jitter": jitter, "tenure": list(tenure), "kick": kick,
        "target_size": m * (q * q + 1),
        "n_points": get_W(q).n, "n_lines": get_W(q).nlines,
        "restarts": restarts, "iters": iters, "stall": stall, "seed0": seed0,
        "procs": procs, "wall_seconds": round(wall, 2),
        "best_defect": best["best_defect"],
        "best_viol": best["best_viol"],
        "best_seed": best["seed"],
        "best_histogram": best["histogram"],
        "best_set": best["best_set"],
        "distribution": hist,
        "per_restart": results,
        "defect_min": defects[0],
        "defect_median": defects[len(defects) // 2],
        "defect_max": defects[-1],
        "reached_zero": defects[0] == 0,
        "n_zero": sum(1 for d in defects if d == 0),
        # violated-line counts of the incumbent sets, one per restart
        "viol_distribution": _viol_hist(results),
    }
    if verbose:
        tag = obj if obj != "heavy" else f"heavy(lam={lam})"
        print(f"  [{tag}/{mode}] q={q} m={m} restarts={restarts} iters={iters} "
              f"topk={topk} kick={kick} -> min {out['defect_min']} "
              f"med {out['defect_median']} max {out['defect_max']}  "
              f"#zero={out['n_zero']}/{restarts}  best viol {out['best_viol']}  "
              f"wall {out['wall_seconds']}s")
    return out


def _viol_hist(results):
    h: dict[str, int] = {}
    for r in sorted(results, key=lambda r: r["best_viol"]):
        key = str(r["best_viol"])
        h[key] = h.get(key, 0) + 1
    return h


def describe(prob: Problem, idx) -> dict:
    """Self-contained, independently checkable description of a point set."""
    loads = prob.loads(prob.mask_of(idx))
    bad = np.flatnonzero(loads != prob.m)
    return {
        "size": len(idx),
        "defect": prob.defect(loads),
        "violated_lines": int(bad.size),
        "load_histogram": prob.histogram(loads),
        "e_collinear_pairs": collinear_pairs(loads),
        "target_e": prob.m * prob.nlines,
        "is_m_ovoid": bool(bad.size == 0) and len(idx) == prob.size,
        "point_indices": [int(v) for v in idx],
        "point_coordinates": [list(prob.W.points[int(v)]) for v in idx],
        "violated_line_details": [
            {"line_id": int(L), "load": int(loads[L]),
             "points": [list(prob.W.points[int(v)]) for v in prob.line_points[L]]}
            for L in bad],
    }


def main():
    ap = argparse.ArgumentParser(
        description="tabu / annealing local search for m-ovoids in W(3,q); "
                    "default = attack on the 3-ovoid of W(3,7) (Q9.1)")
    ap.add_argument("--q", type=int, default=7)
    ap.add_argument("--m", type=int, default=3)
    ap.add_argument("--restarts", type=int, default=200)
    ap.add_argument("--iters", type=int, default=60000)
    ap.add_argument("--stall", type=int, default=15000)
    ap.add_argument("--seed0", type=int, default=0)
    ap.add_argument("--obj", default="defect", choices=["defect", "heavy", "viol"])
    ap.add_argument("--lam", type=float, default=0.25)
    ap.add_argument("--mode", default="tabu", choices=["tabu", "anneal"])
    ap.add_argument("--topk", type=int, default=48)
    ap.add_argument("--kick", type=int, default=0)
    ap.add_argument("--tenure", type=int, nargs=2, default=(8, 20))
    ap.add_argument("--procs", type=int, default=0)
    ap.add_argument("--out", default="output/best.json")
    ap.add_argument("--skip-sanity", action="store_true")
    args = ap.parse_args()
    t0 = time.time()

    report = {
        "task": "Q9.1 - does W(3,7) have a 3-ovoid? stochastic local search attack",
        "q": args.q, "m": args.m,
        "target_size": args.m * (args.q ** 2 + 1),
        "objective": "defect(S) = sum over isotropic lines L of (|S cap L| - m)^2",
        "identity": "defect(S) = 2*e(S) - m(m-1)*#lines  (for |S| = m(q^2+1))",
        "started": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }

    prob = Problem(args.q, args.m)
    if not args.skip_sanity:
        from geometry import pg_census_check, sanity
        report["geometry_sanity"] = {f"q{q}": sanity(q) for q in (3, 5, 7)}
        report["pg_census_q7"] = pg_census_check(7)
        rng = np.random.default_rng(1)
        ids = []
        for _ in range(3):
            S = np.zeros(prob.n, dtype=bool)
            S[rng.choice(prob.n, prob.size, replace=False)] = True
            ids.append(identity_report(prob, S))
        report["identity_checks"] = ids
        report["identity_ok"] = all(r["identity_specialised_ok"] for r in ids)

    res = campaign(args.q, args.m, restarts=args.restarts, iters=args.iters,
                   stall=args.stall, seed0=args.seed0, obj=args.obj, lam=args.lam,
                   mode=args.mode, topk=args.topk, kick=args.kick,
                   tenure=tuple(args.tenure), procs=args.procs or None)
    wall = round(time.time() - t0, 1)

    sets = [tuple(sorted(r["best_set"])) for r in res["per_restart"]]
    itb = sorted(r["iters_to_best"] for r in res["per_restart"])
    total_iters = sum(r["iters"] for r in res["per_restart"])
    report["campaign"] = res
    report["best"] = describe(prob, res["best_set"])
    report["statistics"] = {
        "restarts": res["restarts"],
        "iters_per_restart_cap": args.iters,
        "stall": args.stall,
        "defect_distribution": res["distribution"],
        "viol_distribution": res["viol_distribution"],
        "best_defect": res["best_defect"],
        "min_violated_lines": res["best_viol"],
        "reached_defect_zero": res["reached_zero"],
        "n_zero": res["n_zero"],
        "n_distinct_incumbents": len(set(sets)),
        "iters_to_best_min": itb[0],
        "iters_to_best_median": itb[len(itb) // 2],
        "iters_to_best_max": itb[-1],
        "total_iterations": int(total_iters),
        "swap_deltas_per_iteration_at_most": int(args.topk ** 2),
        "swap_deltas_evaluated_at_most": int(total_iters * args.topk ** 2),
        "wall_seconds_campaign": res["wall_seconds"],
        "wall_seconds_total": wall,
        "procs": res["procs"],
        "objective_variant": args.obj,
        "kick": args.kick,
        "topk": args.topk,
        "tenure": list(args.tenure),
    }
    if args.out:
        os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as fh:
            json.dump(report, fh, indent=1, sort_keys=True)
        print("wrote", args.out)
    print(json.dumps(report["statistics"], indent=1, sort_keys=True))
    print("best load histogram:", report["best"]["load_histogram"])


if __name__ == "__main__":
    main()
