#!/usr/bin/env python3
"""FINAL CORE verification with correct sign representation.
Claims:
 (A) chi(Zt(c,Q)) == (-1)^c * eps(Q-c) * eps(d-c-Q)      [identity ii]
 (B) chi(z_a(Q)) * (-1)^[Q>d]  is a single global constant over all (a,Q)
 (C) that constant == -chi(c*/2)  where c* = m2*g2^{-d}
"""
import sys
sys.path.insert(0, '.')
from anchor_full import extract
from probe_t3proof import chi

def sgn(x, q):
    # normalize to +1/-1 python ints
    v = x % q
    return 1 if v == 1 else -1

for q in [5, 7, 11, 13, 17, 19, 23]:
    r = extract(q)
    ncls = r['ncls']; d = r['d']; h = r['h']
    pairs = r['pair_reps']; Zt = r['Zt']; tgl = r['tgl']
    pair_of = r['pair_of']; eps = r['eps']
    detY1 = r['detY1']; NY1 = r['NY1']; ta = r['ta']
    rows = r['rows']; tau_of = r['tau_of']
    cstar = r['cstar_gfq']
    # (A)
    badA = totA = 0
    for c in range(ncls):
        for Q in pairs:
            u = (Q - c) % (q + 1); u2 = (d - c - Q) % (q + 1)
            if u == 0 or u2 == 0:
                continue
            z = Zt[f"{c}|{Q}"]
            if z in (None, 0):
                continue
            totA += 1
            lhs = chi(q, z)
            rhs = sgn((pow(-1, c, q) * eps[str(u)] * eps[str(u2)]) % q, q)
            if lhs != rhs:
                badA += 1
    # (B)
    vals = set(); totB = 0
    for a in rows:
        for Q in pairs:
            if Q == tau_of[a]:
                continue
            dQ = detY1[f"{a}|{Q}"]; dQ2 = detY1[f"{a}|{(d - Q) % ncls}"]
            N = NY1[str(a)]; t = (ta[str(a)] + tgl[str(Q)]) % q
            if dQ in (None, 0) or dQ2 in (None, 0) or N in (None, 0) or t == 0:
                continue
            z = (dQ * dQ2 % q) * N % q * t % q
            totB += 1
            vals.add(chi(q, z) * (1 if Q <= d else -1))
    # (C)
    inv2 = (q + 1) // 2
    pred_const = -chi(q, (cstar * inv2) % q) if cstar is not None else None
    okC = (list(vals) == [pred_const]) if (len(vals) == 1 and pred_const is not None) else False
    print(f"q={q}: (A) chiZt-identity bad={badA}/{totA} | (B) chi(z)*(-1)^[Q>d] values={sorted(vals)} (n={totB}) | (C) const==-chi(c*/2)={okC} (c*={cstar}, pred={pred_const})")
