"""Class-level q=3 checks for the remaining three multi-class buckets.

* (-1,1): two order-6 classes, both size 1440.  t3 = 5 -> (6,6,3,3,3,3,3); t3 = -1 -> (6,6,6,6,3)
* (2,4):  two order-6 classes, both size 1440.  t3 = 5 -> (6,3,3,3,3,2,2,2,1,1,1);
                                                 t3 = -1 -> (6,6,6,2,2,2,1,1,1)
* (0,2):  (10,5,5,5,2) size 5184 has #F9-lines = #Fix(g^2) = 2;
          (12,12,3)    size 4320 has #F9-lines = 0.
The 14 other q=3 buckets contain a single class each (no class-level content).

Sampling: 1200 random F_3 forms (seed 11111); smooth; t1 from #X(F3); t2 from #X(F9);
bucket (0,2): count F9-lines; buckets (-1,1),(2,4): t3 from #X(F27).

Writes output/class_level_q3_remaining.json.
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


def main(samples=1200, seed=11111):
    rng = random.Random(seed)
    t0 = time.time()
    tried = smooth = 0
    hists = {("-1", "1"): defaultdict(int), ("0", "2"): defaultdict(int),
             ("2", "4"): defaultdict(int)}
    counts = {"-1,1": 0, "0,2": 0, "2,4": 0}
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
        t1 = (n3 - 10) // 3
        if t1 not in (-1, 0, 2):
            continue
        n9 = cnt(9, f)
        t2 = (n9 - 82) // 9
        key = (str(t1), str(t2))
        if key not in hists:
            continue
        counts["%d,%d" % (t1, t2)] += 1
        if key == ("0", "2"):
            w = L.count_lines(f, 9)
            hists[key][w] += 1
        else:
            n27 = cnt(27, f)
            t3 = (n27 - 730) // 27
            hists[key][t3] += 1
    out = {"samples": samples, "seed": seed, "tried": tried, "smooth": smooth,
           "bucket_counts": counts,
           "hists": {",".join(k): {str(x): v for x, v in sorted(h.items())}
                     for k, h in hists.items()},
           "seconds": round(time.time() - t0, 1)}
    with open(os.path.join(HERE, "output", "class_level_q3_remaining.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print("DONE", out)


if __name__ == "__main__":
    main()
