"""Trace-level (t_1 only) census over F_11 and F_13: a larger-q out-of-sample test.

Sampled forms at q=11 (300) and q=13 (200), smoothness by exact_smooth, t_1 from #X(F_q)
(1464 points for q=11, 2380 for q=13).  Compare with the exact prediction from the Das table
and with size-proportional.

Writes output/census_trace_big.json.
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
import das_exact_prediction as D  # noqa: E402
import smooth_on_surface  # noqa: E402


def count(q, f):
    F = census.field(q)
    return cubic.count_points(F, {e: F.mul(F.one, c % q) for e, c in f.items()})


def run(q, samples, seed):
    rng = random.Random(seed)
    tried = smooth = 0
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
        n = count(q, f)
        t1 = (n - 1 - q * q) // q
        hist[t1] += 1
    return {"tried": tried, "smooth": smooth,
            "hist": {str(k): v for k, v in sorted(hist.items())},
            "seconds": round(time.time() - t0, 1)}


def exact_trace_prob(q, cp):
    out = defaultdict(float)
    for v in cp.values():
        a, b, c, d = v["abcd"]
        P = q ** 4 + a * q ** 3 + b * q ** 2 + c * q + d
        out[v["trace"]] += v["size"] * P / (51840 * q ** 4)
    return dict(out)


def size_trace_prob(cp):
    out = defaultdict(int)
    for v in cp.values():
        out[v["trace"]] += v["size"]
    tot = sum(out.values())
    return {k: v / tot for k, v in out.items()}


def stats(obs, prob, N, nsim=3000, seed=91):
    ks = sorted(set(prob) | set(obs))
    tv = 0.5 * sum(abs(obs.get(k, 0) / N - prob.get(k, 0.0)) for k in ks)
    chi = sum((obs.get(k, 0) - N * prob.get(k, 0.0)) ** 2 / (N * prob.get(k, 0.0))
              for k in ks if prob.get(k, 0.0) > 0)
    rng = random.Random(seed)
    gt = gc = 0
    for _ in range(nsim):
        cnt = [0] * len(ks)
        for _ in range(N):
            r = rng.random()
            s = 0.0
            for i, k in enumerate(ks):
                s += prob.get(k, 0.0)
                if r <= s:
                    cnt[i] += 1
                    break
        tt = 0.5 * sum(abs(cnt[i] / N - prob.get(k, 0.0)) for i, k in enumerate(ks))
        cc = sum((cnt[i] - N * prob.get(k, 0.0)) ** 2 / (N * prob.get(k, 0.0))
                 for i, k in enumerate(ks) if prob.get(k, 0.0) > 0)
        if tt >= tv:
            gt += 1
        if cc >= chi:
            gc += 1
    return {"tv": round(tv, 4), "chi2": round(chi, 1), "p_tv": round(gt / nsim, 4),
            "p_chi2": round(gc / nsim, 4), "df": len(ks) - 1}


def main():
    cp = json.load(open(os.path.join(HERE, "output", "das_exact_prediction.json")))["class_prediction"]
    out = {"by_q": {}}
    for q, samples, seed in ((11, 300, 1111), (13, 200, 1313)):
        r = run(q, samples, seed)
        hist = {int(k): v for k, v in r["hist"].items()}
        se = stats(hist, exact_trace_prob(q, cp), r["smooth"])
        ss = stats(hist, size_trace_prob(cp), r["smooth"])
        out["by_q"][str(q)] = {"tried": r["tried"], "smooth": r["smooth"],
                              "hist": r["hist"], "exact": se, "proportional": ss,
                              "seconds": r["seconds"]}
        print("q=%d tried %d smooth %d hist %s (%.0fs)"
              % (q, r["tried"], r["smooth"], r["hist"], r["seconds"]))
        print("   EXACT tv %.4f chi2 %.1f p_tv %.4f p_chi2 %.4f | PROP tv %.4f p_tv %.4f"
              % (se["tv"], se["chi2"], se["p_tv"], se["p_chi2"], ss["tv"], ss["p_tv"]))
    with open(os.path.join(HERE, "output", "census_trace_big.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
