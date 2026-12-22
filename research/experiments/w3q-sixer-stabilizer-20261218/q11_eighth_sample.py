"""Eighth q=11 trace sample (600 forms, seed 88888) and combination with the previous seven.

Reads the seven-sample total from output/q11_seventh_sample.json["combined7"] (N=2155).
Writes output/q11_eighth_sample.json.
"""
import json
import os
import random
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
for p in (os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217"),
          os.path.join(os.path.dirname(HERE), "w3q-arithmetic-defect-20261217"), HERE):
    if p not in sys.path:
        sys.path.insert(0, p)

import census  # noqa: E402
import cubic  # noqa: E402
import census_trace_big as C  # noqa: E402
import smooth_on_surface  # noqa: E402

Q = 11


def main(samples=600, seed=88888):
    rng = random.Random(seed)
    tried = smooth = 0
    hist = defaultdict(int)
    for _ in range(samples):
        cs = [rng.randrange(Q) for _ in census.MONO]
        if not any(cs):
            continue
        tried += 1
        f = {tuple(e): c for e, c in zip(census.MONO, cs) if c}
        if not smooth_on_surface.is_smooth_on_surface(f, Q):
            continue
        smooth += 1
        F = census.field(Q)
        n = cubic.count_points(F, {e: F.mul(F.one, c % Q) for e, c in f.items()})
        hist[(n - 1 - Q * Q) // Q] += 1
    cp = json.load(open(os.path.join(HERE, "output", "das_exact_prediction.json")))["class_prediction"]
    ex = C.exact_trace_prob(Q, cp)
    pr = C.size_trace_prob(cp)
    se = C.stats(dict(hist), ex, smooth)
    ss = C.stats(dict(hist), pr, smooth)

    prev = json.load(open(os.path.join(HERE, "output", "q11_seventh_sample.json")))["combined7"]
    comb = defaultdict(int, {int(k): v for k, v in prev["obs"].items()})
    for k, v in hist.items():
        comb[k] += v
    N = prev["N"] + smooth
    sc = C.stats(dict(comb), ex, N)
    sp = C.stats(dict(comb), pr, N)
    out = {"samples": samples, "seed": seed, "tried": tried, "smooth": smooth,
           "hist": {str(k): v for k, v in sorted(hist.items())},
           "exact": se, "proportional": ss,
           "combined8": {"N": N, "obs": {str(k): v for k, v in sorted(comb.items())},
                         "exact": sc, "proportional": sp}}
    with open(os.path.join(HERE, "output", "q11_eighth_sample.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print("N", smooth, "exact", se)
    print("combined8 N", N, "exact", sc, "prop", sp)


if __name__ == "__main__":
    main()
