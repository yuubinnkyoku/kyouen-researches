"""Independent post-hoc report on a saved state: full 820-line count distribution."""
import json, sys, os
import numpy as np
import w39

pts, lines = w39.load_or_build()
pl = w39.verify_geometry(pts, lines)

for f in sys.argv[1:]:
    d = json.load(open(f))
    m = d["m"]
    P = d.get("points") or d.get("state")
    s = set(int(x) for x in P)
    cnt = np.array([sum(1 for q in lines[li] if int(q) in s) for li in range(len(lines))])
    dev = cnt - m
    E1 = int(np.abs(dev).sum())
    E2 = int((dev.astype(np.int64) ** 2).sum())
    hist = {int(k): int(v) for k, v in zip(*np.unique(cnt, return_counts=True))}
    print(f"{os.path.basename(f):24s} m={m} |O|={len(s)} (need {82*m})  "
          f"E1={E1} E2={E2}  #bad_lines={int((dev!=0).sum())}/820  counts_hist={hist}")
    print(f"{'':24s} search-reported best_E={d.get('best_E')}  secs={d.get('seconds',0):.0f}  iters={d.get('iters')}")
