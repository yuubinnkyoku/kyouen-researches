"""Universal w-law (UW) verification + decomposition diagnostics (0930z).

UW (conjectured):  w_{rho(j)}(P) = chi(-1) * w_j(P),
where  w_j(P) = E[j][P] * E[j][s(P)],
rho = row involution with tau_{rho(j)} = s(tau_j)   (s = pair involution, s(P) = pairrep(P+h)),
chi(-1) = +1 if q = 1 mod 4, -1 if q = 3 mod 4.

E[j][P] = dl_{j,c} * u_P^[c != P]  (secant, c = c_P(j) in {P, d-P} from sel)
         = tang_D[0]                (P == tau_j diagonal)

Checks from extraction data only:
  W1  UW proper: w_{rho(j)}(P) == chi(-1) * w_j(P)  for ALL (j,P) incl. diagonal cases
  S1  selection alignment: sel_{rho(j)}(P) == sel_j(P)     [diagnostic; FALSE in general]
  S1b selection alignment on s(P)                          [diagnostic; FALSE in general]
  D1  dl-product law: dl_{rho(j)}(c_P(rho j)) * dl_{rho(j)}(c_{sP}(rho j))
      == - dl_j(c_P(j)) * dl_j(c_{sP}(j))                  [diagnostic; FALSE in general]
  W1m1  old N10-style check w_{rho(j)} == -w_j (fails for q=1 mod 4 by design)

Outputs: outputs/wlaw_decomp.json
"""
import json

datasets = []
for fn in ['cprime_small.json', 'cprime_big.json', 'cprime_q37.json']:
    datasets += json.load(open('outputs/' + fn))
datasets += json.load(open('outputs/ext_seq.json'))
for fn in ['cprime_data_q47.json', 'cprime_data_q53.json', 'cprime_data_q59.json',
           'cprime_data_q61.json']:
    datasets.append(json.load(open('outputs/' + fn)))

out = []
for D in datasets:
    q = D['q']; h = D['h']; d = D['d']; ncls = q + 1
    chim1 = 1 if q % 4 == 1 else -1   # chi(-1)
    pairs = [p['P'] for p in D['pairs']]
    rows = D['rows']; sec = D['sec']
    def pairrep(c):
        return min(c % ncls, (d - c) % ncls)
    def s_pair(P):
        return pairrep(P + h)
    row_by_tau = {r['tau']: i for i, r in enumerate(rows)}
    rho = [row_by_tau[s_pair(r['tau'])] for r in rows]
    # E matrix
    E = []
    u = {}
    for r in rows:
        D1, D2 = r['tang_D']
        u[r['tau']] = D1 * D2
    for r in rows:
        j = r['j']; tau = r['tau']
        rowE = []
        for P in pairs:
            if P == tau:
                rowE.append(r['tang_D'][0])
            else:
                sel, dl = sec[f"{j}_{P}"]
                w = 1 if sel == 1 else u[P]
                rowE.append(dl * w)
        E.append(rowE)
    Pidx = {P: i for i, P in enumerate(pairs)}
    # checks
    s1_fail = s1b_fail = d1_fail = w1_fail = w1m1_fail = 0
    s1_tot = d1_tot = w1_tot = 0
    diag_cases = {'both_off': 0, 'P_is_tau_j': 0, 'sP_is_tau_j': 0,
                  'P_is_tau_rho': 0, 'sP_is_tau_rho': 0}
    w_diag_ok = 0; w_diag_tot = 0
    for ji, r in enumerate(rows):
        j = r['j']; tau_j = r['tau']
        rj = rho[ji]; rr = rows[rj]; j2 = rr['j']; tau_r = rr['tau']
        for P in pairs:
            sP = s_pair(P)
            wj = E[ji][Pidx[P]] * E[ji][Pidx[sP]]
            wr = E[rj][Pidx[P]] * E[rj][Pidx[sP]]
            involves_diag = (P == tau_j) or (sP == tau_j) or (P == tau_r) or (sP == tau_r)
            w1_tot += 1
            if wr != chim1 * wj: w1_fail += 1
            if wr != -wj: w1m1_fail += 1
            if involves_diag:
                w_diag_tot += 1
                if wr == chim1 * wj: w_diag_ok += 1
                if P == tau_j: diag_cases['P_is_tau_j'] += 1
                if sP == tau_j: diag_cases['sP_is_tau_j'] += 1
                if P == tau_r: diag_cases['P_is_tau_rho'] += 1
                if sP == tau_r: diag_cases['sP_is_tau_rho'] += 1
                continue
            # off-diagonal in both rows: diagnostics
            selj = sec[f"{j}_{P}"][0]; selr = sec[f"{j2}_{P}"][0]
            s1_tot += 1
            if selj != selr: s1_fail += 1
            selj2 = sec[f"{j}_{sP}"][0]; selr2 = sec[f"{j2}_{sP}"][0]
            if selj2 != selr2: s1b_fail += 1
            dlj = sec[f"{j}_{P}"][1] * sec[f"{j}_{sP}"][1]
            dlr = sec[f"{j2}_{P}"][1] * sec[f"{j2}_{sP}"][1]
            d1_tot += 1
            if dlr != -dlj: d1_fail += 1
    rec = {'q': q, 'q_mod4': q % 4, 'chi_minus1': chim1,
           'rho_fixed_rows': sum(1 for i in range(len(rows)) if rho[i] == i),
           'W1_uw_fail': w1_fail, 'W1_total': w1_tot,
           'W1m1_oldsign_fail': w1m1_fail,
           'S1_sel_align_fail': s1_fail, 'S1_total': s1_tot,
           'S1b_sel_align_sP_fail': s1b_fail,
           'D1_dlproduct_law_fail': d1_fail, 'D1_total': d1_tot,
           'diag_cases': diag_cases, 'diag_uw_ok': w_diag_ok, 'diag_uw_tot': w_diag_tot}
    out.append(rec)
    print(f"q={q:3d} (q%4={q%4}) fixedrows={rec['rho_fixed_rows']} "
          f"UW fail {w1_fail}/{w1_tot} oldsign fail {w1m1_fail} "
          f"S1 fail {s1_fail}/{s1_tot} S1b fail {s1b_fail} "
          f"D1 fail {d1_fail}/{d1_tot} diagUW ok {w_diag_ok}/{w_diag_tot}")
json.dump(out, open('outputs/wlaw_decomp.json', 'w'), indent=1)
print('saved outputs/wlaw_decomp.json')
