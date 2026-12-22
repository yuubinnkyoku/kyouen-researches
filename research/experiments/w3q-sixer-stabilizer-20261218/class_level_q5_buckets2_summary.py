"""Summary for the second q=5 class-level sample (K2941) and combined q=5 tests.

Sample1 = class_level_q5_buckets.json (seed 66666); sample2 = class_level_q5_buckets2.json (99999).
Buckets (1,1),(0,2),(-1,1),(2,4); t3 maps as in class_level_q5_buckets_summary.py.

Writes output/class_level_q5_buckets2_summary.json.
"""
import json
import os
import random

import census_f3
import das_exact_prediction as D

HERE = os.path.dirname(os.path.abspath(__file__))
MAPS = {"1,1": {"7": 0, "1": 1, "-2": 2},
        "0,2": {"0": 0, "3": 1},
        "-1,1": {"5": 0, "-1": 1},
        "2,4": {"5": 0, "-1": 1}}


def shares_for(hkey, matched, tab):
    bk = tuple(int(x) for x in hkey.split(","))
    mem = tab[bk]
    weights = []
    for m in mem:
        key = (m["order"], tuple(m["cycle_type"]), m["trace"])
        inf = matched[key]
        a, b, c, d = inf["abcd"]
        P = 5 ** 4 + a * 5 ** 3 + b * 5 ** 2 + c * 5 + d
        weights.append(m["size"] * P)
    tot = sum(weights)
    pe = [w / tot for w in weights]
    pp = [m["size"] / sum(x["size"] for x in mem) for m in mem]
    return pe, pp


def test(obs, pe, pp):
    N = sum(obs)
    res = {"N": N, "obs": obs, "exact_share": [round(x, 4) for x in pe],
           "prop_share": [round(x, 4) for x in pp]}
    for name, p in (("exact", pe), ("prop", pp)):
        c = sum((obs[i] - N * p[i]) ** 2 / (N * p[i]) for i in range(len(p)))
        rng = random.Random(31415)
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
    return res


def main():
    r1 = json.load(open(os.path.join(HERE, "output", "class_level_q5_buckets.json")))
    r2 = json.load(open(os.path.join(HERE, "output", "class_level_q5_buckets2.json")))
    rows = D.parse_table()
    matched, _ = D.match(rows)
    tab = census_f3.class_prefix_table()
    out = {"samples": r2["samples"], "smooth": r2["smooth"], "by_bucket": {},
           "combined2": {}}
    for hkey, m in MAPS.items():
        pe, pp = shares_for(hkey, matched, tab)
        obs = [0] * len(pe)
        for k, v in r2["hists"][hkey].items():
            obs[m[k]] += v
        out["by_bucket"][hkey] = test(obs, pe, pp)
    for hkey, m in MAPS.items():
        pe, pp = shares_for(hkey, matched, tab)
        obs = [0] * len(pe)
        for src in (r1, r2):
            for k, v in src["hists"][hkey].items():
                obs[m[k]] += v
        out["combined2"][hkey] = test(obs, pe, pp)
    with open(os.path.join(HERE, "output", "class_level_q5_buckets2_summary.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    for k, v in out["by_bucket"].items():
        print("sample2", k, v)
    for k, v in out["combined2"].items():
        print("combined", k, v)


if __name__ == "__main__":
    main()
