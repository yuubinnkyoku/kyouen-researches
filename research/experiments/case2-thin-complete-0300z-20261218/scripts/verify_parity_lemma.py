#!/usr/bin/env python3
"""2-adic parity lemma for case-2 candidates — machine verification over the
complete 0300z enumeration (532 saturations).

LEMMA (proved by hand in the kit README addendum; this script only checks that
the published complete-enumeration data satisfies the lemma's predictions,
and that the parametrization identity M = (Q^2+t^2)(2m^2-2m+1) holds):

  For a primitive case-2 candidate (q0 = 2Q, offset t, m >= 2):
    M = (Q^2 + t^2) * (2m^2 - 2m + 1),   second factor always ODD,
    primitivity gcd(a,b,q0)=1 excludes Q,t both even
      (Q,t both even => a,b both even => gcd >= 2 with even q0),
  hence v2(M) = v2(Q^2 + t^2) and:
    (P1) q0 = 0 mod 4  (Q even)  => t odd  => M ODD        [forced]
    (P2) q0 = 2 mod 4  (Q odd), t even                    => M ODD
    (P3) q0 = 2 mod 4  (Q odd), t odd  => Q^2+t^2 = 2 mod 8 => v2(M) = 1 EXACTLY
  In particular v2(M) in {0,1} always, and the census parity
  (218 v2=1 + 314 odd) is fully predicted by (q0 mod 4, t mod 2).

Checks (all must PASS):
  C1 identity: M == (Q^2+t^2)*(2m^2-2m+1) for all hits
  C2 no (Q even, t even) hit exists (primitivity)
  C3 published v2 field == v2(M) recomputed from M
  C4 prediction match: v2==1 iff (Q odd and t odd), else v2==0
  C5 q0 = 0 mod 4 => v2 == 0 (all 132 such hits are odd-M)
  C6 Q,t both odd => (Q^2+t^2) % 8 == 2 (exactness of v2 = 1)
"""
import json, sys, os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, 'outputs', 'parity-lemma-check.json')

def v2(x):
    v = 0
    while x % 2 == 0:
        x //= 2
        v += 1
    return v

def main():
    with open(os.path.join(HERE, 'outputs', 'scan-case2-thin.json')) as f:
        hits = json.load(f)['hits']
    assert len(hits) == 532, len(hits)

    c1 = c2 = c3 = c4 = c5 = c6 = 0
    tab = {}
    for h in hits:
        q0, m, t, M, v2f = h['q0'], h['m'], h['t'], h['M'], h['v2']
        Q = q0 // 2
        B = 2 * m * m - 2 * m + 1
        F = Q * Q + t * t
        # C1 parametrization identity
        if F * B == M:
            c1 += 1
        # C2 primitivity excludes (Q even, t even)
        if Q % 2 == 0 and t % 2 == 0:
            c2 += 1  # violations counted (must stay 0)
        # C3 v2 field consistency
        if v2(M) == v2f and v2(M) == v2(F) and B % 2 == 1:
            c3 += 1
        # C4 prediction
        pred = 1 if (Q % 2 == 1 and t % 2 == 1) else 0
        if v2f == pred:
            c4 += 1
        # C5 q0 = 0 mod 4 forces odd M
        if q0 % 4 == 0 and v2f == 0:
            c5 += 1
        # C6 exactness mod 8
        if Q % 2 == 1 and t % 2 == 1 and F % 8 == 2:
            c6 += 1
        key = (Q % 2, t % 2, v2f)
        tab[str(key)] = tab.get(str(key), 0) + 1

    n_q0mod0 = sum(1 for h in hits if h['q0'] % 4 == 0)
    n_bothodd = sum(1 for h in hits if (h['q0'] // 2) % 2 == 1 and h['t'] % 2 == 1)
    checks = {
        'C1_identity_M_eq_(Q2+t2)(2m2-2m+1)': {'pass': c1 == 532, 'count': c1},
        'C2_no_Qeven_teven_hit': {'pass': c2 == 0, 'violations': c2},
        'C3_v2_field_eq_v2(M)_eq_v2(Q2+t2)_B_odd': {'pass': c3 == 532, 'count': c3},
        'C4_prediction_v2_eq_1_iff_Qodd_todd': {'pass': c4 == 532, 'count': c4},
        'C5_q0_0mod4_forces_odd_M': {'pass': c5 == n_q0mod0, 'count': c5, 'total': n_q0mod0},
        'C6_Qodd_todd_F_2mod8': {'pass': c6 == n_bothodd, 'count': c6, 'total': n_bothodd},
    }
    res = {
        'lemma': 'case-2 2-adic parity: v2(M)=v2(Q^2+t^2); q0=0mod4 => M odd forced; q0=2mod4 => t parity decides; v2=1 exact via Q^2+t^2=2 mod 8',
        'nHits': len(hits),
        'censusTable_(Q%2,t%2,v2)->count': tab,
        'census': {'v2_1': sum(1 for h in hits if h['v2'] == 1),
                   'odd': sum(1 for h in hits if h['v2'] == 0)},
        'checks': checks,
        'allPass': all(c['pass'] for c in checks.values()),
    }
    with open(OUT, 'w') as f:
        json.dump(res, f, indent=2, ensure_ascii=False)
        f.write('\n')
    print(json.dumps(res, indent=2, ensure_ascii=False))
    sys.exit(0 if res['allPass'] else 1)

main()
