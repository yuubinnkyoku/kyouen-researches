"""MaxSAT (RC2, core-guided OLL) on the same instance: soft x_v weight 1,
hard edge clauses.  Optimum = alpha(H').  Cross-check of sat_mis.py."""
import argparse, json, threading, time
from pathlib import Path
HERE = Path(__file__).resolve().parent

from pysat.formula import WCNF
from pysat.examples.rc2 import RC2


def load(path):
    toks = Path(path).read_text().split()
    n, m = int(toks[0]), int(toks[1])
    vals = list(map(int, toks[2:]))
    return n, [(vals[2 * i], vals[2 * i + 1]) for i in range(m)]


ap = argparse.ArgumentParser()
ap.add_argument("--graph", default=str(HERE / "Hprime_q7.txt"))
ap.add_argument("--solver", default="cadical195")
ap.add_argument("--time", type=float, default=480.0)
ap.add_argument("--out", default="")
a = ap.parse_args()
n, E = load(a.graph)
t0 = time.time()
wcnf = WCNF()
for u, v in E:
    wcnf.append([-u - 1, -v - 1])
for i in range(n):
    wcnf.append([i + 1], weight=1)
info = dict(n=n, m=len(E), solver=a.solver, time_limit=a.time,
            hard=len(wcnf.hard), soft=len(wcnf.soft))
res = {"res": "TIMEOUT"}
try:
    with RC2(wcnf, solver=a.solver, adapt=True, exhaust=True, incr=False) as rc2:
        def stop():
            rc2.oracle.interrupt()
        timer = threading.Timer(a.time, stop)
        timer.start()
        try:
            model, cost = rc2.compute()
        finally:
            timer.cancel()
    W = None
    if model:
        pos = set(model)
        W = [i for i in range(n) if i + 1 in pos]
    if W is not None:
        Es = {tuple(sorted(e)) for e in E}
        bad = sum(1 for i in range(len(W)) for j in range(i + 1, len(W))
                  if tuple(sorted((W[i], W[j]))) in Es)
        res = {"res": "OPTIMUM", "cost": cost, "alpha": len(W),
               "witness": sorted(W), "witness_edges_inside": bad}
    else:
        res = {"res": "TIMEOUT"}
except Exception as ex:  # noqa
    res = {"res": "ERROR", "error": repr(ex)}
info.update(res)
info["solve_s"] = round(time.time() - t0, 2)
print(json.dumps(info))
if a.out:
    Path(a.out).write_text(json.dumps(info, indent=1))
