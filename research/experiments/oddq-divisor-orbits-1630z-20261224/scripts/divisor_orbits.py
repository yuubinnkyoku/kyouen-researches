"""DIVISOR-ORBIT-ZEROSUM numerical verification (K3204, session 1630z).

Theorem (proved; full proof in the K3204 item):
  q an odd prime, C'-rigid data (cprime_data.extract): ncls = q+1 = 2h
  classes Z/ncls, involution parameter d (odd, K3177), class pairs
  T = {P_i = {i, (d-i) mod ncls}} with t-values tP in Z/q.
  For 1 <= M <= ncls let iota: a -> d - a act on Z/M; its orbits
  {r, d-r mod M} partition Z/M and, via i mod M, partition T into blocks
    B_[r] = {P_i : i mod M in the iota-orbit of r}.
  (Well defined: the two classes i, d-i of a pair reduce to iota-paired
   residues mod M, so a pair never straddles two orbits; every pair lies
   in exactly one block.)
  THEOREM (DIVISOR-ORBIT-ZEROSUM): if M is a PROPER divisor of ncls
  (M | ncls, M < ncls) then every block is tP-zero-sum:
      sum_{P in B_[r]} tP[P] == 0 in Z/q.
  Proof ingredients (as in K3199 SECTOR-ZEROSUM, generalized from M=3):
    (1) zeta^h = -1 (ncls = 2h) gives tP(pair(c)) = -T(c+h) = T(c) for the
        fiber function T(c) = Tr(m2*zeta^c)/2 on classes,
    (2) fiber constancy T(c) = T(d-c) (K3099 Lemma MU) gives
        sum_B tP = (1/2) sum_{c in C_B} T(c) with C_B = O_r u O_{d-r}
        (classes reducing into the orbit),
    (3) geometric series sum_{c in O_r} zeta^c = 0 (zeta^M != 1 because
        M < ncls and zeta has order ncls) kills both class-orbit sums.
  CONVERSE (empirical, this script): for M in 1..ncls that is NOT a
  proper divisor, at least one block fails the zero-sum, at every prime
  tested. So "all blocks zero-sum" holds exactly for the proper divisors.

Checks:
  DO0 pair-data sanity: i2 == d-P mod ncls, P != i2, classes partition.
  DO1 block partition sanity: every pair in exactly one block; for
     M | ncls the block sizes are ncls/M pairs (2-orbits) resp.
     ncls/(2M) pairs (fixed orbits, only possible for M odd).
  DO2 zero-sum test for every M in 1..ncls (proper divisors must pass).
  DO3 converse: pass set == proper divisor set of ncls.

Usage (from kit root): python3 scripts/divisor_orbits.py Q...
Writes outputs/cprime_data_q{q}.json (raw extract) and
outputs/divisor_orbits_q{q}.json (full M sweep) and
outputs/divisor_orbits_summary.json.

Dependencies: scripts of research/experiments/oddq-cprime-core-0400z-20261224
(oddq_norm_model.py, oddq_norm_model_fast.py, oddq_census_q19.py,
cprime_data.py), placed next to this file (see MANIFEST-dependencies.txt).
"""
import sys
import json
import time

sys.path.insert(0, 'scripts')
sys.path.insert(0, '.')

from oddq_norm_model import GF4
from oddq_census_q19 import apply_patch

_patched = False


def patched_extract(q):
    """extract(q) with the GF4._pow log-table patch applied BEFORE the first
    large GF4(q) construction, so the Frobenius tables of the first (and
    second, inside build) instance are built from the log tables instead of
    _pow_slow. apply_patch validates the patched _pow against _pow_slow on a
    small instance first (50 random samples), exactly as in the 0400z kit.
    """
    global _patched
    if not _patched:
        Fs = GF4(5)
        apply_patch(Fs)
        del Fs
        _patched = True
    import cprime_data
    return cprime_data.extract(q)


def iota_orbits(d, M):
    """Orbits of a -> d-a on Z/M, as sorted tuples; fixed points (M odd)
    appear as (r, r)."""
    seen = set()
    orbs = []
    for r in range(M):
        if r in seen:
            continue
        s = (d - r) % M
        orb = (r, s) if r <= s else (s, r)
        seen.add(r)
        seen.add(s)
        orbs.append(orb)
    return orbs


def do0_sanity(data):
    d, ncls = data['d'], data['ncls']
    seen = set()
    for p in data['pairs']:
        assert p['i2'] == (d - p['P']) % ncls, p
        assert p['P'] != p['i2'], p
        assert p['P'] not in seen and p['i2'] not in seen, p
        seen.add(p['P'])
        seen.add(p['i2'])
    assert seen == set(range(ncls)), 'classes do not partition'


def sweep(data):
    """DO1+DO2+DO3 for all M in 1..ncls."""
    q, d, ncls = data['q'], data['d'], data['ncls']
    pairs = data['pairs']
    npairs = len(pairs)
    rows = []
    for M in range(1, ncls + 1):
        orbs = iota_orbits(d, M)
        oidx = {}
        for k, (a, b) in enumerate(orbs):
            oidx[a] = k
            oidx[b] = k
        sums = [0] * len(orbs)
        cnt = [0] * len(orbs)
        for p in pairs:
            k = oidx[p['P'] % M]
            sums[k] = (sums[k] + p['tP']) % q
            cnt[k] += 1
        # DO1: partition + (for divisors) orbit-size arithmetic
        assert sum(cnt) == npairs, (M, sum(cnt), npairs)
        divides = (ncls % M == 0)
        proper = divides and M < ncls
        if divides and M < ncls:
            for k, (a, b) in enumerate(orbs):
                want = ncls // M if a != b else ncls // (2 * M)
                assert cnt[k] == want, (M, orbs[k], cnt[k], want)
        ok = all(s == 0 for s in sums)
        rows.append({
            'M': M,
            'proper_divisor': proper,
            'ok': ok,
            'nblocks': len(orbs),
            'fixed_orbits': sum(1 for (a, b) in orbs if a == b),
            'block_sizes': sorted(set(cnt)),
            'nonzero_blocks': sum(1 for s in sums if s != 0),
        })
    expected = [M for M in range(1, ncls) if ncls % M == 0]
    got = [r['M'] for r in rows if r['ok']]
    return {
        'rows': rows,
        'pass_set': got,
        'expected_set': expected,
        'converse_ok': got == expected,
    }


def main():
    qs = [int(x) for x in sys.argv[1:]] or [5, 7, 11, 13]
    summary = []
    for q in qs:
        t0 = time.time()
        data = patched_extract(q)
        do0_sanity(data)
        with open(f'outputs/cprime_data_q{q}.json', 'w') as f:
            json.dump(data, f)
        res = sweep(data)
        res.update({'q': q, 'd': data['d'], 'h': data['h'],
                    'ncls': data['ncls'], 'npairs': len(data['pairs']),
                    'time': round(time.time() - t0, 1)})
        with open(f'outputs/divisor_orbits_q{q}.json', 'w') as f:
            json.dump(res, f, indent=1)
        print(f"q={q}: d={res['d']} h={res['h']} ncls={res['ncls']} "
              f"proper={res['expected_set']} pass={res['pass_set']} "
              f"converse={'OK' if res['converse_ok'] else 'VIOLATED'} "
              f"({res['time']}s)", flush=True)
        summary.append({'q': q, 'd': res['d'], 'h': res['h'],
                        'ncls': res['ncls'], 'proper': res['expected_set'],
                        'pass': res['pass_set'],
                        'converse_ok': res['converse_ok'],
                        'time': res['time']})
    with open('outputs/divisor_orbits_summary.json', 'w') as f:
        json.dump(summary, f, indent=1)
    print('ALL DONE', flush=True)


if __name__ == '__main__':
    main()
