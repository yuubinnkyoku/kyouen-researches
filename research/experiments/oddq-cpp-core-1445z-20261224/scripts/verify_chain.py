#!/usr/bin/env python3
"""Verify intermediate identities of the CORE proof chain."""
import sys
sys.path.insert(0, '.')
from anchor_full import extract
from probe_t3proof import chi

for q in [5, 7, 11, 13, 17, 19, 23]:
    r = extract(q)
    ncls = r['ncls']; d = r['d']; h = r['h']
    pairs = r['pair_reps']; Zt = r['Zt']; tgl = r['tgl']
    pair_of = r['pair_of']; eps = r['eps']; epsp = r['epsp']
    b = r['b_gfq']; K1 = r['K1']; Cstar = r['Cstar']
    # (iv) conjecture m2*omega^d in GF(q)
    conj = 'OK' if b is not None else 'FAIL'
    # (i) eps(u)*epsp(u) == eps(2u mod q+1)
    bad1 = 0
    for u in range(1, q + 1):
        u2 = (2 * u) % (q + 1)
        lhs = (eps[str(u)] * epsp[str(u)]) % q
        rhs = eps[str(u2)] if u2 != 0 else None
        if u2 == 0 or rhs is None or lhs != rhs:
            bad1 += 1
    # (ii) chi(Zt(c,Q)) == Cstar*(-1)^c*eps(Q-c)*eps(d-c-Q)
    bad2 = tot2 = 0
    for c in range(ncls):
        for Q in pairs:
            if pair_of[str(Q)] == pair_of[str(c)]:
                continue
            u = (Q - c) % (q + 1); u2 = (d - c - Q) % (q + 1)
            if u == 0 or u2 == 0:
                continue
            z = Zt[f"{c}|{Q}"]
            if z in (None, 0):
                continue
            tot2 += 1
            lhs = chi(q, z)
            rhs = (Cstar * pow(-1, c, q) * eps[str(u)] * eps[str(u2)]) % q
            if lhs != rhs:
                bad2 += 1
    # (iii) chi(T*Zt) == K1*chi(b/2)*eps(2*(d-c-Q))
    bad3 = tot3 = 0
    inv2 = (q + 1) // 2
    chi_b2 = chi(q, (b * inv2) % q) if b is not None else None
    if b is None:
        print(f"q={q}: b_gfq is None (conjecture m2*w^d in GF(q) FAILED); K1={K1} Cstar={Cstar}")
        continue
    for c in range(ncls):
        for Q in pairs:
            if pair_of[str(Q)] == pair_of[str(c)]:
                continue
            u = (Q - c) % (q + 1); u2 = (d - c - Q) % (q + 1)
            w = (2 * u2) % (q + 1)
            if u == 0 or u2 == 0 or w == 0:
                continue
            z = Zt[f"{c}|{Q}"]
            T = (tgl[str(Q)] - tgl[str(c)]) % q
            if z in (None, 0) or T == 0:
                continue
            tot3 += 1
            lhs = chi(q, (T * z) % q)
            rhs = (K1 * chi_b2 * eps[str(w)]) % q
            if lhs != rhs:
                bad3 += 1
    # (v) is eps(2*(d-c-Q)) really c-independent per Q on sec domain?
    bad5 = 0
    for Q in pairs:
        vals = set()
        for c in range(ncls):
            if pair_of[str(Q)] == pair_of[str(c)]:
                continue
            u2 = (d - c - Q) % (q + 1); w = (2 * u2) % (q + 1)
            if u2 == 0 or w == 0:
                continue
            vals.add(eps[str(w)])
        if len(vals) > 1:
            bad5 += 1
    print(f"q={q}: m2w^d={conj} | (i)eps*epsp=eps2 bad={bad1} | (ii)chiZt bad={bad2}/{tot2} | (iii)chiTZt bad={bad3}/{tot3} | (v)eps2-c-indep fail={bad5}/{len(pairs)}")
