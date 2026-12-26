#!/usr/bin/env python3
"""Random-objective CP-SAT over the 352 free lines of the anchored a24 manifold.

For each trial:
  * orientation R (D contains R, avoids A) or A (D contains A, avoids R);
  * integer random weights c_l ~ Uniform[-100,100] on the 352 free lines;
  * randomly maximize or minimize c.x;
  * optional hint = a known anchored witness from scratch/lead-anchored2
    snapshot, passed as a JSON file with trial specs;
  * optional no-good blocks: for every blocked anchored cover S of this
    orientation, sum_{l in S∩free} x_l <= |S∩free|-1.

Every returned model is independently decoded to absolute line indices and
verified (100 distinct lines, point loads exactly 2); its trade twin is also
verified; both exact induced common-neighbour histograms are computed.
"""
from __future__ import annotations

import argparse
import json
import random
import sys
import time
import traceback
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common  # noqa: E402

_GEO = None
_MODELS = {}


def _init_worker():
    global _GEO
    _GEO = common.Geo()


def _get_model(target):
    """Build base anchored model for orientation target (without objective)."""
    from ortools.sat.python import cp_model
    if target in _MODELS:
        return _MODELS[target]
    geo = _GEO
    dat = geo.anchored(target)
    n = len(dat["free"])
    model = cp_model.CpModel()
    x = [model.NewBoolVar(f"x{k}") for k in range(n)]
    for coef, d in dat["rows"]:
        model.Add(sum(x[k] for k in coef) == d)
    _MODELS[target] = (model, x, dat)
    return _MODELS[target]


def run_trial(spec):
    from ortools.sat.python import cp_model
    t0 = time.time()
    geo = _GEO
    target = spec["target"]
    hint_lines = spec.get("hint_lines")
    # Build a fresh model per trial (base model is reused only for structure).
    # Rebuilding is cheap and keeps objective/block/hint state isolated.
    dat = geo.anchored(target)
    free = dat["free"]
    idx = {li: k for k, li in enumerate(free)}
    model = cp_model.CpModel()
    x = [model.NewBoolVar(f"x{k}") for k in range(len(free))]
    for coef, d in dat["rows"]:
        model.Add(sum(x[k] for k in coef) == d)
    # optional hint
    if hint_lines is not None:
        hset = set(hint_lines)
        for k, li in enumerate(free):
            model.AddHint(x[k], 1 if li in hset else 0)
    # no-good blocks for already-known covers of this orientation
    blocked = spec.get("block_lines") or []
    for S in blocked:
        ks = [idx[li] for li in S if li in idx]
        assert len(ks) == 76, (len(ks), target)
        model.Add(sum(x[k] for k in ks) <= len(ks) - 1)
    rng = random.Random(spec["seed"])
    weights = [rng.randint(-100, 100) for _ in range(len(free))]
    obj = sum(weights[k] * x[k] for k in range(len(free)))
    sign = 1 if rng.random() < 0.5 else -1
    if sign > 0:
        model.Maximize(obj)
    else:
        model.Minimize(obj)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = float(spec["time_limit"])
    solver.parameters.num_search_workers = int(spec.get("num_workers", 1))
    solver.parameters.random_seed = int(spec["seed"]) & 0x7FFFFFFF
    if spec.get("randomize_search"):
        solver.parameters.randomize_search = True
    if spec.get("search_branching"):
        solver.parameters.search_branching = spec["search_branching"]
    status = solver.Solve(model)
    status_name = solver.StatusName(status)
    rec = dict(trial=spec["trial"], target=target, sign=("max" if sign > 0 else "min"),
               seed=spec["seed"], time_limit=spec["time_limit"],
               hinted=bool(hint_lines is not None), n_blocked=len(blocked),
               status=status_name,
               wall=round(time.time() - t0, 3),
               solver_wall=round(solver.WallTime(), 3))
    if status_name in ("OPTIMAL", "FEASIBLE"):
        S = sorted(free[k] for k in range(len(free)) if solver.Value(x[k]) == 1)
        D = sorted(dat["target"] + S)
        rec["objective"] = int(round(solver.ObjectiveValue()))
        rec["best_bound"] = float(solver.BestObjectiveBound())
        vD = geo.verify(D)
        prD = geo.profile(D)
        ovD = geo.overlap_y0(D)
        T = geo.twin(D, target)
        vT = geo.verify(T)
        prT = geo.profile(T)
        ovT = geo.overlap_y0(T)
        rec["D"] = D
        rec["twin"] = T
        rec["maskD"] = geo.mask_hex(D)
        rec["maskTwin"] = geo.mask_hex(T)
        rec["okD"] = vD["ok"]
        rec["okTwin"] = vT["ok"]
        rec["ovD"] = ovD
        rec["ovTwin"] = ovT
        rec["profileD"] = prD["compact"]
        rec["profileTwin"] = prT["compact"]
        rec["labelD"] = prD["profile_label"]
        rec["labelTwin"] = prT["profile_label"]
        rec["adjHistD"] = prD["adjacent_common_neighbor_hist"]
        rec["adjHistTwin"] = prT["adjacent_common_neighbor_hist"]
        rec["unique_profiles_known3"] = bool(prD["profile_label"] != "NEW_profile" and prT["profile_label"] != "NEW_profile")
        # which side did the twin anchor? D anchored target; twin anchored other.
        other = "A" if target == "R" else "R"
        rec["twin_anchor"] = other
        rec["twin_anchor_ok"] = geo.anchor_ok(T, other)
        # sanity: D must anchor target
        rec["anchor_ok"] = geo.anchor_ok(D, target)
        rec["has_forced_count"] = len(set(D) & set(dat["target"]))
        rec["avoid_forbid"] = not (set(D) & set(dat["forbid"]))
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--trials", type=int, default=24)
    ap.add_argument("--workers", type=int, default=12)
    ap.add_argument("--time", type=float, default=5.0)
    ap.add_argument("--seed", type=int, default=20261226)
    ap.add_argument("--targets", default="both", choices=["both", "R", "A", "random"])
    ap.add_argument("--hint-frac", type=float, default=0.5)
    ap.add_argument("--start-trial", type=int, default=0)
    ap.add_argument("--blocks", default=None, help="json file with lists block_R, block_A of covers")
    ap.add_argument("--seed-R-json", default=None, help="optional JSON file with {'lines': [...]} valid R-anchored seed; also unblocked")
    ap.add_argument("--seed-A-json", default=None, help="optional JSON file with {'lines': [...]} valid A-anchored seed; also unblocked")
    ap.add_argument("--out", default=str(HERE / "out/random_trials.jsonl"))
    ap.add_argument("--randomize-search", action="store_true")
    args = ap.parse_args()
    geo = common.Geo()
    # Hint witnesses from the read-only lead snapshot; inferred by anchor_ok.
    hint_R = hint_A = None
    snap = common.load_root_snapshot()
    # also pick NEWPROFILE files if present
    for p in sorted(common.LEAD_DIR.glob("*.json")) if common.LEAD_DIR.exists() else []:
        try:
            d = json.loads(p.read_text())
        except Exception:
            continue
        if isinstance(d, dict) and "D" in d and len(d["D"]) == 100:
            S = sorted(d["D"])
            if geo.verify(S)["ok"]:
                snap.append(dict(file=p.name, kind="D", target_name="?", lines=S))
    for rec in snap:
        S = rec["lines"]
        if hint_R is None and geo.anchor_ok(S, "R"):
            hint_R = S
        if hint_A is None and geo.anchor_ok(S, "A"):
            hint_A = S
    print("hints: R", hint_R is not None, "A", hint_A is not None, flush=True)
    blocks = {"R": [], "A": []}
    if args.blocks:
        bd = json.loads(Path(args.blocks).read_text())
        for tn in ("R", "A"):
            for S in bd.get("block_" + tn, []):
                if geo.verify(S)["ok"] and geo.anchor_ok(S, tn):
                    blocks[tn].append(sorted(S))
        print("blocks loaded: R", len(blocks["R"]), "A", len(blocks["A"]), flush=True)
    # Optional valid unblocked seeds per orientation.  A seed is kept outside
    # the no-good list so the hint is feasible and the random objective moves
    # away from it to optimize.
    for tn, path in (("R", args.seed_R_json), ("A", args.seed_A_json)):
        if not path:
            continue
        d = json.loads(Path(path).read_text())
        S = sorted(int(x) for x in (d["lines"] if isinstance(d, dict) else d))
        assert geo.verify(S)["ok"] and geo.anchor_ok(S, tn), (path, tn)
        before = len(blocks[tn])
        blocks[tn] = [B for B in blocks[tn] if sorted(B) != S]
        print(f"seed {tn}: kept unblocked {len(blocks[tn])}/{before}", flush=True)
        if tn == "R":
            hint_R = S
        else:
            hint_A = S
    print("final hints: R", hint_R is not None, "A", hint_A is not None, flush=True)
    rng = random.Random(args.seed)
    specs = []
    for i in range(args.trials):
        tid = args.start_trial + i
        if args.targets == "both":
            target = "R" if i % 2 == 0 else "A"
        elif args.targets == "random":
            target = "R" if rng.random() < 0.5 else "A"
        else:
            target = args.targets
        hint = None
        if rng.random() < args.hint_frac:
            hint = hint_R if target == "R" else hint_A
        specs.append(dict(trial=tid, target=target, seed=rng.randrange(1, 2_000_000_000),
                          time_limit=args.time, hint_lines=hint,
                          block_lines=blocks[target],
                          randomize_search=args.randomize_search))
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    results = []
    with ProcessPoolExecutor(max_workers=args.workers, initializer=_init_worker) as ex:
        futs = {ex.submit(run_trial, s): s for s in specs}
        for fut in as_completed(futs):
            s = futs[fut]
            try:
                rec = fut.result()
            except Exception:
                rec = dict(trial=s["trial"], target=s["target"], seed=s["seed"], status="WORKER_ERROR",
                           error=traceback.format_exc())
            results.append(rec)
            with out.open("a") as f:
                f.write(json.dumps(rec) + "\n")
            if rec.get("status") in ("OPTIMAL", "FEASIBLE"):
                print(f"trial {rec['trial']:4d} {rec['target']} {rec['sign']} {rec['status']} wall {rec['wall']:.2f} "
                      f"hint {int(rec['hinted'])} blk {rec['n_blocked']} ovD {rec['ovD']:2d} ovT {rec['ovTwin']:2d} "
                      f"D:{rec['labelD']} T:{rec['labelTwin']} nprof {sum(1 for x in (rec['labelD'],rec['labelTwin']) if x=='NEW_profile')} "
                      f"adjD {rec['adjHistD']}", flush=True)
            else:
                print(f"trial {rec['trial']:4d} {rec['target']} {rec['sign']} {rec['status']} wall {rec.get('wall')}", flush=True)
    print("batch done", len(results), "wall", round(time.time() - t0, 2),
          "statuses", dict(Counter(r["status"] for r in results)), flush=True)
    (HERE / "out" / f"last_batch_summary_{args.start_trial}_{args.trials}.json").write_text(
        json.dumps(dict(trials=args.trials, workers=args.workers, time=args.time, targets=args.targets,
                        hint_frac=args.hint_frac, seed=args.seed, elapsed_s=round(time.time() - t0, 2),
                        statuses=dict(Counter(r["status"] for r in results))), indent=1) + "\n")


if __name__ == "__main__":
    main()
