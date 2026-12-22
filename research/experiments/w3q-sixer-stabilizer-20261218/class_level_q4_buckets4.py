"""Fourth q=4 class-level sample: retest (1,1),(0,2) and add (-1,1),(2,4), split by t3.

Uses fast_count + the F_4 -> F_16/F_64 subfield embeddings (w=6 / w=58).
For each smooth form (gf4_smooth):
  t1 from #X(F_4) = 17 + 4 t1, t2 from #X(F_16) = 257 + 16 t2,
  if (t1,t2) in {1,1},{0,2},{-1,1},{2,4}: t3 from #X(F_64) = 4097 + 64 t3.

t3 values: (1,1): 7 (C9), 1 (C23), -2 (C14);  (0,2): 0, 3;
           (-1,1): 5, -1 (two order-6 classes);  (2,4): 5, -1.

Writes output/class_level_q4_buckets4.json.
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
    F = census.field(q)
    w = next(x for x in range(q) if x != 1 and F.mul(x, x) == F.add(x, F.one))
    return {0: 0, 1: 1, 2: w, 3: F.add(w, F.one)}


_E16 = _embedding(16)
_E64 = _embedding(64)
KEYS = {"1,1", "0,2", "-1,1", "2,4"}


def cnt(q, f):
    if q == 4:
        return fast_count.count_points_fast(4, f)
    emb = _E16 if q == 16 else _E64
    return fast_count.count_points_fast(q, {e: emb[c] for e, c in f.items()})


def main(samples=1500, seed=55555):
    rng = random.Random(seed)
    t0 = time.time()
    tried = smooth = 0
    hists = {k: defaultdict(int) for k in KEYS}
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
        if t1 not in (-1, 0, 1, 2):
            continue
        n16 = cnt(16, f)
        t2 = (n16 - 257) // 16
        key = "%d,%d" % (t1, t2)
        if key not in KEYS:
            continue
        n64 = cnt(64, f)
        t3 = (n64 - 4097) // 64
        hists[key][t3] += 1
    out = {"samples": samples, "seed": seed, "tried": tried, "smooth": smooth,
           "hists": {k: {str(x): v for x, v in sorted(h.items())}
                     for k, h in hists.items()},
           "seconds": round(time.time() - t0, 1)}
    with open(os.path.join(HERE, "output", "class_level_q4_buckets4.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print("DONE", out)


if __name__ == "__main__":
    main()
