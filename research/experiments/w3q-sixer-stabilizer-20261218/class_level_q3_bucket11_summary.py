"""Summary test of the unbiased q=3 bucket (1,1) class-level sample.

obs (N=110): t3=-2 (C14): 80, t3=1 (C23): 30, t3=7 (C9): 0.
exact conditional shares at q=3: (C9, C23, C14) = (0.0040, 0.3240, 0.6720).
size-proportional shares:                 (0.0455, 0.4091, 0.5455).

Also quantify the earlier stopped sample (K2921, seed 5555): 44 candidates with one t3=7;
under exact, P(at least one C9 in 44 candidates) = 1 - (1-0.004)^44 ~ 0.16.

Writes output/class_level_q3_bucket11_summary.json.
"""
import json
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
N = 110
OBS = {"C9": 0, "C23": 30, "C14": 80}
EXACT = {"C9": 0.004, "C23": 0.324, "C14": 0.672}
PROP = {"C9": 480 / 10560.0, "C23": 4320 / 10560.0, "C14": 5760 / 10560.0}
KEYS = ["C9", "C23", "C14"]


def chi2(o, p):
    return sum((o[k] - N * p[k]) ** 2 / (N * p[k]) for k in KEYS)


def main():
    out = {"N": N, "obs": OBS, "exact": EXACT, "prop": PROP}
    rng = random.Random(20261222)
    for name, p in (("exact", EXACT), ("prop", PROP)):
        c = chi2(OBS, p)
        gt = 0
        nsim = 20000
        for _ in range(nsim):
            cnt = [0, 0, 0]
            pr = [p[k] for k in KEYS]
            for _ in range(N):
                r = rng.random()
                s = 0.0
                for i in range(3):
                    s += pr[i]
                    if r <= s:
                        cnt[i] += 1
                        break
            if sum((cnt[i] - N * pr[i]) ** 2 / (N * pr[i]) for i in range(3)) >= c:
                gt += 1
        out[name + "_chi2"] = round(c, 2)
        out[name + "_p"] = round(gt / nsim, 4)
    out["stopped_sample"] = {"N": 44, "obs": {"C9": 1, "C23": 18, "C14": 25},
                             "prob_at_least_one_C9_under_exact": round(1 - 0.996 ** 44, 3)}
    with open(os.path.join(HERE, "output", "class_level_q3_bucket11_summary.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
