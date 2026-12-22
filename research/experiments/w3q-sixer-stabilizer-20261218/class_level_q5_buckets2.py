"""Second class-level sample at q=5: buckets (1,1),(0,2),(-1,1),(2,4), split by t3 via fast_count.

For each smooth form over F_5 (exact_smooth):
  t1 from #X(F_5)   = 26 + 5 t1
  t2 from #X(F_25)  = 626 + 25 t2
  if (t1,t2) in {(1,1),(0,2),(-1,1),(2,4)}:
    t3 from #X(F_125) = 15626 + 125 t3  (fast_count: ~0.7 s)

t3 values are q-independent (trace powers of the Frobenius element):
  (1,1): 7 (C9), 1 (C23), -2 (C14);   (0,2): 0, 3;
  (-1,1): 5, -1;   (2,4): 5, -1.
(Bucket (1,3) is not split by t3: both classes have t3=1; needs #F25-lines.)

Writes output/class_level_q5_buckets2.json.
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
import fast_count  # noqa: E402
import smooth_on_surface  # noqa: E402

KEYS = {"1,1", "0,2", "-1,1", "2,4"}


def main(samples=600, seed=99999):
    rng = random.Random(seed)
    t0 = time.time()
    tried = smooth = 0
    hists = {k: defaultdict(int) for k in KEYS}
    bad = 0
    for _ in range(samples):
        cs = [rng.randrange(5) for _ in census.MONO]
        if not any(cs):
            continue
        tried += 1
        f = {tuple(e): c for e, c in zip(census.MONO, cs) if c}
        if not smooth_on_surface.is_smooth_on_surface(f, 5):
            continue
        smooth += 1
        n5 = fast_count.count_points_fast(5, f)
        if (n5 - 26) % 5:
            bad += 1
            continue
        t1 = (n5 - 26) // 5
        if t1 not in (-1, 0, 1, 2):
            continue
        n25 = fast_count.count_points_fast(25, f)
        if (n25 - 626) % 25:
            bad += 1
            continue
        t2 = (n25 - 626) // 25
        key = "%d,%d" % (t1, t2)
        if key not in KEYS:
            continue
        n125 = fast_count.count_points_fast(125, f)
        if (n125 - 15626) % 125:
            bad += 1
            continue
        t3 = (n125 - 15626) // 125
        hists[key][t3] += 1
    out = {"samples": samples, "seed": seed, "tried": tried, "smooth": smooth,
           "bad": bad,
           "hists": {k: {str(x): v for x, v in sorted(h.items())}
                     for k, h in hists.items()},
           "seconds": round(time.time() - t0, 1)}
    with open(os.path.join(HERE, "output", "class_level_q5_buckets2.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print("DONE", out)


if __name__ == "__main__":
    main()
