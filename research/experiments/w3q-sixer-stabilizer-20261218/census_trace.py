"""Trace-level (t_1 only) Frobenius census for F_5 and F_7.

#X(F_q) = 1 + q^2 + q t_1 is a single point count over F_q (156 points for q=5,
400 for q=7), so compared with the (t1,t2) bucket censuses this is cheap and can
afford larger samples.  F_5 is a fresh, independent sample from census_f5.py.

Writes output/census_trace_raw.json:
    {str(q): {samples, tried, smooth, trace: {str(t): count}}}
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
import smooth_on_surface  # noqa: E402


def count(q, form):
    F = census.field(q)
    return cubic.count_points(F, {e: F.mul(F.one, c % q) for e, c in form.items()})


def run(q, samples, seed):
    rng = random.Random(seed)
    tried = smooth = 0
    dist = defaultdict(int)
    t0 = time.time()
    for _ in range(samples):
        cs = [rng.randrange(q) for _ in census.MONO]
        if not any(cs):
            continue
        tried += 1
        form = {tuple(e): c for e, c in zip(census.MONO, cs) if c}
        if not smooth_on_surface.is_smooth_on_surface(form, q):
            continue
        smooth += 1
        n = count(q, form)
        if (n - 1 - q * q) % q != 0:
            continue
        dist[(n - 1 - q * q) // q] += 1
    return {"q": q, "samples": samples, "seed": seed, "tried": tried, "smooth": smooth,
            "trace": {str(k): v for k, v in sorted(dist.items())},
            "seconds": round(time.time() - t0, 1)}


if __name__ == "__main__":
    out = {}
    for q, samples, seed in ((5, 800, 555), (7, 600, 777)):
        r = run(q, samples, seed)
        out[str(q)] = r
        print("q=%d tried %d smooth %d trace %s (%.0fs)"
              % (q, r["tried"], r["smooth"], r["trace"], r["seconds"]), flush=True)
    with open(os.path.join(HERE, "output", "census_trace_raw.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
