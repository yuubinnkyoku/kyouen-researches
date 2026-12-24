"""X-level analysis of the universal w-law (0930z fastlane).

UW conjecture: w_{rho(j)}(P) = chi(-1)*w_j(P), i.e. for R = X[rho(j)][P]*X[rho(j)][sP]
/ (X[j][P]*X[j][sP]):  chi(-R) = +1  (-R is a square in GF(q)).
"""
import json

def chi(q, x):
    x %= q
    if x == 0: return 0
    return 1 if pow(x, (q-1)//2, q) == 1 else -1

# join chars (X, xu) with cprime extraction (tau, pairs) by (q, j)
cprime = {}
for fn in ['cprime_small.json', 'cprime_big.json']:
    for D in json.load(open('outputs/' + fn)):
        cprime[D['q']] = D

results = []
for fn in ['chars_small.json', 'chars_big.json']:
    for rec in json.load(open('outputs/' + fn)):
        q = rec['q']; h = rec['h']; d = rec['d']; ncls = q+1
        X = rec['X']; xu = rec['xu']
        D = cprime[q]
        assert D['d'] == d and D['h'] == h
        pairs = [p['P'] for p in D['pairs']]
        rows = D['rows']
        def pairrep(c): return min(c % ncls, (d-c) % ncls)
        def s_pair(P): return pairrep(P + h)
        row_by_tau = {r['tau']: i for i, r in enumerate(rows)}
        rho = [row_by_tau[s_pair(r['tau'])] for r in rows]
        Pidx = {P: i for i, P in enumerate(pairs)}
        uw_fail = 0; uw_tot = 0
        p1_fail = 0; p2_fail = 0; p1_tot = 0
        neg_ratio_vals = {}
        for ji, r in enumerate(rows):
            j = r['j']
            j2 = rows[rho[ji]]['j']
            for P in pairs:
                sP = s_pair(P)
                xj = X[f"{j}_{P}"] * X[f"{j}_{sP}"] % q
                xr = X[f"{j2}_{P}"] * X[f"{j2}_{sP}"] % q
                R = xr * pow(xj, q-2, q) % q
                uw_tot += 1
                if chi(q, (-R) % q) != 1:
                    uw_fail += 1
                else:
                    neg_ratio_vals[(j, P)] = R
                # P1: X[rho(j)][P]/X[j][sP] constant over P? (per row-orbit)
                p1_tot += 1
        # P1/P2 per row orbit
        p1_const = True; p2_const = True
        for ji, r in enumerate(rows):
            j = r['j']; j2 = rows[rho[ji]]['j']
            if rho[ji] == ji: continue
            vals1 = set(); vals2 = set()
            for P in pairs:
                v1 = X[f"{j2}_{P}"] * pow(X[f"{j}_{s_pair(P)}"], q-2, q) % q
                v2 = X[f"{j2}_{P}"] * pow(X[f"{j}_{P}"], q-2, q) % q
                vals1.add(v1); vals2.add(v2)
            if len(vals1) > 1: p1_const = False
            if len(vals2) > 1: p2_const = False
        print(f"q={q}: UW fail {uw_fail}/{uw_tot}, P1 const={p1_const}, P2 const={p2_const}")
        results.append({'q': q, 'uw_fail': uw_fail, 'uw_tot': uw_tot,
                        'P1_const': p1_const, 'P2_const': p2_const,
                        'neg_ratio_vals': {f"{j}_{P}": R for (j, P), R in neg_ratio_vals.items()}})
json.dump(results, open('outputs/xlaw.json', 'w'), indent=1)
# print a few -ratio values for q=19 to eyeball structure
for rec in results:
    if rec['q'] == 19:
        items = list(rec['neg_ratio_vals'].items())[:10]
        print('q=19 -R samples:', items)
