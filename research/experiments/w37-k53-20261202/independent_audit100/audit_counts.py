"""Audit of K1512 theorem R: double-plane counts N1, Nline, N2, N3. Fresh code."""
import json
from itertools import combinations

import numpy as np

from board import Board
from audit_dp import double_plane


def counts(b):
    n, q = b.n, b.q
    Dlist, Dset = [], set()
    for x in range(n):
        for y in b.adj[x]:
            if y < x:
                continue
            D = frozenset(double_plane(b, x, y))
            if D in Dset:
                continue
            Dset.add(D)
            Dlist.append(D)
    Bm = np.zeros((len(Dlist), n))
    for i, D in enumerate(Dlist):
        for p in D:
            Bm[i, p] = 1.0
    per_point = Bm.sum(0).astype(int)
    Lm = np.zeros((b.nlines, n))
    for li, L in enumerate(b.lines):
        for p in L:
            Lm[li, p] = 1.0
    BL = np.rint(Bm @ Lm.T)
    per_line = (BL == q + 1).sum(0)
    M = np.rint(Bm.T @ Bm).astype(np.int64)

    # representatives of each collinearity pattern, several each
    reps = {}
    want = 4
    for u, v, w in combinations(range(n), 3):
        k = (b.collinear(u, v) + b.collinear(u, w) + b.collinear(v, w))
        reps.setdefault(k, [])
        if len(reps[k]) < 5:
            reps[k].append((u, v, w))
        if sum(1 for kk in reps if len(reps[kk]) >= 5) == want:
            break
    tri = {}
    for k, lst in sorted(reps.items()):
        vals = []
        for (u, v, w) in lst:
            vals.append(int(round(Bm[:, u] @ Bm[:, v] * 0 + Bm[:, u] @ (Bm[:, v] * Bm[:, w]))))
        tri[k] = dict(reps=lst[:3], values=sorted(set(vals)))
    # combinatorial numbers of triples per pattern
    nline = b.nlines
    t3 = nline * (q + 1) * q * (q - 1) // 6                   # collinear triple
    t2 = n * ((q + 1) * q // 2) * q * q                       # exactly 2 coll. pairs
    ntrip = n * (n - 1) * (n - 2) // 6
    pair_multiplicity = b.npairs * (n - (q + 1))
    t1 = pair_multiplicity - 2 * t2 - 3 * t3
    t0 = ntrip - t1 - t2 - t3
    # sum rule:  sum over triples of #{D containing it} = #D * C(|D|,3)
    sizeD = sorted({len(D) for D in Dlist})
    assert len(sizeD) == 1
    s = sizeD[0]
    lhs = sum(t * tri[k]["values"][0] for k, t in
              ((3, t3), (2, t2), (1, t1), (0, t0)))
    rhs = len(Dlist) * s * (s - 1) * (s - 2) // 6
    # pair split
    Mcol = M[b.adj[0][0], 0]
    ncand = None
    for p in range(n):
        for r in range(p + 1, n):
            if not b.collinear(p, r):
                ncand = int(M[r, p])
                break
        if ncand is not None:
            break
    return dict(n_planes=len(Dlist), size_D=sizeD, N1=sorted(set(per_point.tolist())),
                Nline=sorted(set(per_line.tolist())),
                N2_collinear=int(Mcol), N2_noncollinear=ncand,
                N3=tri, triple_totals=dict(line=t3, two=t2, one=t1, zero=t0,
                                           total=ntrip),
                sum_rule=dict(lhs=int(lhs), rhs=int(rhs), ok=int(lhs) == int(rhs)),
                identity_2968=(int(per_point[0]) * n == len(Dlist) * s),
                n_collinear_pairs=b.npairs,
                n_noncollinear_pairs=n * (n - 1) // 2 - b.npairs)


out = {}
for q in (3, 5, 7):
    b = Board(q)
    c = counts(b)
    out[q] = c
    print(f"q={q}: #D={c['n_planes']} |D|={c['size_D']} N1={c['N1']} "
          f"Nline={c['Nline']} N2={c['N2_collinear']}/{c['N2_noncollinear']}")
    print(f"   N3 by pattern (0,1,2,3 collinear pairs): " +
          str({k: v['values'] for k, v in c['N3'].items()}))
    print(f"   triple totals {c['triple_totals']}")
    print(f"   sum rule {c['sum_rule']}  2968*400=11200*106 -> {c['identity_2968']}")
json.dump({str(k): v for k, v in out.items()}, open("counts_results.json", "w"),
          indent=1, default=str)
print("wrote counts_results.json")
