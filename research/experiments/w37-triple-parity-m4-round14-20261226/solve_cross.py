"""Attempt C feasibility for every eligible asymmetric x all-other-explicit pair.
Reads results/cross_eligible.txt + cross_metadata.json. For each pair runs
CP-SAT (time limit configurable); records verified C and H=A xor B xor C.
Also runs HiGHS LP feasibility on every pair as an independent infeasibility
screen (LP infeasible => integer infeasible). Any verified positive is written
immediately to results/cross_positives.jsonl and reported loudly.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
RES = HERE / "results"
sys.path.insert(0, str(HERE))
from solve_cpsat import geometry, solve_pair  # noqa: E402


def lp_status(A, B, r, pt_lines):
    rows = np.zeros((800, 400))
    rhs = np.zeros(800)
    for p in range(400):
        inc = pt_lines[p]
        rows[2 * p, inc] = 1.0
        rhs[2 * p] = 4
        E = [l for l in inc if ((A >> l) & 1) == ((B >> l) & 1)]
        rows[2 * p + 1, E] = 1.0
        rhs[2 * p + 1] = r[p] - 1
    res = linprog(np.zeros(400), A_eq=rows, b_eq=rhs, bounds=(0, 1), method="highs")
    return int(res.status)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--time", type=float, default=3.0)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--out", type=str, default="results/cross_cpsat.jsonl")
    ap.add_argument("--skip-solved", action="store_true")
    args = ap.parse_args()
    lines, pt_lines = geometry()
    sup = (1 << 400) - 1
    meta = json.load(open(RES / "cross_metadata.json"))
    asym_hex, other_hex = meta["asym_hex"], meta["other_hex"]
    pairs = []
    with open(RES / "cross_eligible.txt", encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            i, o = int(parts[0]), int(parts[1])
            r = [int(x) for x in parts[2].split(",")]
            assert len(r) == 400 and set(r) <= {1, 2, 3}
            pairs.append((i, o, r))
    print("eligible cross pairs", len(pairs), flush=True)
    outp = HERE / args.out
    done = set()
    if args.skip_solved and outp.exists():
        for line in open(outp, encoding="utf-8"):
            if line.strip():
                q = json.loads(line)
                done.add((q["i"], q["o"]))
    posp = RES / "cross_positives.jsonl"
    t0 = time.time()
    with open(outp, "a", encoding="utf-8") as f:
        for k, (i, o, r) in enumerate(pairs):
            if (i, o) in done:
                continue
            A = int(asym_hex[i], 16)
            B = int(other_hex[o], 16)
            assert ((A >> 1).bit_length() > 0)
            t1 = time.time()
            sat = solve_pair(A, B, r, sup, pt_lines, time_limit=args.time, workers=args.workers, seed=k)
            lps = lp_status(A, B, r, pt_lines)
            rec = {"k": k, "i": i, "o": o, "A_hex": asym_hex[i], "B_hex": other_hex[o], "r_p": r, **sat, "highs_lp_status": lps, "wall_s": round(time.time() - t1, 3)}
            if sat["status"] in ("OPTIMAL", "FEASIBLE"):
                rec["trivial_A_certified_in_tracked_census"] = True
                with open(posp, "a", encoding="utf-8") as pf:
                    pf.write(json.dumps(rec) + "\n")
                print("POSITIVE", k, i, o, sat["status"], sat["elapsed_s"], "H", sat["H_mask_hex"], flush=True)
            else:
                print(k, i, o, "A=" + asym_hex[i][:10], "Bsource", sat["status"], sat["elapsed_s"], "LP", lps, flush=True)
            f.write(json.dumps(rec) + "\n")
            f.flush()
            if k % 50 == 0:
                print("progress", k, "elapsed", round(time.time() - t0, 1), flush=True)
    print("done elapsed", round(time.time() - t0, 2), flush=True)


if __name__ == "__main__":
    main()
