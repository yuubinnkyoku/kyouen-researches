#!/usr/bin/env python3
"""Counterexample search: odd M' with an admissible class at even Q.

Result: oddHit(2k) = {} is NOT a theorem.
  - Q=4 (4|Q):    M'=325  rho=(2,3) size 6 primitive  (first hit)
  - Q=6 (2||Q):   M'=4225 rho=(3,2) size 6 primitive  (first hit, Q=2 mod 4)
  - Q=4 census: 230 odd M' < 20000 with an admissible class.
For the 17 band targets (Q in [130,198], Q=2 mod 4), oddHit={} was machine-
verified in range by the Node all-parity xcheck (K2594 kit). For fixed Q and
M' -> infinity, congruence coincidences (Q | a-a', Q | b-b') become plentiful
once sqrt(M') >> Q, so no universal nonexistence holds; whether hits occur
below a given cap is empirical.
"""
import json
from wv2core import reps_of, classes_of, primitive, ncut5_of_class

def first_hit(Qs, Mmax):
    for M in range(5, Mmax, 2):
        reps = reps_of(M)
        if len(reps) < 20:
            continue
        for Q in Qs:
            for rho, rl in classes_of(M, Q, reps).items():
                if len(rl) >= 5 and primitive(rho, Q):
                    n = ncut5_of_class(M, Q, rl)
                    return {'M': M, 'Q': Q, 'rho': list(rho), 'size': len(rl),
                            'ncut5': n}
    return None

def main():
    out = {}
    h4 = first_hit([4], 200000)
    h6 = first_hit(range(6, 402, 4), 500000)
    out['firstHit_Q4'] = h4
    out['firstHit_Q2mod4'] = h6
    cnt = 0
    for M in range(5, 20000, 2):
        reps = reps_of(M)
        if len(reps) < 20:
            continue
        cl = classes_of(M, 4, reps)
        if any(len(rl) >= 5 and primitive(r, 4) for r, rl in cl.items()):
            cnt += 1
    out['Q4_census_Mlt20000'] = cnt
    out['conclusion'] = ("oddHit(2k)={} is a range-dependent empirical fact, "
                         "not a theorem; band inequality application to "
                         "first(2k) remains conditional (discharged in range "
                         "for the 17 targets by Node all-parity xcheck)")
    json.dump(out, open('out-oddhit.json', 'w'), indent=1)
    print(json.dumps(out, indent=1))

if __name__ == '__main__':
    main()
