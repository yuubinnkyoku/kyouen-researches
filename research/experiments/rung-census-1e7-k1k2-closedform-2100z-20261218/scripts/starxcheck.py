"""Integer cross-check for S10f: for coprime (A,B), A > B >= 1, opposite
parity, A <= AMAX (primality of p NOT required):
 (a) coordinate identity: peval(poly, A/B) * B^4 == integer formula
     (M=p^2, x1=2ABp, x2=4AB(A^2-B^2), h1=(A^2-B^2)p,
      h2=|A^4-6A^2B^2+B^4| with region sign) for all 5 base polys and all
     26 candidate elements (per-candidate max vs integer C_j);
 (b) W from integer candidates == W from polynomial evaluation * B^4;
 (c) dangerous check: W in {2M, 2h1, 2h2} -> expect 0;
 (d) viol_at (Boolean formula) at t=A/B agrees with integer W == 2h_k.
Independent of the Sturm/cell machinery (pure integer arithmetic)."""
import math
import sys
import os
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from poly import peval
from starverify import region_polys, viol_at, CAND_NAMES

F = Fraction


def integer_data(A, B):
    p = A * A + B * B
    M = p * p
    x1 = 2 * A * B * p
    x2 = 4 * A * B * (A * A - B * B)
    h1 = (A * A - B * B) * p
    s = A ** 4 - 6 * A * A * B * B + B ** 4
    h2 = abs(s)
    region = 'Rminus' if s < 0 else 'Rplus'
    mx = max(x1, x2); mh = max(h1, h2); nh = min(h1, h2)
    C1 = max(mx, M + mh); C2 = max(mx + x2, M + h1); C3 = max(x1 + mx, M + h2)
    C4 = max(2 * mx, M - nh); C5a = max(x1 + mx, h1 + mh)
    C5c = max(x2 + mx, h2 + mh); C8 = max(2 * x1, M + h1)
    C9 = max(2 * x2, M + h2)
    W = min(C1, C2, C3, C4, C5a, C5c, C8, C9)
    return dict(p=p, M=M, x1=x1, x2=x2, h1=h1, h2=h2, s=s, region=region,
                W=W, cands_int={'C1': C1, 'C2': C2, 'C3': C3, 'C4': C4,
                                'C5a': C5a, 'C5c': C5c, 'C8': C8, 'C9': C9})


def main(AMAX=400):
    fails = {'coord': 0, 'W': 0, 'danger': 0, 'formula': 0}
    units = 0
    prime_units = 0
    for A in range(2, AMAX + 1):
        for B in range(1, A):
            if (A + B) % 2 == 0 or math.gcd(A, B) != 1:
                continue
            units += 1
            d = integer_data(A, B)
            t = F(A, B)
            B4 = B ** 4
            P = region_polys(d['region'])
            vals = {}
            for name in ('M', 'x1', 'x2', 'h1', 'h2'):
                pv = peval(P[name], t) * B4
                if pv != d[name]:
                    fails['coord'] += 1
                vals[name] = pv
            for j in CAND_NAMES:
                elems = []
                for idx, e in enumerate(P['cands'][j]):
                    pv = peval(e, t) * B4
                    elems.append(pv)
                    vals[(j, idx)] = pv
                if max(elems) != d['cands_int'][j]:
                    fails['coord'] += 1
            Wpoly = min(max(vals[(j, idx)]
                            for idx in range(len(P['cands'][j])))
                        for j in CAND_NAMES)
            if Wpoly != d['W']:
                fails['W'] += 1
            if d['W'] in (2 * d['M'], 2 * d['h1'], 2 * d['h2']):
                fails['danger'] += 1
                print(f'  DANGEROUS integer: A={A} B={B} W={d["W"]}')
            for k in (1, 2):
                if viol_at(P, vals, k) != (d['W'] == 2 * d['h1'] and k == 1 or
                                          d['W'] == 2 * d['h2'] and k == 2):
                    fails['formula'] += 1
    print(f'units: {units} (A <= {AMAX}, coprime, opposite parity, '
          f'primality not required)')
    print(f'coordinate identity failures: {fails["coord"]}')
    print(f'W poly-vs-integer failures: {fails["W"]}')
    print(f'dangerous (W in {{2M,2h1,2h2}}): {fails["danger"]}')
    print(f'formula-vs-integer disagreements: {fails["formula"]}')
    return fails


if __name__ == '__main__':
    main()
