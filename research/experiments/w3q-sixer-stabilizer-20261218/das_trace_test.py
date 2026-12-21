"""Trace-level test of the Das exact formula, including the out-of-sample F_7 sample.

The exact-formula comparison (K2910) used the (t1,t2)-prefix censuses at q=2..5.
Here we test the trace-level (t1 only) distributions, including q=7 (N=506), which
played no role in the comparison.

Exact trace probability:  Pr[t1=t] = sum_{C: trace(C)=t} |C| P_C(q) / (51840 q^4).
Compare with the size-proportional trace probability sum_{C:trace=t} |C| / 51840.

Writes output/das_trace_test.json.
"""
import json
import os
import random
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))


def load_pred():
    d = json.load(open(os.path.join(HERE, "output", "das_exact_prediction.json")))
    cp = d["class_prediction"]
    sizes = defaultdict(int)
    for v in cp.values():
        sizes[v["trace"]] += v["size"]
    return cp, sizes


def exact_trace_prob(cp, q):
    out = defaultdict(float)
    for v in cp.values():
        a, b, c, dd = v["abcd"]
        P = q ** 4 + a * q ** 3 + b * q ** 2 + c * q + dd
        out[v["trace"]] += v["size"] * P / (51840 * q ** 4)
    return dict(out)


def stats(obs, prob, N, nsim=4000, seed=1234):
    ks = sorted(set(prob) | set(obs))
    p = [prob.get(k, 0.0) for k in ks]
    tv = 0.5 * sum(abs(obs.get(k, 0) / N - p[i]) for i, k in enumerate(ks))
    chi = sum((obs.get(k, 0) - N * p[i]) ** 2 / (N * p[i])
              for i, k in enumerate(ks) if p[i] > 0)
    rng = random.Random(seed)
    gt = gc = 0
    for _ in range(nsim):
        cnt = [0] * len(ks)
        for _ in range(N):
            r = rng.random()
            s = 0.0
            for i in range(len(ks)):
                s += p[i]
                if r <= s:
                    cnt[i] += 1
                    break
        tt = 0.5 * sum(abs(cnt[i] / N - p[i]) for i in range(len(ks)))
        cc = sum((cnt[i] - N * p[i]) ** 2 / (N * p[i]) for i in range(len(ks)) if p[i] > 0)
        if tt >= tv:
            gt += 1
        if cc >= chi:
            gc += 1
    return {"tv": round(tv, 4), "chi2": round(chi, 1), "p_tv": round(gt / nsim, 3),
            "p_chi2": round(gc / nsim, 3), "df": len([x for x in p if x > 0]) - 1}


def main():
    cp, sizes = load_pred()
    comp = json.load(open(os.path.join(HERE, "output", "census_compare.json")))["by_q"]
    br = json.load(open(os.path.join(HERE, "output", "bucket_residuals.json")))
    raw = json.load(open(os.path.join(HERE, "output", "census_trace_raw.json")))

    obs = {}
    # q=2,3 from bucket censuses
    for q in ("2", "3"):
        o = defaultdict(int)
        for k, v in comp[q]["per_bucket"].items():
            o[int(k.split(",")[0])] += v[0]
        obs[q] = dict(o)
    # q=4 combined N=831
    o4 = defaultdict(int)
    for k, v in br["f4_combined"]["obs"].items():
        o4[int(k.split(",")[0])] += v
    obs["4"] = dict(o4)
    # q=5: trace census N=595 (fresh), and combined bucket N=674
    obs["5"] = {int(k): v for k, v in raw["5"]["trace"].items()}
    obs["5b_combined"] = None
    # q=7: trace census N=506
    obs["7"] = {int(k): v for k, v in raw["7"]["trace"].items()}

    N = {"2": comp["2"]["N"], "3": comp["3"]["N"], "4": br["f4_combined"]["N"],
         "5": raw["5"]["smooth"], "7": raw["7"]["smooth"]}

    out = {"by_q": {}, "note": "exact formula is out-of-sample at q=7 (and q=5 trace sample)"}
    for q in ("2", "3", "4", "5", "7"):
        pe = exact_trace_prob(cp, int(q))
        pp = {t: sizes[t] / 51840 for t in sizes}
        se = stats(obs[q], pe, N[q])
        sp = stats(obs[q], pp, N[q])
        out["by_q"][q] = {"N": N[q], "exact": se, "proportional": sp}
        print("q=%s N=%d | prop TV %.4f p %.3f | EXACT TV %.4f chi2 %.1f p_tv %.3f p_chi2 %.3f"
              % (q, N[q], sp["tv"], sp["p_tv"], se["tv"], se["chi2"], se["p_tv"], se["p_chi2"]))
    with open(os.path.join(HERE, "output", "das_trace_test.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
