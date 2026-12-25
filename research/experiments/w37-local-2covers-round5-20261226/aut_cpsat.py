"""Bounded CP-SAT test for a nonidentity automorphism of an induced
line-collinearity graph.  INFEASIBLE certifies rigidity; FEASIBLE prints a
nontrivial automorphism; UNKNOWN is only a timeout.
"""
import json
import os
import sys
import time

from ortools.sat.python import cp_model

HERE = os.path.dirname(os.path.abspath(__file__))


def solve(name, limit=30.0, workers=4, seed=1):
    rec = json.load(open(os.path.join(HERE, "candidates", name + ".json")))
    S = rec["solution"]
    # Reconstruct adjacency from saved solution using the instance text.
    adj = [[False] * 100 for _ in range(100)]
    with open(os.path.join(HERE, "instance.txt")) as f:
        f.readline()
        linepts = [tuple(map(int, f.readline().split())) for _ in range(400)]
    for i in range(100):
        for j in range(i + 1, 100):
            if set(linepts[S[i]]) & set(linepts[S[j]]):
                adj[i][j] = adj[j][i] = True
    model = cp_model.CpModel()
    x = [[model.NewBoolVar(f"x_{i}_{j}") for j in range(100)] for i in range(100)]
    for i in range(100):
        model.Add(sum(x[i]) == 1)
    for j in range(100):
        model.Add(sum(x[i][j] for i in range(100)) == 1)
    # adjacency preservation by implication for each directed edge i~k
    for i in range(100):
        nbrs = [k for k in range(100) if adj[i][k]]
        for a in range(100):
            # image of all neighbors of i must lie in N(a) when x[i,a]=1
            na = [b for b in range(100) if adj[a][b]]
            # If i maps to a, all 8 neighbor images (each contributes at most 1)
            # must lie in N(a); RHS counts images of N(i) that fall in N(a).
            model.Add(8 * x[i][a] <= sum(x[k][b] for k in nbrs for b in na))
    # require a nonidentity permutation
    model.Add(sum(x[i][i] for i in range(100)) <= 99)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = limit
    solver.parameters.num_search_workers = workers
    solver.parameters.random_seed = seed
    t0 = time.time()
    status = solver.Solve(model)
    elapsed = time.time() - t0
    out = {"candidate": name, "status": solver.StatusName(status),
           "wall_s": round(elapsed, 3), "limit_s": limit,
           "fixed_points": None, "permutation": None}
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        p = [next(j for j in range(100) if solver.Value(x[i][j])) for i in range(100)]
        out["permutation_indices"] = p
        out["fixed_points"] = sum(i == p[i] for i in range(100))
        out["moved_points"] = 100 - out["fixed_points"]
        out["is_nontrivial_automorphism"] = True
    elif status == cp_model.INFEASIBLE:
        out["is_nontrivial_automorphism"] = False
        out["note"] = "INFEASIBLE: graph has trivial automorphism group"
    else:
        out["is_nontrivial_automorphism"] = None
        out["note"] = "bounded timeout; no conclusion"
    return out


if __name__ == "__main__":
    names = sys.argv[1].split(",")
    limit = float(sys.argv[2]) if len(sys.argv) > 2 else 30.0
    workers = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    results = []
    for name in names:
        r = solve(name, limit, workers)
        results.append(r)
        print(json.dumps(r), flush=True)
    suffix = sys.argv[4] if len(sys.argv) > 4 else "aut_cpsat"
    json.dump(results, open(os.path.join(HERE, suffix + ".json"), "w"), indent=1)
