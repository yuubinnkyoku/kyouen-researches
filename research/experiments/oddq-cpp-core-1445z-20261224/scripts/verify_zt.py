#!/usr/bin/env python3
"""Class-level rank-1 test: T(c,Q)*Zt(c,Q) = f(c)*W(Q)?"""
import sys, itertools
sys.path.insert(0, '.')
from anchor_full import extract
from probe_t3proof import chi

for q in [5, 7, 11, 13, 17, 19, 23]:
    r = extract(q)
    ncls = r['ncls']; d = r['d']; h = r['h']
    pairs = r['pair_reps']; Zt = r['Zt']; tgl = r['tgl']
    pair_of = r['pair_of']
    # sanity: Zt in GF(q) (not None), nonzero where expected
    none_cnt = sum(1 for v in Zt.values() if v is None)
    zero_cnt = sum(1 for v in Zt.values() if v == 0)
    # build TZ(c,Q) = T*Zt for pair_of(Q) != pair_of(c)
    TZ = {}
    for c in range(ncls):
        for Q in pairs:
            if pair_of[str(Q)] == pair_of[str(c)]:
                continue
            T = (tgl[str(Q)] - tgl[str(c)]) % q
            if T == 0 or Zt[f"{c}|{Q}"] in (None, 0):
                continue
            TZ[(c, Q)] = (T * Zt[f"{c}|{Q}"]) % q
    # rank-1 test in exact GF(q) sense: TZ(c,Q)*TZ(c2,Q2) == TZ(c,Q2)*TZ(c2,Q) ?
    bad = 0; tot = 0
    keys = list(TZ)
    for (c1, Q1) in keys:
        for (c2, Q2) in keys:
            if (c1, Q2) in TZ and (c2, Q1) in TZ:
                tot += 1
                if (TZ[(c1, Q1)] * TZ[(c2, Q2)]) % q != (TZ[(c1, Q2)] * TZ[(c2, Q1)]) % q:
                    bad += 1
    # chi-level: chi(TZ(c,Q)) c-independent per Q?
    badchi = 0; totq = 0
    for Q in pairs:
        chis = {chi(q, TZ[(c, Q)]) for c in range(ncls) if (c, Q) in TZ}
        totq += 1
        if len(chis) > 1:
            badchi += 1
    print(f"q={q}: Zt None={none_cnt} zero={zero_cnt} |TZ|={len(TZ)} exact-rank1 {bad}/{tot} chi-c-indep_fail={badchi}/{totq}")
