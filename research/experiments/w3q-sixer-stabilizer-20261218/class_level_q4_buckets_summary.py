"""Summary tests for the first class-level q=4 buckets: (1,1) and (0,2), split by t3.

Reads class_level_q4_buckets.json.  Exact conditional shares from |C| P_C(4); size-proportional
shares |C|/bucket size.  Multinomial Monte Carlo p (20000 draws).

Writes output/class_level_q4_buckets_summary.json.
"""
import json
import os
import random

import census_f3
import das_exact_prediction as D

HERE = os.path.dirname(os.path.abspath(__file__))
BUCKETS = {"1,1": {"7": 0, "1": 1, "-2": 2},
           "0,2": {"0": 0, "3": 1}}


def main():
    r = json.load(open(os.path.join(HERE, "output", "class_level_q4_buckets.json")))
    rows = D.parse_table()
    matched, _ = D.match(rows)
    tab = census_f3.class_prefix_table()
    out = {"samples": r["samples"], "smooth": r["smooth"], "by_bucket": {}}
    for hkey, t3map in BUCKETS.items():
        bk = tuple(int(x) for x in hkey.split(","))
        mem = tab[bk]
        weights = []
        for m in mem:
            key = (m["order"], tuple(m["cycle_type"]), m["trace"])
            inf = matched[key]
            a, b, c, d = inf["abcd"]
            P = 4 ** 4 + a * 4 ** 3 + b * 4 ** 2 + c * 4 + d
            weights.append(m["size"] * P)
        tot = sum(weights)
        pe = [w / tot for w in weights]
        pp = [m["size"] / sum(x["size"] for x in mem) for m in mem]
        hist = r["hists"][hkey]
        obs = [0] * len(mem)
        for k, v in hist.items():
            obs[t3map[k]] += v
        N = sum(obs)
        res = {"N": N, "obs": obs, "exact_share": [round(x, 4) for x in pe],
               "prop_share": [round(x, 4) for x in pp]}
        for name, p in (("exact", pe), ("prop", pp)):
            c = sum((obs[i] - N * p[i]) ** 2 / (N * p[i]) for i in range(len(p)))
            rng = random.Random(777)
            gt = 0
            nsim = 20000
            for _ in range(nsim):
                cnt = [0] * len(p)
                for _ in range(N):
                    x = rng.random()
                    s = 0.0
                    for i in range(len(p)):
                        s += p[i]
                        if x <= s:
                            cnt[i] += 1
                            break
                if sum((cnt[i] - N * p[i]) ** 2 / (N * p[i]) for i in range(len(p))) >= c:
                    gt += 1
            res[name + "_chi2"] = round(c, 2)
            res[name + "_p"] = round(gt / nsim, 4)
        out["by_bucket"][hkey] = res
    with open(os.path.join(HERE, "output", "class_level_q4_buckets_summary.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    for k, v in out["by_bucket"].items():
        print(k, v)


if __name__ == "__main__":
    main()
