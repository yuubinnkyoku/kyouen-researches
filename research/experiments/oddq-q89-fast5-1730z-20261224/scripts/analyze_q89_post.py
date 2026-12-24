"""q=89 post-extraction analysis, general-k version (q89 fastlane).

Runs on outputs/cprime_data_q{q}.json (default 89; any q for
shakeout) and computes EVERY structural probe of the oddq fastlane
in one pass, with the general-k forms (k = dim ker B / 2):

  P-A  det C, det M' (Lemma CR: +-det C), EXACT SNF of both by
       snf_local2.snf_of (local Smith elimination over Z/p^E,
       rigorous for arbitrary exponents - replaces the corank-
       profile method, which only certifies exponents <= 2).
  P-B  CR3-K (K3178 generalization, conjectured): with k = dim/2,
       v2(det C) = k(k+1), gap = v2 - dim = k(k-1), and the 2-adic
       exponents of the nonunit SNF(M') factors are
       [1,1,2,2,...,k,k].  k=1 recovers CR3 (dim = v2(det C)).
       q=89 E3K prediction: dim 6 -> k=3 -> v2=12, gap=6,
       e2=[1,1,2,2,3,3] (first k=3 test).
  P-C  kernel structure: ALL 2^dim - 1 nonzero kernel supports,
       zero-sum test, support-size histogram; minimal support size
       (k+1)*atom_size with atom_size = h/(3k).
  P-D  atoms by COLUMN-EQUIVALENCE: pair j -> its ker-basis column
       (ker[0][j], ..., ker[dim-1][j]); atoms = column classes.
       Verified against outputs/atoms_all.json (q=59: 6 atoms of 5,
       q=83: 3 atoms of 14, byte-exact as sets).  Checks: 3k atoms,
       equal sizes, zero tP sums, no zero columns.
  P-E  E3K-S sector purity: every atom purely S or purely M;
       k S-atoms and 2k M-atoms.
  P-F  functional triples: all {f, g, f+g} triples of atom
       columns (deduped as frozensets); per-triple composition
       1S+2M; per-atom triple count (regularity).  k=1: 1 triple,
       k=2 (q=59): 4 triples (the K1..K4 minimal supports), each
       atom in exactly 2.
  P-G  s action: s(P) = rep of class P+h (K3177 NEG-pair);
       atom -> atom permutation, recorded.
  P-H  SZ4 (M=3 sector blocks): fixed iota-orbit = S block of
       size h/3, other = M block of 2h/3, both zero-sum, r* =
       the fixed residue.
  P-I  GF(2) P1/P2/P3 (K3202): f_M factorization through
       typ(tau_j), pinned f(S) = |S_r| - 1 mod 2, dim flip
       f(M) - f(S) = [dim = 0].  q=89: |S_r| = 15 -> f(S) = 0
       (even, unlike q=83).
  P-J  TAU TS0-TS4 (K3201/K3202): g(S), g(M) mod 4, delta
       dichotomy, single-M-row test, sub-sector negative check,
       tangent-bulk correlation.
  P-K  ATOM-ORBIT (K3204 MO4/MO5, first k=3 test): mod-6 iota
       blocks (size ncls/6 pairs each); atom containment, atoms
       per block (k=1: atoms ARE blocks; k=2: 2:1 subdivision;
       k=3 prediction: 3 atoms per block), block zero-sums
       (DIVISOR-ORBIT-ZEROSUM theorem: 6 proper divisor of ncls),
       s block action = shift by h mod 6.
  P-L  DIVISOR-ORBIT full M-sweep (K3204 theorem + converse):
       pass set == proper divisors of ncls.

Usage: python3 scripts/analyze_q89_post.py [q ...]   (default 89)
Writes outputs/q{q}_post.json; merges atoms into
outputs/atoms_all.json (atoms_all/1550z format).
"""
import sys, json, itertools
sys.path.insert(0, 'scripts')
from cprime_shadow_kernel import build_Efull, gf2_kernel
from cprime_core import core_C
from snf_local2 import snf_of, build_Mp, det_bareiss, factorize
from divisor_orbits import iota_orbits, do0_sanity, sweep


def v2_of(x):
    v = 0
    while x and x % 2 == 0:
        x //= 2
        v += 1
    return v


def typ_of(d):
    def typ(P):
        return 'S' if P % 3 == (d - P) % 3 else 'M'
    return typ


def analyze(D, atoms_all=None):
    q, h, d, ncls = D['q'], D['h'], D['d'], D['ncls']
    pairs = [p['P'] for p in D['pairs']]
    tP = {p['P']: p['tP'] for p in D['pairs']}
    res = {'q': q, 'h': h, 'd': d, 'ncls': ncls}
    E, _, u = build_Efull(D)

    # ---- P-A: det + exact SNF ----
    C = core_C(E)
    rC = snf_of(C)
    Mp = build_Mp(E)
    rMp = snf_of(Mp)
    res['detC'] = rC['det']
    res['detC_factorization'] = rC['factorization']
    res['snf_C_nonunit'] = rC['nonunit']
    res['detMp'] = rMp['det']
    res['detMp_eq_pm_detC'] = abs(rMp['det']) == abs(rC['det'])
    res['snf_Mp_nonunit'] = rMp['nonunit']
    res['snf_Mp_e2'] = [v2_of(x) for x in rMp['nonunit']]
    print(f"P-A: detC={rC['det']} snfC_nonunit={rC['nonunit']}",
          flush=True)
    print(f"P-A: snfMp_nonunit={rMp['nonunit']} e2={res['snf_Mp_e2']}",
          flush=True)

    # ---- P-B: kernel + CR3-K ----
    B = [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)]
                     for i in range(1, h)]
    ker = gf2_kernel(B, h)
    dim = len(ker)
    res['dim_ker_B'] = dim
    v2C = rC['factorization'].get(2, 0)
    res['v2_detC'] = v2C
    res['CR3'] = (dim == v2C)
    k = dim // 2 if dim and dim % 2 == 0 else None
    res['CR3K_k'] = k
    if k is not None:
        res['CR3K_v2'] = v2C
        res['CR3K_v2_pred'] = k * (k + 1)
        res['CR3K_v2_match'] = (v2C == k * (k + 1))
        res['CR3K_gap'] = v2C - dim
        res['CR3K_gap_pred'] = k * (k - 1)
        res['CR3K_gap_match'] = (v2C - dim == k * (k - 1))
        e2_pred = [x for x in range(1, k + 1) for _ in range(2)]
        res['CR3K_e2_pred'] = e2_pred
        res['CR3K_e2_match'] = (res['snf_Mp_e2'] == e2_pred)
        print(f"P-B: dim={dim} k={k} v2={v2C} (pred {k*(k+1)}) "
              f"gap={v2C-dim} (pred {k*(k-1)}) "
              f"e2_match={res['CR3K_e2_match']}", flush=True)
    else:
        print(f"P-B: dim={dim} (no k; CR3={res['CR3']})", flush=True)

    # ---- P-C: kernel supports ----
    if dim == 0:
        res['ker'] = {'dim_ker_B': 0,
                      'note': 'trivial kernel; no atom structure'}
    elif dim > 20:
        res['ker'] = {'dim_ker_B': dim,
                      'note': f'dim {dim} > 20, support enumeration skipped'}
    else:
        sups = []
        for r0 in range(1, dim + 1):
            for comb in itertools.combinations(range(dim), r0):
                v = [0] * h
                for kk in comb:
                    vb = ker[kk]
                    for j in range(h):
                        v[j] ^= vb[j]
                sups.append(frozenset(pairs[j] for j in range(h) if v[j]))
        sizes = sorted(len(s) for s in sups)
        res['ker'] = {
            'dim_ker_B': dim,
            'n_supports': len(sups),
            'support_sizes': sizes,
            'all_zero_sum': all(sum(tP[p] for p in s) % q == 0
                                for s in sups),
        }
        print(f"P-C: {len(sups)} supports, sizes={sizes[:8]}"
              f"{'...' if len(sizes) > 8 else ''} "
              f"zerosum={res['ker']['all_zero_sum']}", flush=True)

    # ---- P-D..P-G: atom structure (column equivalence) ----
    if dim and dim % 2 == 0 and dim <= 20:
        atom_size = h // (3 * k)
        cols = {}
        for j, P in enumerate(pairs):
            c = tuple(ker[r][j] for r in range(dim))
            cols.setdefault(c, []).append(P)
        zero_cols = cols.get((0,) * dim, [])
        # atoms = column classes, excluding the zero column
        atoms = [sorted(v) for c, v in cols.items()
                 if any(c)]
        res['atoms'] = {
            'n_atoms': len(atoms),
            'pred_3k': 3 * k,
            'n_atoms_eq_3k': len(atoms) == 3 * k,
            'atom_size': atom_size,
            'sizes': sorted(len(a) for a in atoms),
            'sizes_uniform': all(len(a) == atom_size for a in atoms),
            'zero_columns': sorted(zero_cols),
            'partition_T': sorted(P for a in atoms for P in a)
                           == sorted(pairs),
            'atom_tsums': [sum(tP[P] for P in a) % q for a in atoms],
            'all_zero_sum': all(sum(tP[P] for P in a) % q == 0
                                for a in atoms),
        }
        # cross-check vs published atoms
        if atoms_all and str(q) in atoms_all:
            pub = [sorted(a) for a in atoms_all[str(q)]['atoms']]
            got = sorted(map(sorted, atoms))
            res['atoms']['match_atoms_all'] = (got == sorted(pub))
            print(f"P-D: atoms match atoms_all: "
                  f"{res['atoms']['match_atoms_all']}", flush=True)
        # atom columns (as ints) for triples / orbit checks
        col_of = {}
        for c, v in cols.items():
            if any(c):
                for P in v:
                    col_of[P] = c
        # ---- P-E: sector purity ----
        typ = typ_of(d)
        types = []
        pure = True
        for a in atoms:
            ts = {typ(P) for P in a}
            if len(ts) != 1:
                pure = False
                types.append('MIXED')
            else:
                types.append(ts.pop())
        res['atoms']['sector_types'] = types
        res['atoms']['all_pure'] = pure
        res['atoms']['n_S_atoms'] = types.count('S')
        res['atoms']['n_M_atoms'] = types.count('M')
        res['atoms']['pred_k_S_2k_M'] = (types.count('S') == k
                                        and types.count('M') == 2 * k)
        # ---- P-F: functional triples {f, g, f+g} ----
        colset = {c for c in cols if any(c)}
        colint = {c: sum(b << i for i, b in enumerate(c)) for c in colset}
        intcol = {v: c for c, v in colint.items()}
        triples = set()
        cl = sorted(colint.values())
        for i1 in range(len(cl)):
            for i2 in range(i1 + 1, len(cl)):
                s = cl[i1] ^ cl[i2]
                if s in intcol and s not in (cl[i1], cl[i2]):
                    triples.add(frozenset((cl[i1], cl[i2], s)))
        trip_list = sorted(sorted(t) for t in triples)
        trip_sect = []
        for t in trip_list:
            ts = []
            for ci in t:
                P = next(P for P in col_of if colint[col_of[P]] == ci)
                ts.append(typ(P))
            trip_sect.append(sorted(ts))
        res['atoms']['functional_triples'] = [
            {'cols': t, 'sectors': s}
            for t, s in zip(trip_list, trip_sect)]
        res['atoms']['n_triples'] = len(trip_list)
        res['atoms']['all_triples_1S_2M'] = all(
            s == ['M', 'M', 'S'] for s in trip_sect)
        cnt_in_triple = {}
        for t in trip_list:
            for ci in t:
                cnt_in_triple[ci] = cnt_in_triple.get(ci, 0) + 1
        res['atoms']['triples_per_atom'] = sorted(
            set(cnt_in_triple.values()))
        res['atoms']['triples_per_atom_uniform'] = (
            len(set(cnt_in_triple.values())) == 1
            and len(cnt_in_triple) == len(colset))
        print(f"P-F: {len(trip_list)} triples, per-triple 1S+2M: "
              f"{res['atoms']['all_triples_1S_2M']}, "
              f"per-atom counts={res['atoms']['triples_per_atom']}",
              flush=True)
        # ---- P-G: s action ----
        def s(P):
            i1 = (P + h) % ncls
            i2 = (d - P - h) % ncls
            return min(i1, i2)
        s_action = []
        s_ok = True
        for a in atoms:
            sb = set(s(P) for P in a)
            tgt = next((j for j, a2 in enumerate(atoms) if sb == set(a2)),
                       None)
            if tgt is None:
                s_ok = False
            s_action.append(tgt)
        res['atoms']['s_action_on_atoms'] = s_action
        res['atoms']['s_is_atom_permutation'] = s_ok
        print(f"P-G: s action on atoms: {s_action} perm={s_ok}",
              flush=True)

    # ---- P-H: SZ4 (M=3 blocks) ----
    if ncls % 3 == 0:
        orbs3 = iota_orbits(d, 3)
        oidx3 = {}
        for kk, (a, b) in enumerate(orbs3):
            oidx3[a] = kk
            oidx3[b] = kk
        mem = {kk: [] for kk in range(len(orbs3))}
        for P in pairs:
            mem[oidx3[P % 3]].append(P)
        fixed = [kk for kk, (a, b) in enumerate(orbs3) if a == b]
        fk = fixed[0]
        res['SZ4'] = {
            'r_star': orbs3[fk][0],
            'S_size': len(mem[fk]),
            'M_size': len(mem[1 - fk]),
            'S_sum': sum(tP[P] for P in mem[fk]) % q,
            'M_sum': sum(tP[P] for P in mem[1 - fk]) % q,
            'sizes_h_over_3': (len(mem[fk]) == h // 3
                               and len(mem[1 - fk]) == 2 * h // 3),
            'both_zero_sum': (sum(tP[P] for P in mem[fk]) % q == 0
                              and sum(tP[P] for P in mem[1 - fk]) % q == 0),
        }
        print(f"P-H: SZ4 r*={res['SZ4']['r_star']} "
              f"|S|={res['SZ4']['S_size']} |M|={res['SZ4']['M_size']} "
              f"zerosum={res['SZ4']['both_zero_sum']}", flush=True)

    # ---- P-I: GF(2) P1/P2/P3 ----
    taus = [r['tau'] for r in D['rows']]
    rows_S = [j for j in range(h) if typ_of(d)(taus[j]) == 'S']
    rows_M = [j for j in range(h) if typ_of(d)(taus[j]) == 'M']
    a = [[1 if E[j][i] == -1 else 0 for i in range(h)] for j in range(h)]
    Mset = [i for i, P in enumerate(pairs) if typ_of(d)(P) == 'M']
    Sset = [i for i, P in enumerate(pairs) if typ_of(d)(P) == 'S']
    fM = [sum(a[j][i] for i in Mset) % 2 for j in range(h)]
    fS_cls = sorted({fM[j] for j in rows_S})
    fM_cls = sorted({fM[j] for j in rows_M})
    p1 = len(fS_cls) == 1 and len(fM_cls) == 1
    fS1, fM1 = fS_cls[0], fM_cls[0]
    res['GF2'] = {
        'P1_factorization': p1,
        'S_r_size': len(Sset),
        'f_S': fS1, 'f_M': fM1,
        'P2_pinned_S': (fS1 == (len(Sset) - 1) % 2) if q >= 11 else None,
        'P3_dim_flip': ((fM1 - fS1) % 2 == (1 if dim == 0 else 0)),
    }
    print(f"P-I: GF(2) f(S)={fS1} f(M)={fM1} |S_r|={len(Sset)} "
          f"P1={p1} P2={res['GF2']['P2_pinned_S']} "
          f"P3={res['GF2']['P3_dim_flip']}", flush=True)

    # ---- P-J: TAU TS0-TS4 ----
    A = [sum(E[j][i] for i in Mset) for j in range(h)]
    gS = sorted({A[j] % 4 for j in rows_S})
    gM = sorted({A[j] % 4 for j in rows_M})
    ts0 = (len(gS) == 1 and len(gM) == 1)
    gS1, gM1 = gS[0], gM[0]
    delta = (gS1 - gM1) % 4
    ts1 = (gS1 == 2) if q >= 11 else None
    ts2 = ((delta == 2) == (dim == 0))
    j0 = rows_M[0]
    ts3 = ((A[j0] % 4 == 2) == (dim > 0)) if q >= 11 else None
    M1 = [i for i, P in enumerate(pairs) if typ_of(d)(P) == 'M'
          and (d - P) % 3 == (P + 1) % 3]
    M2 = [i for i, P in enumerate(pairs) if typ_of(d)(P) == 'M'
          and (d - P) % 3 == (P + 2) % 3]
    m1S = sorted({sum(E[j][i] for i in M1) % 4 for j in rows_S})
    m1M = sorted({sum(E[j][i] for i in M1) % 4 for j in rows_M})
    m2S = sorted({sum(E[j][i] for i in M2) % 4 for j in rows_S})
    m2M = sorted({sum(E[j][i] for i in M2) % 4 for j in rows_M})
    ts4 = (len(m1S) > 1 or len(m1M) > 1 or len(m2S) > 1 or len(m2M) > 1)
    bulkM = [sum(E[j][i] for i in Mset if pairs[i] != taus[j])
             for j in rows_M]
    tangM = [E[j][pairs.index(taus[j])] for j in rows_M]
    tang_corr = all((b + t) % 4 == gM1 for b, t in zip(bulkM, tangM))
    res['TAU'] = {
        'g_S': gS1, 'g_M': gM1, 'delta_mod4': delta,
        'TS0_factorization': ts0, 'TS1_S_unconditional2': ts1,
        'TS2_delta_dichotomy': ts2, 'TS3_single_Mrow_test': ts3,
        'TS4_subsectors_dont_factor': ts4,
        'tangent_bulk_correlation': tang_corr,
    }
    print(f"P-J: TAU g(S)={gS1} g(M)={gM1} delta={delta} TS0={ts0} "
          f"TS1={ts1} TS2={ts2} TS3={ts3} TS4={ts4} "
          f"tangcorr={tang_corr}", flush=True)

    # ---- P-K: ATOM-ORBIT (mod-6 blocks) ----
    if ncls % 6 == 0 and ncls // 6 > 1:
        orbs6 = iota_orbits(d, 6)
        oidx6 = {}
        for kk, (x, y) in enumerate(orbs6):
            oidx6[x] = kk
            oidx6[y] = kk
        blocks = [[] for _ in orbs6]
        for P in pairs:
            blocks[oidx6[P % 6]].append(P)
        blocks = [sorted(b) for b in blocks]
        sums6 = [sum(tP[P] for P in b) % q for b in blocks]
        rec = {
            'orbits_mod6': orbs6,
            'block_sizes': [len(b) for b in blocks],
            'block_sums': sums6,
            'all_zero_sum': all(s == 0 for s in sums6),
            '6_proper_divisor': True,
        }
        if 'atoms' in res:
            atom_sets = [set(sorted(v)) for c, v in cols.items()
                         if any(c)]
            contained = True
            apb = [0] * len(blocks)
            block_of = {}
            for ai, atom in enumerate(atom_sets):
                hit = [bi for bi, b in enumerate(blocks) if atom <= set(b)]
                if len(hit) != 1:
                    contained = False
                    break
                block_of[ai] = hit[0]
                apb[hit[0]] += 1
            rec['atom_block_containment'] = contained
            if contained:
                rec['atoms_per_block'] = apb
                rec['atoms_per_block_pred_k'] = k
                rec['atoms_per_block_match'] = all(
                    c == k for c in apb)
                # s block action = shift by h mod 6
                sa = res['atoms']['s_action_on_atoms']
                induced = {}
                consistent = True
                for ai in range(len(atom_sets)):
                    b_from = block_of[ai]
                    b_to = block_of[sa[ai]] if sa[ai] is not None else None
                    if b_from in induced and induced[b_from] != b_to:
                        consistent = False
                    induced[b_from] = b_to
                pred = {}
                for bi, (x, y) in enumerate(orbs6):
                    tgt = tuple(sorted(((x + h) % 6, (y + h) % 6)))
                    for bj, o in enumerate(orbs6):
                        if tuple(sorted(o)) == tgt:
                            pred[bi] = bj
                rec['s_block_induced'] = induced
                rec['s_block_predicted'] = pred
                rec['s_block_consistent'] = (consistent
                                             and induced == pred)
        res['ATOM_ORBIT'] = rec
        print(f"P-K: mod6 blocks sizes={rec['block_sizes']} "
              f"zerosum={rec['all_zero_sum']}"
              + (f" atoms/block={rec.get('atoms_per_block')} "
                 f"(pred {k}) match={rec.get('atoms_per_block_match')} "
                 f"s_block={rec.get('s_block_consistent')}"
                 if 'atoms_per_block' in rec else ''), flush=True)

    # ---- P-L: DIVISOR-ORBIT full sweep ----
    do0_sanity(D)
    sw = sweep(D)
    res['DIVISOR'] = {
        'pass_set': sw['pass_set'],
        'expected_set': sw['expected_set'],
        'converse_ok': sw['converse_ok'],
    }
    print(f"P-L: divisor sweep pass={sw['pass_set']} "
          f"expected={sw['expected_set']} "
          f"converse={'OK' if sw['converse_ok'] else 'VIOLATED'}",
          flush=True)
    return res, E, pairs


def main():
    qs = [int(x) for x in sys.argv[1:]] or [89]
    try:
        atoms_all = json.load(open('outputs/atoms_all.json'))
    except FileNotFoundError:
        atoms_all = None
    for q in qs:
        D = json.load(open(f'outputs/cprime_data_q{q}.json'))
        res, E, pairs = analyze(D, atoms_all)
        # merge atoms entry into atoms_all.json (ONLY if missing:
        # published entries are canonical - their atom order/s_action
        # depend on the 1550z kernel basis and must not be rewritten;
        # the fresh recomputation is cross-checked in P-D
        # 'match_atoms_all' instead)
        if 'atoms' in res and res['atoms'].get('partition_T'):
            if atoms_all is None or str(q) not in atoms_all:
                atoms_rec = {
                    'q': q, 'h': D['h'],
                    'dim_ker_B': res['dim_ker_B'],
                    'atoms': column_atoms(res, E, D),
                    'atom_sums': [res['atoms']['atom_tsums']],
                    's_action_on_atoms':
                        res['atoms']['s_action_on_atoms'],
                    'pairs': sorted(p['P'] for p in D['pairs']),
                    'tP': {str(p['P']): p['tP'] for p in D['pairs']},
                    'd': D['d'],
                }
                if atoms_all is None:
                    atoms_all = {}
                atoms_all[str(q)] = atoms_rec
                json.dump(atoms_all,
                          open('outputs/atoms_all.json', 'w'), indent=1)
                print(f"merged atoms entry for q={q} into "
                      f"outputs/atoms_all.json", flush=True)
            else:
                print(f"atoms entry for q={q} already published; "
                      f"kept canonical (match="
                      f"{res['atoms'].get('match_atoms_all')})",
                      flush=True)
        with open(f'outputs/q{q}_post.json', 'w') as f:
            json.dump(res, f, indent=1)
        print(f"saved outputs/q{q}_post.json", flush=True)


def column_atoms(res, E, D):
    """Recompute the column-equivalence atoms for the atoms_all merge
    (same grouping as P-D)."""
    from cprime_shadow_kernel import gf2_kernel as gk
    q, h, d, ncls = D['q'], D['h'], D['d'], D['ncls']
    pairs = [p['P'] for p in D['pairs']]
    B = [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)]
                     for i in range(1, h)]
    ker = gk(B, h)
    cols = {}
    for j, P in enumerate(pairs):
        c = tuple(ker[r][j] for r in range(len(ker)))
        cols.setdefault(c, []).append(P)
    return [sorted(v) for c, v in cols.items() if any(c)]


main()
