"""ALT probe: is the tau-identified tangent-zeroed E alternating? (1130z)

Identification: column P <-> row j(P) = row_by_tau[P] (the row whose
tangent pair is P; tau is a bijection rows -> pairs by K3109/B4).

  A[j][j'] := E[j][tau_{j'}]  for j != j',  A[j][j] := 0.

ALT1: A[j][j'] == -A[j'][j] for all j != j'  (alternating).
ALT2: same up to the u-factors: E[j][tau_j'] * u_{tau_j} == -E[j'][tau_j] * u_{tau_{j'}}
      (i.e. alternating after the tangent-Vieta rescaling of each column).
ALT3: A + A^T == 2*? (record the value distribution of A[j][j'] + A[j'][j]).

Datasets: all 17 primes q=3..61 (saved extraction data).
"""
import json

datasets = []
for fn in ['cprime_small.json', 'cprime_big.json', 'cprime_q37.json']:
    datasets += json.load(open('outputs/' + fn))
datasets += json.load(open('outputs/ext_seq.json'))
for fn in ['cprime_data_q47.json', 'cprime_data_q53.json', 'cprime_data_q59.json',
           'cprime_data_q61.json']:
    datasets.append(json.load(open('outputs/' + fn)))


def build_E(D):
    pairs = [p['P'] for p in D['pairs']]
    rows = D['rows']; sec = D['sec']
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
    return E, pairs, u, row_by_tau


out = []
for D in datasets:
    q = D['q']; h = D['h']
    E, pairs, u, row_by_tau = build_E(D)
    taus = [r['tau'] for r in D['rows']]
    Pidx = {P: i for i, P in enumerate(pairs)}
    # A[j][j'] = E[j][tau_{j'}]
    A = [[0] * h for _ in range(h)]
    for j in range(h):
        for jp in range(h):
            if j != jp:
                A[j][jp] = E[j][Pidx[taus[jp]]]
    alt1_fail = sum(1 for j in range(h) for jp in range(j + 1, h)
                    if A[j][jp] != -A[jp][j])
    alt2_fail = sum(1 for j in range(h) for jp in range(j + 1, h)
                    if A[j][jp] * u[taus[jp]] != -A[jp][j] * u[taus[j]])
    # distribution of A[j][j'] + A[j'][j] and of products A[j][j']*A[jp][j]
    from collections import Counter
    sums = Counter(A[j][jp] + A[jp][j] for j in range(h)
                   for jp in range(j + 1, h))
    prods = Counter(A[j][jp] * A[jp][j] for j in range(h)
                    for jp in range(j + 1, h))
    # also: with the diagonal kept (tang_D[0] at (j, tau_j)) -- full
    # skew check including diagonal is impossible (diag nonzero), but check
    # whether E[j][tau_j'] * E[jp][tau_j] has a constant character per q
    rec = dict(q=q, h=h, alt1_fail=alt1_fail, alt2_fail=alt2_fail,
               n_pairs=h * (h - 1) // 2, sums=dict(sums), prods=dict(prods))
    out.append(rec)
    print(f"q={q}: ALT1 fail {alt1_fail}/{h*(h-1)//2}  ALT2 fail {alt2_fail}  "
          f"sums={dict(sums)} prods={dict(prods)}", flush=True)

with open('outputs/alt_probe.json', 'w') as f:
    json.dump(out, f, indent=1)
print("DONE")
