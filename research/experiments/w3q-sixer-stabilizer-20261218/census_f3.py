"""Census of Frobenius classes of smooth cubic surfaces over F_3.

The F_2 census (K2793) found that the class distribution is close to size-proportional in the
trace t, but strongly skewed inside a fixed (order, trace) fibre.  This does the same at q=3.

Classification by point counts: t_k = (#X(F_{q^k}) - 1 - q^{2k}) / q^k satisfies
t_k = tr(U^k | NS).  Over F_3 the counts over F_3 and F_9 are cheap (40 and 820 points), so
we use the (t_1, t_2) prefix.  That prefix identifies 19 of the 25 classes; the remaining
frontiers are reported as buckets.  (t_3 over F_27 would separate 24 of 25 but costs ~10 s
per surface here.)

Smoothness is decided by the corrected exact test (smooth_on_surface: charts + F).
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
import cubic  # noqa: E402
import determine  # noqa: E402
import e6  # noqa: E402
import sixer  # noqa: E402
import smooth_on_surface  # noqa: E402

TOTAL = 51840


def class_prefix_table():
    """(t1,t2) -> list of class descriptors with their sizes."""
    group = list(e6.enumerate_group(e6.generators()))
    oracle = e6.TraceOracle()
    classes = sixer.conjugate_classes(group, oracle)
    table = defaultdict(list)
    for (order, ctype, tr), members in classes.items():
        rep = members[0]
        ps = determine.power_sums(rep, 2, oracle)
        table[(ps[0], ps[1])].append({"order": order, "cycle_type": list(ctype),
                                       "trace": tr, "size": len(members)})
    return table


def count(q, form):
    F = census.field(q)
    return cubic.count_points(F, {e: F.mul(F.one, c % 3) for e, c in form.items()})


def run(samples=1200, seed=20261222):
    table = class_prefix_table()
    rng = random.Random(seed)
    tried = smooth = 0
    dist = defaultdict(int)
    unexpected = 0
    t0 = time.time()
    for _ in range(samples):
        cs = [rng.randrange(3) for _ in census.MONO]
        if not any(cs):
            continue
        tried += 1
        form = {tuple(e): c for e, c in zip(census.MONO, cs) if c}
        if not smooth_on_surface.is_smooth_on_surface(form, 3):
            continue
        smooth += 1
        n3 = count(3, form)
        t1 = (n3 - 1 - 9) // 3
        if (n3 - 10) % 3 != 0:
            unexpected += 1
            continue
        n9 = count(9, form)
        t2 = (n9 - 1 - 81) // 9
        if (n9 - 82) % 9 != 0:
            unexpected += 1
            continue
        dist[(t1, t2)] += 1
    out = {
        "samples": samples, "tried": tried, "smooth": smooth,
        "unexpected": unexpected,
        "seconds": round(time.time() - t0, 1),
        "buckets": [],
    }
    for key, c in sorted(dist.items(), key=lambda kv: -kv[1]):
        members = table.get(key, [])
        mass = sum(m["size"] for m in members) / TOTAL
        out["buckets"].append({
            "t1": key[0], "t2": key[1], "observed": c,
            "classes": [{"order": m["order"], "trace": m["trace"], "size": m["size"],
                         "cycle_type": m["cycle_type"]} for m in members],
            "expected": round(mass * smooth, 1),
            "ratio": round(c / (mass * smooth), 2) if mass else None,
        })
    seen_buckets = len([k for k in dist if k in table])
    out["buckets_seen"] = seen_buckets
    out["buckets_possible"] = len(table)
    out["classes_in_seen_buckets"] = sum(len(table.get(k, [])) for k in dist)
    return out


if __name__ == "__main__":
    out = run()
    print("tried %d smooth %d unexpected %d (%.0fs)" % (out["tried"], out["smooth"],
                                                         out["unexpected"], out["seconds"]))
    print("buckets: %d of %d possible; classes covered: %d of 25"
          % (out["buckets_seen"], out["buckets_possible"], out["classes_in_seen_buckets"]))
    for b in out["buckets"]:
        print("  t1=%2d t2=%2d  obs %4d  exp %7.1f  ratio %s  classes %s"
              % (b["t1"], b["t2"], b["observed"], b["expected"], b["ratio"],
                 [(c["order"], c["trace"]) for c in b["classes"]]))
    with open(os.path.join(HERE, "output", "census_f3.json"), "w", encoding="utf-8",
              newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
