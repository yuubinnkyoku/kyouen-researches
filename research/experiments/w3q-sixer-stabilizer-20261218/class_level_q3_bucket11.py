"""Unbiased class-level sample of the q=3 bucket (t1,t2)=(1,1).

Bucket (1,1) contains three classes:
  C9  = (3, 3^9, trace 1, size 480)  -> t3 = 7
  C23 = (6, 6^4 3, trace 1, size 4320) -> t3 = 1
  C14 = (9, 9^3, trace 1, size 5760)  -> t3 = -2
The exact formula predicts conditional shares (0.0040, 0.3240, 0.6720) at q=3, whereas
size-proportional would give (0.0455, 0.4091, 0.5455).

The earlier search_class_33.py stopped at the first t3=7 hit (stopped sample, K2921), so its
44-candidate histogram is not an iid sample.  Here we scan a fixed number of forms with no
early break: for each smooth form with t1=1, t2=1 we compute t3 from #X(F_27).

Writes output/class_level_q3_bucket11.json.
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
import smooth_on_surface  # noqa: E402


def cnt(q, f):
    F = census.field(q)
    return cubic.count_points(F, {e: F.mul(F.one, c % q) for e, c in f.items()})


def main(samples=1200, seed=8888):
    rng = random.Random(seed)
    t0 = time.time()
    tried = smooth = bucket = 0
    t3hist = defaultdict(int)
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
        if (n9 - 82) // 9 != 1:
            continue
        bucket += 1
        n27 = cnt(27, f)
        t3 = (n27 - 730) // 27
        t3hist[t3] += 1
    out = {"samples": samples, "seed": seed, "tried": tried, "smooth": smooth,
           "bucket_11": bucket, "t3hist": {str(k): v for k, v in sorted(t3hist.items())},
           "seconds": round(time.time() - t0, 1)}
    with open(os.path.join(HERE, "output", "class_level_q3_bucket11.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print("DONE", out)


if __name__ == "__main__":
    main()
