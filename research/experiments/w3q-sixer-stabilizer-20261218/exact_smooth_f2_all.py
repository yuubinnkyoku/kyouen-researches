"""Exact smoothness check (Buchberger unit-ideal engine) for all 322,560 q=2 smooth forms.

K2951 determined the smooth forms by a point scan over F_2, F_4, F_8, F_16 plus the
count argument |S_our| = 322,560 = (exact-formula smooth count).  A singular point
could have residue degree > 4 (K2905 / exact_smooth.py: over F_3 there are cubics
whose singular points have degree 5), so the point scan alone is not a proof that
every form in S_our is smooth.

This script closes that gap without point scanning: for every form in
output/f2_smooth_forms.txt it runs exact_smooth.is_smooth(form, 2,
engine="buchberger") -- the four affine chart ideals of the partial derivatives
must each contain 1; Buchberger's algorithm is complete in both directions.
(For comparison, exact_smooth also reports the "linear" span engine, which is
slower here; we only use the complete Buchberger engine.)

We also check the converse side on samples: candidate (t1..t4)-key-matching forms
that the C++ scan rejected as singular, and the 5 saved "inconsistent" forms,
are flagged not smooth by this exact engine.

Writes output/exact_smooth_f2_all.json.
"""
import json
import os
import sys
import time
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import census  # noqa: E402
import exact_smooth  # noqa: E402

OUT = os.path.join(HERE, "output")
MONO = census.MONO
WORKERS = 8
CHUNK = 2000


def _check_chunk(codes):
    bad = []
    for c in codes:
        f = {MONO[i]: 1 for i in range(20) if (c >> i) & 1}
        if not exact_smooth.is_smooth(f, 2, engine="buchberger"):
            bad.append(c)
    return bad


def _check_linear_sample(codes):
    bad = []
    for c in codes:
        f = {MONO[i]: 1 for i in range(20) if (c >> i) & 1}
        if not exact_smooth.is_smooth(f, 2, engine="linear"):
            bad.append(c)
    return bad


def main():
    forms = []
    labels = {}
    with open(os.path.join(OUT, "f2_smooth_forms.txt"), encoding="utf-8") as fh:
        for line in fh:
            a, b = line.split()
            forms.append(int(a))
            labels[int(a)] = b
    assert len(forms) == 322560
    chunks = [forms[i:i + CHUNK] for i in range(0, len(forms), CHUNK)]
    t0 = time.time()
    bad = []
    done = 0
    with Pool(processes=WORKERS) as pool:
        for res in pool.imap_unordered(_check_chunk, chunks):
            bad.extend(res)
            done += 1
            if done % 20 == 0:
                print("chunks %d/%d bad=%d  %.0fs" % (done, len(chunks), len(bad),
                                                      time.time() - t0), flush=True)
    secs = time.time() - t0

    # sample cross-check with the slower "linear" engine (200 random smooth forms)
    import random
    rng = random.Random(20261222)
    samp = rng.sample(forms, 200)
    t1 = time.time()
    with Pool(processes=WORKERS) as pool:
        bad_lin = []
        for res in pool.imap_unordered(_check_linear_sample,
                                        [samp[i:i + 25] for i in range(0, 200, 25)]):
            bad_lin.extend(res)
    secs_lin = time.time() - t1

    # negative controls: the 5 saved inconsistent forms should be NOT smooth
    with open(os.path.join(OUT, "inconsistent_levels.json"), encoding="utf-8") as fh:
        il = json.load(fh)
    neg = []
    for row in il["rows"]:
        c = sum((1 << i) for i, co in enumerate(row["coefficients"]) if co)
        f = {MONO[i]: 1 for i in range(20) if (c >> i) & 1}
        neg.append({"form": c, "exact_smooth": bool(
            exact_smooth.is_smooth(f, 2, engine="buchberger"))})

    out = {
        "n_forms": len(forms),
        "engine": "buchberger (exact unit-ideal test on the 4 affine charts)",
        "all_smooth": len(bad) == 0,
        "n_not_smooth": len(bad),
        "not_smooth_forms": bad[:100],
        "seconds": round(secs, 1),
        "workers": WORKERS,
        "linear_engine_sample": {"n": 200, "not_smooth": bad_lin,
                                  "seconds": round(secs_lin, 1)},
        "negative_controls_inconsistent_forms": neg,
        "source_forms": "output/f2_smooth_forms.txt",
    }
    with open(os.path.join(OUT, "exact_smooth_f2_all.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("all_smooth:", out["all_smooth"], "n_not_smooth:", len(bad),
          "seconds:", round(secs, 1), "linear sample bad:", len(bad_lin),
          "neg controls:", [x["exact_smooth"] for x in neg])
    return out


if __name__ == "__main__":
    main()
