"""Combine the three F_11 trace samples and summarize the larger-q (11, 13) trace tests.

q=11: census_trace_big.json (seed 1111, N=270) + census_trace_11b.json (2222, 266)
      + census_trace_11c.json (3333, 279).
q=13: census_trace_big.json (batch 1313, N=187).

Writes output/census_trace_big_summary.json (batch stats, combined, homogeneity).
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

    h1 = {int(k): v for k, v in big["11"]["hist"].items()}
    h2 = {int(k): v for k, v in b2["hist"].items()}
    h3 = {int(k): v for k, v in b3["hist"].items()}
    Ns = [big["11"]["smooth"], b2["smooth"], b3["smooth"]]
    hs = [h1, h2, h3]

    ex11 = C.exact_trace_prob(11, cp)
    pr11 = C.size_trace_prob(cp)
    out = {"q11": {"batches": [], "combined": None, "homogeneity": None}}
    for i, (h, N) in enumerate(zip(hs, Ns)):
        s = C.stats(h, ex11, N)
        out["q11"]["batches"].append({"N": N, **s})
    comb = defaultdict(int)
    for h in hs:
        for k, v in h.items():
            comb[k] += v
    Nc = sum(Ns)
    out["q11"]["combined"] = {"N": Nc, **C.stats(dict(comb), ex11, Nc)}
    out["q11"]["combined_proportional"] = {"N": Nc, **C.stats(dict(comb), pr11, Nc)}
    out["q11"]["obs"] = {str(k): v for k, v in comb.items()}
    # homogeneity across the three batches
    ks = sorted(set(h1) | set(h2) | set(h3))
    chi = 0.0
    for k in ks:
        tot = h1.get(k, 0) + h2.get(k, 0) + h3.get(k, 0)
        if tot > 0:
            for h, N in zip(hs, Ns):
                e = N * tot / Nc
                chi += (h.get(k, 0) - e) ** 2 / e
    out["q11"]["homogeneity"] = {"chi2": round(chi, 2), "df": 2 * (len(ks) - 1)}

    h13 = {int(k): v for k, v in big["13"]["hist"].items()}
    N13 = big["13"]["smooth"]
    ex13 = C.exact_trace_prob(13, cp)
    pr13 = C.size_trace_prob(cp)
    out["q13"] = {"N": N13, "exact": C.stats(h13, ex13, N13),
                  "proportional": C.stats(h13, pr13, N13),
                  "obs": {str(k): v for k, v in h13.items()}}

    with open(os.path.join(HERE, "output", "census_trace_big_summary.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print("q11 batches:", [(b["N"], b["tv"], b["p_tv"]) for b in out["q11"]["batches"]])
    print("q11 combined N=%d TV %.4f chi2 %.1f p_tv %.4f p_chi2 %.4f"
          % (Nc, out["q11"]["combined"]["tv"], out["q11"]["combined"]["chi2"],
             out["q11"]["combined"]["p_tv"], out["q11"]["combined"]["p_chi2"]))
    print("q11 homogeneity:", out["q11"]["homogeneity"])
    print("q13 N=%d exact %s" % (N13, out["q13"]["exact"]))


if __name__ == "__main__":
    main()
