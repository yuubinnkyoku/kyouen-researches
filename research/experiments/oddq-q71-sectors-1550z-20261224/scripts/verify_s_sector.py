"""SZ6: s (K3177 NEG-pair involution) preserves the mod-3 sector type.

K3177 (proved, all odd primes q): s(pair(c)) = pair(c+h) is a
well-defined involution on class pairs with tP(s(P)) = -tP(P).
For q = 5 mod 6 (3 | h), the class translation c -> c+h satisfies
h = 0 mod 3, so the residues (c mod 3, (d-c) mod 3) of a pair's two
classes are invariant under s. Hence s maps S_r pairs to S_r pairs
and M pairs to M pairs -- E3K-S part (3) is a COROLLARY of K3177
(proved, unconditional for q = 5 mod 6; no kernel assumption).

This script verifies numerically at every saved q = 5 mod 6:
  - s is involutive on the pair labels and maps the label set onto
    itself (label formula from analyze_ker_q59.py),
  - NEG-pair tP(s(P)) = -tP(P) (K3177 characterisation),
  - sector type (via label residues = class residues mod 3, since
    h = 0 mod 3) is preserved: S_r -> S_r, M -> M.
"""
import sys, os, json
sys.path.insert(0, 'scripts')
DATA_DIRS = ['data', 'outputs', '.']


def find(name):
    for d in DATA_DIRS:
        if os.path.exists(os.path.join(d, name)):
            return os.path.join(d, name)
    raise FileNotFoundError(name)


def out(name):
    return os.path.join('outputs' if os.path.isdir('outputs') else 'verify', name)


def load_q(q):
    for f in [find('cprime_small.json'), find('cprime_big.json'),
              find('ext_seq.json'), find('cprime_data_q59.json')]:
        d = json.load(open(f))
        if isinstance(d, list):
            for x in d:
                if x['q'] == q:
                    return x
        elif d.get('q') == q:
            return d
    raise KeyError(q)


res = {}
for q in [5, 11, 17, 23, 29, 41, 59]:
    D = load_q(q)
    d = D['d']; h = D['h']; ncls = q + 1
    assert h % 3 == 0, (q, 'not a sector prime')
    tP = {p['P']: p['tP'] for p in D['pairs']}
    labels = sorted(tP)

    def s(P):
        i1 = (P + h) % ncls
        i2 = (d - P - h) % ncls
        return min(i1, i2)

    r = next(a for a in range(3) if (2 * a - d) % 3 == 0)

    def typ(P):
        m1, m2 = P % 3, (d - P) % 3
        return 'S' if m1 == m2 else 'M'

    inv = all(s(s(P)) == P for P in labels)
    closed = sorted(set(s(P) for P in labels)) == labels
    neg = all(tP[s(P)] == (-tP[P]) % q for P in labels)
    sp = all(typ(s(P)) == typ(P) for P in labels)
    # per-type counts and image counts
    nS = sum(1 for P in labels if typ(P) == 'S')
    nM = len(labels) - nS
    res[q] = {'r': r, 's_involution': inv, 's_label_closed': closed,
              'NEG_pair_tP': neg, 'sector_type_preserved': sp,
              '|S_r|': nS, '|M|': nM}
    print(f"q={q}: inv={inv} closed={closed} NEG-pair={neg} "
          f"sector-preserving={sp} |S_r|={nS} |M|={nM}", flush=True)

ok = all(v['s_involution'] and v['s_label_closed'] and v['NEG_pair_tP']
         and v['sector_type_preserved'] for v in res.values())
res['ALL_PASS'] = ok
json.dump(res, open(out('s_sector_check.json'), 'w'), indent=1)
print('SZ6 ALL PASS:', ok, '->', out('s_sector_check.json'))
