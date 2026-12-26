"""Exact-load repair CP-SAT over all 400 W(3,7) lines from a verified E=16 near-half H0.

Decision variables x_l in {0,1}: is line l in repaired cover H'.
Constraints:
  sum_{l ni p} x_l == 2 for all 400 points p  (each point on exactly 2 selected lines)
  sum_l x_l == 100                           (redundant with rows, added explicitly)
Objective (opt mode): minimize t := sum_{l not in H0} x_l = |H' \\ H0| = |H0 \\ H'|
(= half the Hamming distance to H0).
Fixed-t mode: add sum_{l not in H0} x_l == t, sum_{l in H0} x_l == 100-t, pure feasibility.

Any FEASIBLE/OPTIMAL result is independently re-verified here from geom.txt and written as witness.
"""
from __future__ import annotations
import argparse, json, sys, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
lines = [tuple(map(int, s.split())) for s in (HERE / "geom.txt").read_text().splitlines() if s.strip()]
assert len(lines) == 400
pt_lines = [[] for _ in range(400)]
for l, L in enumerate(lines):
    for p in L:
        pt_lines[p].append(l)
adj = [0] * 400
for l, L in enumerate(lines):
    m = 0
    for p in L:
        for k in pt_lines[p]:
            m |= 1 << k
    adj[l] = m & ~(1 << l)

KNOWN_PROFILES = {
    "H_A": {0: 2356, 1: 1664, 2: 456, 3: 72, 4: 2},
    "H_B": {0: 2296, 1: 1744, 2: 476, 3: 32, 4: 2},
    "Y0_type": {0: 2422, 1: 1592, 2: 416, 3: 104, 4: 16},
}
Y0_PATH = HERE.parents[1] / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"
Y0mask = sum(1 << li for li in json.loads(Y0_PATH.read_text())["solution"])

def verify(S):
    S = sorted(S)
    ok = len(S) == 100 and len(set(S)) == 100
    ld = [0] * 400
    for l in S:
        for p in lines[l]:
            ld[p] += 1
    lc = Counter(ld)
    ok = ok and lc == {2: 400}
    return dict(ok=bool(ok), size=len(S), load_profile={str(k): v for k, v in sorted(lc.items())})

def profile(S):
    S = sorted(S)
    maskS = sum(1 << u for u in S)
    h_non = Counter()
    for i, u in enumerate(S):
        nu = adj[u]
        for v in S[i + 1:]:
            if not ((nu >> v) & 1):
                h_non[(nu & adj[v] & maskS).bit_count()] += 1
    compact = {k: v for k, v in sorted(h_non.items()) if v}
    label = "NEW_profile"
    for name, prof in KNOWN_PROFILES.items():
        if compact == prof:
            label = name
            break
    m = maskS
    return dict(compact={str(k): v for k, v in compact.items()}, profile_label=label,
                nonadjacent_pair_count=sum(h_non.values()), mask_hex=format(m, "0100x"),
                overlap_Y0=(m & Y0mask).bit_count())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", default="", help="comma separated candidate ids, e.g. gen2_404,r9_77")
    ap.add_argument("--filter", default="", help="python expression on candidate dict, e.g. status.startswith('NEW_ONLY')")
    ap.add_argument("--mode", choices=["opt", "fixed"], default="opt")
    ap.add_argument("--t", type=int, default=-1)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--time", type=float, default=30.0)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--hint", choices=["none", "H0", "valid"], default="H0")
    ap.add_argument("--hint-file", default="")
    ap.add_argument("--tmax", type=int, default=-1, help="optional upper bound t <= tmax")
    ap.add_argument("--out", default="results_cpsat.jsonl")
    ap.add_argument("--max-cands", type=int, default=0)
    args = ap.parse_args()
    from ortools.sat.python import cp_model
    cands = json.loads((HERE / "candidates_e16.json").read_text())
    if args.ids:
        ids = set(args.ids.split(","))
        cands = [c for c in cands if c["id"] in ids]
    if args.filter:
        cands = [c for c in cands if eval(args.filter, {"__builtins__": {}}, dict(c))]
    if args.max_cands:
        cands = cands[:args.max_cands]
    assert cands
    hint_data = None
    if args.hint == "valid":
        hint_data = json.loads(Path(args.hint_file).read_text())
    for c in cands:
        hintS = None
        if hint_data is not None:
            if "nearest_masks" in hint_data:
                hintS = {l for l in range(400) if (int(hint_data["nearest_masks"][c["id"]], 16) >> l) & 1}
            elif "Hnew" in hint_data:
                hintS = set(hint_data["Hnew"])
            elif "H" in hint_data:
                hintS = set(hint_data["H"])
            assert hintS is not None and len(hintS) == 100
        H0 = set(c["H"])
        assert len(H0) == 100
        t0 = time.time()
        m = cp_model.CpModel()
        x = [m.NewBoolVar(f"x{l}") for l in range(400)]
        m.Add(sum(x) == 100)
        for p in range(400):
            m.Add(sum(x[l] for l in pt_lines[p]) == 2)
        outside = [l for l in range(400) if l not in H0]
        tin = sum(1 - x[l] for l in H0)
        tout = sum(x[l] for l in outside)
        m.Add(tin == tout)
        if args.mode == "opt":
            m.Minimize(tout)
        else:
            assert args.t >= 0
            m.Add(tout == args.t)
        if args.tmax >= 0:
            m.Add(tout <= args.tmax)
        if args.hint == "H0":
            for l in range(400):
                m.AddHint(x[l], 1 if l in H0 else 0)
        elif args.hint == "valid" and hintS is not None:
            for l in range(400):
                m.AddHint(x[l], 1 if l in hintS else 0)
        solver = cp_model.CpSolver()
        p = solver.parameters
        p.num_search_workers = args.workers
        p.max_time_in_seconds = args.time
        p.random_seed = args.seed
        status = solver.Solve(m)
        name = solver.StatusName(status)
        wall = round(time.time() - t0, 3)
        rec = dict(kind="repair_cpsat", id=c["id"], which=c["which"], idx=c["idx"],
                   status_class=c.get("status"), class_id=c.get("class_id"),
                   overlap_H0_source=c.get("overlap_Y0"), mode=args.mode, t_req=args.t if args.mode == "fixed" else None,
                   tmax=args.tmax,
                   workers=args.workers, timelimit=args.time, seed=args.seed, hint=args.hint,
                   status=name, wall_s=wall)
        if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            rec["obj_bound"] = float(solver.BestObjectiveBound())
            if args.mode == "opt":
                rec["t"] = int(round(solver.ObjectiveValue()))
            else:
                rec["t"] = args.t
            sel = [l for l in range(400) if solver.Value(x[l])]
            v = verify(sel)
            assert v["ok"], (c["id"], v)
            pr = profile(sel)
            rec.update(valid_2cover=True, n=len(sel), H=sel,
                       overlap_H0=len(H0 & set(sel)), removed=sorted(H0 - set(sel)),
                       added=sorted(set(sel) - H0), **pr)
            assert len(rec["removed"]) == len(rec["added"]) == rec["t"] == 100 - rec["overlap_H0"]
            print("FOUND", json.dumps({k: v for k, v in rec.items() if k not in ("H", "removed", "added")}), flush=True)
        else:
            rec["valid_2cover"] = False
            if status == cp_model.UNKNOWN:
                rec["obj_bound"] = float(solver.BestObjectiveBound())
            print("NONE", json.dumps(rec), flush=True)
        with (HERE / args.out).open("a") as f:
            f.write(json.dumps(rec) + "\n")
        sys.stdout.flush()

if __name__ == "__main__":
    main()
