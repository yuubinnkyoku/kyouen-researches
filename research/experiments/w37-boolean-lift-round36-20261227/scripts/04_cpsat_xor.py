#!/usr/bin/env python3
"""OR-Tools CP-SAT encoding of the same elementary-symmetric recurrence using
native AddBoolXOr constraints plus AND gates and exact cardinality sum x=100.
"""
from __future__ import annotations
import argparse, collections, json, random, sys, time
from pathlib import Path
from ortools.sat.python import cp_model

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE / "scripts"))
import lift36  # noqa: E402

RUNS = HERE / "results" / "runs"
RUNS.mkdir(parents=True, exist_ok=True)
PROFILES = {
    "H_A": {0: 2356, 1: 1664, 2: 456, 3: 72, 4: 2},
    "H_B": {0: 2296, 1: 1744, 2: 476, 3: 32, 4: 2},
    "Y0_type": {0: 2422, 1: 1592, 2: 416, 3: 104, 4: 16},
}


def profile_of(mask, pt_lines):
    sel = [l for l in range(400) if (mask >> l) & 1]
    pos = {l: i for i, l in enumerate(sel)}
    adj = [0] * len(sel)
    for pl in pt_lines:
        chosen = [l for l in pl if l in pos]
        if len(chosen) != 2:
            return None
        a, b = pos[chosen[0]], pos[chosen[1]]
        adj[a] |= 1 << b
        adj[b] |= 1 << a
    h = collections.Counter()
    for i in range(len(sel)):
        ai = adj[i]
        for j in range(i + 1, len(sel)):
            if not ((ai >> j) & 1):
                h[(ai & adj[j]).bit_count()] += 1
    return dict(sorted(h.items()))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--variant", default="full", choices=["full", "e2_weight", "e2_e4_weight"])
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--maxtime", type=float, default=90.0)
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    t0 = time.time()
    N, lines, pt_lines = lift36.load_geometry()
    k1428 = set(lift36.load_mask_list(ROOT / "research/experiments/w37-orbit-flips-round27-20261227/out/known1428_hex.txt"))
    orb = json.loads((ROOT / "research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json").read_text())
    k10080 = {int(h, 16) for h in orb["mask_hex"]}
    y0mask = sum(1 << int(l) for l in json.load(open(
        ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"))["solution"])
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{l}") for l in range(400)]
    rng = random.Random(a.seed * 1000003 ^ 0x36A7C000)
    max_k = 4 if a.variant in ("full", "e2_e4_weight") else 2
    n_and = n_xor = 0
    var_counter = [0]

    def new_bool(prefix):
        var_counter[0] += 1
        return m.NewBoolVar(f"{prefix}_{var_counter[0]}")

    def and2(u, v):
        nonlocal n_and
        if u is None or v is None:
            return None
        p = new_bool("and")
        m.AddBoolAnd([u, v]).OnlyEnforceIf(p)
        m.AddBoolOr([u.Not(), v.Not(), p])
        n_and += 1
        return p

    def xor2(u, v):
        nonlocal n_xor
        if u is None:
            return v
        if v is None:
            return u
        z = new_bool("xor")
        # AddBoolXOr requires odd parity: u + v + (1-z) odd <=> u XOR v = z.
        m.AddBoolXOr([u, v, z.Not()])
        n_xor += 1
        return z

    for p in range(400):
        inc = pt_lines[p]
        xs = [x[l] for l in inc]
        e = [None] * (max_k + 1)
        e[1] = xs[0]
        for i in range(1, 8):
            xi = xs[i]
            prev = list(e)
            new = [None] * (max_k + 1)
            new[1] = xor2(prev[1], xi)
            for k in range(2, max_k + 1):
                if i + 1 >= k:
                    prod = and2(xi, prev[k - 1])
                    new[k] = xor2(prev[k], prod)
            e = new
        if a.variant == "full":
            m.Add(e[1] == 0)
            m.Add(e[2] == 1)
            m.Add(e[4] == 0)
        elif a.variant in ("e2_weight", "e2_e4_weight"):
            m.Add(e[2] == 1)
            if a.variant == "e2_e4_weight":
                m.Add(e[4] == 0)
    m.Add(sum(x) == 100)
    lf = open(RUNS / f"{a.tag}.log", "w", encoding="utf-8", buffering=1)

    def log(*xs):
        lf.write(" ".join(str(z) for z in xs) + "\n")
        lf.flush()

    log(json.dumps({"event": "START", "tag": a.tag, "variant": a.variant, "seed": a.seed,
                    "workers": a.workers, "maxtime": a.maxtime, "n_and": n_and, "n_xor": n_xor,
                    "nvars": len(m.Proto().variables), "nconstraints": len(m.Proto().constraints),
                    "build_seconds": round(time.time() - t0, 3)}, separators=(",", ":")))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = a.maxtime
    solver.parameters.random_seed = a.seed
    solver.parameters.num_search_workers = a.workers
    solver.parameters.log_search_progress = True
    status = solver.Solve(m)
    status_name = solver.StatusName(status)
    log(f"STATUS {status_name} wall={time.time()-t0:.3f}")
    recs = []
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sel = [l for l in range(400) if solver.Value(x[l])]
        mask = sum(1 << l for l in sel)
        loads = [0] * 400
        for l in sel:
            for p in lines[l]:
                loads[p] += 1
        valid = len(sel) == 100 and len(set(sel)) == 100 and all(d == 2 for d in loads)
        prof = profile_of(mask, pt_lines) if valid else None
        label = next((k for k, v in PROFILES.items() if v == prof), "NEW" if prof else "INVALID")
        rec = {"tag": a.tag, "solver": "cpsat_xor", "seed": a.seed, "variant": a.variant,
               "status": status_name, "elapsed": round(time.time() - t0, 3),
               "hex": format(mask, "0100x"), "lines": sel, "size": len(sel), "valid_2cover": bool(valid),
               "loads_hist": {str(k): v for k, v in sorted(collections.Counter(loads).items())},
               "profile": {str(k): v for k, v in prof.items()} if prof else None, "profile_label": label,
               "overlap_Y0": (mask & y0mask).bit_count(), "in_known1428": mask in k1428,
               "in_literal_known10080": mask in k10080}
        recs.append(rec)
        with open(RUNS / f"{a.tag}.models.jsonl", "w", encoding="utf-8") as rf:
            rf.write(json.dumps(rec, separators=(",", ":")) + "\n")
        log("MODEL", json.dumps(rec, separators=(",", ":")))
    meta = {"tag": a.tag, "status": status_name, "nmodels": len(recs),
            "total_elapsed": round(time.time() - t0, 3), "n_and": n_and, "n_xor": n_xor,
            "nvars": len(m.Proto().variables), "nconstraints": len(m.Proto().constraints), "args": vars(a)}
    (RUNS / f"{a.tag}.meta.json").write_text(json.dumps(meta, indent=1))
    log("DONE", json.dumps(meta, separators=(",", ":")))


if __name__ == "__main__":
    main()
