"""Summary test of the unbiased q=3 bucket (1,3) class-level sample (via #F9-lines).

obs (N=147): #F9-lines=7  ((4·2) class): 20;  #F9-lines=3  (order-8 class): 127.
exact conditional shares at q=3: (4·2) 129600/907200 = 0.142857, order-8 0.857143.
size-proportional: 3240/9720 = 1/3, 6480/9720 = 2/3.

Writes output/class_level_q3_bucket13_summary.json.
"""
import json
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
N = 147
OBS = {"7": 20, "3": 127}
EXACT = {"7": 129600 / 907200, "3": 777600 / 907200}
PROP = {"7": 3240 / 9720, "3": 6480 / 9720}
KEYS = ["7", "3"]


def chi2(o, p):
    return sum((o[k] - N * p[k]) ** 2 / (N * p[k]) for k in KEYS)


def main():
    out = {"N": N, "obs": OBS, "exact": EXACT, "prop": PROP}
    rng = random.Random(20261223)
    for name, p in (("exact", EXACT), ("prop", PROP)):
        c = chi2(OBS, p)
        gt = 0
        nsim = 20000
        for _ in range(nsim):
            k = 0
            for _ in range(N):
                if rng.random() < p["7"]:
                    k += 1
            cc = (k - N * p["7"]) ** 2 / (N * p["7"]) \
                + ((N - k) - N * p["3"]) ** 2 / (N * p["3"])
            if cc >= c:
                gt += 1
        out[name + "_chi2"] = round(c, 2)
        out[name + "_p"] = round(gt / nsim, 4)
    out["stopped_sample"] = {"N": 3, "obs": {"7": 1, "3": 2},
                             "prob_at_least_one_42_under_exact":
                             round(1 - (1 - EXACT["7"]) ** 3, 3)}
    with open(os.path.join(HERE, "output", "class_level_q3_bucket13_summary.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
