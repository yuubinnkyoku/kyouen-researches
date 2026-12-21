"""Monte-Carlo calibration of the deviation from size-proportionality.

For each census q in {2,3,4,5}, draw 4000 multinomial samples of size N from the
size-proportional bucket probabilities (the null), and record the fraction with
TV >= observed and chi-square >= observed.  Small p = the census deviates from
size-proportional; p ~ 0.5 = consistent with sampling noise.

Output: output/census_null_pvalues.json
"""
import json
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))


def main(nsim=4000, seed=999):
    comp = json.load(open(os.path.join(HERE, 'output', 'census_compare.json')))['by_q']
    rng = random.Random(seed)
    out = {}
    for q in ('2', '3', '4', '5'):
        b = comp[q]
        N = b['N']
        p = [v[1] for v in b['per_bucket'].values()]
        tot = sum(p)
        p = [x / tot for x in p]
        ge_tv = ge_ch = 0
        for _ in range(nsim):
            cnt = [0] * len(p)
            for _ in range(N):
                r = rng.random()
                s = 0.0
                for i, pi in enumerate(p):
                    s += pi
                    if r <= s:
                        cnt[i] += 1
                        break
            tv = 0.5 * sum(abs(cnt[i] / N - p[i]) for i in range(len(p)))
            ch = sum((cnt[i] - N * p[i]) ** 2 / (N * p[i]) for i in range(len(p)) if p[i] > 0)
            if tv >= b['tv']:
                ge_tv += 1
            if ch >= b['chi2']:
                ge_ch += 1
        out[q] = {'p_tv': round(ge_tv / nsim, 4), 'p_chi2': round(ge_ch / nsim, 4),
                  'nsim': nsim, 'seed': seed}
        print('q=%s p(TV>=obs)=%.4f  p(chi2>=obs)=%.4f' % (q, ge_tv / nsim, ge_ch / nsim))
    with open(os.path.join(HERE, 'output', 'census_null_pvalues.json'), 'w',
              encoding='utf-8', newline='\n') as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    return out


if __name__ == '__main__':
    main()
