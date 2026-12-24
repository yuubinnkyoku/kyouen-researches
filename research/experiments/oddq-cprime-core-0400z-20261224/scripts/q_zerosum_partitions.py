"""
0400z session: complete (uncapped) zero-sum 3-partition analysis,
generalized over all q with 3 | h (q = 5, 11, 17, 23, 29, 41, ...).

For each q:
  - all zero-sum (h/3)-subsets of the h t-values
  - exact count of 3-partitions of T into zero-sum blocks
    (earlier q=41 runs capped at "500+"; the exact number is 39824)
  - classification of partitions by how many of their three 2-block
    unions lie in ker2 B(E)  (possible values: 0, 1, 3 — any two imply
    the third, since v12 + v13 + v23 = 0 in F2)
  - the canonical partition of the kernel (dim 2 case):
    A = supp(v1) ∩ supp(v2), B = supp(v1) ∩ supp(v3),
    C = supp(v2) ∩ supp(v3); check it is a zero-sum 3-partition and
    is the unique partition with all three unions in ker
  - per nonzero kernel vector: number of splits of its support into
    two zero-sum blocks
  - identity check: sum of splits over kernel vectors
    = n_lift1 + 3 * n_lift3

Usage:
  python3 q_zerosum_partitions.py OUT.json EXT_SEQ.json DATA1.json [DATA2.json ...]
(DATA*.json = extract-model JSONs, cprime_data convention; q=41 etc. can
also come from EXT_SEQ.json entries.)
"""
import sys
import json
from itertools import combinations

sys.path.insert(0, 'scripts')
from cprime_gram import build_Efull
from cprime_shadow_kernel import gf2_kernel


def analyze(D):
    q = D['q']
    h = D['h']
    E, pairs, u = build_Efull(D)
    if h % 3:
        return {'q': q, 'h': h, 'skip': '3 does not divide h'}
    blk = h // 3
    tvals = [p['tP'] for p in D['pairs']]
    assert len(tvals) == h
    if len(set(tvals)) != h:
        return {'q': q, 'h': h, 'skip': 't-values not distinct'}

    # kernel of B(E) over F2
    B = [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)]
                     for i in range(1, h)]
    ker_basis = gf2_kernel(B, h)
    dim = len(ker_basis)
    kerset = set()
    for r in range(1, 1 << dim):
        v = None
        for i in range(dim):
            if r >> i & 1:
                v = list(ker_basis[i]) if v is None else [a ^ b for a, b in zip(v, ker_basis[i])]
        m = 0
        for c in range(h):
            if v[c]:
                m |= 1 << c
        kerset.add(m)

    # zero-sum blk-subsets
    full = (1 << h) - 1
    zs = []
    for comb in combinations(range(h), blk):
        if sum(tvals[c] for c in comb) % q == 0:
            m = 0
            for c in comb:
                m |= 1 << c
            zs.append(m)
    zss = set(zs)

    # 3-partitions: ordered pairs (m1<m2 in list order) with zero-sum
    # complement; each partition visited exactly 3 times.
    hist = {0: 0, 1: 0, 2: 0, 3: 0}
    n_ord = 0
    for i in range(len(zs)):
        m1 = zs[i]
        for j in range(i + 1, len(zs)):
            m2 = zs[j]
            if m1 & m2:
                continue
            m3 = full ^ m1 ^ m2
            if m3 not in zss:
                continue
            n_ord += 1
            k = sum(1 for um in (m1 | m2, m1 | m3, m2 | m3) if um in kerset)
            hist[k] += 1
    assert n_ord % 3 == 0
    nparts = n_ord // 3
    lifts = {k: hist[k] // 3 for k in hist}

    # canonical partition (dim 2)
    canon = None
    if dim == 2:
        v1 = ker_basis[0]
        v2 = ker_basis[1]
        s1 = {c for c in range(h) if v1[c]}
        s2 = {c for c in range(h) if v2[c]}
        s3 = s1 ^ s2
        A = s1 & s2
        Bp = s1 & s3
        Cp = s2 & s3

        def mk(S):
            m = 0
            for c in S:
                m |= 1 << c
            return m
        covers = (A | Bp | Cp == set(range(h))) and not (A & Bp) and not (A & Cp) and not (Bp & Cp)
        sizes_ok = len(A) == len(Bp) == len(Cp) == blk
        sums = [sum(tvals[c] for c in S) % q for S in (A, Bp, Cp)]
        u_ab, u_ac, u_bc = mk(A | Bp), mk(A | Cp), mk(Bp | Cp)
        unions_ker = [u_ab in kerset, u_ac in kerset, u_bc in kerset]
        canon = {
            'covers_T': covers, 'sizes_ok': sizes_ok,
            'block_sums': sums, 'all_sums_zero': sums == [0, 0, 0],
            'unions_in_ker': unions_ker,
            'blocks_t': [sorted(tvals[c] for c in S) for S in (A, Bp, Cp)],
        }

    # splits per kernel vector
    splits = []
    for m in sorted(kerset):
        cnt = 0
        for z in zs:
            if (z & m) == z and z < (m ^ z) and (m ^ z) in zss:
                cnt += 1
        splits.append({'support_P': sorted(pairs[c] for c in range(h) if m >> c & 1),
                       'support_t': sorted(tvals[c] for c in range(h) if m >> c & 1),
                       'n_splits': cnt})
    if dim == 2:
        tot = sum(s['n_splits'] for s in splits)
        assert tot == lifts[1] + 3 * lifts[3], (tot, lifts)

    return {
        'q': q, 'h': h, 'block': blk,
        'n_zerosum_blocks': len(zs),
        'n_3partitions': nparts,
        'dim_kerB': dim,
        'partitions_by_unions_in_ker': lifts,
        'canonical': canon,
        'ker_splits': splits,
        'sum_t_mod_q': sum(tvals) % q,
    }


def main():
    outp = sys.argv[1]
    datas = []
    for fn in sys.argv[2:]:
        try:
            d = json.load(open(fn))
        except Exception:
            continue
        if isinstance(d, list):
            datas.extend(d)
        else:
            datas.append(d)
    seen = {}
    for D in datas:
        if 'q' in D and 'pairs' in D:
            seen.setdefault(D['q'], D)
    res = []
    for q in sorted(seen):
        D = seen[q]
        if D['h'] % 3 == 0:
            r = analyze(D)
            print(f"q={q}: {json.dumps({k: v for k, v in r.items() if k not in ('canonical', 'ker_splits')})}", flush=True)
            if r.get('canonical'):
                c = r['canonical']
                print(f"    canonical: covers={c['covers_T']} sizes_ok={c['sizes_ok']} sums={c['block_sums']} unions_in_ker={c['unions_in_ker']}", flush=True)
            res.append(r)
        else:
            print(f"q={q}: h={D['h']} not divisible by 3, skip", flush=True)
    json.dump(res, open(outp, 'w'), indent=1)
    print("wrote", outp, flush=True)


if __name__ == '__main__':
    main()
