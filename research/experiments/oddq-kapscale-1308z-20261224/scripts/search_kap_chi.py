"""KAP-CHI negative search (1308z fastlane, K3187 residual 10-4).

Question: can chi(kap_1^a), chi(kap_2^a) or chi(r_a) (the per-row anchor
scales / their ratio, the irreducible content of the kappa_1 value
formula) be written as a product of <= 3 "simple" character factors
from the standard row-invariant pool?

Pool (per row): chi(A), chi(B), chi(C), chi(s), chi(t), chi(det),
chN = chi(-1), chi(2), chi(-2), chi(N(Nu)), chi(N(Nv)), and the parity
signs (-1)^tau, (-1)^{c1}, (-1)^{c2}, (-1)^{cls(Nu)}, (-1)^{fixed},
(-1)^{[C=0]}, (-1)^{[sig=id]}.

Method: exhaustive enumeration of all products of 1..3 distinct pool
factors, tested against all 51 census rows (q = 5..23). A candidate must
match every row exactly.

Result (as of this run): NO candidate fits any of the three targets.
This is a finite negative search over a fixed pool -- NOT a proof that
no formula exists; it delimits where the kappa_1 value formula does
not live.

Usage: python3 search_kap_chi.py kap_scale_q5-23.json
"""
import itertools
import json
import sys


def chi(q, a):
    a %= q
    return 0 if a == 0 else (1 if pow(a, (q - 1) // 2, q) == 1 else -1)


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else 'kap_scale_q5-23.json'
    data = json.load(open(src))
    rows = []
    for blk in data:
        q = blk['q']
        for a, v in blk['rows_info'].items():
            rows.append(dict(q=q, **v))
    print(f"rows loaded: {len(rows)}")

    cands = {
        'chiA': lambda r: chi(r['q'], r['A']),
        'chiB': lambda r: chi(r['q'], r['B']),
        'chiC': lambda r: chi(r['q'], r['C']),
        'chis': lambda r: chi(r['q'], r['s']),
        'chit': lambda r: chi(r['q'], r['t']),
        'chidet': lambda r: chi(r['q'], r['det']),
        'chN': lambda r: 1 if r['q'] % 4 == 1 else -1,
        'chi2': lambda r: chi(r['q'], 2),
        'chim2': lambda r: chi(r['q'], r['q'] - 2),
        'chiNNu': lambda r: chi(r['q'], r['NNu']),
        'chiNNv': lambda r: chi(r['q'], r['NNv']),
        'tau%2': lambda r: -1 if r['tau'] % 2 else 1,
        'c1%2': lambda r: -1 if r['clsY'][0] % 2 else 1,
        'c2%2': lambda r: -1 if r['clsY'][1] % 2 else 1,
        'clsNu%2': lambda r: -1 if r['clsNu'] % 2 else 1,
        'fixed': lambda r: -1 if r['fixed'] else 1,
        'C0': lambda r: -1 if r['C'] == 0 else 1,
        'sig_id': lambda r: -1 if r['sig'] == 'id' else 1,
    }
    names = sorted(cands)
    for tgt in ['kapS1', 'kapS2', 'r']:
        target = [chi(r['q'], r[tgt]) for r in rows]
        best = (None, -1)
        found = []
        for k in (1, 2, 3):
            for combo in itertools.combinations(names, k):
                ok = 0
                for r, t in zip(rows, target):
                    val = 1
                    for nm in combo:
                        v = cands[nm](r)
                        if v == 0:
                            val = None
                            break
                        val *= v
                    if val == t:
                        ok += 1
                    else:
                        break
                else:
                    ok = len(rows)
                if ok == len(rows):
                    found.append(combo)
                if ok > best[1]:
                    best = (combo, ok)
        print(f"target chi({tgt}): exact formulas: "
              f"{found if found else 'NONE'}; best {best[1]}/{len(rows)} "
              f"by {best[0]}")


if __name__ == '__main__':
    main()
