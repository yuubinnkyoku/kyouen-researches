"""Summary for q=5 bucket (1,3) via #F25-lines (K2937).

obs: #F25-lines=7 -> (4·2); =3 -> order-8.
Exact shares at q=5: (4·2) 3240*468=1516320, order-8 6480*780=5054400 -> (0.2308, 0.7692).
size-proportional -> (1/3, 2/3).

Writes output/class_level_q5_bucket13_summary.json.
"""
import json
import os
import random

import das_exact_prediction as D

HERE = os.path.dirname(os.path.abspath(__file__))
KEYS = [(4, (4,) * 5 + (2,) * 3 + (1,), 1), (8, (8,) * 3 + (2, 1), 1)]


def main():
    r = json.load(open(os.path.join(HERE, "output", "class_level_q5_bucket13.json")))
    rows = D.parse_table()
    matched, _ = D.match(rows)
    weights = []
    for k in KEYS:
        inf = matched[k]
        a, b, c, d = inf["abcd"]
        P = 5 ** 4 + a * 5 ** 3 + b * 5 ** 2 + c * 5 + d
        weights.append(inf["size"] * P)
    tot = sum(weights)
    pe = [w / tot for w in weights]
    pp = [matched[k]["size"] for k in KEYS]
    pp = [x / sum(pp) for x in pp]
    hist = r["f25_line_hist"]
    obs = [hist.get("7", 0), hist.get("3", 0)]
    N = sum(obs)
    out = {"N": N, "obs": obs, "exact_share": [round(x, 4) for x in pe],
           "prop_share": [round(x, 4) for x in pp], "weights": weights}
    for name, p in (("exact", pe), ("prop", pp)):
        c = sum((obs[i] - N * p[i]) ** 2 / (N * p[i]) for i in range(2))
        rng = random.Random(777)
        gt = 0
        nsim = 20000
        for _ in range(nsim):
            k = sum(1 for _ in range(N) if rng.random() < p[0])
            cc = (k - N * p[0]) ** 2 / (N * p[0]) + ((N - k) - N * p[1]) ** 2 / (N * p[1])
            if cc >= c:
                gt += 1
        out[name + "_chi2"] = round(c, 2)
        out[name + "_p"] = round(gt / nsim, 4)
    with open(os.path.join(HERE, "output", "class_level_q5_bucket13_summary.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
