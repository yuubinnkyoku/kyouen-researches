"""q=83 light re-verification of DIVISOR-ORBIT-ZEROSUM (K3204 follow-up).

The 1630z first-half stack4 extraction of q=83 (dim ker B = 2, atoms =
mod-6 blocks, all-proper-divisor test ALL PASS) was lost to the
~17:18Z sandbox reset before publication. The full re-extraction
(K3203, stack4 rebuild) is deferred to the next run, but the
divisor-orbit part of the q=83 data only needs the FIELD, not the
geometry: d = Klog(tau^2) mod ncls and tP(pair(c)) are computed from
GF(q^4) arithmetic alone (cprime_data.extract formulas, verbatim).

This script builds ONE GF4Lite3(83) instance (log/alog array('i'),
380 MB steady, no frob tables, no geometry, no second instance),
computes d / tP / epsP for all 42 class pairs, and runs the full
DO0-DO3 sweep (all M in 1..ncls) plus the M=6 block detail with the
s-block action, using the same checkers as divisor_orbits.py /
mod6_orbits.py. Expected (recorded 1630z values): d = 59, h = 42,
ncls = 84, all proper divisors M in {1,2,3,4,6,7,12,14,21,28,42}
PASS, M=6 blocks = the three mod-6 class pairs {0,5},{1,4},{2,3}
(matching the recorded E3K atoms B1/B2/B3).

Usage (from kit root): python3 scripts/q83_light.py
Writes outputs/cprime_data_q83_light.json and
outputs/divisor_orbits_q83_light.json and appends nothing else.
"""
import sys
import json
import time

sys.path.insert(0, 'scripts')
sys.path.insert(0, '.')

from oddq_norm_model import GF4 as GF4Base  # noqa: F401 (base class)
from gf4_lite3 import GF4Lite3

from divisor_orbits import iota_orbits, do0_sanity, sweep


def chi(q, x):
    x %= q
    if x == 0:
        return 0
    return 1 if pow(x, (q - 1) // 2, q) == 1 else -1


def main():
    q = 83
    t0 = time.time()
    F = GF4Lite3(q)
    print(f'field built ({time.time()-t0:.1f}s)', flush=True)
    ncls = q + 1
    h = ncls // 2
    inv2 = (q + 1) // 2
    gen = F.gen
    g2 = F._pow(gen, q * q + 1)          # order q^2-1, generates K*
    # Klog table (K* has q^2-1 elements)
    Klog = {}
    x = 1
    for i in range(q * q - 1):
        Klog[x] = i
        x = F.mul(x, g2)
    assert x == 1

    def coords(v):
        return [(v // q ** i) % q for i in range(4)]

    def fsub(a, b):
        r = 0
        for i in range(4):
            r += (((a // q ** i) - (b // q ** i)) % q) * q ** i
        return r

    def fadd(a, b):
        r = 0
        for i in range(4):
            r += (((a // q ** i) + (b // q ** i)) % q) * q ** i
        return r

    # tau in K- : first y with y^{q^2} != y (same search as build())
    tau = None
    for y in range(1, F.n):
        if F.frob2[y] != y:
            tau = fsub(F.frob2[y], y)
            break
    assert tau is not None
    assert F.frob2[tau] == fsub(0, tau)  # tau^{q^2} = -tau
    tau_K = F._pow(g2, (q + 1) // 2)
    assert fsub(0, F.frob(tau_K)) == tau_K  # tau_K^q = -tau_K
    beta = F.mul(tau, tau)
    m2 = F.mul(beta, F.mul(tau_K, tau_K))
    d = Klog[beta] % ncls
    print(f'd={d} h={h} ncls={ncls} (expected d=59)', flush=True)

    pair_reps = sorted({min(i, (d - i) % ncls) for i in range(ncls)})
    tP = {}
    epsP = {}
    chi2 = chi(q, 2)
    for i in pair_reps:
        uc = (i + h) % ncls
        c = F._pow(g2, uc)
        sP = F._pow(c, q - 1)
        a_ = F.mul(m2, sP)
        b_ = F.mul(F.frob(m2), F.inv(sP))
        sm = fadd(a_, b_)
        tP[i] = ((q - sm) % q * inv2) % q
        w = F._pow(sP, (q + 1) // 2)
        epsP[i] = chi2 * (1 if w == 1 else -1)

    data = {
        'q': q, 'd': d, 'h': h, 'ncls': ncls,
        'pairs': [{'P': i, 'i2': (d - i) % ncls, 'tP': tP[i],
                   'epsP': epsP[i]} for i in pair_reps],
    }
    do0_sanity(data)
    with open('outputs/cprime_data_q83_light.json', 'w') as f:
        json.dump(data, f)
    print(f'pairs written ({time.time()-t0:.1f}s)', flush=True)

    res = sweep(data)
    res.update({'q': q, 'd': d, 'h': h, 'ncls': ncls,
                'npairs': len(pair_reps),
                'time': round(time.time() - t0, 1),
                'source': 'GF4Lite3 field-only light run (no geometry)'})
    with open('outputs/divisor_orbits_q83_light.json', 'w') as f:
        json.dump(res, f, indent=1)
    print(f"q=83 light: d={d} proper={res['expected_set']} "
          f"pass={res['pass_set']} converse={'OK' if res['converse_ok'] else 'VIOLATED'} "
          f"({res['time']}s)", flush=True)

    # M=6 block detail + s-block action (h=42 -> identity expected)
    orbs = iota_orbits(d, 6)
    oidx = {}
    for k, (a, b) in enumerate(orbs):
        oidx[a] = k
        oidx[b] = k
    blocks = [[] for _ in orbs]
    for p in data['pairs']:
        blocks[oidx[p['P'] % 6]].append(p['P'])
    blocks = [sorted(b) for b in blocks]
    sums = [sum(tP[P] for P in b) % q for b in blocks]
    print('M=6 orbits:', orbs, flush=True)
    for b, s in zip(blocks, sums):
        print(f'  block (size {len(b)}, sum {s}): {b}', flush=True)
    pred = {}
    for bi, (a, b) in enumerate(orbs):
        tgt = tuple(sorted(((a + h) % 6, (b + h) % 6)))
        for bj, o in enumerate(orbs):
            if tuple(sorted(o)) == tgt:
                pred[bi] = bj
    print(f's-block predicted (h={h} mod 6 = {h % 6}): {pred}', flush=True)
    print(f'M=6 all zero-sum: {all(s == 0 for s in sums)}', flush=True)
    print('ALL DONE', flush=True)


if __name__ == '__main__':
    main()
