"""For each eligible asymmetric m4 pair (A,B) with r_p in {1,2,3},
search for an m4 cover C satisfying |C & E_p| = r_p - 1 at all 400 points,
where E_p = lines through p on which A,B agree (both selected or both absent).

If found, H = A xor B xor C is proved to be a 100-line 2-cover (loads 2 at
every point).  CP-SAT model: 400 Bool c_l; for every point p:
  sum_{l in L(p)} c_l == 4                      (C is m4)
  sum_{l in E_p} c_l == r_p - 1                 (triple parity condition)
Verification is done independently by bit/load arithmetic on H and C.
"""
from __future__ import annotations

import gzip
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
WPLANE_DIR = ROOT / "research/experiments/w37-3ovoid-plane-20261205"
sys.path.insert(0, str(WPLANE_DIR))
import wplane  # noqa: E402

from ortools.sat.python import cp_model  # noqa: E402

RES = HERE / "results"


def geometry():
    g = wplane.build(7)
    lines = [tuple(sorted(L)) for L in g["iso_lines"]]
    assert len(lines) == 400 and all(len(L) == 8 for L in lines)
    pt_lines = [[] for _ in range(400)]
    for li, L in enumerate(lines):
        for p in L:
            pt_lines[p].append(li)
    assert all(len(v) == 8 for v in pt_lines)
    return lines, pt_lines


def popcount(x):
    return bin(x).count("1")


def verify_triple(A, B, C, superset, pt_lines, r_p):
    """Independent verification of the triple-parity theorem & output objects."""
    n = superset.bit_count()
    assert A.bit_count() == 200 and B.bit_count() == 200 and C.bit_count() == 200
    assert (A | B | C) & ~superset == 0
    H = A ^ B ^ C
    assert H.bit_count() == 100, H.bit_count()
    loads = [0] * n
    for l in range(superset.bit_length()):
        if (H >> l) & 1:
            for p in pt_lines[l]:
                loads[p] += 1
    assert set(loads) == {2}, sorted(set(loads))
    # also re-verify C m4 and agreement constraints
    loadsC = [0] * n
    for l in range(superset.bit_length()):
        if (C >> l) & 1:
            for p in pt_lines[l]:
                loadsC[p] += 1
    assert set(loadsC[:400]) == {4}
    loadsA = [0] * 400
    loadsB = [0] * 400
    for l in range(superset.bit_length()):
        for p in pt_lines[l]:
            if (A >> l) & 1:
                loadsA[p] += 1
            if (B >> l) & 1:
                loadsB[p] += 1
    assert set(loadsA) == {4} and set(loadsB) == {4} and len(loadsA) == 400
    for p in range(400):
        inc = [l for l in pt_lines[p] if l < superset.bit_length()]
        E = [l for l in inc if ((A >> l) & 1) == ((B >> l) & 1)]
        r = sum(1 for l in inc if ((A >> l) & 1) and ((B >> l) & 1))
        assert r == r_p[p] and len(E) == 2 * r
        assert sum((C >> l) & 1 for l in E) == r - 1
    return H


def solve_pair(A, B, r_p, superset, pt_lines, time_limit=30.0, workers=8, seed=0, log=False, hint=None):
    """Return dict with status etc. superset is bitmask of usable candidate lines."""
    cand = [l for l in range(superset.bit_length()) if (superset >> l) & 1]
    candset = set(cand)
    model = cp_model.CpModel()
    c = {l: model.NewBoolVar(f"c{l}") for l in cand}
    for p in range(400):
        inc = pt_lines[p]
        # all lines must be available for the m4 constraints to be meaningful
        model.Add(sum(c[l] for l in inc) == 4)
        E = [l for l in inc if ((A >> l) & 1) == ((B >> l) & 1)]
        assert len(E) == 2 * r_p[p]
        model.Add(sum(c[l] for l in E) == r_p[p] - 1)
    if hint is not None:
        for l in cand:
            model.AddHint(c[l], 1 if ((hint >> l) & 1) else 0)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = time_limit
    solver.parameters.num_search_workers = workers
    solver.parameters.random_seed = seed
    if log:
        solver.parameters.log_search_progress = True
    t0 = time.time()
    status = solver.Solve(model)
    elapsed = time.time() - t0
    name = solver.StatusName(status)
    out = {"status": name, "elapsed_s": round(elapsed, 3), "conflicts": int(solver.NumConflicts()), "branches": int(solver.NumBranches())}
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        C = 0
        for l in cand:
            if solver.Value(c[l]):
                C |= 1 << l
        out["C_mask_hex"] = hex(C)
        H = verify_triple(A, B, C, superset, pt_lines, r_p)
        out["H_mask_hex"] = hex(H)
        out["H_lines"] = [l for l in range(superset.bit_length()) if (H >> l) & 1]
        out["H_line_count"] = H.bit_count()
        out["verified"] = True
    return out


def main():
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("--time", type=float, default=30.0)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--pairs", type=str, default="all", help="comma separated pair numbers from eligible list")
    ap.add_argument("--out", type=str, default="results/cpsat_solutions.jsonl")
    ap.add_argument("--log", action="store_true")
    args = ap.parse_args()
    if args.time < 0:  # -1 = no limit
        args.time = 1e9
    lines, pt_lines = geometry()
    sup = (1 << 400) - 1
    elig = json.load(open(RES / "eligible_pairs.json"))["pairs"]
    sel = range(len(elig)) if args.pairs == "all" else [int(x) for x in args.pairs.split(",")]
    outp = (HERE / args.out).resolve()
    outp.parent.mkdir(parents=True, exist_ok=True)
    with open(outp, "a", encoding="utf-8") as f:
        for k in sel:
            e = elig[k]
            A, B = int(e["A_hex"], 16), int(e["B_hex"], 16)
            t0 = time.time()
            res = solve_pair(A, B, e["r_p"], sup, pt_lines, time_limit=args.time, workers=args.workers, log=args.log)
            rec = {"pair_index": k, "i": e["i"], "j": e["j"], "A_hex": e["A_hex"], "B_hex": e["B_hex"], **res, "wall_s": round(time.time() - t0, 3)}
            f.write(json.dumps(rec) + "\n")
            f.flush()
            print(k, e["i"], e["j"], res["status"], res["elapsed_s"], res.get("H_mask_hex", "")[:24], flush=True)


if __name__ == "__main__":
    main()
