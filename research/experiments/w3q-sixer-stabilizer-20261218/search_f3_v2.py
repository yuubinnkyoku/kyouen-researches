"""F_3 search for the three missing non-S6 classes, using the exact smoothness test.

Random cubics over F_3 are usually singular (about 11 in 12 have a rational singular point,
because in characteristic 3 the partials satisfy the syzygy sum x_i d_i F = 3F = 0), so the
search is: test smoothness exactly first (about 35 ms), and only for the rare smooth surfaces
compute the point counts, cheapest first (F_3: 40 points, F_9: 820, F_27: 20,440).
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
    (19, 73): (811, 7129, "order 4, 4^6 1^3, t=3"),
}


def form_of(cs):
    return {tuple(e): c for e, c in zip(census.MONO, cs) if c}


def count(q, form):
    F = census.field(q)
    return cubic.count_points(F, {e: F.mul(F.one, c % 3) for e, c in form.items()})


def main(samples=15000, seed=99, max_f81=2):
    rng = random.Random(seed)
    tried = smooth_n = reached9 = reached27 = f81 = 0
    hits = {}
    t0 = time.time()
    for _ in range(samples):
        cs = [rng.randrange(3) for _ in census.MONO]
        if not any(cs):
            continue
        tried += 1
        form = form_of(cs)
        if not smooth_on_surface.is_smooth_on_surface(form, 3):
            continue
        smooth_n += 1
        n3 = count(3, form)
        if n3 not in (7, 19):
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
        if f81 < max_f81:
            f81 += 1
            n81 = count(81, form)
            hit["n81"] = n81
            hit["match"] = n81 == want81
        hits.setdefault(label, []).append(hit)
        print("HIT %s %s" % (label, hit), flush=True)
    return {"samples": samples, "tried": tried, "smooth": smooth_n,
            "smooth_rate": round(smooth_n / max(tried, 1), 4),
            "reached_f9": reached9, "reached_f27": reached27, "f81_counted": f81,
            "hits": hits, "seconds": round(time.time() - t0, 1)}


if __name__ == "__main__":
    out = main()
    print(json.dumps({k: v for k, v in out.items() if k != "hits"}, indent=1))
    print("hit labels:", list(out["hits"]) or "none")
    with open(os.path.join(HERE, "output", "search_f3_exact.json"), "w", encoding="utf-8",
              newline="\n") as fh:
        json.dump({k: v for k, v in out.items() if k != "hits"}, fh, indent=1, sort_keys=True)
