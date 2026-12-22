"""Joint (t1, #F5-rational lines) census at q=5 — extends K2916/K2938 (q=2,3,4) to q=5.

120 random F_5 forms; t1 via fast_count(5) (#X(F5)=26+5*t1); #lines via
fast_lines.count_lines_fast(5, f) (806 lines in PG(3,5)).
Exact joint prediction from the class table:
  Pr[t1=t, #lines=w] = sum_{C: trace=t, #1cycles=w} |C| P_C(5) / (51840 * 5^4).

Note: the identity class has P(5)=0 (no six points in general position over F5) so the
(7,27) cell has zero probability at q=5.

Writes output/joint_lines_trace_q5.json.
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
import census_f3  # noqa: E402
import das_exact_prediction as D  # noqa: E402
import fast_count  # noqa: E402
import fast_lines  # noqa: E402
import smooth_on_surface  # noqa: E402


def predicted(matched, tab):
    ex = defaultdict(float)
    sp = defaultdict(float)
    for bk, mem in tab.items():
        for m in mem:
            key = (m["order"], tuple(m["cycle_type"]), m["trace"])
            inf = matched[key]
            a, b, c, d = inf["abcd"]
            P = 5 ** 4 + a * 5 ** 3 + b * 5 ** 2 + c * 5 + d
            w = m["cycle_type"].count(1)
            ex[(m["trace"], w)] += inf["size"] * P / (51840 * 625)
            sp[(m["trace"], w)] += inf["size"] / 51840
    return dict(ex), dict(sp)


def stats(obs, prob, N, nsim=4000, seed=83):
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
    return {"tv": round(tv, 4), "chi2": round(chi, 1), "p_tv": round(gt / nsim, 4),
            "p_chi2": round(gc / nsim, 4), "df": len([x for x in p if x > 0]) - 1}


def main(samples=120, seed=77777):
    rng = random.Random(seed)
    t0 = time.time()
    tried = smooth = 0
    hist = defaultdict(int)
    for _ in range(samples):
        cs = [rng.randrange(5) for _ in census.MONO]
        if not any(cs):
            continue
        tried += 1
        f = {tuple(e): c for e, c in zip(census.MONO, cs) if c}
        if not smooth_on_surface.is_smooth_on_surface(f, 5):
            continue
        smooth += 1
        n5 = fast_count.count_points_fast(5, f)
        t1 = (n5 - 26) // 5
        w = fast_lines.count_lines_fast(5, f)   # #F5-lines = #Fix(g) = #1-cycles
        hist[(t1, w)] += 1
    rows = D.parse_table()
    matched, _ = D.match(rows)
    tab = census_f3.class_prefix_table()
    ex, sp = predicted(matched, tab)
    se = stats(dict(hist), ex, smooth)
    ss = stats(dict(hist), sp, smooth)
    out = {"samples": samples, "seed": seed, "tried": tried, "smooth": smooth,
           "hist": {"%d,%d" % k: v for k, v in sorted(hist.items())},
           "exact": se, "proportional": ss, "seconds": round(time.time() - t0, 1)}
    with open(os.path.join(HERE, "output", "joint_lines_trace_q5.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print("smooth", smooth, "cells", len(hist))
    print("EXACT", se)
    print("PROP", ss)


if __name__ == "__main__":
    main()
