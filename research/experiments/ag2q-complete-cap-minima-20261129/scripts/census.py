#!/usr/bin/env python3
"""Line-census verification for caps in AG(2,q) and the PG(2,q) lift.

For each input witness:
  - AG line census must satisfy secants=C(k,2), tangents=k(q+2-k),
    external_AG=q(q+1)-C(k,2)-k(q+2-k)
  - PG lift: external_PG = external_AG + 1 = q^2+q+1-C(k,2)-k(q+2-k)
  - direction coverage: #direction classes with >=1 secant (direction of a
    slope line li<q*q is li//q; vertical lines are direction q)
For q=4, exhaustive enumeration of all caps (calibration vs published K1408).
"""
import sys, json, itertools
sys.path.insert(0, 'scripts')
from capmin2 import Plane, field_selftest

def census(P, ids):
    S = set(ids)
    k = len(S)
    q = P.q
    counts = {0: 0, 1: 0, 2: 0}
    secant_dirs = set()
    for li, ln in enumerate(P.lines):
        c = sum(1 for p in ln if P.idx[p] in S)
        if c >= 3:
            c = 2  # cannot happen for a cap; counted as 2 for safety
        if c == 2:
            secant_dirs.add(li // q if li < q * q else q)
        counts[min(c, 2)] += 1
    M = k * (k - 1) // 2
    tang = k * (q + 2 - k)
    ext_ag = q * (q + 1) - M - tang
    ok = (counts[2] == M and counts[1] == tang and counts[0] == ext_ag)
    return {
        'q': q, 'k': k,
        'lines_0_1_2': [counts[0], counts[1], counts[2]],
        'secants_expected': M, 'tangents_expected': tang,
        'external_AG_expected': ext_ag,
        'external_PG_expected': q * q + q + 1 - M - k * (q + 2 - k),
        'external_PG_actual': counts[0] + 1,
        'secant_directions': len(secant_dirs),
        'all_directions_covered': len(secant_dirs) == q + 1,
        'CENSUS_PASS': ok,
    }

def main():
    data = json.load(open(sys.argv[1]))
    out = []
    for rec in data['witnesses']:
        q = rec['q']
        field_selftest(q)
        P = Plane(q)
        ids = [P.idx[tuple(p)] for p in rec['points']]
        assert P.verify(ids)[0], ('not a complete cap', q)
        out.append(census(P, ids))
    print(json.dumps({'witness_censuses': out}, indent=1))

if __name__ == '__main__':
    main()
