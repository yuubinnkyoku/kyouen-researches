#!/usr/bin/env python3
"""Constancy probe (pure arithmetic, all odd d):
On xi=1 pairs (Q == (P+h)%ncls, i.e. (P+h)%ncls < (d-P-h)%ncls), is
    kappa(P) := (-1)^{1+[Q>=h]+[Q>d]}
constant over all such pairs?  And does the constant have a closed form
in (q,d)?  (If constant for all odd d, the constancy is arithmetic.)
Also record the constant per (q,d) to look for its closed form.
"""
def probe(q):
    ncls = q + 1
    h = ncls // 2
    results = {}
    for d in range(1, ncls, 2):
        pairs = sorted(set(min(i, (d - i) % ncls) for i in range(ncls)))
        vals = set()
        for P in pairs:
            Q = min((P + h) % ncls, (d - P - h) % ncls)
            if Q != (P + h) % ncls:
                continue  # xi=0 pair
            vals.add((-1) ** (1 + (1 if Q >= h else 0) + (1 if Q > d else 0)))
        if vals:
            results[d] = (len(vals) == 1, vals.pop())
        else:
            results[d] = (True, None)  # empty xi=1 set
    return results


for q in [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]:
    res = probe(q)
    nonconst = [d for d, (c, v) in res.items() if not c]
    consts = {}
    for d, (c, v) in res.items():
        if v is not None:
            consts.setdefault(v, []).append(d)
    print(f"q={q}: nonconst {nonconst}  const +1 at d={consts.get(1, [])[:12]}  "
          f"const -1 at d={consts.get(-1, [])[:12]}  empty at d={[d for d,(c,v) in res.items() if v is None]}")
