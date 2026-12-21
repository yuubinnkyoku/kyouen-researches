"""Compare the F_3 class census (K2902) with the F_2 census (K2900) on the same 19 buckets.

Writes output/f3_vs_f2.json: the (t1,t2) bucket table with observed/expected counts for both
fields, the total-variation distance and chi-square for each, and the t2=7 (U^2=1) summary.
"""
import ast
import json
import os

import census_f3
import determine
import e6
import sixer

HERE = os.path.dirname(os.path.abspath(__file__))
TOTAL = 51840


def build():
    tab = census_f3.class_prefix_table()
    group = list(e6.enumerate_group(e6.generators()))
    oracle = e6.TraceOracle()
    classes = sixer.conjugate_classes(group, oracle)
    cp = {}
    for (o, c, t), mem in classes.items():
        ps = determine.power_sums(mem[0], 2, oracle)
        cp[(o, tuple(c), t)] = (ps[0], ps[1])

    d3 = json.load(open(os.path.join(HERE, 'output', 'census_f3.json')))
    obs3 = {(b['t1'], b['t2']): b['observed'] for b in d3['buckets']}
    N3 = d3['smooth']

    d2 = json.load(open(os.path.join(HERE, 'output', 'census_f2.json')))['distribution']
    obs2 = {}
    for k, v in d2.items():
        if k.startswith("('inconsistent'"):
            continue
        key = ast.literal_eval(k)
        pref = cp[(key[0], tuple(key[1]), key[2])]
        obs2[pref] = obs2.get(pref, 0) + v
    N2 = sum(obs2.values())

    rows = []
    for k in sorted(tab):
        size = sum(c['size'] for c in tab[k])
        e2 = size / TOTAL * N2
        e3 = size / TOTAL * N3
        rows.append({'t1': k[0], 't2': k[1], 'size': size,
                     'obs2': obs2.get(k, 0), 'exp2': round(e2, 1),
                     'obs3': obs3.get(k, 0), 'exp3': round(e3, 1),
                     'classes': [{'order': c['order'], 'trace': c['trace']} for c in tab[k]]})

    def tv(obs, N):
        return 0.5 * sum(abs(obs.get(k, 0) / N - sum(c['size'] for c in tab[k]) / TOTAL)
                         for k in tab)

    def chi2(obs, N):
        out = 0.0
        for k in tab:
            e = sum(c['size'] for c in tab[k]) / TOTAL * N
            if e > 0:
                out += (obs.get(k, 0) - e) ** 2 / e
        return out

    t7 = [r for r in rows if r['t2'] == 7]
    out = {
        'N2': N2, 'N3': N3,
        'tv2': round(tv(obs2, N2), 3), 'tv3': round(tv(obs3, N3), 3),
        'chi2_2': round(chi2(obs2, N2), 1), 'chi2_3': round(chi2(obs3, N3), 1),
        'rows': rows,
        't2_7': {'size': sum(r['size'] for r in t7),
                 'obs2': sum(r['obs2'] for r in t7), 'exp2': round(sum(r['exp2'] for r in t7), 1),
                 'obs3': sum(r['obs3'] for r in t7), 'exp3': round(sum(r['exp3'] for r in t7), 1)},
        'missing3': [r for r in rows if r['obs3'] == 0],
    }
    return out


if __name__ == '__main__':
    out = build()
    print('N2=%d N3=%d  TV2=%s TV3=%s  chi2_2=%s chi2_3=%s'
          % (out['N2'], out['N3'], out['tv2'], out['tv3'], out['chi2_2'], out['chi2_3']))
    print('t2=7:', out['t2_7'])
    print('missing at F3:', [(r['t1'], r['t2']) for r in out['missing3']])
    with open(os.path.join(HERE, 'output', 'f3_vs_f2.json'), 'w', encoding='utf-8',
              newline='\n') as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
