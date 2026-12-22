"""q=11: do the three smoothness engines agree?  And a fresh trace sample.

The q=11 trace census showed a mild tension (K2918/K2919).  One candidate cause would be a
smoothness-judgement bias at p=11.  Here we compare the three exact engines (buchberger,
grevlex, linear) on 300 random F_11 forms, and use the buchberger-smooth ones for another
independent trace sample (t1 from #X(F_11)=1464 points).

Writes output/q11_engine_agreement.json.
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
import exact_smooth as E  # noqa: E402
import census_trace_big as C  # noqa: E402

Q = 11


def cnt(f):
    F = census.field(Q)
    return cubic.count_points(F, {e: F.mul(F.one, c % Q) for e, c in f.items()})


def main(samples=300, seed=12221):
    rng = random.Random(seed)
    t0 = time.time()
    tried = 0
    disagree = []
    verdicts = defaultdict(int)
    hist = defaultdict(int)
    smooth = 0
    for _ in range(samples):
        cs = [rng.randrange(Q) for _ in census.MONO]
        if not any(cs):
            continue
        tried += 1
        f = {tuple(e): c for e, c in zip(census.MONO, cs) if c}
        v = {eng: E.is_smooth(f, Q, engine=eng) for eng in ("buchberger", "grevlex", "linear")}
        verdicts[tuple(v[eng] for eng in ("buchberger", "grevlex", "linear"))] += 1
        if len(set(v.values())) != 1:
            disagree.append(cs)
        if v["buchberger"]:
            smooth += 1
            n = cnt(f)
            t1 = (n - 1 - Q * Q) // Q
            hist[t1] += 1
    cp = json.load(open(os.path.join(HERE, "output", "das_exact_prediction.json")))["class_prediction"]
    ex = C.exact_trace_prob(Q, cp)
    pr = C.size_trace_prob(cp)
    se = C.stats(dict(hist), ex, smooth)
    ss = C.stats(dict(hist), pr, smooth)
    out = {"samples": samples, "seed": seed, "tried": tried, "smooth": smooth,
           "verdict_patterns": {"".join("T" if x else "F" for x in k): v
                               for k, v in verdicts.items()},
           "disagreements": len(disagree),
           "hist": {str(k): v for k, v in sorted(hist.items())},
           "exact": se, "proportional": ss,
           "seconds": round(time.time() - t0, 1)}
    with open(os.path.join(HERE, "output", "q11_engine_agreement.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print(json.dumps(out))


if __name__ == "__main__":
    main()
