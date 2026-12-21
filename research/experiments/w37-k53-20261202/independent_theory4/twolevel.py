"""twolevel.py -- two-level eigenspace structure and the integral relaxation.

Sub-commands
  spectrum            verify Adj spectrum {q(q+1), q-1, -(q+1)}, dim ker A = q(q^2+1)/2,
                      and ker A = E_{-(q+1)}  (all q)
  find  m q secs      min-conflicts 0/1 search for an m-ovoid of W(3,q)
  intsol c q secs     min-conflicts INTEGER search for x in Z^n with A x = 1
                      (the "integral fractional ovoid": certificate that the
                       integer relaxation is m-blind)
  check file q m      verify the two-level identities on a point set from file
"""
from __future__ import annotations

import json
import random
import sys
import time

import numpy as np

import w3q


def board(q):
    pts, lines, B = w3q.build(q)
    n, m = len(pts), len(lines)
    A = np.zeros((m, n), dtype=np.int64)
    for i, L in enumerate(lines):
        for p in L:
            A[i, p] = 1
    return pts, lines, A


# ---------------------------------------------------------------- spectrum
def spectrum(q):
    pts, lines, A = board(q)
    n = A.shape[1]
    L = len(lines)
    Adj = A.T @ A - (q + 1) * np.eye(n, dtype=np.int64)     # collinearity graph
    ev = np.round(np.linalg.eigvalsh(Adj.astype(float)), 6)
    uniq, mult = np.unique(ev, return_counts=True)
    evA = np.round(np.linalg.svd(A.astype(float), compute_uv=False), 6)
    rank = int((evA > 0.5).sum())
    # eigenspace of Adj for -(q+1) via the exact integer matrix  M = Adj + (q+1) I
    M = Adj + (q + 1) * np.eye(n, dtype=np.int64)
    rankM = np.linalg.matrix_rank(M.astype(float))
    dimker = n - rankM
    # is 1 in the -(q+1) eigenspace, and is ker A contained in it?
    lam = [float(e) for e in uniq]
    return dict(q=q, n_points=int(n), n_lines=int(L), spectrum={str(e): int(c) for e, c in zip(uniq, mult)},
                rank_A=rank, dim_ker_A=int(n - rank),
                dim_E_negq1=int(dimker), kerA_eq_E=bool(n - rank == dimker),
                predicted_dim_ker=q * (q * q + 1) // 2,
                k=int(Adj[0].sum()), r=q - 1, s=-(q + 1))


# ---------------------------------------------------------------- searches
def _lines_of_point(lines, n):
    pl = [[] for _ in range(n)]
    for i, L in enumerate(lines):
        for p in L:
            pl[p].append(i)
    return pl


def find_ovoid(q, m, budget=30.0, seed=1, val_lo=0, val_hi=1, target=1):
    """min-conflicts on F = sum_L |line sum - m| over integer x in [val_lo,val_hi]."""
    random.seed(seed)
    pts, lines, A = board(q)
    n, L = A.shape
    pl = _lines_of_point(lines, n)
    x = [random.randint(val_lo, val_hi) for _ in range(n)]
    s = [sum(x[p] for p in lines[i]) for i in range(L)]
    F = sum(abs(v - m) for v in s)
    t0 = time.time()
    it = 0
    best = F
    bestx = list(x)
    while F > 0 and time.time() - t0 < budget:
        it += 1
        # pick a violated line
        bad = [i for i in range(L) if s[i] != m]
        i = random.choice(bad)
        # pick the point on it whose move helps most (random tie-break)
        cand = list(lines[i])
        random.shuffle(cand)
        bestd, bestp, bestv = None, None, None
        for p in cand:
            for v in range(val_lo, val_hi + 1):
                d = v - x[p]
                if d == 0:
                    continue
                delta = 0
                for j in pl[p]:
                    delta += abs(s[j] + d - m) - abs(s[j] - m)
                if bestd is None or delta < bestd:
                    bestd, bestp, bestv = delta, p, v
        if bestp is None or (bestd >= 0 and random.random() < 0.25):
            bestp = random.choice(cand)
            bestv = random.randint(val_lo, val_hi)
            if bestv == x[bestp]:
                continue
        d = bestv - x[bestp]
        for j in pl[bestp]:
            s[j] += d
        x[bestp] = bestv
        F = sum(abs(v - m) for v in s)
        if F < best:
            best = F
            bestx = list(x)
    return dict(q=q, m=m, F=best, iters=it, secs=round(time.time() - t0, 2),
                supp=int(sum(1 for v in bestx if v), ), sol=bestx if best == 0 else None)


def find_int(q, target=1, lo=-3, hi=4, budget=60.0, seed=7, m=None):
    """integer search: x in [lo,hi]^n integers with all line sums = target."""
    random.seed(seed)
    pts, lines, A = board(q)
    n, L = A.shape
    pl = _lines_of_point(lines, n)
    x = [random.randint(lo, hi) for _ in range(n)]
    s = [int(sum(x[p] for p in lines[i])) for i in range(L)]
    F = sum(abs(v - target) for v in s)
    t0 = time.time()
    it = 0
    best, bestx = F, list(x)
    while F > 0 and time.time() - t0 < budget:
        it += 1
        bad = [i for i in range(L) if s[i] != target]
        i = random.choice(bad)
        cand = list(lines[i])
        random.shuffle(cand)
        bestd, bestp, bestv = None, None, None
        for p in cand:
            for v in range(max(lo, x[p] - 3), min(hi, x[p] + 3) + 1):
                d = v - x[p]
                if d == 0:
                    continue
                delta = 0
                for j in pl[p]:
                    delta += abs(s[j] + d - target) - abs(s[j] - target)
                if bestd is None or delta < bestd:
                    bestd, bestp, bestv = delta, p, v
        if bestp is None:
            break
        d = bestv - x[bestp]
        for j in pl[bestp]:
            s[j] += d
        x[bestp] = bestv
        F = sum(abs(v - target) for v in s)
        if F < best:
            best, bestx = F, list(x)
    return dict(q=q, target=target, F=best, iters=it, secs=round(time.time() - t0, 2),
                x=bestx if best == 0 else None)


# ---------------------------------------------------------------- two-level check
def check_twolevel(q, m, x):
    pts, lines, A = board(q)
    n, L = A.shape
    x = np.array(x, dtype=np.int64)
    S = np.nonzero(x)[0]
    line_sums = A @ x
    Adj = A.T @ A - (q + 1) * np.eye(n, dtype=np.int64)
    deg_in = np.array([int(Adj[p] @ x) for p in range(n)])
    inside = deg_in[S]
    outside = np.delete(deg_in, S)
    v = x - m / (q + 1)
    # level structure
    lv = sorted(set(np.round(v, 9)))
    return dict(q=q, m=int(m), size=int(len(S)), expected_size=m * (q * q + 1),
                line_sums_uniform=bool(np.all(line_sums == m)),
                levels=[float(t) for t in lv],
                expected_levels=[1 - m / (q + 1), -m / (q + 1)],
                two_level=bool(len(lv) == 2),
                mult_inside=int(len(inside)),
                expected_mult_inside=m * (q * q + 1),
                regular_inside=bool(len(set(inside.tolist())) == 1),
                regular_outside=bool(len(set(outside.tolist())) == 1),
                deg_in_inside=int(inside[0]) if len(inside) else None,
                deg_in_outside=int(outside[0]) if len(outside) else None,
                predicted_inside=(q + 1) * (m - 1), predicted_outside=(q + 1) * m,
                edges_inside=int(Adj[S][:, S].sum() // 2),
                predicted_edges=int(L) * m * (m - 1) // 2,
                norm_v=float(v @ v),
                predicted_norm=m * (q + 1 - m) * (q * q + 1) / (q + 1),
                kernel_residual=float(np.abs(A @ v).max()))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "spectrum":
        out = [spectrum(q) for q in (3, 5, 7)]
        for r in out:
            print(json.dumps(r, indent=1))
        json.dump(out, open("spectrum_report.json", "w"), indent=1)
    elif cmd == "find":
        m, q, secs = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
        r = find_ovoid(q, m, budget=secs)
        print(json.dumps({k: v for k, v in r.items() if k != "sol"}))
        if r["sol"]:
            json.dump(r["sol"], open(f"m{m}_q{q}.json", "w"))
            print("SOLVED ->", f"m{m}_q{q}.json")
            print(json.dumps(check_twolevel(q, m, r["sol"]), indent=1))
    elif cmd == "intsol":
        q, secs = int(sys.argv[2]), float(sys.argv[3])
        lo = int(sys.argv[4]) if len(sys.argv) > 4 else -3
        hi = int(sys.argv[5]) if len(sys.argv) > 5 else 4
        seed = int(sys.argv[6]) if len(sys.argv) > 6 else 7
        r = find_int(q, target=1, budget=secs, lo=lo, hi=hi, seed=seed)
        print(json.dumps({k: v for k, v in r.items() if k != "x"}))
        if r["x"]:
            json.dump(r["x"], open(f"intsol1_q{q}.json", "w"))
            print("SOLVED ->", f"intsol1_q{q}.json")
            xs = np.array(r["x"])
            pts, lines, A = board(q)
            print("max |line sum - 1| =", int(np.abs(A @ xs - 1).max()),
                  " | min/max entry =", int(xs.min()), int(xs.max()))
    elif cmd == "check":
        f, q, m = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
        x = json.load(open(f))
        print(json.dumps(check_twolevel(q, m, x), indent=1))
