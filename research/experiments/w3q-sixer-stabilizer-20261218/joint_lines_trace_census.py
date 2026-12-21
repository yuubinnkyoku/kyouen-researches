"""Joint census of (t_1, #F_q-rational lines) on random smooth cubic surfaces.

Both marginals were tested separately (K2902/K2910 traces; K2914 line counts).  Here we
record them together and compare the joint distribution with the exact prediction

    Pr[t_1=t, #lines=w] = sum_{C: trace(C)=t, #1cycles(C)=w} |C| P_C(q)/(51840 q^4).

Needs both a point count and a line count per smooth surface; cheap for q=2,3.

Writes output/joint_lines_trace.json.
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
import lines_on_surface as L  # noqa: E402
import smooth_on_surface  # noqa: E402


def count_pts(q, f):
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
        n = count_pts(q, f)
        t1 = (n - 1 - q * q) // q
        w = L.count_lines(f, q)
        hist[(t1, w)] += 1
    return {"tried": tried, "smooth": smooth,
            "hist": {("%d,%d" % k): v for k, v in sorted(hist.items())},
            "seconds": round(time.time() - t0, 1)}


def predicted(q, matched):
    ex = defaultdict(float)
    sp = defaultdict(float)
    for key, inf in matched.items():
        w = sum(1 for x in key[1] if x == 1)
        t = key[2]
        a, b, c, d = inf["abcd"]
        P = q ** 4 + a * q ** 3 + b * q ** 2 + c * q + d
        ex[(t, w)] += inf["size"] * P / (51840 * q ** 4)
        sp[(t, w)] += inf["size"] / 51840
    return dict(ex), dict(sp)


def stats(obs, prob, N, nsim=3000, seed=41):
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


def main():
    rows = D.parse_table()
    matched, _ = D.match(rows)
    out = {"by_q": {}}
    for q, samples, seed in ((2, 2000, 20261222), (3, 1000, 20261222)):
        r = run(q, samples, seed)
        hist = {}
        for k, v in r["hist"].items():
            a, b = k.split(",")
            hist[(int(a), int(b))] = v
        ex, sp = predicted(q, matched)
        se = stats(hist, ex, r["smooth"])
        ss = stats(hist, sp, r["smooth"])
        out["by_q"][str(q)] = {"tried": r["tried"], "smooth": r["smooth"],
                              "hist": r["hist"], "exact": se, "proportional": ss}
        print("q=%d tried %d smooth %d (%d cells observed; (%.0fs))"
              % (q, r["tried"], r["smooth"], len(hist), r["seconds"]))
        print("   EXACT tv %.4f chi2 %.1f p_tv %.4f p_chi2 %.4f | PROP tv %.4f p_tv %.4f"
              % (se["tv"], se["chi2"], se["p_tv"], se["p_chi2"], ss["tv"], ss["p_tv"]))
    with open(os.path.join(HERE, "output", "joint_lines_trace.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
