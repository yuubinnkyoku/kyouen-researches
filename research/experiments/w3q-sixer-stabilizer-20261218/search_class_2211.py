"""Search for an explicit F_5 witness of the S_6 class (2^2 1^2): 2^10 1^7, trace 3, size 270.

Bucket (t1,t2)=(3,7) contains only this class (checked via census_f3.class_prefix_table).
At q=5 its probability is ~0.0018 per random form (exact formula), so ~550 samples per hit.

  #X(F_5)  = 1 + 25 + 5*3  = 41  -> t1 = 3
  #X(F_25) = 1 + 625 + 25*7 = 801 -> t2 = 7
Since the bucket is a single class, (t1,t2)=(3,7) determines the class.

Writes output/f5_witness_2_2_1_1.json and output/search_class_2211_summary.json.
"""
import json
import os
import random
import sys
import time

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


def main(samples=1500, seed=7777):
    rng = random.Random(seed)
    t0 = time.time()
    tried = smooth = t1hit = 0
    witness = None
    for _ in range(samples):
        cs = [rng.randrange(5) for _ in census.MONO]
        if not any(cs):
            continue
        tried += 1
        f = {tuple(e): c for e, c in zip(census.MONO, cs) if c}
        if not smooth_on_surface.is_smooth_on_surface(f, 5):
            continue
        smooth += 1
        n5 = cnt(5, f)
        if (n5 - 26) // 5 != 3:
            continue
        t1hit += 1
        n25 = cnt(25, f)
        if (n25 - 626) // 25 != 7:
            continue
        witness = {"coefficients": cs, "counts": {"5": n5, "25": n25},
                   "t1": 3, "t2": 7, "seed": seed,
                   "class": {"order": 2, "cycle_type": "2^10 1^7", "trace": 3,
                             "size": 270}}
        print("  *** (2^2 1^2) witness found: #X5=%d #X25=%d" % (n5, n25), flush=True)
        break
    summary = {"samples": samples, "seed": seed, "tried": tried, "smooth": smooth,
               "t1_3_candidates": t1hit, "found": witness is not None,
               "seconds": round(time.time() - t0, 1)}
    with open(os.path.join(HERE, "output", "search_class_2211_summary.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(summary, fh, indent=1, sort_keys=True)
    if witness is not None:
        with open(os.path.join(HERE, "output", "f5_witness_2_2_1_1.json"), "w",
                  encoding="utf-8", newline="\n") as fh:
            json.dump(witness, fh, indent=1, sort_keys=True)
    print("DONE", summary)


if __name__ == "__main__":
    main()
