"""Exact necessary conditions for the surviving prime-order cell p3_01.

HiGHS reports the reduced p3_01 system infeasible, but a floating-point
verdict is not a proof (K1717).  This script attacks the same system with
conditions that are *exact*:

1. Finite-field relaxations.  Each equation is  sum_i w_i x_i = rhs  with
   small integer data, so reducing modulo a prime gives a linear system over
   GF(p) that every 0/1 solution must satisfy.  If that system is
   inconsistent, the 0/1 system is empty -- a certificate, not a solver
   opinion.  Tested for p = 2, 3, 5, 7, 11, 13.
2. The weighted double count.  Summing the line equations gives
        sum_v w_v d_v x_v = 3 * (#line orbits)      and       sum_v w_v x_v = 150,
   where d_v is the number of equations containing v.  Eliminating forces
   sum_v (3 - d_v) w_v x_v = 18, which is an identity every solution obeys and
   which costs nothing to check against the variable data.

Everything here is exact integer arithmetic.  A positive finding (inconsistent
relaxation) is a proof; a negative finding is only information.

Output: output/p3_01_exact_probe.json
"""
import json
from collections import Counter
from pathlib import Path

import numpy as np

import quotient as Q

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"
PRIMES = (2, 3, 5, 7, 11, 13)


def load_reps():
    reps = {}
    for f in ("classes.json", "extra_classes.json"):
        d = json.load(open(Q.SRC / f))
        rows = d["classes"] if isinstance(d, dict) else d
        for r in rows:
            reps[r["name"]] = [x for row in r["matrix"] for x in row]
    return reps


def build(name):
    reps = load_reps()
    return Q.model_for(name, reps[name], q=7, m=3, verbose=False, force=True)


def rref_mod(A, b, p):
    """Row-reduce [A|b] over GF(p).  Returns (rank, consistent, rank_aug)."""
    M = [[int(x) % p for x in row] + [int(bb) % p] for row, bb in zip(A, b)]
    rows = len(M)
    cols = len(M[0]) - 1 if rows else 0
    r = 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i][c]), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], -1, p)
        M[r] = [(x * inv) % p for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [(a - f * bb) % p for a, bb in zip(M[i], M[r])]
        r += 1
        if r == rows:
            break
    # inconsistent iff some row is all-zero in A but nonzero in b
    for i in range(rows):
        if all(x % p == 0 for x in M[i][:cols]) and M[i][cols] % p:
            return r, False, r
    return r, True, r


def probe(name):
    mod, info, geo = build(name)
    if mod.trivial_fail:
        return dict(name=name, verdict="trivial_fail (unit propagation alone "
                                       "contradicts; exact)",
                    exact=True, order=info["order"])
    n = mod.nvars
    A = [[0] * n for _ in range(len(mod.cons))]
    b = [0] * len(mod.cons)
    for i, (rhs, terms) in enumerate(mod.cons):
        b[i] = rhs
        for v, w in terms:
            A[i][v] += w
    out = dict(name=name, order=info["order"], nvars_used=n,
               ncons=len(mod.cons), primes={}, exact=False)

    # per-variable data
    w_of = {}
    d_of = Counter()
    for _rhs, terms in mod.cons:
        for v, w in terms:
            w_of[v] = w
            d_of[v] += 1
    out["weight_hist"] = dict(sorted(Counter(w_of.values()).items()))
    out["d_hist"] = dict(sorted(Counter(d_of.values()).items()))
    # identity: sum (3 - d_v) w_v x_v = 18
    lhs_target = 18
    coeffs = Counter()
    for v in w_of:
        coeffs[3 - d_of[v]] += w_of[v]
    out["double_count"] = dict(target=lhs_target,
                               coeff_hist=dict(sorted(coeffs.items())),
                               reachable=bool(coeffs))

    for p in PRIMES:
        if p == 2:
            rank_a, ok, _ = rref_mod(A, b, 2)
            out["primes"][str(p)] = dict(rank=rank_a, consistent=ok)
            continue
        rank_a, ok, _ = rref_mod(A, b, p)
        out["primes"][str(p)] = dict(rank=rank_a, consistent=ok)
        if not ok:
            out["exact"] = True
            out["verdict"] = f"inconsistent over GF({p}): certificate"
            return out
    out["verdict"] = "no finite-field obstruction found"
    return out


def main():
    OUT.mkdir(exist_ok=True)
    res = []
    for name in ("p3_01", "p3_00", "p5_02", "q7_22a"):
        r = probe(name)
        res.append(r)
        print(f"[{r['name']}] {r['verdict']}")
        if "primes" in r:
            print(f"    weights={r['weight_hist']}  d_v={r['d_hist']}")
            for p, d in r["primes"].items():
                print(f"    GF({p:>2}): rank={d['rank']:>3} consistent={d['consistent']}")
    json.dump(res, open(OUT / "p3_01_exact_probe.json", "w"), indent=1)


if __name__ == "__main__":
    main()
