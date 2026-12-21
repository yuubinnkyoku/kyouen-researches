"""Census of Frobenius classes of smooth cubic surfaces over F_5.

Same 19-bucket (t1,t2) partition as K2900 (F_2), K2902 (F_3), K2904 (F_4):
#X(F_5) has 156 points -> t_1 = (#X(F_5) - 26)/5,
#X(F_25) has 16276 points -> t_2 = (#X(F_25) - 626)/25.
F_5 is a prime field, so the validated exact_smooth judge applies directly.

Question: where does the distribution go at q=5?  TV was 0.144 (q=2), 0.119 (q=3),
0.121 (q=4); the t2=7 involution buckets were 0, 1, 3 observed (expected 11.3, 11.6, 7.0).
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
import smooth_on_surface  # noqa: E402

TOTAL = 51840


def count(q, form):
    F = census.field(q)
    return cubic.count_points(F, {e: F.mul(F.one, c % 5) for e, c in form.items()})


def run(samples=300, seed=20261222):
    table = census_f3.class_prefix_table()
    rng = random.Random(seed)
    tried = smooth = 0
    dist = defaultdict(int)
    unexpected = 0
    t0 = time.time()
    for _ in range(samples):
        cs = [rng.randrange(5) for _ in census.MONO]
        if not any(cs):
            continue
        tried += 1
        form = {tuple(e): c for e, c in zip(census.MONO, cs) if c}
        if not smooth_on_surface.is_smooth_on_surface(form, 5):
            continue
        smooth += 1
        n5 = count(5, form)
        if (n5 - 26) % 5 != 0:
            unexpected += 1
            continue
        t1 = (n5 - 26) // 5
        n25 = count(25, form)
        if (n25 - 626) % 25 != 0:
            unexpected += 1
            continue
        t2 = (n25 - 626) // 25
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
    with open(os.path.join(HERE, "output", "census_f5.json"), "w", encoding="utf-8",
              newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
