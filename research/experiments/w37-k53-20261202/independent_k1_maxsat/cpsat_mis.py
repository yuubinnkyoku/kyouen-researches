"""CP-SAT (OR-Tools) exact max independent set on H'."""
import argparse, json, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
from ortools.sat.python import cp_model


def load(path):
    toks = Path(path).read_text().split()
    n, m = int(toks[0]), int(toks[1])
    vals = list(map(int, toks[2:]))
    return n, [(vals[2 * i], vals[2 * i + 1]) for i in range(m)]


ap = argparse.ArgumentParser()
ap.add_argument("--graph", default=str(HERE / "Hprime_q7.txt"))
ap.add_argument("--time", type=float, default=480.0)
ap.add_argument("--workers", type=int, default=4)
ap.add_argument("--target", type=int, default=0, help="stop when this size is found")
ap.add_argument("--out", default="")
a = ap.parse_args()
n, E = load(a.graph)
t0 = time.time()
m = cp_model.CpModel()
x = [m.NewBoolVar(f"x{i}") for i in range(n)]
for u, v in E:
    m.AddBoolOr([x[u].Not(), x[v].Not()])
# clique constraints: the 48 coset K_7 cliques (direction x coset)
try:
    cl = json.loads((HERE / "cliques.json").read_text())
    for C in cl["cliques"]:
        m.AddAtMostOne([x[i] for i in C])
except Exception:
    pass
m.Maximize(sum(x))
s = cp_model.CpSolver()
s.parameters.max_time_in_seconds = a.time
s.parameters.num_workers = a.workers
if a.target:
    s.parameters.stop_after_first_solution = False
st = s.Solve(m)
W = [i for i in range(n) if s.Value(x[i])]
Es = {tuple(sorted(e)) for e in E}
bad = sum(1 for i in range(len(W)) for j in range(i + 1, len(W))
          if tuple(sorted((W[i], W[j]))) in Es)
info = dict(n=n, m=len(E), time_limit=a.time, workers=a.workers,
            status=s.StatusName(st), alpha=len(W), witness=sorted(W),
            witness_edges_inside=bad, objective=s.ObjectiveValue(),
            best_bound=s.BestObjectiveBound(), wall=round(time.time() - t0, 2))
print(json.dumps(info))
if a.out:
    Path(a.out).write_text(json.dumps(info, indent=1))
