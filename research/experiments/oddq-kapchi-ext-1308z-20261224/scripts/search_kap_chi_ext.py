"""Extended chi-pool search for the K3190 §10-4 residual bit
(1308z fastlane, follow-up to K3190 KAP-SCALE).

Targets: u_a = chi(kap_1^a), chi(kap_2^a), chi(r_a), and the pair
product u_a * u_{rho a}.

Pool (33 factors per row) = the original 18-factor pool of the K3190
kit search_kap_chi.py PLUS:
  - the SCALE characters chi(kapNu), chi(kapNv), chi(kapN) of the
    non-anchor row elements (genuinely new: by N-ANCHOR-GEN every
    norm character chi(N(y)) equals the class parity (-1)^{cls(y)},
    so the original pool had NO scale information at all),
  - class parities (-1)^{cls(Nv)}, (-1)^{cls(N)}, (-1)^{cls(W)}
    (W: per-q frame constant),
  - mod-4 bits (-1)^{c1//2}, (-1)^{c2//2}, (-1)^{clsNu//2},
    (-1)^{clsNv//2}, (-1)^{clsN//2}, (-1)^{tau//2},
  - chi(A-s), chi(A+s), chi(N(n)),
  - the frame scale character chi(kapW) (per-q constant).

Method: exhaustive enumeration of products of 1..4 distinct pool
factors (i.e., GF(2)-LINEAR functions of the factor log-bits; NOT
arbitrary boolean functions), tested against (a) all 51 census rows,
(b) the 40 C!=0 rows alone, (c) the 27 rho-pairs for the pair
product. A candidate must match every row exactly.

Result (as of this run): NO candidate fits any target in any
setting. This is a finite negative search -- NOT a proof that no
formula exists.

Usage: python3 search_kap_chi_ext.py kap_ext_q5-23.json
"""
import itertools
import json
import sys


def chi(q, a):
    a %= q
    return 0 if a == 0 else (1 if pow(a, (q - 1) // 2, q) == 1 else -1)


def build_rows(data):
    rows = []
    pairs = []
    for blk in data:
        q = blk['q']
        chN = chi(q, q - 1)
        clsW, kapW = blk['frame']['clsW'], blk['frame']['kapW']
        rho = blk['rho']
        ri = blk['rows_info']
        seen = set()
        for a, v in ri.items():
            A, B, C, s, t = v['A'], v['B'], v['C'], v['s'], v['t']
            c1, c2 = v['clsY']
            pool = {
                'chA': chi(q, A), 'chB': chi(q, B), 'chC': chi(q, C),
                'chs': chi(q, s), 'cht': chi(q, t),
                'chdet': chi(q, v['det']), 'chN': chN,
                'ch2': chi(q, 2), 'chm2': chi(q, -2),
                'chNNu': chi(q, v['NNu']), 'chNNv': chi(q, v['NNv']),
                'tau%2': (-1) ** (v['tau'] % 2),
                'c1%2': (-1) ** (c1 % 2), 'c2%2': (-1) ** (c2 % 2),
                'clsNu%2': (-1) ** (v['clsNu'] % 2),
                'fixed': -1 if v['fixed'] else 1,
                'C0': -1 if C == 0 else 1,
                'chkapNu': chi(q, v['kapNu']),
                'chkapNv': chi(q, v['kapNv']),
                'chkapN': chi(q, v['kapN']),
                'clsNv%2': (-1) ** (v['clsNv'] % 2),
                'clsN%2': (-1) ** (v['clsN'] % 2),
                'clsW%2': (-1) ** (clsW % 2), 'chkapW': chi(q, kapW),
                'c1//2': (-1) ** (c1 // 2), 'c2//2': (-1) ** (c2 // 2),
                'clsNu//2': (-1) ** (v['clsNu'] // 2),
                'clsNv//2': (-1) ** (v['clsNv'] // 2),
                'clsN//2': (-1) ** (v['clsN'] // 2),
                'tau//2': (-1) ** (v['tau'] // 2),
                'chAms': chi(q, (A - s) % q), 'chAps': chi(q, (A + s) % q),
                'chNn': chi(q, v['Nn']),
            }
            rows.append((q, a, pool, chi(q, v['kapS1']),
                         chi(q, v['kapS2']), chi(q, v['r']), C))
        # pair-level records for u_a * u_{rho a}
        for a, v in ri.items():
            ra = str(rho[a])
            key = tuple(sorted((a, ra)))
            if key in seen:
                continue
            seen.add(key)
            v2 = ri[ra]
            # use row a's pool (representative) extended with pair det char
            base = next(r for r in rows if r[0] == q and r[1] == a)
            pool = dict(base[2])
            pool['chdet2'] = chi(q, v['det'] * v2['det'] % q)
            pairs.append((q, key, pool,
                          chi(q, v['kapS1']) * chi(q, v2['kapS1'])))
    return rows, pairs


def search(records, ti, maxk=4, label=''):
    keys = sorted(records[0][2].keys())
    found = []
    best = (0, None)
    for k in range(1, maxk + 1):
        for combo in itertools.combinations(keys, k):
            cnt = 0
            for rec in records:
                x = 1
                for f in combo:
                    x *= rec[2][f]
                if x == rec[3 + ti]:
                    cnt += 1
            if cnt == len(records):
                found.append(combo)
            if cnt > best[0]:
                best = (cnt, combo)
    print(f'{label}: exact formulas: {found if found else "NONE"}; '
          f'best {best[0]}/{len(records)} by {best[1]}')
    return found


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else 'kap_ext_q5-23.json'
    data = json.load(open(src))
    rows, pairs = build_rows(data)
    print('rows loaded:', len(rows), 'pairs loaded:', len(pairs))
    print('pool size:', len(sorted(rows[0][2].keys())))
    allrows = rows
    cnrows = [r for r in rows if r[6] != 0]
    for label, sub in (('all 51 rows', allrows), ('40 C!=0 rows', cnrows)):
        for name, ti in (('chi(kapS1)', 0), ('chi(kapS2)', 1), ('chi(r)', 2)):
            search(sub, ti, 4, f'[{label}] {name}')
    # pair product
    keys = sorted(pairs[0][2].keys())
    found = []
    best = (0, None)
    for k in range(1, 5):
        for combo in itertools.combinations(keys, k):
            cnt = 0
            for (q, key, pool, tgt) in pairs:
                x = 1
                for f in combo:
                    x *= pool[f]
                if x == tgt:
                    cnt += 1
            if cnt == len(pairs):
                found.append(combo)
            if cnt > best[0]:
                best = (cnt, combo)
    print(f'[27 pairs] u_a*u_(rho a): exact formulas: '
          f'{found if found else "NONE"}; best {best[0]}/{len(pairs)} by {best[1]}')


if __name__ == '__main__':
    main()
