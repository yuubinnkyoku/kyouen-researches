"""Census of Frobenius classes of smooth cubic surfaces over F_4.

Same 19-bucket (t1,t2) partition as the F_2 census (K2900) and the F_3 census (K2902), but
over F_4: #X(F_4) has 85 points and #X(F_16) has 4369 points, so t_1 = (#X(F_4)-17)/4 and
t_2 = (#X(F_16)-257)/16 are affordable.  F_64 (266305 points) is not.

Question: does the distance from size-proportional keep shrinking (F_2: TV 0.144, chi2 73.5;
F_3: TV 0.119, chi2 54.1), and do the t_2 = 7 involution buckets (absent at F_2, 1 vs 11.6 at
F_3) finally appear at F_4?
"""
import json
import os
import random
import sys
import time
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
R130 = os.path.join(os.path.dirname(HERE), "w3q-arithmetic-defect-20261217")
R131 = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for path in (R130, R131, HERE):
    if path in sys.path:
        sys.path.remove(path)
    sys.path.insert(0, path)

import census  # noqa: E402
import census_f3  # noqa: E402
import cubic  # noqa: E402
import gf4_smooth  # noqa: E402
import smooth_on_surface  # noqa: E402

TOTAL = 51840


def _f4_into_f16():
    """Map the F_4 labels 0,1,2,3 to the F_4 subfield of F_16 = {0,1,6,7}.

    The dictionary keys of a form are F_4 labels (0..3, with 2 = w, w^2 = w+1).
    In F_16 those are not the integers 0..3: the subfield is {0,1,6,7} with w = 7.
    Using the integers 0..3 directly gives counts for a different (wrong) form.
    """
    F = census.field(16)
    els = [F.mul(F.one, c) for c in range(16)]
    w = next(x for x in els if F.mul(x, x) == F.add(x, F.one))
    return {0: 0, 1: 1, 2: w, 3: F.add(w, F.one)}


_EMB16 = None


def count(q, form):
    global _EMB16
    F = census.field(q)
    if q == 16:
        if _EMB16 is None:
            _EMB16 = _f4_into_f16()
        return cubic.count_points(F, {e: F.mul(F.one, _EMB16[c]) for e, c in form.items()})
    return cubic.count_points(F, {e: F.mul(F.one, c % 4) for e, c in form.items()})


def run(samples=600, seed=20261222):
    table = census_f3.class_prefix_table()
    rng = random.Random(seed)
    tried = smooth = 0
    dist = defaultdict(int)
    unexpected = 0
    t0 = time.time()
    for _ in range(samples):
        cs = [rng.randrange(4) for _ in census.MONO]
        if not any(cs):
            continue
        tried += 1
        form = {tuple(e): c for e, c in zip(census.MONO, cs) if c}
        if not gf4_smooth.is_smooth(form):
            continue
        smooth += 1
        n4 = count(4, form)
        if (n4 - 17) % 4 != 0:
            unexpected += 1
            continue
        t1 = (n4 - 17) // 4
        n16 = count(16, form)
        if (n16 - 257) % 16 != 0:
            unexpected += 1
            continue
        t2 = (n16 - 257) // 16
        dist[(t1, t2)] += 1
    out = {"samples": samples, "tried": tried, "smooth": smooth,
           "unexpected": unexpected, "seconds": round(time.time() - t0, 1),
           "buckets": []}
    for key, c in sorted(dist.items(), key=lambda kv: -kv[1]):
        members = table.get(key, [])
        mass = sum(m["size"] for m in members) / TOTAL
        out["buckets"].append({"t1": key[0], "t2": key[1], "observed": c,
                               "expected": round(mass * smooth, 1),
                               "classes": [{"order": m["order"], "trace": m["trace"],
                                            "size": m["size"]} for m in members]})
    out["buckets_seen"] = len([k for k in dist if k in table])
    out["buckets_possible"] = len(table)
    out["classes_in_seen_buckets"] = sum(len(table.get(k, [])) for k in dist)
    return out


if __name__ == "__main__":
    out = run()
    print("tried %d smooth %d unexpected %d (%.0fs)" % (out["tried"], out["smooth"],
                                                         out["unexpected"], out["seconds"]))
    print("buckets %d of %d; classes covered %d of 25"
          % (out["buckets_seen"], out["buckets_possible"], out["classes_in_seen_buckets"]))
    for b in out["buckets"]:
        print("  t=(%2d,%2d) obs %4d exp %6.1f  classes %s"
              % (b["t1"], b["t2"], b["observed"], b["expected"],
                 [(c["order"], c["trace"]) for c in b["classes"]]))
    with open(os.path.join(HERE, "output", "census_f4.json"), "w", encoding="utf-8",
              newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
