#!/usr/bin/env python3
"""W84: local window clauses and carry-boundary audit for p mod 4.

Builds the actual top-window CNF directly from local quadruples of the
modular parabola y=t^2 mod p (no global edge file), and compares it with the
p-free template F(k,W=floor((k+4)/3)).

Exact algebra (see log):
  p = 3 mod 4: carry threshold at height u is (2u+1)^2 >= 3p
  p = 1 mod 4: carry threshold at height u is (2u+1)^2 >= p
Predictions:
  k*(p) = min{k >= 20 : (2k+1)^2 >= 3p}   (p = 3 mod 4)
  k*(p) = min{k >= 20 : (2k+1)^2 >= p}    (p = 1 mod 4)
with k*-1 matching the template and k* mismatching (template has extra
clauses, only_actual=0).
"""
from __future__ import annotations
import itertools, json, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / "research/experiments/w57-c1-c2-attack-omp-20261206"))
import lib  # noqa: E402


def det4(ts, p):
    y = [(t * t) % p for t in ts]
    x = [ts[i] - ts[3] for i in range(3)]
    z = [y[i] - y[3] for i in range(3)]
    n = [x[i] * x[i] + z[i] * z[i] for i in range(3)]
    return (x[0] * (z[1] * n[2] - n[1] * z[2])
            - z[0] * (x[1] * n[2] - n[1] * x[2])
            + n[0] * (x[1] * z[2] - z[1] * x[2]))


def actual_window_local(p, k, W):
    h = (p - 1) // 2
    H = list(range(W + 1))
    if k > W:
        H.append(k)
    out = set()
    for quad in itertools.combinations(H, 4):
        for signs in itertools.product((1, -1), repeat=4):
            # sign +1 = low (t = h - w), sign -1 = high (t = p - (h - w))
            ts = [h - w if s > 0 else p - (h - w) for w, s in zip(quad, signs)]
            if sum(ts) % p != 0:
                continue
            if det4(ts, p) != 0:
                continue
            lits = []
            for w, s in zip(quad, signs):
                if w == k:
                    continue
                lits.append((w + 1) * s)  # low positive, high negative
            if lits:
                out.add(tuple(sorted(lits)))
    return out


def compare(p, k, W):
    act = actual_window_local(p, k, W)
    mod = lib.window_model(k, W)
    only_act = len(act - mod)
    only_mod = len(mod - act)
    return {"p": p, "p_mod_4": p % 4, "k": k, "W": W,
            "n_actual": len(act), "n_model": len(mod),
            "only_actual": only_act, "only_model": only_mod,
            "match": act == mod}


def pred_kstar(p, kmin=20):
    factor = 3 if p % 4 == 3 else 1
    k = kmin
    while (2 * k + 1) ** 2 < factor * p:
        k += 1
    return k


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def audit_prime(p, kmin=20, span=(2, 2)):
    t0 = time.time()
    ks = pred_kstar(p, kmin)
    rows = []
    for k in range(ks - span[0], ks + span[1] + 1):
        if k < 1:
            continue
        W = (k + 4) // 3
        rows.append(compare(p, k, W))
    # exact geometric carry check at height u=ks-1 and u=ks:
    # centered coordinate u, y = u^2+u+const mod p; carry iff y>=p after const.
    # We record u^2+u and thresholds directly.
    factor = 3 if p % 4 == 3 else 1
    return {
        "p": p, "p_mod_4": p % 4, "is_prime": is_prime(p),
        "predicted_kstar": ks,
        "threshold_factor_p": factor,
        "u2u_at_kstar": ks * ks + ks,
        "boundary_expression": "4u^2+4u+1 vs factor*p -> (2u+1)^2 vs factor*p",
        "two_k_plus_1_sq_at_kstar": (2 * ks + 1) ** 2,
        "two_k_plus_1_sq_prev": (2 * (ks - 1) + 1) ** 2,
        "rows": rows,
        "seconds": round(time.time() - t0, 3),
    }


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("primes", help="comma-separated")
    ap.add_argument("--kmin", type=int, default=20)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    res = [audit_prime(int(x), args.kmin) for x in args.primes.split(",") if x.strip()]
    obj = {"kmin": args.kmin, "results": res}
    if args.out:
        Path(args.out).write_text(json.dumps(obj, indent=1) + "\n")
    for r in res:
        print(f"p={r['p']} mod4={r['p_mod_4']} k*={r['predicted_kstar']} "
              f"(2k*+1)^2={r['two_k_plus_1_sq_at_kstar']} prev={r['two_k_plus_1_sq_prev']} "
              f"factor*p={r['threshold_factor_p']*r['p']} sec={r['seconds']}")
        for row in r["rows"]:
            print(f"  k={row['k']} W={row['W']} act={row['n_actual']} mod={row['n_model']} "
                  f"only_act={row['only_actual']} only_mod={row['only_model']} match={row['match']}")
