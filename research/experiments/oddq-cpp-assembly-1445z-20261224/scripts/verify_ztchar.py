#!/usr/bin/env python3
"""Verify the ZT-CHAR closed form:

  chi(Ztilde(c,Q)) = (-1)^{c + m} * chi(Cstar) * eps[u1] * eps[u2]

where u1 = (Q-c) mod (q+1) in [1,q], u2 = (d-c-Q) mod (q+1) in [1,q],
m = (u1 + u2 - (d - 2c)) / (q+1)  (integer wrap count),
Cstar = omega^{-d} * g_d^{(q-1)/2} in GF(q),
eps[u] = eta(1-theta^u) * omega^{u-h} in {+-1} (as GF(q) elements).

Derivation (elementary): eta restricted to GF(q)* is chi; factor eta(Ztilde)
multiplicatively over K*, use eta(1-theta^u) = eps[u]*omega^{h-u} with the
reduced lift u in [1,q], and omega^{q+1} = -1 to absorb the wrap difference
between (u1+u2) and (d-2c).
"""
import sys
sys.path.insert(0, '.')
from anchor_full import extract
from probe_t3proof import chi


def sgn(x, q):
    v = x % q
    return 1 if v == 1 else -1


def main():
    allbad = 0
    for q in [5, 7, 11, 13, 17, 19, 23]:
        r = extract(q)
        ncls = r['ncls']; d = r['d']; h = r['h']
        pairs = r['pair_reps']; Zt = r['Zt']
        eps = r['eps']; Cstar = r['Cstar']
        chiC = chi(q, Cstar) if Cstar not in (None, 0) else None
        bad = tot = 0
        m_census = {}
        for c in range(ncls):
            for Q in pairs:
                if Q == c or Q == (d - c) % ncls:
                    continue
                z = Zt[f"{c}|{Q}"]
                if z in (None, 0):
                    continue
                u1 = (Q - c) % (q + 1)
                u2 = (d - c - Q) % (q + 1)
                if u1 == 0 or u2 == 0 or u1 > q or u2 > q:
                    continue
                m = (u1 + u2 - (d - 2 * c)) // (q + 1)
                assert (u1 + u2 - (d - 2 * c)) % (q + 1) == 0
                e1 = eps[str(u1)]; e2 = eps[str(u2)]
                if e1 in (None, 0) or e2 in (None, 0):
                    continue
                pred = sgn(((-1) ** (c + m)) * ((e1 * e2) % q), q) * chiC
                tot += 1
                m_census[m] = m_census.get(m, 0) + 1
                if chi(q, z) != pred:
                    bad += 1
        allbad += bad
        print(f"q={q}: ZT-CHAR bad={bad}/{tot}  chi(Cstar)={chiC}  m-census={dict(sorted(m_census.items()))}")
    print("ALL BAD:", allbad)


if __name__ == "__main__":
    main()
