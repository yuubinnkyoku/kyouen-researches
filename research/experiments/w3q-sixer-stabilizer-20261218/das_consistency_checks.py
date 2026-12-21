"""Two further consistency checks of the Das exact formula.

1. Smooth-form fraction.  The formula implies
      #smooth forms = sum_C |C| P_C(q) * |GL4| ... = |GL4(F_q)| * q^4,
   so the probability that a uniformly random cubic form is smooth is
      p_smooth(q) = |GL4(F_q)| * q^4 / q^20,
   with |GL4(F_q)| = (q^4-1)(q^4-q)(q^4-q^2)(q^4-q^3).
   Compare with the smooth fractions observed in the censuses (binomial z).

2. q=3 trace-level after the second F_3 batch: does the trace residual of batch 1
   (K2911) replicate in batch 2?

Writes output/das_consistency_checks.json.
"""
import json
import math
import os
import random
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))


def gl4(q):
    return (q ** 4 - 1) * (q ** 4 - q) * (q ** 4 - q ** 2) * (q ** 4 - q ** 3)


def smooth_fractions():
    obs = {2: (662, 2200), 3: (674 + 680, 1200 + 1200),
           4: (406 + 425, 600 + 600), 5: (223 + 451, 300 + 600)}
    out = {}
    for q in (2, 3, 4, 5):
        num = gl4(q) * q ** 4
        den = q ** 20
        p = num / den
        o, n = obs[q]
        ph = o / n
        se = math.sqrt(p * (1 - p) / n)
        z = (ph - p) / se
        out[str(q)] = {"obs_smooth": o, "n": n, "obs_frac": round(ph, 4),
                       "pred": round(p, 6), "pred_count": num, "total": den,
                       "z": round(z, 2), "se": round(se, 5)}
    return out


def trace_stats(obs, prob, N, nsim=2000, seed=333):
    ks = sorted(set(prob) | set(obs))
    tv = 0.5 * sum(abs(obs.get(k, 0) / N - prob.get(k, 0)) for k in ks)
    chi = sum((obs.get(k, 0) - N * prob.get(k, 0)) ** 2 / (N * prob.get(k, 0))
              for k in ks if prob.get(k, 0) > 0)
    rng = random.Random(seed)
    gt = gc = 0
    for _ in range(nsim):
        cnt = [0] * len(ks)
        for _ in range(N):
            r = rng.random()
            s = 0.0
            for i, k in enumerate(ks):
                s += prob.get(k, 0)
                if r <= s:
                    cnt[i] += 1
                    break
        tt = 0.5 * sum(abs(cnt[i] / N - prob.get(k, 0)) for i, k in enumerate(ks))
        cc = sum((cnt[i] - N * prob.get(k, 0)) ** 2 / (N * prob.get(k, 0))
                 for i, k in enumerate(ks) if prob.get(k, 0) > 0)
        if tt >= tv:
            gt += 1
        if cc >= chi:
            gc += 1
    return {"tv": round(tv, 4), "chi2": round(chi, 1), "p_tv": round(gt / nsim, 3),
            "p_chi2": round(gc / nsim, 3), "df": len(ks) - 1}


def q3_trace():
    d = json.load(open(os.path.join(HERE, "output", "das_exact_prediction.json")))
    cp = d["class_prediction"]
    ex = defaultdict(float)
    sizes = defaultdict(int)
    for v in cp.values():
        a, b, c, dd = v["abcd"]
        P = 3 ** 4 + a * 3 ** 3 + b * 3 ** 2 + c * 3 + dd
        ex[v["trace"]] += v["size"] * P / (51840 * 3 ** 4)
        sizes[v["trace"]] += v["size"]
    ex = dict(ex)
    pr = {k: sizes[k] / 51840 for k in sizes}
    a = json.load(open(os.path.join(HERE, "output", "census_f3.json")))
    b = json.load(open(os.path.join(HERE, "output", "census_f3b.json")))
    ta, tb = defaultdict(int), defaultdict(int)
    for x in a["buckets"]:
        ta[x["t1"]] += x["observed"]
    for x in b["buckets"]:
        tb[x["t1"]] += x["observed"]
    tc = {k: ta.get(k, 0) + tb.get(k, 0) for k in set(ta) | set(tb)}
    out = {
        "batch1": trace_stats(ta, ex, a["smooth"]),
        "batch2": trace_stats(tb, ex, b["smooth"]),
        "combined": trace_stats(tc, ex, a["smooth"] + b["smooth"]),
        "combined_prop": trace_stats(tc, pr, a["smooth"] + b["smooth"]),
        "N": a["smooth"] + b["smooth"],
    }
    return out


def main():
    out = {"smooth_fraction": smooth_fractions(), "q3_trace": q3_trace()}
    with open(os.path.join(HERE, "output", "das_consistency_checks.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    for q in "2345":
        s = out["smooth_fraction"][q]
        print("q=%s smooth frac obs %.4f pred %.4f z %+.2f" % (q, s["obs_frac"], s["pred"], s["z"]))
    t = out["q3_trace"]
    print("q3 trace: batch1 p_tv %.3f | batch2 p_tv %.3f | combined p_tv %.3f (prop %.3f)"
          % (t["batch1"]["p_tv"], t["batch2"]["p_tv"], t["combined"]["p_tv"],
             t["combined_prop"]["p_tv"]))


if __name__ == "__main__":
    main()
