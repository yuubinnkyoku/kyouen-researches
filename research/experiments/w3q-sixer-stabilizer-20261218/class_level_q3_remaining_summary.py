"""Summary tests for the three remaining multi-class q=3 buckets (K2925).

Observed class-level histograms from class_level_q3_remaining.json (1200 samples, seed 11111):
  (-1,1): N=34,  t3=5 -> 20 (class 6,6,3,3,3,3,3),  t3=-1 -> 14 (class 6,6,6,6,3)
  (0,2):  N=158, #F9-lines=2 -> 59 (class 10,5,5,5,2), #F9-lines=0 -> 99 (class 12,12,3)
  (2,4):  N=37,  t3=5 -> 5  (class 6,3,3,3,3,2,2,2,1,1,1), t3=-1 -> 32 (class 6,6,6,2,2,2,1,1,1)

exact conditional shares from |C| P_C(3) (census_f3.class_prefix_table order), size-proportional
shares |C| / bucket size.  MC p for multinomial (20000 draws).

Writes output/class_level_q3_remaining_summary.json.
"""
import json
import os
import random

import census_f3
import das_exact_prediction as D

HERE = os.path.dirname(os.path.abspath(__file__))
TOTAL = 51840 * 81
BUCKETS = {(-1, 1): {"hkey": "-1,1", "map": {"5": 0, "-1": 1}},
           (2, 4): {"hkey": "2,4", "map": {"5": 0, "-1": 1}},
           (0, 2): {"hkey": "0,2", "map": {"2": 0, "0": 1}}}


def main():
    r = json.load(open(os.path.join(HERE, "output", "class_level_q3_remaining.json")))
    rows = D.parse_table()
    matched, _ = D.match(rows)
    tab = census_f3.class_prefix_table()
    out = {"samples": r["samples"], "smooth": r["smooth"], "by_bucket": {}}
    for bk, spec in BUCKETS.items():
        mem = tab[bk]
        weights = []
        for m in mem:
            key = (m["order"], tuple(m["cycle_type"]), m["trace"])
            inf = matched[key]
            a, b, c, d = inf["abcd"]
            P = 81 + a * 27 + b * 9 + c * 3 + d
            weights.append(m["size"] * P)
        tot = sum(weights)
        pe = [w / tot for w in weights]
        pp = [m["size"] / sum(x["size"] for x in mem) for m in mem]
        hist = r["hists"][spec["hkey"]]
        obs = [0] * len(mem)
        for k, v in hist.items():
            obs[spec["map"][k]] += v
        N = sum(obs)
        assert N == r["bucket_counts"][",".join(map(str, bk))], (bk, N)
        res = {"N": N, "obs": obs, "exact_share": [round(x, 4) for x in pe],
               "prop_share": [round(x, 4) for x in pp]}
        for name, p in (("exact", pe), ("prop", pp)):
            c = sum((obs[i] - N * p[i]) ** 2 / (N * p[i]) for i in range(len(p)))
            rng = random.Random(4242)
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
        out["by_bucket"][spec["hkey"]] = res
    with open(os.path.join(HERE, "output", "class_level_q3_remaining_summary.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    for k, v in out["by_bucket"].items():
        print(k, v)


if __name__ == "__main__":
    main()
