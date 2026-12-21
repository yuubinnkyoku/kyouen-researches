"""Anatomy of the 12 cells: is the obstruction arithmetic or Boolean?

K1741 records that all 12 representatives of the prime-order and outer-
involution classes of Sp(4,7) admit no invariant 3-ovoid, each by a complete
0/1 search on its orbit quotient.  That is a statement about the {0,1} system

    sum_i w_i x_i = rhs        (weights w_i >= 1, one equation per opposite
                                orbit, plus the size equation |S| = 150).

This script drops the {0,1} condition and asks whether the *integer* relaxation
is solvable, which splits the cells into two kinds:

  * arithmetically obstructed -- some prime p makes the system inconsistent
    modulo p, i.e. rank([A|c]) > rank(A) over F_p.  Then the cell is empty for a
    congruence reason and the p-rank gap is a certificate.
  * Boolean-only -- an integer solution exists and is verified exactly
    (A x = c in integers), so the cell is empty only because no integer
    solution happens to lie in {0,1}^n.

Both the unforced system and the fixed-line-forced system are analysed: forcing
is sound for {0,1} solutions (K1736), but it is not sound for the integer
relaxation, so the two can differ.  That difference is exactly what decides
whether a "the obstruction is arithmetic" claim is about the cell or about the
forcing.
"""

import json
import os
import sys

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

HERE = os.path.dirname(os.path.abspath(__file__))
SIB = os.path.normpath(os.path.join(HERE, "..", "w37-quotient-exact-20261206"))
sys.path.insert(0, SIB)

import quotient as Q  # noqa: E402
from dump_system import load_reps  # noqa: E402

PRIMES = (2, 3, 5, 7, 11, 13, 17, 19)


def rank_mod_p(A, p):
    A = (np.asarray(A) % p).astype(np.int64).copy()
    rows, cols = A.shape
    r = 0
    for c in range(cols):
        if r >= rows:
            break
        nz = np.nonzero(A[r:, c])[0]
        if nz.size == 0:
            continue
        piv = r + int(nz[0])
        if piv != r:
            A[[r, piv]] = A[[piv, r]]
        A[r] = (A[r] * pow(int(A[r, c]), -1, p)) % p
        below = A[r + 1:, c].copy()
        idx = np.nonzero(below)[0]
        if idx.size:
            A[r + 1 + idx] = (A[r + 1 + idx] - np.outer(below[idx], A[r])) % p
        r += 1
    return r


def build_matrix(mod):
    A = np.zeros((len(mod.cons), mod.nvars), dtype=np.int64)
    c = np.zeros(len(mod.cons), dtype=np.int64)
    for i, (rhs, terms) in enumerate(mod.cons):
        c[i] = rhs
        for v, w in terms:
            A[i, v] = w
    return A, c


def feasible_integer_point(A, c, bound, tlim=20.0):
    """A x = c, x integral, |x_i| <= bound.  Zero objective: pure feasibility."""
    n = A.shape[1]
    res = milp(c=np.zeros(n),
               constraints=[LinearConstraint(A, c.astype(float), c.astype(float))],
               integrality=np.ones(n),
               bounds=Bounds(np.full(n, -float(bound)), np.full(n, float(bound))),
               options={"time_limit": tlim})
    if res.x is None:
        return None, int(res.status)
    x = np.rint(res.x).astype(np.int64)
    if not np.array_equal(A @ x, c):
        return None, int(res.status)
    return x, int(res.status)


def main():
    reps = load_reps()
    out = {"cells": {}, "primes_checked": list(PRIMES)}
    for force in (False, True):
        tag = "forced" if force else "unforced"
        for name in sorted(reps):
            try:
                mod, info, _ctx = Q.model_for(name, reps[name], q=7, m=3,
                                              verbose=False, force=force, side="points")
            except Exception as exc:  # noqa: BLE001
                print("%-10s %-8s model failed (%s)" % (name, tag, exc))
                continue
            A, c = build_matrix(mod)
            rec = {"nvars": int(mod.nvars), "ncons": int(len(mod.cons)),
                   "order": int(info["order"]),
                   "forced_out": int(info.get("forced_out", 0)),
                   "lemma_impossible": bool(info.get("lemma_impossible", False))}
            witness = None
            for p in PRIMES:
                r = rank_mod_p(A, p)
                ra = rank_mod_p(np.column_stack([A, c]), p)
                rec["rank_p%d" % p] = r
                if ra > r:
                    witness = (p, r, ra)
                    break
            if witness is not None:
                p, r, ra = witness
                rec.update(status="arithmetic", witness_prime=p, rank=r, rank_augmented=ra)
                print("%-10s %-8s ARITHMETIC p=%d rank %d->%d" % (name, tag, p, r, ra))
            else:
                x = None
                used = None
                statuses = []
                # find any certificate quickly at a generous bound, then shrink;
                # a shrink that times out simply leaves the larger certificate
                for bound in (20, 8, 4, 1):
                    xx, st = feasible_integer_point(A, c, bound)
                    statuses.append(st)
                    if xx is not None:
                        x, used = xx, bound
                    elif st == 2:    # 2 = infeasible: no smaller certificate exists
                        break
                if x is None:
                    rec.update(status="unknown", milp_status=statuses)
                    print("%-10s %-8s no prime witness, no integer point (status %s)"
                          % (name, tag, statuses))
                else:
                    rec.update(status="boolean_only", bound_used=used,
                               certificate=[int(v) for v in x],
                               certificate_l1=int(np.abs(x).sum()),
                               certificate_zeros=int((x == 0).sum()),
                               milp_status=statuses)
                    print("%-10s %-8s BOOLEAN-ONLY  |a|<=%d  nvars=%d  l1=%d"
                          % (name, tag, used, int(mod.nvars), int(np.abs(x).sum())))
            out["cells"].setdefault(name, {})[tag] = rec

    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    with open(os.path.join(HERE, "output", "cell_anatomy.json"), "w", newline="\n") as f:
        json.dump(out, f, indent=1, sort_keys=True)
        f.write("\n")
    print("wrote output/cell_anatomy.json")


if __name__ == "__main__":
    main()
