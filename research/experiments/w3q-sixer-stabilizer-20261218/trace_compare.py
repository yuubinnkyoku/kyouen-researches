"""Trace-level (t_1 = tr(Frob|NS)) comparison across q = 2,3,4,5,7 vs size-proportional.

Expected trace mass: sum of |C| over the 25 classes with tr(C) = t.
q=2,3,4: derived from the bucket censuses (census_compare.json).
q=5,7: census_trace_raw.json (fresh large samples, t_1 only).
Monte-Carlo p-values for TV and chi-square under the trace-proportional null.

Writes output/census_trace.json.
"""
import json
import os
import random
from collections import defaultdict

import census_f3

HERE = os.path.dirname(os.path.abspath(__file__))
TOTAL = 51840


def expected_trace_sizes():
    tab = census_f3.class_prefix_table()
    sizes = defaultdict(int)
    for (t1, t2), v in tab.items():
        sizes[t1] += sum(c['size'] for c in v)
    return dict(sizes)


def bucket_trace(per_bucket):
    out = defaultdict(int)
    for k, v in per_bucket.items():
        t1 = int(k.split(',')[0])
        out[t1] += v[0]
    return dict(out)


def stats(tt, sizes, N, nsim=4000, seed=321):
    keys = sorted(sizes)
    p = [sizes[k] / TOTAL for k in keys]
    obs = [tt.get(k, 0) for k in keys]
    # fold any unexpected trace into the tally (none expected)
    tv = 0.5 * sum(abs(obs[i] / N - p[i]) for i in range(len(keys)))
    chi2 = sum((obs[i] - N * p[i]) ** 2 / (N * p[i]) for i in range(len(keys)) if p[i] > 0)
    rng = random.Random(seed)
    ge_tv = ge_ch = 0
    for _ in range(nsim):
        cnt = [0] * len(keys)
        for _ in range(N):
            r = rng.random()
            s = 0.0
            for i, pi in enumerate(p):
                s += pi
                if r <= s:
                    cnt[i] += 1
                    break
        t = 0.5 * sum(abs(cnt[i] / N - p[i]) for i in range(len(keys)))
        c = sum((cnt[i] - N * p[i]) ** 2 / (N * p[i]) for i in range(len(keys)) if p[i] > 0)
        if t >= tv:
            ge_tv += 1
        if c >= chi2:
            ge_ch += 1
    return {"N": N, "tv": round(tv, 4), "chi2": round(chi2, 2), "df": len(keys) - 1,
            "p_tv": round(ge_tv / nsim, 4), "p_chi2": round(ge_ch / nsim, 4),
            "obs": {str(k): tt.get(k, 0) for k in keys},
            "exp": {str(k): round(N * sizes[k] / TOTAL, 1) for k in keys},
            "ratio": {str(k): round(tt.get(k, 0) / (N * sizes[k] / TOTAL), 2) for k in keys}}


def main():
    sizes = expected_trace_sizes()
    comp = json.load(open(os.path.join(HERE, 'output', 'census_compare.json')))['by_q']
    raw = json.load(open(os.path.join(HERE, 'output', 'census_trace_raw.json')))
    out = {"expected_trace_sizes": {str(k): v for k, v in sizes.items()}, "by_q": {}}
    for q in ('2', '3', '4'):
        tt = bucket_trace(comp[q]['per_bucket'])
        out['by_q'][q] = stats(tt, sizes, comp[q]['N'])
    for q in ('5', '7'):
        tt = {int(k): v for k, v in raw[q]['trace'].items()}
        out['by_q'][q] = stats(tt, sizes, raw[q]['smooth'])
        out['by_q'][q]['smooth'] = raw[q]['smooth']
        out['by_q'][q]['tried'] = raw[q]['tried']
    # the earlier (t1,t2)-bucket F_5 census, for comparison
    out['q5_bucket_census_trace'] = stats(bucket_trace(comp['5']['per_bucket']), sizes,
                                           comp['5']['N'])
    for q in ('2', '3', '4', '5', '7'):
        b = out['by_q'][q]
        print('q=%s N=%d TV=%.4f chi2=%.2f p_tv=%.4f p_chi2=%.4f'
              % (q, b['N'], b['tv'], b['chi2'], b['p_tv'], b['p_chi2']))
    with open(os.path.join(HERE, 'output', 'census_trace.json'), 'w',
              encoding='utf-8', newline='\n') as fh:
        json.dump(out, fh, indent=1, sort_keys=True)


if __name__ == '__main__':
    main()
