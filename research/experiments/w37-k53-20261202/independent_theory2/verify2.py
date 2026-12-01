"""Verification of the spread-based necessary conditions (round 2).

A. spread bound:  max_L |C n L| <= K - q^2   (needs a spread through every line)
B. profile rigidity: sum_{L in Sigma} (k_L - 1) = K - q^2 - 1 for every spread
C. the first-moment spread identity  B_L = (q-1) j_L + c  -- and its triviality
D. ILP feasibility of the sampled-spread relaxation at q = 7
"""
from __future__ import annotations

import itertools
import json
import random
import sys

from gq import Board
from spread_theory import (Q3_11, Q5_29, Q7_55, BL, kvec, profile,
                           spread_greedy, star_prediction)

from fractions import Fraction as F


def spread_through(bd, li, rng, tries=200):
    """A spread containing line li, by randomised greedy."""
    ptof = [set(L) for L in bd.lines]
    for _ in range(tries):
        covered = set(ptof[li])
        chosen = [li]
        ok = True
        while len(covered) < bd.np:
            free = [p for p in range(bd.np) if p not in covered]
            p = rng.choice(free)
            cand = [lj for lj in bd.through[p] if not (ptof[lj] & covered)]
            if not cand:
                ok = False
                break
            lj = rng.choice(cand)
            chosen.append(lj)
            covered |= ptof[lj]
        if ok:
            return tuple(sorted(chosen))
    return None


def main():
    rng = random.Random(20261202)
    out = {}

    # ---------------- A. spread bound sharpness on the known optima
    sharp = {}
    for q, S in ((3, Q3_11), (5, Q5_29), (7, Q7_55)):
        bd = Board(q)
        kv = kvec(bd, S)
        K = len(set(S))
        j = [k - 1 for k in kv]
        # lines attaining the bound
        att = [li for li in range(bd.nl) if kv[li] == K - q * q]
        # a spread through an extremal line
        sp = spread_through(bd, att[0], rng) if att else None
        prof = None
        if sp:
            prof = sorted(kv[l2] for l2 in sp)
        sharp[q] = dict(K=K, bound=K - q * q, maxk=max(kv),
                        n_attaining=len(att),
                        spread_through_extremal_line=bool(sp),
                        profile_on_that_spread=prof,
                        spread_sums_ok=(sum(kv[l2] for l2 in sp) == K) if sp else None)
        print("A q=%d" % q, json.dumps(sharp[q]))

    # ---------------- B. profile rigidity on the 55-set: sampled spreads
    bd = Board(7)
    kv = kvec(bd, Q7_55)
    K = 55
    c = K - (7 * 7 + 1)
    profdist = {}
    nsp = 0
    for _ in range(300):
        sp = spread_greedy(bd, rng)
        if not sp:
            continue
        nsp += 1
        vals = sorted((kv[l2] for l2 in sp), reverse=True)
        exc = tuple(v - 1 for v in vals if v > 1)
        profdist[str(exc)] = profdist.get(str(exc), 0) + 1
        assert sum(kv[l2] for l2 in sp) == K
    print("B q=7 55-set: spreads sampled", nsp, "excess profiles:", profdist)

    # ---------------- C. the first-moment identity, all lines, all three sets
    idcheck = {}
    for q, S in ((3, Q3_11), (5, Q5_29), (7, Q7_55)):
        b = Board(q)
        kv2 = kvec(b, S)
        K2 = len(set(S))
        c2 = K2 - (q * q + 1)
        j2 = [k - 1 for k in kv2]
        bad = 0
        for li in range(b.nl):
            pred = (q - 1) * j2[li] + c2
            if BL(b, j2, li) != pred:
                bad += 1
        # point form: sum_{p in L} e_p = 2q j_L + c
        e = [0] * b.np
        for l3, L in enumerate(b.lines):
            for p in L:
                e[p] += kv2[l3] - 1
        bad2 = 0
        for li, L in enumerate(b.lines):
            if sum(e[p] for p in L) != 2 * q * j2[li] + c2:
                bad2 += 1
        idcheck[q] = dict(K=K2, c=c2, violations_line_form=bad, violations_point_form=bad2)
        print("C q=%d" % q, json.dumps(idcheck[q]))

    # ---------------- D. ILP: sampled-spread relaxation at q=7, K=53 and 54
    from scipy.optimize import milp, LinearConstraint, Bounds
    import numpy as np
    b = bd
    sps = []
    for _ in range(2000):
        sp = spread_greedy(b, rng)
        if sp:
            sps.append(sp)
    sps = list({tuple(s) for s in sps})
    print("D sampled", len(sps), "distinct spreads of W(3,7)")
    feas = {}
    for K3 in (53, 54):
        c3 = K3 - 50
        A = np.zeros((len(sps) + 1, b.nl))
        for i, sp in enumerate(sps):
            for l3 in sp:
                A[i, l3] = 1
        A[-1, :] = 1
        lb = np.array([c3] * len(sps) + [(8 * K3 - 400)])
        ub = lb.copy()
        res = milp(c=np.zeros(b.nl), constraints=LinearConstraint(A, lb, ub),
                   integrality=np.ones(b.nl),
                   bounds=Bounds(np.zeros(b.nl), np.full(b.nl, c3)))
        feas[K3] = dict(status=res.status, success=bool(res.success),
                        message=str(res.message)[:80])
        print("D K=%d" % K3, json.dumps(feas[K3]))

    out = dict(sharp=sharp, profiles_q7_55=profdist,
               identity=idcheck, ilp_sampled=feas)
    with open("verify2.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print("wrote verify2.json")


if __name__ == "__main__":
    main()
