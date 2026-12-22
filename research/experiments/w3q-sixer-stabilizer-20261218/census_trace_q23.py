"""Trace-level (t1 only) census over F_23 — one more out-of-sample large-q point.

150 random F_23 forms; smoothness via exact_smooth; t1 from #X(F_23)=530+23*t1
(PG(3,23) has 12720 points).  Compared with the exact prediction and size-proportional.

Writes output/census_trace_q23.json.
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

Q = 23


def main(samples=150, seed=2323):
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
    out = {"samples": samples, "seed": seed, "tried": tried, "smooth": smooth,
           "hist": {str(k): v for k, v in sorted(hist.items())},
           "exact": C.stats(dict(hist), ex, smooth),
           "proportional": C.stats(dict(hist), pr, smooth)}
    with open(os.path.join(HERE, "output", "census_trace_q23.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print(json.dumps(out))


if __name__ == "__main__":
    main()
