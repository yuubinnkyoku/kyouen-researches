"""Negation involution on tP and the canonical 3-partition (0830z fastlane).

Investigates the 0630z residual (c): the t-space structure of the
canonical zero-sum 3-partition blocks (K3163), now that (t_j, tau_j)
and (tP, epsP) are deck-computable (K3174 PN-deck / K3175 CLASS-ELEM).

Checks, per q (all extraction data q = 3..43, canonical blocks q =
11, 17, 41):

  N1  pair shift involution: s(P) = rep of the class shift i -> i+h
      (h = (q+1)/2) is an involution on pair labels.
  N2  tP negation: tP[s(P)] = -tP[P] mod q.
  N3  epsP behaviour under s (recorded, not asserted a priori).
  N4  u[P] = tang_D product behaviour under s.
  N5  E-column relation under s: for each pair P, compare the E columns
      at P and s(P) entrywise (counts of equal / negated / other).
  N6  canonical blocks (dim ker B = 2 cases): block-wise action of s.
  N7  row-side negation: the row rho(j) with tau_{rho(j)} = s(tau_j)
      satisfies t_{rho(j)} = -t_j (corollary of K3109 + N2).
  N8  sum of all tP = 0 mod q (explained by N2: s-orbits cancel).
  N9  per-pair E-column equal counts (uniformity: q = 3 mod 4 gives
      exactly h/2 equal / h/2 negated for EVERY pair).
  N10 w-law: w_j(P) := E[j][P]*E[j][s(P)] satisfies w_{rho(j)} = -w_j
      for the row involution rho(j) (tau_{rho(j)} = s(tau_j)).
      Holds for ALL (j, P) iff q = 3 mod 4; fails for all non-fixed
      row orbits when q = 1 mod 4 (violations counted).
"""
import sys, json
sys.path.insert(0, 'scripts')
from cprime_gram import build_Efull
from cprime_shadow_kernel import gf2_kernel


def load_all():
    datas = []
    for f in ('cprime_small.json', 'cprime_big.json', 'cprime_q37.json',
              'ext_seq.json'):
        datas.extend(json.load(open('outputs/' + f)))
    seen = {}
    for D in datas:
        if 'q' in D and 'pairs' in D:
            seen.setdefault(D['q'], D)
    return [seen[q] for q in sorted(seen)]


def analyze(D, verbose=True):
    q = D['q']; h = D['h']; d = D['d']; ncls = q + 1
    pairs = [p['P'] for p in D['pairs']]
    tP = {p['P']: p['tP'] for p in D['pairs']}
    epsP = {p['P']: p['epsP'] for p in D['pairs']}
    rows = D['rows']
    row_by_tau = {r['tau']: idx for idx, r in enumerate(rows)}
    u = {}
    for P in pairs:
        D1, D2 = rows[row_by_tau[P]]['tang_D']
        u[P] = D1 * D2

    def s(P):
        i1 = (P + h) % ncls
        i2 = (d - P - h) % ncls
        return min(i1, i2)

    res = {'q': q, 'h': h}
    # N1 involution
    n1 = all(s(s(P)) == P for P in pairs)
    # N2 tP negation
    n2 = all(tP[s(P)] % q == (-tP[P]) % q for P in pairs)
    # N3 epsP
    eps_same = sum(1 for P in pairs if epsP[s(P)] == epsP[P])
    # N4 u
    u_same = sum(1 for P in pairs if u[s(P)] == u[P])
    u_neg = sum(1 for P in pairs if u[s(P)] == -u[P])
    res.update(N1_involution=n1, N2_tP_negation=n2,
               N3_epsP_same=eps_same, N3_epsP_total=len(pairs),
               N4_u_same=u_same, N4_u_neg=u_neg)
    # N5 E columns
    E, _, _ = build_Efull(D)
    colidx = {P: k for k, P in enumerate(pairs)}
    eq_cnt = neg_cnt = tot = 0
    per_pair = []
    for P in pairs:
        k1, k2 = colidx[P], colidx[s(P)]
        c1 = [E[j][k1] for j in range(h)]
        c2 = [E[j][k2] for j in range(h)]
        e = sum(1 for a, b in zip(c1, c2) if a == b)
        n = sum(1 for a, b in zip(c1, c2) if a == -b)
        eq_cnt += e; neg_cnt += n; tot += h
        per_pair.append((P, s(P), e, n))
    res.update(N5_equal=eq_cnt, N5_negated=neg_cnt, N5_total=tot)
    # N7 row-side negation: row with tau = s(tau_j) has t = -t_j
    by_tau = {r['tau']: r for r in rows}
    n7 = all(r2['t_j'] % q == (-r['t_j']) % q
             for r in rows
             for r2 in [by_tau.get(s(r['tau']))] if r2 is not None) \
        and all(s(r['tau']) in by_tau for r in rows)
    res['N7_row_negation'] = n7
    # N8 total tP sum
    res['N8_sum_tP_mod_q'] = sum(tP[P] for P in pairs) % q
    # N9 per-pair equal counts (uniformity)
    res['N9_per_pair_equal'] = sorted({e for (_, _, e, _) in per_pair})
    res['N9_uniform_h_half'] = (len(res['N9_per_pair_equal']) == 1
                                 and res['N9_per_pair_equal'][0] == h // 2)
    # N10 w-law w_{rho(j)} = -w_j
    rowidx_by_tau = {r['tau']: j for j, r in enumerate(rows)}
    rho = {j: rowidx_by_tau[s(rows[j]['tau'])] for j in range(h)}
    res['N10_rho_involution'] = all(rho[rho[j]] == j for j in range(h))
    bad = 0; tot = 0
    for j in range(h):
        rj = rho[j]
        if rj == j:
            continue
        for P in pairs:
            w1 = E[j][colidx[P]] * E[j][colidx[s(P)]]
            w2 = E[rj][colidx[P]] * E[rj][colidx[s(P)]]
            tot += 1
            if w1 != -w2:
                bad += 1
    res['N10_wlaw_violations'] = bad
    res['N10_wlaw_total'] = tot
    res['N10_rho_fixed_rows'] = sum(1 for j in range(h) if rho[j] == j)
    # N6 canonical blocks
    zs = json.load(open('outputs/zerosum_partitions.json'))
    zsq = next((z for z in zs if z['q'] == q), None)
    if zsq and zsq.get('canonical'):
        blocks = zsq['canonical']['blocks_t']  # t-values per block
        t2P = {tP[P]: P for P in pairs}
        blocks_P = [[t2P[t] for t in blk] for blk in blocks]
        sblocks = [[s(P) for P in blk] for blk in blocks_P]
        # which block does s map each block to?
        mapping = []
        for bi, blk in enumerate(blocks_P):
            tgt = None
            for bj, blk2 in enumerate(blocks_P):
                if sorted(sblocks[bi]) == sorted(blk2):
                    tgt = bj
            mapping.append(tgt)
        fixed_pts = sorted(set(P for P in pairs if s(P) == P))
        res.update(N6_blocks_P=blocks_P, N6_s_mapping=mapping,
                   N6_fixed_pairs=fixed_pts,
                   N6_fixed_tP=sorted(tP[P] for P in fixed_pts))
    if verbose:
        print(f"q={q}: N1={res['N1_involution']} N2={res['N2_tP_negation']} "
              f"N7={res['N7_row_negation']} N8_sum={res['N8_sum_tP_mod_q']} "
              f"epsP same {eps_same}/{len(pairs)} u same/neg {u_same}/{u_neg} "
              f"Ecol eq/neg {eq_cnt}/{neg_cnt} of {tot}", flush=True)
        if 'N6_s_mapping' in res:
            print(f"    canonical blocks under s: {res['N6_s_mapping']} "
                  f"fixed pairs {res['N6_fixed_pairs']} (tP {res['N6_fixed_tP']})",
                  flush=True)
    return res


def main():
    allres = []
    for D in load_all():
        allres.append(analyze(D))
    with open('outputs/neginv_analysis.json', 'w') as f:
        json.dump(allres, f, indent=1)
    print("wrote outputs/neginv_analysis.json")


if __name__ == '__main__':
    main()
