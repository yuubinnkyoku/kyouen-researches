"""
0400z session: offline block-structure analysis (reduced rebuild).

  B1  ker_from_3part (q = 5, 11, 17, 23, 29): does there exist a zero-sum
      3-partition of the t-values whose 2-block unions (in pair labels)
      are exactly the nonzero kernel supports of B(E)?
      (The pre-0400z ker_from_3part=False was a type-mismatch bug:
      pair labels vs t-values; this rebuild compares like with like.)
  B2  Monte Carlo baseline for the "is E_q special?" question
      (random +-1 matrices of the same sizes, fixed seed):
        m1  P(odd part of det E is a perfect square)
        m2  P(v2(det C) = 0)          (C = 0/1 core of the random E)
        m3  P(for every odd prime p | det C, corank_p(C) is even)

Usage: python3 cprime_blocks.py OUT.json DATA1.json [DATA2.json ...]
"""
import sys
import json
import random
from fractions import Fraction
from itertools import combinations

sys.path.insert(0, 'scripts')
from cprime_gram import build_Efull
from cprime_shadow_kernel import gf2_kernel
from cprime_core import core_C, det_exact, v2_int, factorize, corank_modp


def is_square(n):
    if n < 0:
        return False
    r = int(n ** 0.5)
    while r * r < n:
        r += 1
    return r * r == n


def ker_from_3part(D):
    q = D['q']
    h = D['h']
    if h % 3:
        return {'q': q, 'skip': '3 does not divide h'}
    E, pairs, u = build_Efull(D)
    tvals = [p['tP'] for p in D['pairs']]
    B = [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)]
                     for i in range(1, h)]
    ker = gf2_kernel(B, h)
    kersup = [frozenset(pairs[i] for i in range(h) if v[i])
              for v in ker if any(v)]
    blk = h // 3
    full = (1 << h) - 1
    zs = []
    for comb in combinations(range(h), blk):
        if sum(tvals[c] for c in comb) % q == 0:
            m = 0
            for c in comb:
                m |= 1 << c
            zs.append(m)
    zss = set(zs)
    nparts = 0
    nmatch = 0
    for i in range(len(zs)):
        m1 = zs[i]
        for j in range(i + 1, len(zs)):
            m2 = zs[j]
            if m1 & m2:
                continue
            m3 = full ^ m1 ^ m2
            if m3 not in zss:
                continue
            nparts += 1
            unions = set()
            for (a, b) in ((m1, m2), (m1, m3), (m2, m3)):
                um = a | b
                unions.add(frozenset(pairs[c] for c in range(h) if um >> c & 1))
            if kersup and all(any(k == uu for uu in unions if uu) for k in kersup):
                nmatch += 1
    # count each partition 3 times in the loop above
    return {'q': q, 'h': h, 'block': blk,
            'n_zerosum_blocks': len(zs),
            'n_3partitions': nparts // 3,
            'dim_ker_B': len(ker),
            'ker_from_3part': nmatch > 0,
            'n_matching_partitions': nmatch // 3 if nmatch else 0,
            'ker_supports_P': [sorted(s) for s in kersup]}


def mc_baseline(sizes=(6, 8, 10), samples=300, seed=20261224):
    rng = random.Random(seed)
    out = []
    for n in sizes:
        m1 = m2 = m3 = 0
        valid = 0  # nonsingular samples: the common denominator for m1/m2/m3
        for _ in range(samples):
            E = [[rng.choice((-1, 1)) for _ in range(n)] for _ in range(n)]
            detE = det_exact(E)
            if detE == 0:
                continue
            valid += 1
            odd = abs(detE.numerator) >> v2_int(detE.numerator)
            if is_square(odd):
                m1 += 1
            C = core_C(E)
            detC = det_exact(C)
            # detE = ±2^(n-1) detC, so detC == 0 iff detE == 0; never hit here.
            if detC == 0:
                continue
            if v2_int(detC.numerator) == 0:
                m2 += 1
            ok3 = True
            for p in factorize(detC.numerator):
                if p != 2 and corank_modp(C, p) % 2:
                    ok3 = False
                    break
            if ok3:
                m3 += 1
        out.append({'n': n, 'samples': samples,
                    'valid_nonsingular': valid,
                    'm1_odd_part_square': m1,
                    'm2_v2_detC_zero': m2,
                    'm3_all_odd_coranks_even': m3})
        print(f"MC n={n}: valid={valid}/{samples} "
              f"m1={m1}/{valid} m2={m2}/{valid} m3={m3}/{valid}",
              flush=True)
    return out


def main():
    outp = sys.argv[1]
    datas = []
    for fn in sys.argv[2:]:
        d = json.load(open(fn))
        if isinstance(d, list):
            datas.extend(d)
        else:
            datas.append(d)
    parts = []
    for D in datas:
        if D['h'] % 3 == 0 and D['h'] <= 15:
            r = ker_from_3part(D)
            parts.append(r)
            print(f"q={r['q']}: parts={r['n_3partitions']} dimker={r['dim_ker_B']} "
                  f"ker_from_3part={r['ker_from_3part']}", flush=True)
    mc = mc_baseline()
    json.dump({'ker_from_3part': parts, 'mc_baseline': mc,
               'mc_seed': 20261224},
              open(outp, 'w'), indent=1)
    print("wrote", outp, flush=True)


if __name__ == '__main__':
    main()
