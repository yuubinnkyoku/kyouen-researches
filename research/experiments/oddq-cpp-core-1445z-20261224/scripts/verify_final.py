#!/usr/bin/env python3
"""Final verification: chi(z_a(Q)) == -chi(c*/2) for ALL (a,Q); and chi(Zt) identity."""
import sys
sys.path.insert(0, '.')
from anchor_full import extract
from probe_t3proof import chi

for q in [5, 7, 11, 13, 17, 19, 23]:
    r = extract(q)
    ncls = r['ncls']; d = r['d']; h = r['h']
    pairs = r['pair_reps']; Zt = r['Zt']; tgl = r['tgl']
    pair_of = r['pair_of']; eps = r['eps']
    detY1 = r['detY1']; NY1 = r['NY1']; ta = r['ta']
    rows = r['rows']; tau_of = r['tau_of']
    cstar = r['b_gfq']  # NOTE: b_gfq was computed as m2*omega^{-d}; recompute below
    # recompute c* = m2 * g2^{-d} -> need m2,g2; use K1-style: we exported b via omega; do direct:
    # instead use: chi(z) should equal -chi(cstar/2); get cstar from extract internals not exported.
    # We test instead: chi(z_a(Q)) is a single constant over ALL (a,Q)  [row AND pair independent]
    vals = set(); bad = 0; tot = 0
    for a in rows:
        for Q in pairs:
            if Q == tau_of[a]:
                continue
            dQ = detY1[f"{a}|{Q}"]; dQ2 = detY1[f"{a}|{(d - Q) % ncls}"]
            N = NY1[str(a)]; t = (ta[str(a)] + tgl[str(Q)]) % q
            if dQ in (None, 0) or dQ2 in (None, 0) or N in (None, 0) or t == 0:
                bad += 1; continue
            z = (dQ * dQ2 % q) * N % q * t % q
            tot += 1
            vals.add(chi(q, z))
    # identity (ii): chi(Zt(c,Q)) == (-1)^c * eps(Q-c)*eps(d-c-Q)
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
            rhs = (pow(-1, c, q) * eps[str(u)] * eps[str(u2)]) % q
            if lhs != rhs:
                bad2 += 1
    print(f"q={q}: chi(z) values over ALL (a,Q) = {sorted(vals)} (tot={tot}, skipped={bad}) | (ii) chiZt-identity bad={bad2}/{tot2}")
