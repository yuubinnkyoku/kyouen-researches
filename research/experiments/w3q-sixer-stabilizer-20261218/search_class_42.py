"""Search for an explicit F_3 witness of the S_6 class (4,2): 4^5 2^3 1, trace 1, size 3240.

The (t1,t2)=(1,3) bucket at q=3 contains two classes:
  (4,4^5 2^3 1, trace 1)  -- the target (4·2), #F_9-lines = #Fix(g^2) = 7
  (8,8^8 2 1, trace 1)    -- #F_9-lines = #Fix(g^2) = 3
(both have t1=1, t2=3, t3=1; t4 = 7 vs -1).  So after the bucket filter
  #X(F_3)=13, #X(F_9)=109,
count the F_9-rational lines (lines_on_surface.count_lines(f, 9)): 7 -> (4·2), 3 -> the order-8 class.

Writes output/f3_witness_4_2.json and output/search_class_42_summary.json.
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
import lines_on_surface as L  # noqa: E402
import smooth_on_surface  # noqa: E402


def cnt(q, f):
    F = census.field(q)
    return cubic.count_points(F, {e: F.mul(F.one, c % q) for e, c in f.items()})


def main(samples=600, seed=6666):
    rng = random.Random(seed)
    t0 = time.time()
    tried = smooth = bucket = 0
    lh = {}
    witness = None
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
        lh[w] = lh.get(w, 0) + 1
        print("  bucket(1,3) candidate: #F9-lines=%d  (#X3=%d #X9=%d)" % (w, n3, n9), flush=True)
        if w == 7 and witness is None:
            witness = {"coefficients": cs, "counts": {"3": n3, "9": n9},
                       "t1": 1, "t2": 3, "f9_lines": 7, "seed": seed,
                       "class": {"order": 4, "cycle_type": "4^5 2^3 1", "trace": 1,
                                 "size": 3240}}
            print("  *** (4,2) witness found", flush=True)
            break
    summary = {"samples": samples, "seed": seed, "tried": tried, "smooth": smooth,
               "bucket_13_candidates": bucket, "f9_line_hist": {str(k): v for k, v in lh.items()},
               "found": witness is not None, "seconds": round(time.time() - t0, 1)}
    with open(os.path.join(HERE, "output", "search_class_42_summary.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(summary, fh, indent=1, sort_keys=True)
    if witness is not None:
        with open(os.path.join(HERE, "output", "f3_witness_4_2.json"), "w",
                  encoding="utf-8", newline="\n") as fh:
            json.dump(witness, fh, indent=1, sort_keys=True)
    print("DONE", summary)


if __name__ == "__main__":
    main()
