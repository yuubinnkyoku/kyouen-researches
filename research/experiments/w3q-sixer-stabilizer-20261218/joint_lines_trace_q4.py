"""Joint (t1, #F4-rational lines) census at q=4 — extends K2916 (q=2,3) to q=4.

Fast: gf4_smooth (0.01 s) + fast_count(4) for t1 + fast_lines.count_lines_fast(4) for #lines
(357 lines; 4-point probe).  Exact prediction:
  Pr[t1=t, #lines=w] = sum_{C: trace(C)=t, #1cycles(C)=w} |C| P_C(4) / (51840 * 4^4).

Also validates fast_lines against lines_on_surface.count_lines at q=4 on the first forms.

Writes output/joint_lines_trace_q4.json.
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
import gf4_smooth  # noqa: E402
import lines_on_surface as L  # noqa: E402


def predicted(matched, tab):
    ex = defaultdict(float)
    sp = defaultdict(float)
    for bk, mem in tab.items():
        for m in mem:
            key = (m["order"], tuple(m["cycle_type"]), m["trace"])
            inf = matched[key]
            a, b, c, d = inf["abcd"]
            P = 4 ** 4 + a * 4 ** 3 + b * 4 ** 2 + c * 4 + d
            w = m["cycle_type"].count(1)
            ex[(m["trace"], w)] += inf["size"] * P / (51840 * 256)
            sp[(m["trace"], w)] += inf["size"] / 51840
    return dict(ex), dict(sp)


def stats(obs, prob, N, nsim=4000, seed=71):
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


def main(samples=800, seed=99999):
    rng = random.Random(seed)
    t0 = time.time()
    tried = smooth = 0
    hist = defaultdict(int)
    agree = 0
    disagree = 0
    checked = 0
    for _ in range(samples):
        cs = [rng.randrange(4) for _ in census.MONO]
        if not any(cs):
            continue
        tried += 1
        f = {tuple(e): c for e, c in zip(census.MONO, cs) if c}
        if not gf4_smooth.is_smooth(f):
            continue
        smooth += 1
        n4 = fast_count.count_points_fast(4, f)
        t1 = (n4 - 17) // 4
        w = fast_lines.count_lines_fast(4, f)
        if checked < 10:
            wslow = L.count_lines(f, 4)
            checked += 1
            if wslow == w:
                agree += 1
            else:
                disagree += 1
        hist[(t1, w)] += 1
    rows = D.parse_table()
    matched, _ = D.match(rows)
    tab = census_f3.class_prefix_table()
    ex, sp = predicted(matched, tab)
    se = stats(dict(hist), ex, smooth)
    ss = stats(dict(hist), sp, smooth)
    out = {"samples": samples, "seed": seed, "tried": tried, "smooth": smooth,
           "hist": {"%d,%d" % k: v for k, v in sorted(hist.items())},
           "fast_lines_agreement_q4": {"checked": checked, "agree": agree,
                                        "disagree": disagree},
           "exact": se, "proportional": ss,
           "seconds": round(time.time() - t0, 1)}
    with open(os.path.join(HERE, "output", "joint_lines_trace_q4.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print("smooth", smooth, "cells", len(hist), "agree", agree, "/", checked)
    print("EXACT", se)
    print("PROP", ss)


if __name__ == "__main__":
    main()
