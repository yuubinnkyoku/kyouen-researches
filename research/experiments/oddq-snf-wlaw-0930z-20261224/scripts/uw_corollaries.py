"""UW corollary bundle: UW-X equivalent form + Gram/product laws (0930z addendum 3).

UW (K3179, conjectured, 0 fails q=3..61):  w_{rho(j)}(P) = chi(-1) * w_j(P),
w_j(P) = E[j][P] * E[j][s(P)], rho = row involution (tau_{rho j} = s(tau_j)),
s = pair involution (s(P) = pairrep(P+h)), chi(-1) = +1 iff q = 1 mod 4.

This script verifies, from saved extraction data only, the following statements
(all PROVED as implications UW => corollary, by elementary +-1 arithmetic;
see K3180 for the proofs):

  UW-X (EQUIVALENT to UW):  X[j][P] := E[j][P]*E[rho j][P] satisfies
      X[j][s(P)] = chi(-1) * X[j][P]   for all (j, P).
  Proof of equivalence: X[j][P]*X[j][sP] = w_j(P)*w_{rho j}(P), and UW says
  w_{rho j} = chi(-1) w_j with w^2 = 1.

  For q = 3 mod 4 (s and rho fixed-point-free, chi(-1) = -1):
    GRAM-ZERO:  G[P][sP] = sum_j w_j(P) = 0   (column Gram, rho-orbit sum).
    RG-ZERO:    R[j][rho j] = sum_P X[j][P] = 0   (row Gram, UW-X pair sum).
    RP-CHI2:    rprod[rho j] = chi(2) * rprod[j]   (row products; transversal
                product over s-pairs, |T| = h/2, chi(-1)^{h/2} = chi(2)).
    CP-CHI2:    cprod[sP] = chi(2) * cprod[P]   (column products;
                cprod[P]*cprod[sP] = prod_j w_j(P) = chi(2), cprod^2 = 1).

  For q = 1 mod 4 (exactly one s-fixed pair P0, one rho-fixed row j0,
  chi(-1) = +1):
    RP-FIX:     rprod[rho j] = rprod[j] * E[j][P0] * E[rho j][P0].
    CP-FIX:     cprod[P] * cprod[sP] = w_{j0}(P).

Verification: 0 failures expected on all 17 primes q = 3..61.

Outputs: outputs/uw_corollaries.json
"""
import json

datasets = []
for fn in ['cprime_small.json', 'cprime_big.json', 'cprime_q37.json']:
    datasets += json.load(open('outputs/' + fn))
datasets += json.load(open('outputs/ext_seq.json'))
for fn in ['cprime_data_q47.json', 'cprime_data_q53.json', 'cprime_data_q59.json',
           'cprime_data_q61.json']:
    datasets.append(json.load(open('outputs/' + fn)))


def chi2(q):
    """Quadratic character of 2 mod q (q odd prime)."""
    return 1 if q % 8 in (1, 7) else -1


out = []
for D in datasets:
    q = D['q']; h = D['h']; d = D['d']; ncls = q + 1
    chim1 = 1 if q % 4 == 1 else -1
    pairs = [p['P'] for p in D['pairs']]
    rows = D['rows']; sec = D['sec']

    def pairrep(c):
        return min(c % ncls, (d - c) % ncls)

    def s_pair(P):
        return pairrep(P + h)

    row_by_tau = {r['tau']: i for i, r in enumerate(rows)}
    u = {}
    for r in rows:
        D1, D2 = r['tang_D']
        u[r['tau']] = D1 * D2
    E = []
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
    rho = [row_by_tau[s_pair(r['tau'])] for r in rows]
    s_map = {P: s_pair(P) for P in pairs}

    def w(ji, P):
        return E[ji][Pidx[P]] * E[ji][Pidx[s_map[P]]]

    # UW-X
    uwx_fail = sum(
        1 for ji in range(h) for P in pairs
        if E[ji][Pidx[P]] * E[rho[ji]][Pidx[P]]
        != chim1 * E[ji][Pidx[s_map[P]]] * E[rho[ji]][Pidx[s_map[P]]])
    # Gram / row-Gram
    cols = [[E[j][p] for j in range(h)] for p in range(h)]
    gram_fail = 0; rg_fail = 0
    if chim1 == -1:
        for P in pairs:
            if sum(cols[Pidx[P]][j] * cols[Pidx[s_map[P]]][j] for j in range(h)) != 0:
                gram_fail += 1
        for ji in range(h):
            if sum(E[ji][k] * E[rho[ji]][k] for k in range(h)) != 0:
                rg_fail += 1
    # products
    rprod = [1] * h
    for ji in range(h):
        for x in E[ji]:
            rprod[ji] *= x
    cprod = [1] * h
    for pi in range(h):
        for ji in range(h):
            cprod[pi] *= E[ji][pi]
    rp_fail = cp_fail = 0
    if chim1 == -1:
        for ji in range(h):
            if rprod[rho[ji]] != chi2(q) * rprod[ji]:
                rp_fail += 1
        for P in pairs:
            if cprod[Pidx[s_map[P]]] != chi2(q) * cprod[Pidx[P]]:
                cp_fail += 1
    else:
        j0 = [ji for ji in range(h) if rho[ji] == ji][0]
        P0 = [P for P in pairs if s_map[P] == P][0]
        for ji in range(h):
            if rprod[rho[ji]] != rprod[ji] * E[ji][Pidx[P0]] * E[rho[ji]][Pidx[P0]]:
                rp_fail += 1
        for P in pairs:
            if cprod[Pidx[P]] * cprod[Pidx[s_map[P]]] != w(j0, P):
                cp_fail += 1
    rec = {'q': q, 'q_mod4': q % 4, 'h': h,
           'uwx_fail': uwx_fail, 'uwx_total': h * h,
           'gram_zero_fail': gram_fail, 'rg_zero_fail': rg_fail,
           'rprod_fail': rp_fail, 'cprod_fail': cp_fail}
    out.append(rec)
    print(f"q={q:3d} (mod 4 = {q % 4}): UW-X {uwx_fail}/{h*h}"
          + (f"  G-zero {gram_fail}/{h}  RG-zero {rg_fail}/{h}"
             f"  RP-CHI2 {rp_fail}/{h}  CP-CHI2 {cp_fail}/{h}" if chim1 == -1
             else f"  RP-FIX {rp_fail}/{h}  CP-FIX {cp_fail}/{h}"))

json.dump(out, open('outputs/uw_corollaries.json', 'w'), indent=1)
print('saved outputs/uw_corollaries.json')
