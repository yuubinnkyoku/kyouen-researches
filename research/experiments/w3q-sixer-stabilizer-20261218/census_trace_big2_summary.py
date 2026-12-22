"""Summarize the extended large-q trace samples (q=17,19 and 4th q=11 batch) + combined q=11.

Reads census_trace_big.json, census_trace_11b/11c.json, census_trace_big2.json.
Writes output/census_trace_big2_summary.json.
"""
import json
import os
from collections import defaultdict

import census_trace_big as C

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    cp = json.load(open(os.path.join(HERE, "output", "das_exact_prediction.json")))["class_prediction"]
    big = json.load(open(os.path.join(HERE, "output", "census_trace_big.json")))["by_q"]
    b2 = json.load(open(os.path.join(HERE, "output", "census_trace_11b.json")))
    b3 = json.load(open(os.path.join(HERE, "output", "census_trace_11c.json")))
    big2 = json.load(open(os.path.join(HERE, "output", "census_trace_big2.json")))["by_q"]
    b4 = big2["11"][0]

    hs = [{int(k): v for k, v in big["11"]["hist"].items()},
          {int(k): v for k, v in b2["hist"].items()},
          {int(k): v for k, v in b3["hist"].items()},
          {int(k): v for k, v in b4["hist"].items()}]
    Ns = [big["11"]["smooth"], b2["smooth"], b3["smooth"], b4["smooth"]]
    ex = C.exact_trace_prob(11, cp)
    pr = C.size_trace_prob(cp)
    comb = defaultdict(int)
    for h in hs:
        for k, v in h.items():
            comb[k] += v
    N = sum(Ns)
    ks = sorted(set().union(*[set(h) for h in hs]))
    chi = 0.0
    for k in ks:
        tot = sum(h.get(k, 0) for h in hs)
        if tot > 0:
            for h, NN in zip(hs, Ns):
                e = NN * tot / N
                chi += (h.get(k, 0) - e) ** 2 / e
    out = {
        "q17": {"N": big2["17"][0]["smooth"], "exact": big2["17"][0]["exact"],
                "proportional": big2["17"][0]["proportional"]},
        "q19": {"N": big2["19"][0]["smooth"], "exact": big2["19"][0]["exact"],
                "proportional": big2["19"][0]["proportional"]},
        "q11_batch4": {"N": b4["smooth"], "exact": b4["exact"],
                       "proportional": b4["proportional"]},
        "q11_all4": {"N": N, "Ns": Ns,
                     "exact": C.stats(dict(comb), ex, N),
                     "proportional": C.stats(dict(comb), pr, N),
                     "homogeneity": {"chi2": round(chi, 2), "df": len(ks) * 3},
                     "obs": {str(k): v for k, v in comb.items()}},
    }
    with open(os.path.join(HERE, "output", "census_trace_big2_summary.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print("q17 N=%d exact %s" % (out["q17"]["N"], out["q17"]["exact"]))
    print("q19 N=%d exact %s" % (out["q19"]["N"], out["q19"]["exact"]))
    print("q11 batch4 N=%d exact %s" % (out["q11_batch4"]["N"], out["q11_batch4"]["exact"]))
    print("q11 all4 N=%d exact %s" % (N, out["q11_all4"]["exact"]))
    print("q11 all4 homogeneity:", out["q11_all4"]["homogeneity"])


if __name__ == "__main__":
    main()
