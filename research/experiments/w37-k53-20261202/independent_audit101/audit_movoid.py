"""Audit 101 (A4): the m-ovoid status table of W(3,q), in particular q=7.

An m-ovoid is a point set meeting every line in exactly m points; for W(3,q)
this forces |C| = m(q^2+1).  Complementing a set swaps m <-> q+1-m, so the
statuses are symmetric about (q+1)/2.

Toolchain (all fresh):
  * scipy.optimize.milp (HiGHS) on the 0/1 system  sum_{p in L} x_p = m  for all L
  * an exact-cover DFS for the small cases q=3 (and q=5, m=1)
  * a tabu swap search for q=7 m=2 / m=4 witnesses
Verified afterwards: every claimed witness is checked line by line.
"""

import argparse
import json
import time

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix

from geom import W3q, bits


def incidence(W):
    rows, cols = [], []
    for li, lm in enumerate(W.lines):
        for p in bits(lm):
            rows.append(li)
            cols.append(p)
    data = np.ones(len(rows), dtype=np.float64)
    return csr_matrix((data, (rows, cols)), shape=(W.nlines, W.n))


def check_movoid(W, mask, m):
    ks = [(mask & lm).bit_count() for lm in W.lines]
    return {
        "size": mask.bit_count(),
        "expected_size": m * (W.q * W.q + 1),
        "min_k": min(ks), "max_k": max(ks),
        "is_m_ovoid": all(k == m for k in ks),
    }


def ilp_movoid(W, m, time_limit, A=None):
    if A is None:
        A = incidence(W)
    b = np.full(W.nlines, float(m))
    t = time.time()
    r = milp(c=np.zeros(W.n),
             constraints=LinearConstraint(A, b, b),
             integrality=np.ones(W.n),
             bounds=Bounds(0, 1),
             options={"time_limit": time_limit, "presolve": True, "disp": False})
    dt = time.time() - t
    out = {"status": int(r.status), "message": str(r.message).strip()[:200],
           "seconds": round(dt, 1), "m": m}
    mask = 0
    if r.x is not None:
        xs = np.round(r.x).astype(int)
        if np.all((xs == 0) | (xs == 1)):
            for p in np.nonzero(xs)[0]:
                mask |= 1 << int(p)
            out["witness"] = check_movoid(W, mask, m)
            out["witness_points"] = sorted(int(p) for p in np.nonzero(xs)[0])
        else:
            out["witness"] = "fractional"
    return out, mask


def tabu_movoid(W, m, seconds, seed=0):
    """Swap-based tabu search for an m-ovoid witness."""
    import random
    rng = random.Random(seed)
    q = W.q
    n = W.n
    target = m * (q * q + 1)
    lines, lat = W.lines, W.lines_at
    # lines through a point -> local list
    best_mask, best_F = 0, 10 ** 9
    t_end = time.time() + seconds
    while time.time() < t_end:
        mem = rng.sample(range(n), target)
        S = set(mem)
        k = [0] * W.nlines
        for p in mem:
            for li in lat[p]:
                k[li] += 1
        F = sum(abs(x - m) for x in k)
        if F < best_F:
            best_F, best_mask = F, sum(1 << p for p in mem)
        it = 0
        while F > 0 and time.time() < t_end:
            it += 1
            best = None
            for _ in range(400):
                a = mem[rng.randrange(len(mem))]
                b = rng.randrange(n)
                if b in S:
                    continue
                la, lb = lat[a], lat[b]
                common = set(la) & set(lb)
                d = 0
                for li in la:
                    if li in common:
                        continue
                    d += abs(k[li] - 1 - m) - abs(k[li] - m)
                for li in lb:
                    if li in common:
                        continue
                    d += abs(k[li] + 1 - m) - abs(k[li] - m)
                if best is None or d < best[0]:
                    best = (d, a, b)
                    if d < 0:
                        break
            if best is None:
                continue
            d, a, b = best
            for li in lat[a]:
                k[li] -= 1
            for li in lat[b]:
                k[li] += 1
            S.discard(a)
            S.add(b)
            mem[mem.index(a)] = b
            F += d
            if F < best_F:
                best_F = F
                best_mask = sum(1 << p for p in mem)
                if F == 0:
                    break
    return {"best_F": best_F, "seconds": seconds,
            "witness": check_movoid(W, best_mask, m) if best_F == 0 else None,
            "witness_points": sorted(bits(best_mask)) if best_F == 0 else None}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=7)
    ap.add_argument("--ms", type=str, default="1,2,3,4,6,7")
    ap.add_argument("--time", type=float, default=60.0)
    ap.add_argument("--out", default="audit_movoid.json")
    ap.add_argument("--tabu", type=float, default=0.0,
                    help="if >0 use local swap search for this many seconds")
    args = ap.parse_args()

    W = W3q(args.q)
    A = incidence(W)
    res = {"q": args.q, "points": W.n, "lines": W.nlines,
           "trivial": {"m=0": "empty set", "m=q+1": "all points"},
           "complement_symmetry": "m <-> q+1-m",
           "runs": {}}
    for ms in args.ms.split(","):
        m = int(ms)
        if args.tabu:
            out = tabu_movoid(W, m, args.tabu)
            out["m"] = m
        else:
            out, mask = ilp_movoid(W, m, args.time, A)
        res["runs"][f"m={m}"] = out
        print(f"q={args.q} m={m}: {out.get('message', '')[:60]!r} "
              f"{out.get('seconds', args.tabu)}s best_F={out.get('best_F')} "
              f"witness={out.get('witness')}", flush=True)
    # complement check: complement of an m-ovoid is a (q+1-m)-ovoid
    for key, val in list(res["runs"].items()):
        if isinstance(val.get("witness"), dict) and val["witness"].get("is_m_ovoid"):
            m = val["m"]
            pts = val["witness_points"]
            mask = 0
            for p in pts:
                mask |= 1 << p
            comp = W.full & ~mask
            res["runs"][key]["complement_is_x_ovoid"] = check_movoid(W, comp, W.q + 1 - m)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1)
    print("[written]", args.out)


if __name__ == "__main__":
    main()
