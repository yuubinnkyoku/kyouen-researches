"""Combine all five q=11 trace samples (4 census batches + engine-agreement sample).

Batch data: census_trace_big.json (b1), census_trace_11b (b2), census_trace_11c (b3),
census_trace_big2.json['11'][0] (b4), q11_engine_agreement.json (b5, N=260; engine-checked).
Also: homogeneity across the five samples; exact vs size-proportional.

Writes output/q11_combined_all.json.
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
    b4 = json.load(open(os.path.join(HERE, "output", "census_trace_big2.json")))["by_q"]["11"][0]
    b5 = json.load(open(os.path.join(HERE, "output", "q11_engine_agreement.json")))
    hs = [{int(k): v for k, v in big["11"]["hist"].items()},
          {int(k): v for k, v in b2["hist"].items()},
          {int(k): v for k, v in b3["hist"].items()},
          {int(k): v for k, v in b4["hist"].items()},
          {int(k): v for k, v in b5["hist"].items()}]
    Ns = [big["11"]["smooth"], b2["smooth"], b3["smooth"], b4["smooth"], b5["smooth"]]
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
    out = {"Ns": Ns, "N": N, "obs": {str(k): v for k, v in sorted(comb.items())},
           "exact": C.stats(dict(comb), ex, N),
           "proportional": C.stats(dict(comb), pr, N),
           "homogeneity": {"chi2": round(chi, 2), "df": (len(ks) - 1) * (len(hs) - 1)}}
    with open(os.path.join(HERE, "output", "q11_combined_all.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print("Ns", Ns, "N", N)
    print("obs", out["obs"])
    print("exact", out["exact"])
    print("prop", out["proportional"])
    print("homogeneity", out["homogeneity"])


if __name__ == "__main__":
    main()
