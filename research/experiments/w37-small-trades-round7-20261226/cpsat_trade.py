"""CP-SAT search for line-point incidence trades t = +1_A - 1_R in W(3,7).

Theorem used (proved in README): every trade has both sides partial spreads,
so the complete free model constrains each point load on each side to <=1 and
the two sides to be equal. Anchored model additionally fixes R subset C and
A subset C^c for a chosen m=4 cover C, with symmetry breaking by the cyclic
invariance group of C.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import geom  # noqa: E402

from ortools.sat.python import cp_model  # noqa: E402


def build_anchored(a, mask, group, symmetry_break=True, hint=None, partial_spread=True):
    _, lines, through, _ = geom.geometry()
    inside = set(geom.mask_to_lines(mask))
    outside = [l for l in range(400) if l not in inside]
    model = cp_model.CpModel()
    r = {l: model.NewBoolVar(f"r_{l}") for l in sorted(inside)}
    av = {l: model.NewBoolVar(f"a_{l}") for l in outside}
    for p in range(400):
        rt = [r[l] for l in through[p] if l in inside]
        at = [av[l] for l in through[p] if l not in inside]
        assert len(rt) == 4 and len(at) == 4
        rs = sum(rt)
        as_ = sum(at)
        model.Add(rs == as_)
        if partial_spread:
            model.Add(rs <= 1)
            model.Add(as_ <= 1)
    model.Add(sum(r.values()) == a)
    model.Add(sum(av.values()) == a)
    if symmetry_break and group is not None and a > 0:
        reps = geom.group_orbit_reps_on_mask(mask, group)
        # A nonempty R can be mapped by <rep> so that it contains an orbit rep.
        model.Add(sum(r[x] for x in reps) >= 1)
    if hint:
        # optional hint: dict R and A lists
        R = set(hint.get("R", []))
        A = set(hint.get("A", []))
        for l, v in r.items():
            model.AddHint(v, 1 if l in R else 0)
        for l, v in av.items():
            model.AddHint(v, 1 if l in A else 0)
    return model, r, av, inside, outside


def build_free(a, hint=None, partial_spread=True):
    _, lines, through, _ = geom.geometry()
    model = cp_model.CpModel()
    x = [model.NewBoolVar(f"x_{l}") for l in range(400)]
    y = [model.NewBoolVar(f"y_{l}") for l in range(400)]
    for l in range(400):
        model.Add(x[l] + y[l] <= 1)
    for p in range(400):
        xs = sum(x[l] for l in through[p])
        ys = sum(y[l] for l in through[p])
        if partial_spread:
            model.Add(xs <= 1)
            model.Add(ys <= 1)
        model.Add(xs == ys)
    if a is None:
        # minimize the trade size; sum(x)==sum(y) follows from point equalities
        model.Add(sum(x) >= 1)  # exclude the trivial empty trade
        model.Minimize(sum(x))
    else:
        model.Add(sum(x) == a)
        model.Add(sum(y) == a)
    if hint:
        X = set(hint.get("A", []))
        Y = set(hint.get("R", []))
        for l in range(400):
            model.AddHint(x[l], 1 if l in X else 0)
            model.AddHint(y[l], 1 if l in Y else 0)
    return model, x, y


def extract_solution(solver, status, r, av, inside=None, free=False):
    if solver.status_name(status) not in ("OPTIMAL", "FEASIBLE"):
        return None
    if free:
        A = [l for l in range(400) if solver.Value(r[l]) == 1]
        R = [l for l in range(400) if solver.Value(av[l]) == 1]
    else:
        R = [l for l in sorted(inside) if solver.Value(r[l]) == 1]
        A = [l for l in sorted(av) if solver.Value(av[l]) == 1]
    return A, R


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["anchored", "free", "min"], default="anchored")
    ap.add_argument("--a", type=int, default=None)
    ap.add_argument("--seed", default="p5:0")
    ap.add_argument("--time", type=float, default=30.0)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--no-sym-break", action="store_true")
    ap.add_argument("--general", action="store_true", help="do NOT impose partial-spread loads<=1")
    ap.add_argument("--hint-file", default=None, help="JSON with R and A lists to hint")
    ap.add_argument("--out", default=None)
    ap.add_argument("--tag", default="")
    ap.add_argument("--log", action="store_true")
    args = ap.parse_args()
    t0 = time.time()
    seeds = None
    group = None
    mask = None
    inside = None
    outside = None
    if args.mode == "anchored":
        seeds = geom.catalogue_seeds()
        assert args.seed in seeds, f"unknown seed {args.seed}; available {len(seeds)}"
        mask, group = seeds[args.seed]
        assert geom.verify_m4_mask(mask)["ok"]
        assert geom.is_invariant(mask, group)
    hint = json.load(open(args.hint_file)) if args.hint_file else None
    if args.mode == "anchored":
        model, r, av, inside, outside = build_anchored(
            args.a, mask, group, symmetry_break=not args.no_sym_break, hint=hint,
            partial_spread=not args.general)
    else:
        model, r, av = build_free(args.a, hint=hint, partial_spread=not args.general)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = args.time
    solver.parameters.num_search_workers = args.workers
    if args.log:
        solver.parameters.log_search_progress = True
        solver.log_callback = lambda s: print(s, file=sys.stderr, flush=True)
    status = solver.Solve(model)
    wall = time.time() - t0
    rec = {
        "mode": args.mode,
        "a": args.a,
        "objective": solver.ObjectiveValue() if args.mode == "min" else None,
        "best_bound": solver.BestObjectiveBound() if args.mode == "min" else None,
        "seed": args.seed if args.mode == "anchored" else None,
        "group": group,
        "sym_break": not args.no_sym_break,
        "general": bool(args.general),
        "workers": args.workers,
        "time_limit": args.time,
        "status": solver.status_name(status),
        "wall_s": round(wall, 3),
        "solve_s": round(solver.WallTime(), 3),
        "conflicts": solver.NumConflicts(),
        "branches": solver.NumBranches(),
        "tag": args.tag,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
    }
    sol = extract_solution(solver, status, r, av, inside=inside, free=(args.mode != "anchored"))
    if sol is not None:
        A, R = sol
        if args.mode == "min":
            rec["a"] = len(A)
            vt = geom.verify_trade(A, R, a=None)
            rec["trade_check"] = vt
            rec["R"] = R
            rec["A"] = A
            if vt["ok"]:
                rec["VERIFIED_TRADE"] = True
                if 0 < len(A) < 25:
                    rec["NEW_SUB25_TRADE"] = True
        elif args.mode == "anchored":
            newmask, chk = geom.apply_trade_to_cover(mask, A, R)
            vt = geom.verify_trade(A, R, a=args.a)
            rec["trade_check"] = vt
            rec["apply_check"] = chk
            rec["new_cover_sha256"] = geom.hashlib.sha256(
                bytes.fromhex("") if False else newmask.to_bytes(50, "big")).hexdigest()
            rec["new_cover_mask_hex"] = newmask.to_bytes(50, "big").hex()
            rec["R"] = R
            rec["A"] = A
            if chk["all_ok"] and vt["ok"]:
                rec["VERIFIED_NEW_COVER"] = True
        else:
            vt = geom.verify_trade(A, R, a=args.a)
            rec["trade_check"] = vt
            rec["R"] = R
            rec["A"] = A
            if vt["ok"]:
                rec["VERIFIED_TRADE"] = True
    line = json.dumps(rec, sort_keys=True)
    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        with open(args.out, "a") as f:
            f.write(line + "\n")
    print(line, flush=True)


if __name__ == "__main__":
    main()
