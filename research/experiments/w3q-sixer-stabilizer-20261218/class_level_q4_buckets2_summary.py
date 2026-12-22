"""Summary tests for the second q=4 class-level sample (K2930) and combined sample 1+2.

Buckets and t3 maps (same class order as census_f3.class_prefix_table()[bucket]):
  (1,1): {7:0, 1:1, -2:2}   classes: C9 480, C23 4320, C14 5760
  (0,2): {0:0, 3:1}         classes: (10,5,5,5,2) 5184, (12,12,3) 4320
  (-1,1): {5:0, -1:1}       two order-6 classes, both size 1440
  (2,4): {5:0, -1:1}        two order-6 classes, both size 1440

Exact conditional shares from |C| P_C(4); size-proportional = |C|/bucket size.
Multinomial MC p, 20000 draws.
Also pools sample 1 (class_level_q4_buckets.json, seed 22222) for (1,1) and (0,2).

Writes output/class_level_q4_buckets2_summary.json.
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
SAMPLE1_MAP = {"1,1": {"7": 0, "1": 1, "-2": 2}, "0,2": {"0": 0, "3": 1}}


def shares_for(hkey, matched, tab):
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
    return pe, pp


def test(obs, pe, pp):
    N = sum(obs)
    res = {"N": N, "obs": obs, "exact_share": [round(x, 4) for x in pe],
           "prop_share": [round(x, 4) for x in pp]}
    for name, p in (("exact", pe), ("prop", pp)):
        c = sum((obs[i] - N * p[i]) ** 2 / (N * p[i]) for i in range(len(p)))
        rng = random.Random(1234)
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
    r2 = json.load(open(os.path.join(HERE, "output", "class_level_q4_buckets2.json")))
    r1 = json.load(open(os.path.join(HERE, "output", "class_level_q4_buckets.json")))
    rows = D.parse_table()
    matched, _ = D.match(rows)
    tab = census_f3.class_prefix_table()
    out = {"samples": r2["samples"], "smooth": r2["smooth"], "by_bucket": {},
           "combined12": {}}
    for hkey, m in MAPS.items():
        pe, pp = shares_for(hkey, matched, tab)
        hist = r2["hists"][hkey]
        obs = [0] * len(pe)
        for k, v in hist.items():
            obs[m[k]] += v
        out["by_bucket"][hkey] = test(obs, pe, pp)
    for hkey in ("1,1", "0,2"):
        pe, pp = shares_for(hkey, matched, tab)
        m = SAMPLE1_MAP[hkey]
        obs = [0] * len(pe)
        for src in (r1, r2):
            for k, v in src["hists"][hkey].items():
                obs[m[k]] += v
        out["combined12"][hkey] = test(obs, pe, pp)
    with open(os.path.join(HERE, "output", "class_level_q4_buckets2_summary.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    for k, v in out["by_bucket"].items():
        print("sample2", k, v)
    for k, v in out["combined12"].items():
        print("combined", k, v)


if __name__ == "__main__":
    main()
