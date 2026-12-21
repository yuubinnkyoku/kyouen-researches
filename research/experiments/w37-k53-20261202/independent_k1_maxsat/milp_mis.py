"""MILP (HiGHS via scipy.optimize.milp): max IS on H' with edge rows plus the
48 coset K_7 clique rows.  Reports incumbent (lower bound) and dual bound."""
import argparse, json, time
import numpy as np
from pathlib import Path
from scipy.optimize import milp, LinearConstraint, Bounds
HERE = Path(__file__).resolve().parent


def load(path):
    toks = Path(path).read_text().split()
    n, m = int(toks[0]), int(toks[1])
    vals = list(map(int, toks[2:]))
    return n, [(vals[2 * i], vals[2 * i + 1]) for i in range(m)]


ap = argparse.ArgumentParser()
ap.add_argument("--graph", default=str(HERE / "Hprime_q7.txt"))
ap.add_argument("--time", type=float, default=480.0)
ap.add_argument("--out", default="")
a = ap.parse_args()
n, E = load(a.graph)
t0 = time.time()
rows, lo, hi = [], [], []
for u, v in E:
    r = np.zeros(n); r[u] = 1; r[v] = 1
    rows.append(r); lo.append(-np.inf); hi.append(1.0)
cl = json.loads((HERE / "cliques.json").read_text())["cliques"]
for C in cl:
    r = np.zeros(n); r[C] = 1
    rows.append(r); lo.append(-np.inf); hi.append(1.0)
A = np.vstack(rows)
print(f"rows={A.shape[0]} (edges {len(E)} + clique {len(cl)})", flush=True)
c = -np.ones(n)
res = milp(c=c, constraints=LinearConstraint(A, lo, hi),
           integrality=np.ones(n), bounds=Bounds(0, 1),
           options={"time_limit": a.time, "mip_rel_gap": 0.0, "disp": False,
                    "presolve": True})
dt = time.time() - t0
info = dict(n=n, m=len(E), rows=int(A.shape[0]), time_limit=a.time,
            status=int(res.status), message=str(res.message), wall=round(dt, 2))
if res.x is not None:
    W = [i for i in range(n) if res.x[i] > 0.5]
    Es = {tuple(sorted(e)) for e in E}
    bad = sum(1 for i in range(len(W)) for j in range(i + 1, len(W))
              if tuple(sorted((W[i], W[j]))) in Es)
    info.update(alpha_lb=len(W), witness=sorted(W), witness_edges_inside=bad,
                objective=float(res.fun))
if getattr(res, "mip_dual_bound", None) is not None:
    info["alpha_ub"] = float(-res.mip_dual_bound)
if getattr(res, "mip_node_count", None) is not None:
    info["nodes"] = int(res.mip_node_count)
if getattr(res, "mip_gap", None) is not None:
    info["gap"] = float(res.mip_gap)
print(json.dumps(info))
if a.out:
    Path(a.out).write_text(json.dumps(info, indent=1))
