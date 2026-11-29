#!/usr/bin/env python3
"""Generate the full bounds table JSON for the kit."""
import sys, json
sys.path.insert(0, 'scripts')
from capmin2 import basic_bound_min_k, maxsum_pairs

def entry(q, k):
    M = k * (k - 1) // 2
    h = k // 2
    cap_capacity = (q + 1) * h
    if M > cap_capacity:
        return {'q': q, 'k': k, 'verdict': 'no-such-cap',
                'reason': 'direction capacity C(k,2) <= (q+1)*floor(k/2) violated',
                'M': M, 'capacity': cap_capacity}
    s_max = maxsum_pairs(M, h, q + 1)
    assert s_max >= 0
    P2 = M * (M - 1) // 2 - k * ((k - 1) * (k - 2) // 2) - s_max
    if P2 < 0:
        P2 = 0
    lhs = M * (q - 2) - (q * q - k)
    rhs = (2 * P2 + h - 1) // h
    infeasible = lhs * h < 2 * P2
    basic_infeasible = lhs < 0
    return {'q': q, 'k': k, 'M': M, 'h': h, 'maxsum_Csc': s_max, 'P2min': P2,
            'lhs': lhs, 'rhs_ceil': rhs,
            'verdict': ('infeasible-basic' if basic_infeasible else
                        ('infeasible-pair' if infeasible else 'open')),
            'basic_bound_min_k': basic_bound_min_k(q)}

def main():
    out = {'lemmaA': 'C(k,2)(q-2) >= q^2-k',
           'lemmaB_capacity': 'C(k,2) <= (q+1)*floor(k/2) (else no k-cap exists)',
           'lemmaC': '(M(q-2)-(q^2-k))*h >= 2*P2min, h=floor(k/2), '
                     'P2min=C(M,2)-k*C(k-1,2)-maxsum_C(s_c,2)',
           'rows': []}
    for q in (4, 5, 8, 9, 16, 32):
        for k in range(3, 17):
            out['rows'].append(entry(q, k))
    json.dump(out, open(sys.argv[1], 'w'), indent=1)
    summ = {}
    for q in (4, 5, 8, 9, 16, 32):
        m = None
        for r in out['rows']:
            if r['q'] == q and r['verdict'] == 'open':
                m = r['k']
                break
        summ[str(q)] = m
    out['min_admissible_k'] = summ
    print(json.dumps(summ))

if __name__ == '__main__':
    main()
