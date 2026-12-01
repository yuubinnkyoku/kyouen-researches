"""Final checks: sharpness at q=7, profile rigidity on the 55-set, ILP at q=7."""
from __future__ import annotations

import json

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

from gq import Board
from spread_theory import Q7_55, kvec
from spreads2 import spread_dfs


def main():
    rng = None
    bd = Board(7)
    kv = kvec(bd, Q7_55)
    K = 55
    c = K - 50
    out = {}

    # 1. sharpness: the extremal line (k = 6) carries a spread whose other 49 lines
    #    have exactly one point of C each.
    ext = [li for li in range(bd.nl) if kv[li] == K - 49]
    print("extremal lines (k=%d):" % (K - 49), ext)
    sp = spread_dfs(bd, forced=ext, nodecap=4_000_000, limit=1)
    pr = None
    if sp:
        pr = sorted(kv[l] for l in sp[0])
    out["sharp_q7"] = dict(extremal_lines=ext, found=bool(sp), profile=pr)
    print("1. sharpness q=7:", json.dumps(out["sharp_q7"]))

    # 2. profile rigidity on the 55-set over the sampled spreads
    smp = json.load(open("spreads_q7_sample.json"))
    dist = {}
    for s in smp:
        vals = sorted((kv[l] - 1 for l in s), reverse=True)
        exc = tuple(v for v in vals if v)
        dist[str(exc)] = dist.get(str(exc), 0) + 1
        assert sum(kv[l] for l in s) == K
    out["profile_q7_55"] = dist
    print("2. profiles on 60 sampled spreads (55-set):", json.dumps(dist))

    # 3. ILP with the sampled spreads: is the relaxation feasible at K = 53, 54?
    A = np.zeros((len(smp) + 1, bd.nl))
    for i, s in enumerate(smp):
        for l in s:
            A[i, l] = 1
    A[-1, :] = 1
    feas = {}
    for K2 in (53, 54):
        c2 = K2 - 50
        lb = np.array([c2] * len(smp) + [8 * K2 - 400])
        res = milp(c=np.zeros(bd.nl), constraints=LinearConstraint(A, lb, lb.copy()),
                   integrality=np.ones(bd.nl),
                   bounds=Bounds(np.zeros(bd.nl), np.full(bd.nl, c2)))
        feas[K2] = dict(status=int(res.status), success=bool(res.success))
        print("3. ILP sampled-spread relaxation K=%d:" % K2, json.dumps(feas[K2]))
    out["ilp_sampled_q7"] = feas

    # 4. q=3: uniformity of n(L,L') and of n1, exhaustively
    b3 = Board(3)
    sp3 = spread_dfs(b3, limit=10 ** 6)
    n1 = {}
    for s in sp3:
        for l in s:
            n1[l] = n1.get(l, 0) + 1
    import itertools
    pairs = {}
    for s in sp3:
        for a, b in itertools.combinations(sorted(s), 2):
            pairs[(a, b)] = pairs.get((a, b), 0) + 1
    skew = [(a, b) for a, b in itertools.combinations(range(b3.nl), 2)
            if not (set(b3.lines[a]) & set(b3.lines[b]))]
    vals = sorted({pairs.get(p, 0) for p in skew})
    out["q3_uniformity"] = dict(nspreads=len(sp3), n1_values=sorted(set(n1.values())),
                                skew_pairs=len(skew), n2_values=vals)
    print("4. q=3 uniformity:", json.dumps(out["q3_uniformity"]))
    json.dump(out, open("verify3.json", "w"), indent=1)
    print("wrote verify3.json")


if __name__ == "__main__":
    main()
