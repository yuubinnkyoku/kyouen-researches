"""Unbiased class-level sample of the q=3 bucket (t1,t2)=(1,3).

Bucket (1,3) contains two classes:
  (4, 4^5 2^3 1, trace 1, size 3240)  -- (4·2):  #F_9-lines = #Fix(g^2) = 7
  (8, 8^3 2 1, trace 1, size 6480)    -- order 8: #F_9-lines = #Fix(g^2) = 3
(t1=1, t2=3, t3=1 are common to both, so t3 does not separate them.)

Exact conditional shares at q=3 (from |C| P_C(3)):
  (4·2): 129600/907200 = 0.1429,   order-8: 777600/907200 = 0.8571
size-proportional would give (0.3333, 0.6667).

The earlier search_class_42.py stopped at the first #F9-lines = 7 hit (stopped sample).
Here: fixed number of samples, no early break; each bucket-(1,3) candidate gets an F9 line
count (lines_on_surface.count_lines(f, 9)).

Writes output/class_level_q3_bucket13.json.
"""
import json
import os
import random
import sys
import time
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
for p in (os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217"),
          os.path.join(os.path.dirname(HERE), "w3q-arithmetic-defect-20261217"), HERE):
    if p not in sys.path:
        sys.path.insert(0, p)

import census  # noqa: E402
import cubic  # noqa: E402
import lines_on_surface as L  # noqa: E402
import smooth_on_surface  # noqa: E402


def cnt(q, f):
    F = census.field(q)
    return cubic.count_points(F, {e: F.mul(F.one, c % q) for e, c in f.items()})


def main(samples=1200, seed=9999):
    rng = random.Random(seed)
    t0 = time.time()
    tried = smooth = bucket = 0
    lh = defaultdict(int)
    for _ in range(samples):
        cs = [rng.randrange(3) for _ in census.MONO]
        if not any(cs):
            continue
        tried += 1
        f = {tuple(e): c for e, c in zip(census.MONO, cs) if c}
        if not smooth_on_surface.is_smooth_on_surface(f, 3):
            continue
        smooth += 1
        n3 = cnt(3, f)
        if (n3 - 10) // 3 != 1:
            continue
        n9 = cnt(9, f)
        if (n9 - 82) // 9 != 3:
            continue
        bucket += 1
        w = L.count_lines(f, 9)
        lh[w] += 1
    out = {"samples": samples, "seed": seed, "tried": tried, "smooth": smooth,
           "bucket_13": bucket, "f9_line_hist": {str(k): v for k, v in sorted(lh.items())},
           "seconds": round(time.time() - t0, 1)}
    with open(os.path.join(HERE, "output", "class_level_q3_bucket13.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print("DONE", out)


if __name__ == "__main__":
    main()
