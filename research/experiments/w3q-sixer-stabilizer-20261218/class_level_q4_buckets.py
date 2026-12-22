"""First class-level tests at q=4: buckets (1,1) and (0,2), split by t3 from #X(F_64).

Uses fast_count.count_points_fast (same values as cubic.count_points, ~435x faster at q=64).
For each smooth form (gf4_smooth):
  t1 from #X(F_4)  = 17 + 4 t1
  t2 from #X(F_16) = 257 + 16 t2
  if (t1,t2) in {(1,1),(0,2)}: t3 from #X(F_64) = 4097 + 64 t3.

Bucket (1,1): three classes with t3 = 7 (C9, 480), 1 (C23, 4320), -2 (C14, 5760).
Bucket (0,2): two classes with t3 = 0 (10,5,5,5,2; 5184), 3 (12,12,3; 4320).

Writes output/class_level_q4_buckets.json.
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


def _embedding(q):
    """Map F_4 labels 0,1,2,3 (2 = w, w^2 = w+1) to the F_4 subfield of F_q.

    The subfield is NOT the integers 0..3 in the F_16 / F_64 encoding (K2904):
    F_16: {0,1,6,7} (w=6); F_64: w = 58.  w is a root of x^2 + x + 1 = 0.
    """
    F = census.field(q)
    w = next(x for x in range(q) if x != 1 and F.mul(x, x) == F.add(x, F.one))
    return {0: 0, 1: 1, 2: w, 3: F.add(w, F.one)}


_E16 = _embedding(16)
_E64 = _embedding(64)


def cnt(q, f):
    if q == 4:
        return fast_count.count_points_fast(4, f)
    emb = _E16 if q == 16 else _E64
    return fast_count.count_points_fast(q, {e: emb[c] for e, c in f.items()})


def main(samples=500, seed=22222):
    rng = random.Random(seed)
    t0 = time.time()
    tried = smooth = 0
    hists = {"1,1": defaultdict(int), "0,2": defaultdict(int)}
    for _ in range(samples):
        cs = [rng.randrange(4) for _ in census.MONO]
        if not any(cs):
            continue
        tried += 1
        f = {tuple(e): c for e, c in zip(census.MONO, cs) if c}
        if not gf4_smooth.is_smooth(f):
            continue
        smooth += 1
        n4 = cnt(4, f)
        t1 = (n4 - 17) // 4
        if t1 not in (0, 1):
            continue
        n16 = cnt(16, f)
        t2 = (n16 - 257) // 16
        key = "%d,%d" % (t1, t2)
        if key not in hists:
            continue
        n64 = cnt(64, f)
        t3 = (n64 - 4097) // 64
        hists[key][t3] += 1
    out = {"samples": samples, "seed": seed, "tried": tried, "smooth": smooth,
           "hists": {k: {str(x): v for x, v in sorted(h.items())}
                     for k, h in hists.items()},
           "seconds": round(time.time() - t0, 1)}
    with open(os.path.join(HERE, "output", "class_level_q4_buckets.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print("DONE", out)


if __name__ == "__main__":
    main()
