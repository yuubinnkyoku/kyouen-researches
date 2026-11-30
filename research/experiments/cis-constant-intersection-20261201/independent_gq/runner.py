"""Full computation: parameters, exact rank/corank, spectra, and the
constant-intersection spectrum for the doily GQ(2,2), W(3,3) and W(3,5).

Writes result.json next to this file.
"""
import json
import os
import time
from fractions import Fraction

import numpy as np

import gqcore as G
import gqfast as F

HERE = os.path.dirname(os.path.abspath(__file__))
P = 2147483647  # Mersenne prime, 2^31-1


def mod_rank(mat, p=P):
    A = np.array(mat, dtype=np.int64) % p
    m, n = A.shape
    r = 0
    for c in range(n):
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0:
            continue
        i = r + int(nz[0])
        if i != r:
            A[[r, i]] = A[[i, r]]
        A[r] = (A[r] * pow(int(A[r, c]), p - 2, p)) % p
        factors = A[:, c].copy()
        factors[r] = 0
        rows = np.nonzero(factors)[0]
        if len(rows):
            A[rows] = (A[rows] - factors[rows, None] * A[r][None, :]) % p
        r += 1
        if r == m:
            break
    return r


def frac(x):
    return int(x) if isinstance(x, Fraction) and x.denominator == 1 else (
        str(x) if isinstance(x, Fraction) else x)


def lab2json(l):
    if isinstance(l, frozenset):
        return sorted(l)
    if isinstance(l, (tuple, list)):
        return list(l)
    return l


def analyse(name, labels, blocks, q, enum_budget):
    t_start = time.time()
    v = len(labels)
    b = len(blocks)
    info, bop = G.verify_board(name, labels, blocks, q)
    k = q + 1
    r_per_pt = q + 1
    inc = []
    for blk in blocks:
        row = [0] * v
        for x in blk:
            row[x] = 1
        inc.append(row)

    # ---- exact rank over Q, certified:
    #  (i) modular rank r_p <= rank_Q  (rank over GF(p) never exceeds rank over Q)
    #  (ii) RREF gives c = v - rank_rref independent kernel vectors (unit vector
    #       on a distinct free column), each verified A z = 0 exactly
    #       => nullity_Q >= c => rank_Q <= v - c = rank_rref
    rank_rref, pivots, rref_rows, ker = G.rref_q(inc, ncols=v, want_kernel=True)
    ker_ok = True
    for z in ker:
        for row, blk in zip(inc, blocks):
            s = sum((z[p] for p in blk), Fraction(0))
            if s != 0:
                ker_ok = False
                break
        if not ker_ok:
            break
    r_mod = mod_rank(inc)
    corank = v - rank_rref
    certified = (len(ker) == corank) and ker_ok and (r_mod == rank_rref)

    # ---- collinearity graph, srg parameters, spectrum
    adj = G.collinearity_graph(v, blocks)
    srg = G.srg_params(adj)
    spec = G.spectrum_from_srg(srg['v'], srg['k'], srg['lambda_'][0], srg['mu'][0])
    num = G.numeric_spectrum(adj)
    m_minus = 0
    for ev, mult in spec['eigenvalues']:
        if ev == -(q + 1):
            m_minus = mult
    numeric_minus = sum(m for x, m in num if abs(x + (q + 1)) < 1e-6)
    eigenvalues = sorted(([frac(ev), frac(m)] for ev, m in spec['eigenvalues']),
                         key=lambda z: -z[0])

    # ---- constant-intersection spectrum, per t
    per_t = {}
    counts = {}
    for t in range(0, k + 1):
        # affine solution space of A x = t*1: particular solution t/(q+1)*1
        particular = [Fraction(t, q + 1)] * v
        consistent = all(sum((particular[p] for p in blk), Fraction(0)) == t
                         for blk in blocks)
        d_t = corank if consistent else None
        budget = enum_budget.get(t, 10.0)
        t0 = time.time()
        st = F.enum_cis_fast(v, blocks, k, t, cap=100000,
                             deadline=time.time() + budget, collect_limit=8)
        dt = time.time() - t0
        rec = {
            "t": t,
            "affine_consistent": bool(consistent),
            "particular_solution": "t/(q+1) * all-ones",
            "d_t": d_t,
            "nullity": corank,
            "n_solutions_01": st['count'],
            "exact": bool(st['complete']),
            "hit_cap": bool(st['hit_cap']),
            "hit_time_limit": bool(st['hit_deadline']),
            "nodes": st['nodes'],
            "seconds": round(dt, 3),
            "search_budget_s": budget,
        }
        if st['complete'] or st['hit_cap']:
            rec["count_status"] = "exact" if st['complete'] else "at_least_100000"
        else:
            rec["count_status"] = "lower_bound_only"
        if st['count'] <= 64 and st['complete']:
            rec["solutions"] = [sorted((lab2json(labels[i]) for i in s), key=str)
                                for s in st['solutions']]
        per_t[str(t)] = rec
        counts[str(t)] = rec["n_solutions_01"]
        print('  t=%d d_t=%s count=%d %s nodes=%d %.2fs%s' % (
            t, d_t, st['count'], rec['count_status'], st['nodes'], dt,
            ('  CAPPED' if st['hit_cap'] else '')), flush=True)

    out = {
        "board": name,
        "q": q,
        "v": v, "b": b, "k": k, "r": r_per_pt,
        "v_expected": info['expect_v'], "b_expected": info['expect_v'],
        "parameters_ok": (v == b == info['expect_v'] and info['k'] == [k]
                          and info['r'] == [k]),
        "gq_axioms_ok": info['gq_axiom_ok'],
        "max_blocks_per_point_pair": info['max_blocks_through_point_pair'],
        "max_points_per_block_pair": info['max_pair_on_common_block'],
        "rank_A": rank_rref,
        "corank": corank,
        "rank_certified": bool(certified),
        "rank_rref": rank_rref,
        "rank_mod_p": r_mod,
        "kernel_vectors_verified": bool(ker_ok),
        "eigenvalue_minus_k_multiplicity": frac(m_minus),
        "eigenvalue_minus_k_multiplicity_numeric": numeric_minus,
        "corank_equals_multiplicity": bool(m_minus == corank),
        "spectrum": {
            "srg_parameters": {"v": srg['v'], "k": srg['k'],
                               "lambda": srg['lambda_'], "mu": srg['mu']},
            "eigenvalues": eigenvalues,
            "numeric_eigenvalues": [[round(x, 6), m] for x, m in num],
        },
        "per_t": per_t,
        "counts": counts,
        "seconds": round(time.time() - t_start, 3),
    }
    return out


def main():
    boards = []
    labels, blocks = G.build_doily()
    boards.append(("doily_GQ(2,2)", labels, blocks, 2,
                   {0: 2, 1: 5, 2: 5, 3: 2}))
    labels3, blocks3 = G.build_W(3)
    boards.append(("W(3,3)_GQ(3,3)", labels3, blocks3, 3,
                   {0: 2, 1: 20, 2: 40, 3: 40, 4: 2}))
    labels5, blocks5 = G.build_W(5)
    boards.append(("W(3,5)_GQ(5,5)", labels5, blocks5, 5,
                   {0: 2, 1: 25, 2: 40, 3: 40, 4: 40, 5: 25, 6: 2}))
    results = {}
    for name, lab, blk, q, budget in boards:
        print('=== %s ===' % name, flush=True)
        res = analyse(name, lab, blk, q, budget)
        results[name] = res
        print('  v=%d b=%d k=%d r=%d rank=%d corank=%d mult(-(q+1))=%s '
              'identity=%s certified=%s (%.2fs)' % (
                  res['v'], res['b'], res['k'], res['r'], res['rank_A'],
                  res['corank'], res['eigenvalue_minus_k_multiplicity'],
                  res['corank_equals_multiplicity'], res['rank_certified'],
                  res['seconds']), flush=True)
        with open(os.path.join(HERE, 'result.json'), 'w') as fh:
            json.dump(results, fh, indent=2)
    with open(os.path.join(HERE, 'result.json'), 'w') as fh:
        json.dump(results, fh, indent=2)
    print('written', os.path.join(HERE, 'result.json'))


if __name__ == '__main__':
    main()
