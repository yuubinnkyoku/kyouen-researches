"""Bucket-level residuals of the q=2..5 (t1,t2)-prefix censuses, plus the independent
F_4 re-sample (census_f4b.json, seed 424242) and the class composition of each bucket.

Writes output/bucket_residuals.json:
  * composition: for each bucket, its classes (order, cycle type, trace, size);
    catches mislabels such as calling (3,3) the witness class;
  * pooled q=2..5 obs/exp/ratio/z per bucket;
  * q=5 only obs/exp per bucket;
  * F_4 batch-1 vs batch-2 homogeneity (chi^2, df) and per-bucket z.
"""
import json
import math
import os

import census_f3

HERE = os.path.dirname(os.path.abspath(__file__))


def mc_stats(obs, prob, N, nsim=4000, seed=777):
    """TV, chi-square and Monte-Carlo p-values under the multinomial null with probs prob."""
    import random
    ks = list(prob)
    p = [prob[k] for k in ks]
    tv = 0.5 * sum(abs(obs[k] / N - prob[k]) for k in ks)
    chi = sum((obs[k] - N * prob[k]) ** 2 / (N * prob[k]) for k in ks if prob[k] > 0)
    rng = random.Random(seed)
    ge_tv = ge_ch = 0
    for _ in range(nsim):
        cnt = [0] * len(ks)
        for _ in range(N):
            r = rng.random()
            s = 0.0
            for i, pi in enumerate(p):
                s += pi
                if r <= s:
                    cnt[i] += 1
                    break
        tt = 0.5 * sum(abs(cnt[i] / N - p[i]) for i in range(len(ks)))
        cc = sum((cnt[i] - N * p[i]) ** 2 / (N * p[i]) for i in range(len(ks)) if p[i] > 0)
        if tt >= tv:
            ge_tv += 1
        if cc >= chi:
            ge_ch += 1
    return {"N": N, "tv": round(tv, 4), "chi2": round(chi, 1),
            "p_tv": round(ge_tv / nsim, 4), "p_chi2": round(ge_ch / nsim, 4),
            "nsim": nsim, "seed": seed}


def main():
    tab = census_f3.class_prefix_table()
    comp = json.load(open(os.path.join(HERE, 'output', 'census_compare.json')))['by_q']
    keys = list(comp['2']['per_bucket'].keys())

    composition = {}
    for k in keys:
        a, b = k.split(',')
        members = tab.get((int(a), int(b)), [])
        composition[k] = [{"order": m['order'], "cycle_type": list(m['cycle_type']),
                           "trace": m['trace'], "size": m['size']} for m in members]

    pooled = {}
    for k in keys:
        O = sum(comp[q]['per_bucket'][k][0] for q in ('2', '3', '4', '5'))
        E = sum(comp[q]['per_bucket'][k][1] for q in ('2', '3', '4', '5'))
        pooled[k] = {"obs": O, "exp": round(E, 1), "ratio": round(O / E, 2) if E else None,
                     "z": round((O - E) / math.sqrt(E), 2) if E else None}

    q5 = {k: comp['5']['per_bucket'][k] for k in keys}

    out = {"composition": composition, "pooled_q2_q5": pooled, "q5": q5,
           "pooled_N": sum(comp[q]['N'] for q in ('2', '3', '4', '5'))}

    path_b = os.path.join(HERE, 'output', 'census_f4b.json')
    if os.path.exists(path_b):
        b = json.load(open(path_b))
        a = json.load(open(os.path.join(HERE, 'output', 'census_f4.json')))
        obs_a = {(x['t1'], x['t2']): x['observed'] for x in a['buckets']}
        obs_b = {(x['t1'], x['t2']): x['observed'] for x in b['buckets']}
        keys2 = sorted(set(obs_a) | set(obs_b))
        Na, Nb = a['smooth'], b['smooth']
        chi = 0.0
        per = {}
        for k in keys2:
            oa, ob = obs_a.get(k, 0), obs_b.get(k, 0)
            tot = oa + ob
            ea = Na * tot / (Na + Nb)
            eb = Nb * tot / (Na + Nb)
            if ea > 0:
                chi += (oa - ea) ** 2 / ea + (ob - eb) ** 2 / eb
            per[k] = [oa, ob]
        out['f4_batches'] = {"batch1_N": Na, "batch2_N": Nb, "batch2_tried": b['tried'],
                             "batch2_smooth": b['smooth'], "chi2": round(chi, 2),
                             "df": len(keys2) - 1,
                             "per_bucket": {('%d,%d' % k): v for k, v in per.items()},
                             "batch2_seen": b['buckets_seen'],
                             "batch2_classes": b['classes_in_seen_buckets']}
    if os.path.exists(path_b):
        # combined F_4 (both batches): bucket level
        keys_s = list(composition.keys())   # all 19 buckets: the never-observed ones contribute too
        O = {ks: obs_a.get(tuple(map(int, ks.split(','))), 0)
             + obs_b.get(tuple(map(int, ks.split(','))), 0) for ks in keys_s}
        prob = {ks: sum(c['size'] for c in composition[ks]) / 51840 for ks in keys_s}
        out['f4_combined'] = mc_stats(O, prob, Na + Nb, seed=777)
        out['f4_combined']['obs'] = {ks: O[ks] for ks in keys_s}
        out['f4_combined']['ratio'] = {ks: round(O[ks] / ((Na + Nb) * prob[ks]), 2)
                                       if prob[ks] > 0 else None for ks in keys_s}
        # combined F_4 trace level
        tsize = {}
        for ks in keys_s:
            tt = ks.split(',')[0]
            tsize[tt] = tsize.get(tt, 0) + sum(c['size'] for c in composition[ks])
        T = {}
        for ks in keys_s:
            tt = ks.split(',')[0]
            T[tt] = T.get(tt, 0) + O[ks]
        out['f4_combined_trace'] = mc_stats(T, {k: v / 51840 for k, v in tsize.items()},
                                            Na + Nb, seed=555)

    with open(os.path.join(HERE, 'output', 'bucket_residuals.json'), 'w',
              encoding='utf-8', newline='\n') as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print('pooled N', out['pooled_N'])
    for k in sorted(pooled, key=lambda x: (pooled[x]['z'] is None, pooled[x]['z'] or 0)):
        if pooled[k]['z'] is None:
            print('  %-6s obs %4d exp %6.1f (no expectation)' % (k, pooled[k]['obs'], pooled[k]['exp']))
            continue
        print('  %-6s obs %4d exp %6.1f ratio %.2f z %+.2f'
              % (k, pooled[k]['obs'], pooled[k]['exp'], pooled[k]['ratio'], pooled[k]['z']))
    if 'f4_combined' in out:
        print('F4 combined:', {k: out['f4_combined'][k] for k in ('N', 'tv', 'chi2', 'p_tv', 'p_chi2')})
        print('F4 combined trace:', {k: out['f4_combined_trace'][k]
                                       for k in ('N', 'tv', 'chi2', 'p_tv', 'p_chi2')})
    if 'f4_batches' in out:
        b = out['f4_batches']
        print('F4 batch1 N=%d, batch2 N=%d, homogeneity chi2 %.2f df %d'
              % (b['batch1_N'], b['batch2_N'], b['chi2'], b['df']))
        print('batch2 buckets', b['batch2_seen'], 'classes', b['batch2_classes'])
        for k in ('1,1', '3,3', '1,3', '0,2', '2,2'):
            print('   %.2f' % 1, k, b['per_bucket'].get(k))


if __name__ == '__main__':
    main()
