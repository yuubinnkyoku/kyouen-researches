"""Compare the F_2, F_3 and F_4 class censuses on the same 19 (t1,t2) buckets.

Output: output/census_compare.json with, for each q: N (smooth surfaces), TV distance and
chi-square to the size-proportional prediction, number of buckets seen, the t2=7 subtotal,
and the missing buckets.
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


def _q2_buckets(tab):
    group = list(e6.enumerate_group(e6.generators()))
    oracle = e6.TraceOracle()
    classes = sixer.conjugate_classes(group, oracle)
    cp = {}
    for (o, c, t), mem in classes.items():
        ps = determine.power_sums(mem[0], 2, oracle)
        cp[(o, tuple(c), t)] = (ps[0], ps[1])
    d2 = json.load(open(os.path.join(HERE, 'output', 'census_f2.json')))['distribution']
    obs = {}
    for k, v in d2.items():
        if k.startswith("('inconsistent'"):
            continue
        key = ast.literal_eval(k)
        pref = cp[(key[0], tuple(key[1]), key[2])]
        obs[pref] = obs.get(pref, 0) + v
    return obs


def build():
    tab = census_f3.class_prefix_table()
    out = {'buckets': len(tab), 'by_q': {}}
    obs2 = _q2_buckets(tab)
    for q, obs in ((2, obs2), (3, None), (4, None), (5, None)):
        if q == 5:
            d = json.load(open(os.path.join(HERE, 'output', 'census_f5.json')))
            obs = {(b['t1'], b['t2']): b['observed'] for b in d['buckets']}
            N = d['smooth']
        elif q == 3:
            d = json.load(open(os.path.join(HERE, 'output', 'census_f3.json')))
            obs = {(b['t1'], b['t2']): b['observed'] for b in d['buckets']}
            N = d['smooth']
        elif q == 4:
            d = json.load(open(os.path.join(HERE, 'output', 'census_f4.json')))
            obs = {(b['t1'], b['t2']): b['observed'] for b in d['buckets']}
            N = d['smooth']
        else:
            N = sum(obs2.values())
        exp = {k: sum(c['size'] for c in v) / TOTAL * N for k, v in tab.items()}
        tv = 0.5 * sum(abs(obs.get(k, 0) / N - exp[k] / N) for k in tab)
        chi2 = sum((obs.get(k, 0) - exp[k]) ** 2 / exp[k] for k in tab if exp[k] > 0)
        t7 = [k for k in tab if k[1] == 7]
        missing = [k for k in tab if obs.get(k, 0) == 0]
        out['by_q'][str(q)] = {
            'N': N, 'tv': round(tv, 3), 'chi2': round(chi2, 1),
            'buckets_seen': len([k for k in tab if obs.get(k, 0) > 0]),
            'missing': [[k[0], k[1]] for k in missing],
            't2_7_obs': sum(obs.get(k, 0) for k in t7),
            't2_7_exp': round(sum(exp[k] for k in t7), 1),
            'per_bucket': {('%d,%d' % k): [obs.get(k, 0), round(exp[k], 1)] for k in tab},
        }
    return out


if __name__ == '__main__':
    out = build()
    for q in ('2', '3', '4', '5'):
        b = out['by_q'][q]
        print('q=%s N=%d TV=%.3f chi2=%.1f buckets=%d/19 t2=7 obs %d exp %.1f'
              % (q, b['N'], b['tv'], b['chi2'], b['buckets_seen'],
                 b['t2_7_obs'], b['t2_7_exp']))
    with open(os.path.join(HERE, 'output', 'census_compare.json'), 'w', encoding='utf-8',
              newline='\n') as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
