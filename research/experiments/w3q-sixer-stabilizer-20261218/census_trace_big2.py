"""Further trace-level samples at larger q: q=17 (100), q=19 (60), and a 4th q=11 batch (300).

Motivated by the mild q=11 tension of K2918: does the trace distribution agree with the
exact formula at other large primes, and does the q=11 deviation persist in a 4th batch?

Writes output/census_trace_big2.json.
"""
import json
import os
import random
import sys
import time
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
for p in (os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217"),
          os.path.join(os.path.dirname(HERE), "w3q-arithmetic-defect-20261217"), HERE):
    if p not in sys.path:
        sys.path.insert(0, p)

import census  # noqa: E402
import cubic  # noqa: E402
import census_trace_big as C  # noqa: E402
import smooth_on_surface  # noqa: E402


def run(q, samples, seed):
    rng = random.Random(seed)
    tried = smooth = bad = 0
    hist = defaultdict(int)
    t0 = time.time()
    for _ in range(samples):
        cs = [rng.randrange(q) for _ in census.MONO]
        if not any(cs):
            continue
        tried += 1
        f = {tuple(e): c for e, c in zip(census.MONO, cs) if c}
        if not smooth_on_surface.is_smooth_on_surface(f, q):
            continue
        smooth += 1
        F = census.field(q)
        n = cubic.count_points(F, {e: F.mul(F.one, c % q) for e, c in f.items()})
        if (n - 1 - q * q) % q:
            bad += 1
            continue
        hist[(n - 1 - q * q) // q] += 1
    return {"tried": tried, "smooth": smooth, "bad": bad,
            "hist": {str(k): v for k, v in sorted(hist.items())},
            "seconds": round(time.time() - t0, 1)}


def main():
    cp = json.load(open(os.path.join(HERE, "output", "das_exact_prediction.json")))["class_prediction"]
    out = {"by_q": {}}
    for q, samples, seed in ((17, 100, 1717), (19, 60, 1919), (11, 300, 4444)):
        r = run(q, samples, seed)
        hist = {int(k): v for k, v in r["hist"].items()}
        ex = C.exact_trace_prob(q, cp)
        pr = C.size_trace_prob(cp)
        se = C.stats(hist, ex, r["smooth"])
        ss = C.stats(hist, pr, r["smooth"])
        out["by_q"].setdefault(str(q), []).append(
            {"tried": r["tried"], "smooth": r["smooth"], "bad": r["bad"],
             "hist": r["hist"], "exact": se, "proportional": ss, "seconds": r["seconds"]})
        print("q=%d tried %d smooth %d hist %s (%.0fs)"
              % (q, r["tried"], r["smooth"], r["hist"], r["seconds"]))
        print("   EXACT tv %.4f chi2 %.1f p_tv %.4f p_chi2 %.4f | PROP tv %.4f p_tv %.4f"
              % (se["tv"], se["chi2"], se["p_tv"], se["p_chi2"], ss["tv"], ss["p_tv"]))
    with open(os.path.join(HERE, "output", "census_trace_big2.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
