"""Class-level (25-class) test of the exact formula on the F_2 census.

The F_2 census (census_f2.json) classified each smooth surface's Frobenius class by its
point-count signature (4 counts determine the class, K2591), so it gives *class-level*
counts for the 25 classes -- finer than the 19 (t1,t2) buckets used in K2910.

  N = 654 consistent samples (662 smooth minus 8 'inconsistent' = singular at F16).
  exact prediction:  E_C = N * |C| P_C(2) / (51840 * 16).
  size-proportional: E_C = N * |C| / 51840.

Writes output/class_level_f2_test.json.
"""
import json
import math
import os
import random
from collections import defaultdict

import das_exact_prediction as D

HERE = os.path.dirname(os.path.abspath(__file__))
TOTAL = 51840


def main():
    import ast
    cf2 = json.load(open(os.path.join(HERE, "output", "census_f2.json")))
    dist = cf2["distribution"]
    obs = {}
    for k, v in dist.items():
        if isinstance(k, str):
            if k.startswith("('inconsistent'"):
                continue
            ko = ast.literal_eval(k)
        else:
            ko = k
        key = (ko[0], tuple(ko[1]), ko[2])
        obs[key] = obs.get(key, 0) + v

    rows = D.parse_table()
    matched, unmatched = D.match(rows)
    allkeys = set(matched)

    # every observed class key must be one of the 25
    extra = set(obs) - allkeys
    print("observed classes:", len(obs), "extra:", extra)

    N = sum(obs.values())
    print("N =", N)

    p_exact = {}
    p_prop = {}
    for key in allkeys:
        inf = matched[key]
        a, b, c, d = inf["abcd"]
        P = 2 ** 4 + a * 2 ** 3 + b * 2 ** 2 + c * 2 + d
        p_exact[key] = inf["size"] * P / (TOTAL * 2 ** 4)
        p_prop[key] = inf["size"] / TOTAL

    def stats(prob):
        ks = sorted(prob)
        tv = 0.5 * sum(abs(obs.get(k, 0) / N - prob[k]) for k in ks)
        chi = sum((obs.get(k, 0) - N * prob[k]) ** 2 / (N * prob[k])
                  for k in ks if prob[k] > 0)
        rng = random.Random(2024)
        gt = gc = 0
        nsim = 4000
        for _ in range(nsim):
            cnt = [0] * len(ks)
            for _ in range(N):
                r = rng.random()
                s = 0.0
                for i, k in enumerate(ks):
                    s += prob[k]
                    if r <= s:
                        cnt[i] += 1
                        break
            tt = 0.5 * sum(abs(cnt[i] / N - prob[k]) for i, k in enumerate(ks))
            cc = sum((cnt[i] - N * prob[k]) ** 2 / (N * prob[k])
                     for i, k in enumerate(ks) if prob[k] > 0)
            if tt >= tv:
                gt += 1
            if cc >= chi:
                gc += 1
        return {"tv": round(tv, 4), "chi2": round(chi, 1), "p_tv": round(gt / nsim, 4),
                "p_chi2": round(gc / nsim, 4), "df": len([k for k in ks if prob[k] > 0]) - 1}

    se = stats(p_exact)
    sp = stats(p_prop)
    print("class-level q=2: EXACT tv %.4f chi2 %.1f p_tv %.4f p_chi2 %.4f | PROP tv %.4f p_tv %.4f"
          % (se["tv"], se["chi2"], se["p_tv"], se["p_chi2"], sp["tv"], sp["p_tv"]))

    resid = []
    for key in sorted(allkeys, key=lambda k: -obs.get(k, 0)):
        e = N * p_exact[key]
        o = obs.get(key, 0)
        z = (o - e) / math.sqrt(e) if e > 0 else 0.0
        resid.append({"order": key[0], "cycle_type": list(key[1]), "trace": key[2],
                      "obs": o, "exp": round(e, 1), "z": round(z, 2)})
    print("largest residuals:")
    for r in sorted(resid, key=lambda r: -abs(r["z"]))[:8]:
        print("   ", r["order"], r["trace"], "obs", r["obs"], "exp", r["exp"], "z", r["z"])

    out = {"N": N, "n_observed_classes": len(obs),
           "exact": se, "proportional": sp,
           "residuals": resid,
           "zero_classes_observed": [list(k) for k in sorted(allkeys) if obs.get(k, 0) == 0]}
    with open(os.path.join(HERE, "output", "class_level_f2_test.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
