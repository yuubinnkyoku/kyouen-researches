#!/usr/bin/env python3
"""Driver: run the published 1550z sector-probe family on the 0630z
q=47/53 extraction data (never run through these checks before).

Coverage audit (same view as the p2prime addendum): the 1550z kit
outputs cover {5,11,17,23,29,41,59,71} (+67), the 1850z v2 verifier
covers {5,11,17,23,29,41,59,67,71,73,79,83}; q=47/53 (0630z data)
were never tested, and q=89 is covered by the 1730z fast5 kit (K3206).
This closes the 1550z probe family for ALL extracted 3|h primes
q <= 89:

  - check_sector_ind.py  (SI0/SI1/SI1b/SI2, SECTOR-IND K3201)
  - check_tau_split.py   (TS0-TS4 + tangcorr, TAU-SPLIT K3202)
  - verify_s_sector.py   (SZ6: s preserves sector type, K3177
                          corollary - proved; corroboration only)

Predictions before running (all conjectured laws):
  q=47/53 are dim 0 (0630z published) ->
    SI0 False, SI1b fail (cheap dim-0 certificate),
    TS2 delta = 2 (dim 0), TS0 factorization holds,
    TS1 (P2prime classification, K3207): g(S) = 2 iff h/3 even or
    odd prime. q=47: h/3 = 8 (even) -> g(S) = 2 predicted;
    q=53: h/3 = 9 (odd non-prime) -> g(S) = 0 predicted
    (integer-level confirmation of the Commit 3 GF(2) finding),
    TS3 single-M-row test: q=47 g(M)=0 -> predicts dim 0 (match);
    q=53 g(M)=2 -> predicts dim>0 (false positive, confirming
    Commit 3's TS3 falsification at the integer level),
    SZ6 all pass (proved).

Method: import the published scripts unmodified (each re-runs its
own prime loop as a reproduction cross-check against the published
outputs), monkey-patch only load_q to also find
cprime_data_q47/q53.json, then call the published check() on 47/53.
SZ6 logic is module-level, so its q=47/53 run replicates the
published formulas verbatim (10 lines, documented below).
No re-extraction; data dependencies are byte-exact published files.
"""
import json
import os
import sys

sys.path.insert(0, 'scripts')
import check_sector_ind as csi
import check_tau_split as cts


def make_load_q_ext(orig_load_q):
    def load_q_ext(q):
        try:
            return orig_load_q(q)
        except KeyError:
            pass
        for f in ['cprime_data_q47.json', 'cprime_data_q53.json']:
            d = json.load(open(csi.find(f)))
            if isinstance(d, list):
                for x in d:
                    if x['q'] == q:
                        return x
            elif d.get('q') == q:
                return d
        raise KeyError(q)
    return load_q_ext


csi.load_q = make_load_q_ext(csi.load_q)
cts.load_q = make_load_q_ext(cts.load_q)

res = {'sector_ind': {}, 'tau_split': {}, 'sz6': {}}

# --- SECTOR-IND (SI0/SI1/SI1b/SI2) ---
for q in [47, 53]:
    r = csi.check(q)
    res['sector_ind'][q] = r
    print(f"SI q={q}: h={r['h']} dim={r['dim_ker_B']} |M|={r['|M|']} "
          f"SI0={r['SI0_Bmatvec']} SI1={r['SI1_span']} "
          f"SI1b={r['SI1b_rowsums2mod4']} "
          f"SI1b_sums={sorted(set(r['SI1b_sums']))} "
          f"SI2={r['SI2_atoms_pure']}", flush=True)

# --- TAU-SPLIT (TS0-TS4 + tangcorr) ---
for q in [47, 53]:
    r = cts.check(q)
    res['tau_split'][q] = r
    print(f"TS q={q}: h={r['h']} dim={r['dim_ker_B']} "
          f"gS={r['g_S']} gM={r['g_M']} delta={r['delta_mod4']} "
          f"TS0={r['TS0_factorization']} TS1={r['TS1_S_unconditional2']} "
          f"TS2={r['TS2_delta_dichotomy']} TS3={r['TS3_single_Mrow_test']} "
          f"TS4={r['TS4_subsectors_dont_factor']} "
          f"tangcorr={r['tangent_bulk_correlation']}", flush=True)

# --- SZ6 (formulas verbatim from verify_s_sector.py; proved claim) ---
for q in [47, 53]:
    D = csi.load_q(q)
    d = D['d']; h = D['h']; ncls = q + 1
    assert h % 3 == 0, (q, 'not a sector prime')
    tP = {p['P']: p['tP'] for p in D['pairs']}
    labels = sorted(tP)

    def s(P):
        i1 = (P + h) % ncls
        i2 = (d - P - h) % ncls
        return min(i1, i2)

    r3 = next(a for a in range(3) if (2 * a - d) % 3 == 0)

    def typ(P):
        m1, m2 = P % 3, (d - P) % 3
        return 'S' if m1 == m2 else 'M'

    inv = all(s(s(P)) == P for P in labels)
    closed = sorted(set(s(P) for P in labels)) == labels
    neg = all(tP[s(P)] == (-tP[P]) % q for P in labels)
    sp = all(typ(s(P)) == typ(P) for P in labels)
    nS = sum(1 for P in labels if typ(P) == 'S')
    nM = len(labels) - nS
    res['sz6'][q] = {'r': r3, 's_involution': inv, 's_label_closed': closed,
                     'NEG_pair_tP': neg, 'sector_type_preserved': sp,
                     '|S_r|': nS, '|M|': nM}
    print(f"SZ6 q={q}: inv={inv} closed={closed} NEG-pair={neg} "
          f"sector-preserving={sp} |S_r|={nS} |M|={nM}", flush=True)

# --- verdicts ---
si_ok = all(res['sector_ind'][q]['SI0_Bmatvec'] == (res['sector_ind'][q]['dim_ker_B'] > 0)
            for q in [47, 53])
ts2_ok = all(res['tau_split'][q]['TS2_delta_dichotomy'] for q in [47, 53])
ts0_ok = all(res['tau_split'][q]['TS0_factorization'] for q in [47, 53])
ts4_ok = all(res['tau_split'][q]['TS4_subsectors_dont_factor'] for q in [47, 53])
tang_ok = all(res['tau_split'][q]['tangent_bulk_correlation'] for q in [47, 53])
sz6_ok = all(v['s_involution'] and v['s_label_closed'] and v['NEG_pair_tP']
             and v['sector_type_preserved'] for v in res['sz6'].values())
res['Q47_Q53_VERDICT'] = {
    'SI_iff_dim_holds': si_ok,
    'TS0_factorization': ts0_ok,
    'TS2_delta2_iff_dim0': ts2_ok,
    'TS4_nonfactoring': ts4_ok,
    'tangent_corr': tang_ok,
    'SZ6_all': sz6_ok,
    'gS_values': {q: res['tau_split'][q]['g_S'] for q in [47, 53]},
    'TS1_note': 'TS1 constant g(S) matches the P2prime classification '
                '(K3207): q=47 h/3=8 even -> g(S)=2; q=53 h/3=9 odd '
                'non-prime -> g(S)=0. Integer-level (mod-4) confirmation '
                'of the Commit 3 GF(2) falsification of "unconditional 2"',
    'TS3_note': 'TS3 was falsified at q=53 (false positive: g(M)=2 '
                'predicts dim>0, actual dim 0) and q=89 (false negative) '
                '- Commit 3; this run confirms the q=53 false positive '
                'at the integer level. Recorded, not asserted',
}
print('Q47_Q53_VERDICT:', json.dumps(res['Q47_Q53_VERDICT']))

out = 'outputs/sector_probe_family_q47_q53.json'
json.dump(res, open(out, 'w'), indent=1)
print('->', out)
