#!/usr/bin/env python3
"""Round40 OR-Tools CP-SAT all-solutions enumeration of anchored-C4 residual completions.

Scratch-only. Input is read from tracked anchor_stats.json; all outputs stay in
scratch/c4-cpsat-round40. The callback independently validates every full cover.
"""
import argparse, json, time
from collections import Counter
from pathlib import Path
from ortools.sat.python import cp_model

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TRACKED = ROOT / "research/experiments/w37-c4-anchor-round37-20261227"

ap = argparse.ArgumentParser()
ap.add_argument("--mode", choices=["solve", "fix", "enum", "block"], default="solve")
ap.add_argument("--tag", default="test")
ap.add_argument("--time", type=float, default=20.0)
ap.add_argument("--workers", type=int, default=1)
ap.add_argument("--hint", choices=["none", "y0"], default="y0")
ap.add_argument("--seed", type=int, default=1)
ap.add_argument("--total", type=int, default=1)
ap.add_argument("--branch", choices=["auto", "fixed", "fixed_low", "fixed_rev"], default="auto")
ap.add_argument("--max_solutions", type=int, default=0)
ap.add_argument("--log-every", type=int, default=1000)
ap.add_argument("--presolve", choices=["auto", "on", "off"], default="auto")
ap.add_argument("--search", default="")
ap.add_argument("--verbose", action="store_true")
ap.add_argument("--lin-level", type=int, default=-1)
ap.add_argument("--probing-level", type=int, default=-1)
ap.add_argument("--sat-presolve", action="store_true")
ap.add_argument("--per-time", type=float, default=0.0)
ap.add_argument("--max-iters", type=int, default=0)
ap.add_argument("--force-multi", action="store_true")
args = ap.parse_args()
t_start = time.time()

st = json.loads((TRACKED / "anchor_stats.json").read_text())
lines = [tuple(int(x) for x in L) for L in st["lines"]]
C4 = [int(x) for x in st["C4"]]
cand = [int(x) for x in st["cand"]]
d = [int(x) for x in st["d"]]
Y0 = int(st["Y0"], 16)
assert len(lines) == 400 and all(len(L) == 8 for L in lines)
assert len(cand) == 372 and len(set(cand)) == 372 and C4 == [0, 7, 329, 16]
assert all(l not in C4 for l in cand)
assert not (set(cand) & set(C4))
assert sum(d) == 768 and Counter(d) == {0: 4, 1: 24, 2: 372}
assert len(st["X0"]) == 96 and sum(l in set(cand) for l in st["X0"]) == 96
assert Y0.bit_count() == 100

# Independent geometry/key verification from the tracked stats.
through = [[] for _ in range(400)]
for l, L in enumerate(lines):
    for p in L:
        through[p].append(l)
anchor_mask = sum(1 << l for l in C4)
inc_anchor = [0] * 400
for l in C4:
    for p in lines[l]:
        inc_anchor[p] += 1
assert [inc_anchor[p] for p in range(400)].count(2) == 4
assert [p for p in range(400) if inc_anchor[p] == 2] == [int(x) for x in st["sat"]]
assert d == [2 - inc_anchor[p] for p in range(400)]
# Every candidate avoids the four saturated points; candidates may cross an
# anchor line at one of its six still-demand-1 points.
sat = [p for p in range(400) if inc_anchor[p] == 2]
assert all(all(inc_anchor[p] != 2 for p in lines[l]) for l in cand)
# Known full cover and residual hint coincide.
Y0_lines = [l for l in range(400) if (Y0 >> l) & 1]
assert Y0 & anchor_mask == anchor_mask
assert [l for l in Y0_lines if l not in C4] == sorted(st["X0"])
loads_y0 = [0] * 400
for l in Y0_lines:
    for p in lines[l]:
        loads_y0[p] += 1
assert loads_y0 == [2] * 400
X0_set = set(st["X0"])
assert len(X0_set) == 96 and all(l in set(cand) for l in X0_set)

# Per-candidate, per-point incidence. A full selected set is anchor lines plus
# selected candidate lines in original line numbering.
bypoint = [[] for _ in range(400)]
for j, l in enumerate(cand):
    for p in lines[l]:
        assert inc_anchor[p] != 2
        bypoint[p].append(j)

model = cp_model.CpModel()
x = [model.NewBoolVar(f"x{j}_L{l}") for j, l in enumerate(cand)]
n_demand_eq = 0
for p in range(400):
    if d[p] > 0:
        assert len(bypoint[p]) >= d[p]
        model.Add(sum(x[j] for j in bypoint[p]) == d[p])
        n_demand_eq += 1
assert n_demand_eq == 396
if args.total:
    # Mathematically redundant: sum_p demand = 8 * sum_j x_j.
    model.Add(sum(x) == 96)

if args.hint == "y0":
    for j, l in enumerate(cand):
        model.AddHint(x[j], 1 if l in X0_set else 0)

if args.mode == "fix":
    for j, l in enumerate(cand):
        model.Add(x[j] == (1 if l in X0_set else 0))

if args.branch in ("fixed", "fixed_low", "fixed_rev"):
    # DecisionStrategy requires a fixed search or is used for fixed search.
    order = list(range(len(x)))
    if args.branch == "fixed_rev":
        order.reverse()
    model.AddDecisionStrategy(
        [x[j] for j in order],
        cp_model.CHOOSE_FIRST,
        cp_model.SELECT_MIN_VALUE if args.branch == "fixed_low" else cp_model.SELECT_MAX_VALUE,
    )

solver = cp_model.CpSolver()
p = solver.parameters
p.max_time_in_seconds = args.time
p.num_search_workers = args.workers
p.random_seed = args.seed
p.log_search_progress = bool(args.verbose)
p.log_to_stdout = bool(args.verbose)
if args.presolve == "on":
    p.cp_model_presolve = True
elif args.presolve == "off":
    p.cp_model_presolve = False
if args.search:
    setattr(p, "search_branching", getattr(cp_model, args.search))
if args.lin_level >= 0:
    p.linearization_level = args.lin_level
if args.probing_level >= 0:
    p.cp_model_probing_level = args.probing_level
if args.sat_presolve:
    p.cp_model_use_sat_presolve = True
if args.mode == "enum":
    p.enumerate_all_solutions = True
    if args.workers != 1 and not args.force_multi:
        raise SystemExit("CP-SAT enumerate_all_solutions requires num_search_workers=1")
    # Keep the encoding deterministic and do not add symmetry breaking: every
    # numbered candidate model must be emitted exactly once.
    p.symmetry_level = 0

out_path = HERE / f"{args.mode}_{args.tag}.tsv"
json_path = HERE / f"{args.mode}_{args.tag}.summary.json"
sols = []
unique = set()
invalid = 0
times = []
first_hex = None
progress = []


def validate_selection(vals):
    """Independent full-cover validation. Return canonical 100-bit hex or None."""
    sel_lines = list(C4)
    nsel = 0
    for j, l in enumerate(cand):
        if vals[j]:
            nsel += 1
            sel_lines.append(l)
    if nsel != 96 or len(sel_lines) != 100 or len(set(sel_lines)) != 100:
        return None
    loads = [0] * 400
    for l in sel_lines:
        for q in lines[l]:
            loads[q] += 1
    if loads != [2] * 400:
        return None
    m = 0
    for l in sel_lines:
        m |= 1 << l
    if m.bit_count() != 100 or m & anchor_mask != anchor_mask:
        return None
    return m


if args.mode == "enum":
    fh = open(out_path, "w", encoding="ascii", buffering=1)

    class CB(cp_model.CpSolverSolutionCallback):
        def __init__(self):
            super().__init__()
            self.n = 0
            self.solved_t = time.time()
            self.last_log_t = self.solved_t

        def on_solution_callback(self):
            vals = [self.Value(v) for v in x]
            m = validate_selection(vals)
            if m is None:
                self.n += 1
                # Save any invalid event rather than silently ignoring it.
                (HERE / f"{args.mode}_{args.tag}_INVALID_{self.n}.txt").write_text(
                    " ".join(str(j) for j, v in enumerate(vals) if v) + "\n"
                )
                print("INVALID_MODEL", self.n, flush=True)
                return
            self.n += 1
            h = f"{m:0100x}"
            elapsed = time.time() - t_start
            sols.append(h)
            unique.add(h)
            times.append(elapsed)
            fh.write(f"{self.n}\t{elapsed:.6f}\t{h}\n")
            if self.n <= 5:
                print("SOL", self.n, h[:24], "elapsed", round(elapsed, 4), flush=True)
            if self.n % args.log_every == 0 or time.time() - self.last_log_t >= 5.0:
                self.last_log_t = time.time()
                info = dict(n=self.n, unique=len(unique), elapsed_s=round(elapsed, 3),
                            branches=self.NumBranches(), conflicts=self.NumConflicts())
                progress.append(info)
                print("PROGRESS", json.dumps(info), flush=True)
            if args.max_solutions and self.n >= args.max_solutions:
                self.StopSearch()

    cb = CB()
    t1 = time.time()
    status = solver.Solve(model, cb)
    elapsed_solve = time.time() - t1
    try:
        fh.close()
    except Exception:
        pass
    emitted = cb.n
elif args.mode == "block":
    fh = open(out_path, "w", encoding="ascii", buffering=1)
    iterations = []
    it = 0
    stalled = 0
    while True:
        remain = args.time - (time.time() - t_start)
        if remain <= 0.05:
            break
        if args.max_iters and it >= args.max_iters:
            break
        p.max_time_in_seconds = min(args.per_time, remain) if args.per_time > 0 else remain
        p.random_seed = args.seed + it
        t1 = time.time()
        status = solver.Solve(model)
        dt = time.time() - t1
        sname_it = solver.StatusName(status)
        it += 1
        if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            vals = [solver.Value(v) for v in x]
            m = validate_selection(vals)
            info = dict(it=it, status=sname_it, dt_s=round(dt, 3),
                        branches=int(solver.NumBranches()), conflicts=int(solver.NumConflicts()))
            if m is None:
                invalid += 1
                info["invalid"] = True
                print("INVALID_MODEL", info, flush=True)
            else:
                h = f"{m:0100x}"
                sols.append(h)
                unique.add(h)
                elapsed = time.time() - t_start
                fh.write(f"{len(sols)}\t{elapsed:.6f}\t{h}\n")
                info.update(n=len(sols), unique=len(unique), elapsed_s=round(elapsed, 3), hex_prefix=h[:16])
                # Block exactly this selected set: at least one of its selected
                # candidates must be removed. (All solutions have size 96.)
                model.Add(sum(x[j] for j, v in enumerate(vals) if v) <= sum(vals) - 1)
                model.ClearHints()
                stalled = 0
            iterations.append(info)
            print("ITER", json.dumps(info), flush=True)
        else:
            info = dict(it=it, status=sname_it, dt_s=round(dt, 3),
                        branches=int(solver.NumBranches()), conflicts=int(solver.NumConflicts()))
            iterations.append(info)
            print("ITER_NO_MODEL", json.dumps(info), flush=True)
            stalled += 1
            if args.per_time <= 0 or args.max_iters and it >= args.max_iters:
                break
    fh.close()
    status = cp_model.UNKNOWN if it else status
    emitted = len(sols)
    # Preserve last iteration status for the summary via an explicit override.
    last_status_name = iterations[-1]["status"] if iterations else "UNKNOWN"
    elapsed_solve = sum(x["dt_s"] for x in iterations)
else:
    t1 = time.time()
    status = solver.Solve(model)
    elapsed_solve = time.time() - t1
    emitted = 0
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        vals = [solver.Value(v) for v in x]
        m = validate_selection(vals)
        if m is None:
            invalid += 1
            print("INVALID_MODEL single", flush=True)
        else:
            h = f"{m:0100x}"
            sols.append(h)
            unique.add(h)
            first_hex = h
            out_path.write_text(f"1\t{time.time()-t_start:.6f}\t{h}\n")
            emitted = 1
            if h == f"{Y0:0100x}":
                print("MODEL_EQUALS_Y0", flush=True)
            else:
                print("MODEL_DIFFERS_FROM_Y0", h[:24], flush=True)

sname = solver.StatusName(status) if args.mode != "block" else last_status_name
res = dict(
    mode=args.mode, tag=args.tag, anchor=C4, num_candidates=len(cand),
    num_point_equalties=n_demand_eq, total_constraint=bool(args.total),
    hint=args.hint, branch=args.branch, workers=p.num_search_workers,
    seed=args.seed, time_limit=args.time, presolve=args.presolve,
    search=args.search, status=sname,
    elapsed_solve_s=round(elapsed_solve, 3), wall_s=round(time.time() - t_start, 3),
    emitted=emitted, valid=len(sols), unique=len(unique), invalid=invalid,
    iterations=iterations if args.mode == "block" else None,
    expected_known=37296, matches_expected=(len(unique) == 37296),
    complete=bool(args.mode == "enum" and sname == "OPTIMAL"),
    exceeds_known=bool(len(unique) > 37296), model_equals_y0=(first_hex == f"{Y0:0100x}"),
    num_branches=int(solver.NumBranches()), num_conflicts=int(solver.NumConflicts()),
    rate_valid_per_s=round(len(sols) / elapsed_solve, 3) if elapsed_solve > 0 else None,
    max_solutions=args.max_solutions, progress_tail=progress[-12:],
    out=out_path.name if out_path.exists() else None,
)
json_path.write_text(json.dumps(res, indent=1) + "\n")
print("RESULT", json.dumps(res), flush=True)
