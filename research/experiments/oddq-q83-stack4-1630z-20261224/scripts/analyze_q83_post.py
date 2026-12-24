"""Post-extraction analysis at q = 83 (1630z fastlane, K3203).

Runs on outputs/cprime_data_q83.json + outputs/cprime_core_q83.json
(produced by extract_q83.py):

  1. tP/d cross-check against the published light re-verification
     (cprime_data_q83_light.json: the geometry-free GF(q^4) path of
     the K3204 follow-up). d and every pair's (P, i2, tP, epsP) must
     agree -- two independent code paths over the same field.
  2. det E / det C exact + factorization; corank of C mod every prime
     factor (incl. 2) -> SNF(C) by the suffix (corank-profile)
     argument: "p | d_i" is a suffix property of the invariant factor
     chain, so corank mod p = 2 for every p | det C forces the last
     two factors to carry every prime, and |det C| pins them.
  3. M' = [m_1; (m_i - m_1)/2]: det, corank mod 2/251/4283 ->
     SNF(M') by the same argument; e2 = [v2 of the last two].
  4. kernel/atom structure (dim 2 -> k = 1): minimal supports, atoms
     (complements), zero-sums, sector typing (E3K-S (1)(2)), s action,
     and the ATOM-ORBIT cross-check of the atoms against the M=6
     blocks of divisor_orbits_q83_light.json.
  5. SECTOR-IND (K3201): 1_M in ker2 B (SI0), mod-4 M-row sums (SI1b).
  6. TAU-SPLIT (K3202) / GF(2) functionals (K3202 P1-P3): g(S), g(M),
     Delta, f(S), f(M).

Usage: python3 scripts/analyze_q83_post.py
"""
import sys, json, itertools
sys.path.insert(0, 'scripts')
from cprime_gram import build_Efull
from cprime_shadow_kernel import gf2_kernel
from cprime_core import core_C, det_exact, v2_int, factorize, corank_modp

LIGHT_DIR = '/home/user/work/q83b/outputs'


def sector_of_pair(P, d, ncls):
    m1, m2 = P % 3, ((d - P) % ncls) % 3
    return 'S' if m1 == m2 else 'M'


def snf_suffix(detC, coranks, fac):
    """SNF suffix argument: given |detC| != 0, its prime factorization,
    and corank mod p for each prime p | detC, determine the SNF when
    corank mod p == 2 for every p. Returns (snf_nonone, argument) or
    (None, reason)."""
    if any(c != 2 for c in coranks.values()):
        return None, f"corank profile {coranks} != all-2"
    rad = 1
    for p in fac:
        rad *= p
    if abs(detC) != rad * rad:
        return None, f"|detC| {abs(detC)} != rad^2 {rad*rad}"
    return [rad, rad], ("corank mod every prime = 2 (suffix property) "
                        "+ |det| = rad^2 => last two factors = rad each")


def m6_blocks(d, ncls):
    """M=6 iota-orbit blocks B_[r] = {P : rep(P) mod 6 in {r, d-r}}
    (K3204 DIVISOR-ORBIT-ZEROSUM), computed directly from (d, ncls)."""
    reps = sorted({min(i, (d - i) % ncls) for i in range(ncls)})
    blocks = {}
    for P in reps:
        r = P % 6
        o = frozenset([r, (d - r) % 6])
        blocks.setdefault(o, []).append(P)
    return [sorted(v) for v in blocks.values()]


def ker_analysis(D, E, pairs, tP):
    q = D['q']; h = D['h']; d = D['d']; ncls = q + 1
    B = [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)]
                     for i in range(1, h)]
    ker = gf2_kernel(B, h)
    dim = len(ker)
    out = {'dim_ker_B': dim}
    if dim == 0:
        out['note'] = 'trivial kernel'
        return out, B, ker
    assert dim % 2 == 0 and dim <= 4, dim
    k = dim // 2

    def s(P):
        i1 = (P + h) % ncls
        i2 = (d - P - h) % ncls
        return min(i1, i2)

    ker_sets = []
    for r0 in range(0, dim + 1):
        for comb in itertools.combinations(range(dim), r0):
            v = [0] * h
            for kk in comb:
                for j in range(h):
                    v[j] ^= ker[kk][j]
            supp = frozenset(pairs[j] for j in range(h) if v[j])
            if supp:
                ker_sets.append(supp)
    atom_size = h // (3 * k)
    minsupp = sorted((S for S in ker_sets if len(S) == 3 * atom_size),
                     key=sorted)
    out['support_sizes'] = sorted(len(S) for S in ker_sets)
    out['all_nonzero_zero_sum'] = all(
        sum(tP[p] for p in S) % q == 0 for S in ker_sets)
    out['n_minimal_supports'] = len(minsupp)
    out['atom_size'] = atom_size
    if k == 1:
        atoms = [frozenset(p for p in pairs if p not in S) for S in minsupp]
        blocks = atoms
    else:
        K1 = minsupp[0]
        K4 = next(S for S in minsupp if len(S & K1) == 2 * atom_size)
        K2 = next(S for S in minsupp if S not in (K1, K4) and not (S & K1))
        K3 = next(S for S in minsupp
                  if S not in (K1, K2, K4) and len(S & K2) == 2 * atom_size)
        blocks = [K1 & K4, K1 - K4, K4 - K1,
                  K2 & K3, K2 - K3, K3 - K2]
    out['atoms_partition_T'] = (sorted(x for b in blocks for x in b)
                                == sorted(pairs))
    out['atom_tsums'] = [sum(tP[p] for p in b) % q for b in blocks]
    out['atom_lists'] = [sorted(b) for b in blocks]
    if ncls % 3 == 0:
        types = []
        for b in blocks:
            ts = {sector_of_pair(P, d, ncls) for P in b}
            types.append(ts.pop() if len(ts) == 1 else 'MIXED')
        out['atom_sector_types'] = types
        out['sector_pure'] = all(t != 'MIXED' for t in types)
        out['triple_composition_1S_2M'] = all(
            sorted(types[3 * i:3 * i + 3]) == ['M', 'M', 'S']
            for i in range(k))
    s_action = []
    for b in blocks:
        sb = set(s(p) for p in b)
        tgt = next((j for j, b2 in enumerate(blocks) if sb == b2), None)
        s_action.append(tgt)
    out['s_action_on_atoms'] = s_action
    out['s_is_atom_permutation'] = all(x is not None for x in s_action)
    return out, B, ker


def main():
    D = json.load(open('outputs/cprime_data_q83.json'))
    core = json.load(open('outputs/cprime_core_q83.json'))
    light = json.load(open(f'{LIGHT_DIR}/cprime_data_q83_light.json'))
    dorbits = json.load(open(f'{LIGHT_DIR}/divisor_orbits_q83_light.json'))
    q = D['q']; h = D['h']; d = D['d']; ncls = q + 1
    res = {'q': q, 'h': h, 'd': d, 'ncls': ncls}

    # ---- 1. light cross-check (independent GF(q^4)-only path) ----
    lp = {p['P']: p for p in light['pairs']}
    pairs_match = (len(lp) == len(D['pairs']) and all(
        all(str(pp.get(k)) == str(lp[pp['P']].get(k))
            for k in ('i2', 'tP', 'epsP'))
        for pp in D['pairs']))
    res['light_cross'] = {
        'd_equal': light['d'] == d,
        'pairs_match': pairs_match,
        'n_pairs': len(D['pairs']),
        'M6_light_ok': [r for r in dorbits['rows'] if r['M'] == 6][0]['ok'],
    }
    print(f"light cross: d_equal={light['d'] == d} "
          f"pairs_match={pairs_match}", flush=True)

    # ---- E, C, det ----
    E, pairs, u = build_Efull(D)
    tP = {p['P']: p['tP'] for p in D['pairs']}
    C = core_C(E)
    detC = det_exact(C)
    detE = det_exact(E)
    fac = factorize(detC.numerator)
    coranks = {str(p): corank_modp(C, p) for p in fac}
    res['detE'] = str(detE)
    res['detC'] = str(detC)
    res['factorization_detC'] = {str(k): v for k, v in fac.items()}
    res['corank_mod_p'] = coranks
    res['v2_detC'] = v2_int(detC.numerator)
    res['detE_factorization'] = {
        'v2': v2_int(detE.numerator),
        'odd_part': abs(detE.numerator) >> v2_int(detE.numerator),
    }
    print(f"detE={str(detE)[:50]} detC={detC} fac={fac} "
          f"coranks={coranks}", flush=True)
    # consistency with the in-extract core analysis
    res['core_consistent'] = (core['detC'] == str(detC) and
                              core['detE'] == str(detE))

    # ---- 2. SNF(C) by the suffix argument ----
    snf, arg = snf_suffix(detC, coranks, fac)
    res['snf_C'] = {'nonone': snf, 'argument': arg}
    print(f"SNF(C): {snf} ({arg})", flush=True)

    # ---- 3. M' and SNF(M') ----
    Mp = [E[0][:]] + [[(E[i][j] - E[0][j]) // 2 for j in range(h)]
                      for i in range(1, h)]
    detMp = det_exact(Mp)
    facMp = factorize(detMp.numerator)
    coranksMp = {str(p): corank_modp(Mp, p) for p in facMp}
    snfMp, argMp = snf_suffix(detMp, coranksMp, len(Mp))
    res['detMp'] = str(detMp)
    res['corank_mod_p_Mp'] = coranksMp
    res['snf_Mp'] = {'nonone': snfMp, 'argument': argMp}
    if snfMp:
        res['e2'] = [v2_int(snfMp[0]), v2_int(snfMp[1])]
    print(f"detM'={detMp} coranks={coranksMp} SNF(M')={snfMp} "
          f"e2={res.get('e2')}", flush=True)

    # ---- 4. kernel / atoms ----
    ker_out, B, ker = ker_analysis(D, E, pairs, tP)
    res['ker'] = ker_out
    print(f"ker: {json.dumps(ker_out)[:400]}", flush=True)

    # ATOM-ORBIT cross-check vs the M=6 blocks (computed from d, ncls)
    if ker_out.get('dim_ker_B') == 2 and 'atom_lists' in ker_out:
        blocks6 = m6_blocks(d, ncls)
        blocks_ker = [sorted(b) for b in ker_out['atom_lists']]
        res['atom_orbit_cross'] = {
            'M6_blocks': blocks6,
            'atoms_equal_M6_blocks': sorted(blocks6) == sorted(blocks_ker),
        }
        print(f"ATOM-ORBIT cross: atoms_equal_M6_blocks="
              f"{res['atom_orbit_cross']['atoms_equal_M6_blocks']}", flush=True)

    # ---- 5. SECTOR-IND ----
    typ = lambda P: 'S' if P % 3 == (d - P) % 3 else 'M'
    Mset = [i for i, P in enumerate(pairs) if typ(P) == 'M']
    Sset = [i for i, P in enumerate(pairs) if typ(P) == 'S']
    oneM = [1 if i in Mset else 0 for i in range(h)]
    si0 = all(sum(B[i][c] * oneM[c] for c in range(h)) % 2 == 0
              for i in range(h))
    A = [sum(E[j][i] for i in Mset) for j in range(h)]
    si1b = all(a % 4 == 2 for a in A)
    res['sector_ind'] = {
        'SI0_1M_in_ker2B': si0,
        'SI1b_all_M_rows_2_mod4': si1b,
        '|S_r|': len(Sset), '|M|': len(Mset),
        'dim_positive': ker_out['dim_ker_B'] > 0,
        'equivalence_holds': si0 == (ker_out['dim_ker_B'] > 0),
    }
    print(f"SECTOR-IND: SI0={si0} SI1b={si1b} |S_r|={len(Sset)}",
          flush=True)

    # ---- 6. TAU-SPLIT / GF(2) functionals ----
    taus = [r['tau'] for r in D['rows']]
    rows_S = [j for j in range(h) if typ(taus[j]) == 'S']
    rows_M = [j for j in range(h) if typ(taus[j]) == 'M']
    a = [[1 if E[j][i] == -1 else 0 for i in range(h)] for j in range(h)]

    def f(X):
        return [sum(a[j][i] for i in X) % 2 for j in range(h)]

    fM = f(Mset)
    fS_cls = sorted({fM[j] for j in rows_S})
    fM_cls = sorted({fM[j] for j in rows_M})
    gS = sorted({A[j] % 4 for j in rows_S})
    gM = sorted({A[j] % 4 for j in rows_M})
    dim = ker_out['dim_ker_B']
    res['tau_split'] = {
        'P1_factorization': len(fS_cls) == 1 and len(fM_cls) == 1,
        'f_S_class': fS_cls[0] if len(fS_cls) == 1 else fS_cls,
        'f_M_class': fM_cls[0] if len(fM_cls) == 1 else fM_cls,
        'g_S': gS, 'g_M': gM,
        'Delta': (gS[0] - gM[0]) % 4 if len(gS) == 1 and len(gM) == 1 else None,
        'P2_pinned_S': (fS_cls[0] == (len(Sset) - 1) % 2) if len(fS_cls) == 1 else None,
        'P3_dim_flip': ((fM_cls[0] - fS_cls[0]) % 2 == (1 if dim == 0 else 0))
                       if len(fS_cls) == 1 and len(fM_cls) == 1 else None,
        'Delta_eq0_iff_dim_pos': ((gS[0] - gM[0]) % 4 == 0) == (dim > 0)
                                  if len(gS) == 1 and len(gM) == 1 else None,
    }
    print(f"TAU-SPLIT: {json.dumps(res['tau_split'])}", flush=True)

    with open('outputs/q83_post.json', 'w') as f:
        json.dump(res, f, indent=1)
    print('saved outputs/q83_post.json', flush=True)


main()
