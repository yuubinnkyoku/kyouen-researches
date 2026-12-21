"""F_3 search restricted to the two classes that still have no realisation.

    (2, 2^12 1^3, t=-1):  #X = 7, 145, 703, 7129
    (6, 6^4 3,   t=-1):   #X = 7,  91, 703, 6643

Both start with #X(F_3) = 7, so the F_3 count is the first filter, F_9 the second (which
discards almost everything), and only the survivors pay for F_27 and F_81.
"""
import json
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
R130 = os.path.join(os.path.dirname(HERE), "w3q-arithmetic-defect-20261217")
for path in (R130, HERE):
    if path in sys.path:
        sys.path.remove(path)
    sys.path.insert(0, path)

import census  # noqa: E402
import cubic  # noqa: E402
import smooth_on_surface  # noqa: E402

TARGETS = {
    (7, 145): (703, 7129, "order 2, 2^12 1^3, t=-1"),
    (7, 91): (703, 6643, "order 6, 6^4 3, t=-1"),
}


def count(q, form):
    F = census.field(q)
    return cubic.count_points(F, {e: F.mul(F.one, c % 3) for e, c in form.items()})


def main(samples=10000, seed=31337, max_f81=1):
    rng = random.Random(seed)
    tried = smooth_n = reached9 = reached27 = 0
    hits = {}
    t0 = time.time()
    for _ in range(samples):
        cs = [rng.randrange(3) for _ in census.MONO]
        if not any(cs):
            continue
        tried += 1
        form = {tuple(e): c for e, c in zip(census.MONO, cs) if c}
        if not smooth_on_surface.is_smooth_on_surface(form, 3):
            continue
        smooth_n += 1
        n3 = count(3, form)
        if n3 != 7:
            continue
        reached9 += 1
        n9 = count(9, form)
        if (n3, n9) not in TARGETS:
            continue
        reached27 += 1
        want27, want81, label = TARGETS[(n3, n9)]
        n27 = count(27, form)
        if n27 != want27:
            continue
        hit = {"label": label, "coefficients": cs, "counts": [n3, n9, n27]}
        if "n81" not in hit and len(hits.get(label, [])) < max_f81:
            n81 = count(81, form)
            hit["n81"] = n81
            hit["match"] = n81 == want81
        hits.setdefault(label, []).append(hit)
        print("HIT %s %s" % (label, hit), flush=True)
    return {"samples": samples, "tried": tried, "smooth": smooth_n,
            "reached_f9": reached9, "reached_f27": reached27,
            "hits": hits, "seconds": round(time.time() - t0, 1)}


if __name__ == "__main__":
    out = main()
    print(json.dumps({k: v for k, v in out.items() if k != "hits"}))
    print("hit labels:", list(out["hits"]) or "none")
    with open(os.path.join(HERE, "output", "search_f3_remaining.json"), "w", encoding="utf-8",
              newline="\n") as fh:
        json.dump({k: v for k, v in out.items() if k != "hits"}, fh, indent=1, sort_keys=True)
