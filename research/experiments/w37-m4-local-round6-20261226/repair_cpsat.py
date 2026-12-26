"""CP-SAT minimum-Hamming-distance exact m=4 cover repair / nearest-solution probe.

Given a 200-line target state S0 (near-m4, or an exact known cover), solve
    x in {0,1}^400,  sum_{lines through p} x_l = 4 for all 400 points,
    minimize Hamming distance d_H(x, 1_{S0}).
For an exact target, optionally add a no-good cut excluding S0 itself, asking
for the nearest OTHER exact cover.  Uses OR-Tools CP-SAT; writes only under
scratch/m4-local-round6.
"""
import argparse
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import catalog  # noqa: E402


def read_lines_file(path):
    L = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            # support comma separated or one int per line
            for tok in line.replace(",", " ").split():
                if tok == "lines=":
                    break
                L.append(int(tok))
            if len(L) >= 200:
                break
    return L[:200]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", required=True, help="seed file with 200 line indices")
    ap.add_argument("--seconds", type=float, default=60.0)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--exclude", type=int, default=0)
    ap.add_argument("--tag", default="run")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--maxdist", type=int, default=-1)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    from ortools.sat.python import cp_model

    lines, through = catalog.load_geometry()
    T = read_lines_file(args.target)
    assert len(T) == 200 and len(set(T)) == 200, (len(T), len(set(T)))
    Tmask = sum(1 << v for v in T)
    ld0 = catalog.mask_loads(Tmask, lines)
    I0 = sum(x * (x - 1) // 2 for x in ld0)
    t0 = time.time()
    model = cp_model.CpModel()
    x = [model.NewBoolVar(f"x{i}") for i in range(400)]
    for p in range(400):
        model.Add(sum(x[v] for v in through[p]) == 4)
    model.Add(sum(x) == 200)
    mismatch = []
    for i in range(400):
        if i in set(T):
            mismatch.append(x[i].Not())
        else:
            mismatch.append(x[i])
    dist = sum(mismatch)
    if args.exclude:
        # Hamming distance >= 2 for same-weight binary vectors is enforced by
        # sum_{i in T} x_i <= 199  (since sum x = 200).
        model.Add(sum(x[i] for i in T) <= 199)
    if args.maxdist >= 0:
        model.Add(dist <= args.maxdist)
    model.Minimize(dist)
    # hints: prefer target values
    for i in range(400):
        model.AddHint(x[i], 1 if (Tmask >> i) & 1 else 0)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = args.seconds
    solver.parameters.num_search_workers = args.workers
    solver.parameters.random_seed = args.seed
    # keep searching for improving solutions after first feasible
    status = solver.Solve(model)
    st = solver.StatusName(status)
    wall = time.time() - t0
    rec = {
        "tag": args.tag, "target": args.target, "target_I": I0,
        "target_load_hist": {str(k): ld0.count(k) for k in sorted(set(ld0))},
        "exclude_target": bool(args.exclude), "maxdist": args.maxdist,
        "status": st, "wall_s": wall, "workers": args.workers,
        "seconds_limit": args.seconds, "objective": None, "best_bound": None,
        "lines": None, "mask": None,
    }
    try:
        rec["objective"] = solver.ObjectiveValue()
        rec["best_bound"] = solver.BestObjectiveBound()
        rec["conflicts"] = solver.NumConflicts()
        rec["branches"] = solver.NumBranches()
    except Exception as e:
        rec["stat_error"] = str(e)
    # use response directly to avoid exceptions if no solution
    try:
        if status in (cp_model.OPTIMAL, cp_model.FEASIBLE) or solver.NumSolutions() > 0:
            L = [i for i in range(400) if solver.Value(x[i]) == 1]
            m = sum(1 << v for v in L)
            if len(L) == 200:
                ld = catalog.mask_loads(m, lines)
                ok = all(v == 4 for v in ld)
                rec["lines"] = L
                rec["mask"] = f"{m:0100x}"
                rec["load_hist_verify"] = {str(k): ld.count(k) for k in sorted(set(ld))}
                rec["valid_m4_verify"] = ok
                rec["I_verify"] = sum(v * (v - 1) // 2 for v in ld)
                rec["hamming_to_target"] = len(set(L) ^ set(T))
                rec["kept_from_target"] = len(set(L) & set(T))
                print("SOLUTION FOUND", args.tag, "status", st, "obj", rec["objective"],
                      "bound", rec["best_bound"], "wall", round(wall, 2), "valid", ok,
                      "kept", rec["kept_from_target"], "I", rec["I_verify"], flush=True)
            else:
                print("solution with unexpected weight", len(L))
    except Exception as e:
        rec["extract_error"] = str(e)
    print("RESULT", args.tag, "status", st, "target_I", I0, "obj", rec["objective"],
          "bound", rec["best_bound"], "wall", round(wall, 2), "conflicts", rec.get("conflicts"),
          "branches", rec.get("branches"), flush=True)
    out = args.out or os.path.join(HERE, f"cpsat_repair_{args.tag}.json")
    with open(out, "w") as f:
        json.dump(rec, f, indent=1)


if __name__ == "__main__":
    main()
