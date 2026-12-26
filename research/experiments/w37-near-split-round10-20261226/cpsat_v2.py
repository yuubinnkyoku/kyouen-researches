"""CP-SAT defect formulations with symmetry breaking, hints, positive-excess encoding."""
from __future__ import annotations
import argparse, gzip, json, sys, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
R9 = ROOT / "research/experiments/w37-automorphic-switch-round9-20261226/output"


def get_lines():
    sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
    import wplane
    return [tuple(L) for L in wplane.build(7)["iso_lines"]]


def get_mask(idx):
    with gzip.open(R9 / "new_covers_canonical835.jsonl.gz", "rt") as f:
        for i, line in enumerate(f):
            if i == idx:
                return int(json.loads(line)["canonical_hex"], 16)
    raise SystemExit(idx)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--idx", type=int, default=0)
    ap.add_argument("--variant", choices=["pos", "abs"], default="pos")
    ap.add_argument("--fixed100", action="store_true")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--time", type=float, default=30.0)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--hint-json", default="")
    ap.add_argument("--hint-key", default="fixed100")
    ap.add_argument("--symbreak", action="store_true", default=True)
    ap.add_argument("--nosymbreak", dest="symbreak", action="store_false")
    ap.add_argument("--out", default="")
    args = ap.parse_args()
    from ortools.sat.python import cp_model
    lines = get_lines()
    pt_lines = [[] for _ in range(400)]
    for l, L in enumerate(lines):
        for p in L:
            pt_lines[p].append(l)
    mask = get_mask(args.idx)
    C = [l for l in range(400) if (mask >> l) & 1]
    pos = {l: i for i, l in enumerate(C)}
    hint_sel = None
    if args.hint_json:
        for rec in json.loads((HERE / args.hint_json).read_text()):
            if rec["idx"] == args.idx:
                hint_sel = set(rec[args.hint_key]["H"])
                break
        assert hint_sel is not None
    # account for symmetry break: complement hint if it contains C[0]
    comp_hint = False
    if hint_sel is not None and args.symbreak and C[0] in hint_sel:
        hint_sel = set(C) - hint_sel
        comp_hint = True
    t0 = time.time()
    m = cp_model.CpModel()
    h = [m.NewBoolVar(f"h{i}") for i in range(200)]
    if args.fixed100:
        m.Add(sum(h) == 100)
    elif args.variant == "pos":
        raise SystemExit("pos requires --fixed100")
    if args.symbreak:
        m.Add(h[0] == 0)
    if hint_sel is not None:
        for i, l in enumerate(C):
            m.AddHint(h[i], 1 if l in hint_sel else 0)
    if args.variant == "pos":
        # E = sum_p [y>=3] + [y>=4]; linear channel a=[y>=3], b=[y>=4]
        cost = []
        for p in range(400):
            inc = [h[pos[l]] for l in pt_lines[p] if l in pos]
            assert len(inc) == 4
            y = sum(inc)
            a = m.NewBoolVar(f"a{p}")
            b = m.NewBoolVar(f"b{p}")
            m.Add(b <= a)
            m.Add(y <= 2 + a + b)
            m.Add(y >= 3 * a)
            m.Add(y >= 4 * b)
            cost.extend([a, b])
        obj = sum(cost)
    else:
        cost = []
        for p in range(400):
            inc = [h[pos[l]] for l in pt_lines[p] if l in pos]
            assert len(inc) == 4
            y = sum(inc)
            z = m.NewIntVar(0, 2, f"z{p}")
            m.AddAbsEquality(z, y - 2)
            cost.append(z)
        obj = sum(cost)
    if args.fixed100 and args.variant == "abs":
        # D=2E; minimizing D/2 is equivalent
        pass
    m.Minimize(obj)
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = args.workers
    solver.parameters.max_time_in_seconds = args.time
    solver.parameters.random_seed = args.seed
    solver.parameters.log_search_progress = False
    status = solver.Solve(m)
    name = solver.StatusName(status)
    rec = dict(idx=args.idx, variant=args.variant, fixed100=args.fixed100, workers=args.workers,
               status=name, wall_s=round(time.time() - t0, 3), obj_bound=float(solver.BestObjectiveBound()))
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sel = [C[i] for i in range(200) if solver.Value(h[i])]
        cnt = Counter()
        for l in sel:
            for p in lines[l]:
                cnt[p] += 1
        D = sum(abs(cnt[p] - 2) for p in range(400))
        E = sum(max(cnt[p] - 2, 0) for p in range(400))
        objv = int(round(solver.ObjectiveValue()))
        rec.update(obj=objv, D=D, E=E, n=len(sel), loads=dict(sorted(Counter(cnt[p] for p in range(400)).items())),
                   H=sorted(sel), hint_complemented=comp_hint)
        if args.variant == "pos":
            assert objv == E, (objv, E)
            assert D == 2 * E
        else:
            assert objv == D
    if args.out:
        with (HERE / args.out).open("a") as f:
            f.write(json.dumps(rec) + "\n")
    print(json.dumps({k: v for k, v in rec.items() if k != "H"}), flush=True)


if __name__ == "__main__":
    main()
