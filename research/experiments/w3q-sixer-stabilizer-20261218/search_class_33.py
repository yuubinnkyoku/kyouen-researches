"""Search for an explicit F_3 cubic surface of the S_6 class (3,3): cycle type 3^9, trace 1 (C9).

C9 is in the (t1,t2)=(1,1) bucket together with C23 (6^4 3, t=1) and C14 (9^3, t=1), so the
bucket-level F_3 census cannot separate them.  But for g of type 3^9 we have g^3 = 1, hence
t_3 = trace(g^3) = trace(1) = 7 and #X(F_27) = 1 + 27^2 + 27*7 = 919.  The other two classes
in the bucket do not have g^3 = 1.

Search: sample random F_3 forms; keep smooth ones with t1 = 1; compute t2 from #X(F_9) and
keep t2 = 1; compute t3 from #X(F_27); t3 == 7 gives an explicit C9 witness.

Writes output/f3_witness_3_3.json (if found) and output/search_class_33_summary.json.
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


def main(samples=600, seed=5555):
    rng = random.Random(seed)
    t0 = time.time()
    tried = smooth = 0
    bucket = 0
    t3hist = {}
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
        t1 = (n3 - 10) // 3
        if t1 != 1:
            continue
        n9 = cnt(9, f)
        t2 = (n9 - 82) // 9
        if t2 != 1:
            continue
        bucket += 1
        n27 = cnt(27, f)
        t3 = (n27 - 730) // 27
        t3hist[t3] = t3hist.get(t3, 0) + 1
        print("  bucket(1,1) candidate: t3=%d #X(F27)=%d" % (t3, n27), flush=True)
        if t3 == 7 and witness is None:
            witness = {"coefficients": cs, "counts": {"3": n3, "9": n9, "27": n27},
                       "t1": 1, "t2": 1, "t3": 7, "seed": seed,
                       "class": {"order": 3, "cycle_type": "3^9", "trace": 1, "size": 480}}
            print("  *** C9 witness found (coeffs saved)", flush=True)
            break
    summary = {"samples": samples, "seed": seed, "tried": tried, "smooth": smooth,
               "bucket_11_candidates": bucket, "t3hist": {str(k): v for k, v in t3hist.items()},
               "found": witness is not None, "seconds": round(time.time() - t0, 1)}
    with open(os.path.join(HERE, "output", "search_class_33_summary.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(summary, fh, indent=1, sort_keys=True)
    if witness is not None:
        with open(os.path.join(HERE, "output", "f3_witness_3_3.json"), "w",
                  encoding="utf-8", newline="\n") as fh:
            json.dump(witness, fh, indent=1, sort_keys=True)
    print("DONE", summary)


if __name__ == "__main__":
    main()
