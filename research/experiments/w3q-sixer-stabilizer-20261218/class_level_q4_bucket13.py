"""First class-level test of the last untested q=4 bucket: (1,3) via #F_16-lines.

Bucket (t1,t2)=(1,3) at q=4 has two classes:
  (4, 4^5 2^3 1, trace 1, size 3240) -- (4·2):  #F16-lines = #Fix(g^2) = 7
  (8, 8^3 2 1, trace 1, size 6480)   -- order 8: #F16-lines = 3
(t1=1, t2=3, t3=1 are common to both, so t3 does not split them; t4 would need #X(F256).)

For each smooth F_4 form (gf4_smooth): t1 from #X(F4) (fast_count, F4 identity embedding),
t2 from #X(F16) via the F4->F16 subfield embedding (w=6); if (t1,t2)=(1,3), count the
F_16-rational lines (lines_on_surface.count_lines(f,16), ~3.4 s).

Exact conditional shares at q=4: weights (4·2) 3240*170, order-8 6480*340 -> (0.2, 0.8);
size-proportional -> (1/3, 2/3).

Writes output/class_level_q4_bucket13.json.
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
import gf4_smooth  # noqa: E402
import lines_on_surface as L  # noqa: E402


def _embedding(q):
    F = census.field(q)
    w = next(x for x in range(q) if x != 1 and F.mul(x, x) == F.add(x, F.one))
    return {0: 0, 1: 1, 2: w, 3: F.add(w, F.one)}


_E16 = _embedding(16)


def main(samples=600, seed=77777):
    rng = random.Random(seed)
    t0 = time.time()
    tried = smooth = bucket = 0
    hist = defaultdict(int)
    cands = []
    for _ in range(samples):
        cs = [rng.randrange(4) for _ in census.MONO]
        if not any(cs):
            continue
        tried += 1
        f = {tuple(e): c for e, c in zip(census.MONO, cs) if c}
        if not gf4_smooth.is_smooth(f):
            continue
        smooth += 1
        n4 = fast_count.count_points_fast(4, f)
        t1 = (n4 - 17) // 4
        if t1 != 1:
            continue
        n16 = fast_count.count_points_fast(16, {e: _E16[c] for e, c in f.items()})
        t2 = (n16 - 257) // 16
        if t2 != 3:
            continue
        bucket += 1
        cands.append(cs)
        fe = {tuple(e): _E16[c] for e, c in f.items()}
        w = L.count_lines(fe, 16)
        hist[w] += 1
    out = {"samples": samples, "seed": seed, "tried": tried, "smooth": smooth,
           "bucket_13": bucket, "f16_line_hist": {str(k): v for k, v in sorted(hist.items())},
           "candidates": cands,
           "seconds": round(time.time() - t0, 1)}
    with open(os.path.join(HERE, "output", "class_level_q4_bucket13.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print("DONE", out)


if __name__ == "__main__":
    main()
