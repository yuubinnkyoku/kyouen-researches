"""Class-level test of the last untested q=5 bucket: (1,3) via #F25-lines.

Bucket (t1,t2)=(1,3) at q=5: (4·2) [3240] has #F25-lines = #Fix(g^2) = 7,
order-8 [6480] has 3; t1=t2=t3=1 are common to both.

For each smooth F_5 form: t1 from #X(F5) (fast_count), t2 from #X(F25); if (t1,t2)=(1,3),
count the F_25-rational lines with fast_lines.count_lines_fast(25, f) (~3.6 s).

Exact conditional shares at q=5: (4·2) 3240*468 = 1516320, order-8 6480*780 = 5054400
-> (0.2308, 0.7692); size-proportional -> (1/3, 2/3).

Writes output/class_level_q5_bucket13.json.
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
import fast_lines  # noqa: E402
import smooth_on_surface  # noqa: E402


def main(samples=600, seed=88888):
    rng = random.Random(seed)
    t0 = time.time()
    tried = smooth = bucket = 0
    hist = defaultdict(int)
    cands = []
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
        if (n5 - 26) // 5 != 1:
            continue
        n25 = fast_count.count_points_fast(25, f)
        if (n25 - 626) // 25 != 3:
            continue
        bucket += 1
        cands.append(cs)
        w = fast_lines.count_lines_fast(25, f)
        hist[w] += 1
    out = {"samples": samples, "seed": seed, "tried": tried, "smooth": smooth,
           "bucket_13": bucket,
           "f25_line_hist": {str(k): v for k, v in sorted(hist.items())},
           "candidates": cands,
           "seconds": round(time.time() - t0, 1)}
    with open(os.path.join(HERE, "output", "class_level_q5_bucket13.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print("DONE", {k: v for k, v in out.items() if k != "candidates"})


if __name__ == "__main__":
    main()
