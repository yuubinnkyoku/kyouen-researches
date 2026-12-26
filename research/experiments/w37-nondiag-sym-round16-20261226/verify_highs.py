"""Independent verification of the five negative Sp partitions with SciPy/HiGHS MILP.

Also recomputes each orbit action from raw geometry, checks orbit-union equivalence,
and elementary orbit-count congestion arguments where applicable.
"""
from __future__ import annotations

import argparse
import json
import time
from collections import Counter

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csr_matrix

from common import (HERE, J, P, SL, mm, orbit_sizes, partition_id, perm_and_orbits,
                    write_json)
from solve_all import Y0_PATH, validate_witness


def rebuild_model(geo, rec):
    M = np.array(rec["matrix"], dtype=int) % P
    # fresh action and orbit recomputation, compare to stored
    perm, pmap, orbs = perm_and_orbits(geo, M)
    assert orbs == [list(o) for o in rec["orbits"]], "orbit recomputation mismatch"
    assert sorted(x for o in orbs for x in o) == list(range(400))
    for o in orbs:
        assert set(perm[x] for x in o) == set(o)
    m = len(orbs)
    A = np.zeros((401, m), dtype=int)
    for oi, o in enumerate(orbs):
        A[0, oi] = len(o)
        for l in o:
            for pt in geo.lines[l]:
                A[1 + pt, oi] += 1
    b = np.array([100] + [2] * 400, dtype=int)
    # column sums of point block: each line has 8 points -> 8*|orbit| incidences
    assert np.array_equal(A[1:].sum(axis=0), 8 * A[0])
    return A, b, orbs, perm, pmap


def solve_highs(A, b, time_limit):
    m = A.shape[1]
    t0 = time.time()
    res = milp(c=np.zeros(m), integrality=np.ones(m),
               bounds=Bounds(np.zeros(m), np.ones(m)),
               constraints=LinearConstraint(csr_matrix(A), b, b),
               options={"time_limit": float(time_limit), "presolve": True, "disp": False})
    elapsed = time.time() - t0
    return res, elapsed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--probe", default="classes_probe.json")
    ap.add_argument("--tag", default="highs_verify")
    ap.add_argument("--time", type=float, default=120.0)
    args = ap.parse_args()
    probe = json.loads((HERE / args.probe).read_text())
    geo = SL.Geo()
    Y0 = json.loads(Y0_PATH.read_text())["solution"]
    out = dict(tag=args.tag, solver="SciPy 1.18 milp / HiGHS 1.12.0", time_limit_s=args.time,
               runs={})
    for name, rec in probe["reps"].items():
        if "expected_multiplier" in rec:
            # outer probe handled separately
            pass
        print("VERIFY", name, flush=True)
        A, b, orbs, perm, pmap = rebuild_model(geo, rec)
        run = dict(name=name, partition_id=partition_id(orbs), n_orbits=len(orbs),
                   orbit_sizes=orbit_sizes(orbs), matrix=rec["matrix"],
                   linear_order=rec["linear_order"], projective_order=rec["projective_order"],
                   fixed_lines=sum(1 for o in orbs if len(o) == 1),
                   fixed_points=sum(1 for i, p in enumerate(pmap) if p == i))
        # elementary fixed-line congruence: 100 = f + 7k with f <= fixed_lines (for p-groups)
        if rec["linear_order"] == 7 and set(orbit_sizes(orbs)) <= {1, 7}:
            fmax = run["fixed_lines"]
            allowed_f = [f for f in range(fmax + 1) if (100 - f) % 7 == 0]
            run["allowed_fixed_line_counts_if_pgroup"] = allowed_f
            if not allowed_f:
                run["elementary_obstruction"] = (
                    f"all nonfixed line orbits have size 7; sum sizes=100 requires selected fixed lines "
                    f"f = 100 mod 7 = 2 mod 7, but only {fmax} fixed lines exist (f<= {fmax}); impossible")
                print("  elementary obstruction:", run["elementary_obstruction"], flush=True)
        res, elapsed = solve_highs(A, b, args.time)
        run.update(scipy_status=int(res.status), scipy_message=str(res.message),
                   elapsed_s=round(elapsed, 3), mip_node_count=getattr(res, "mip_node_count", None),
                   mip_dual_bound=getattr(res, "mip_dual_bound", None),
                   mip_gap=getattr(res, "mip_gap", None), fun=(None if res.fun is None else float(res.fun)))
        witnesses = []
        if res.x is not None:
            chosen = [o for o, v in enumerate(res.x) if v > 0.5]
            S = sorted(l for o in chosen for l in orbs[o])
            w = validate_witness(geo, S, Y0)
            witnesses.append(w)
            run["incumbent_valid_2cover"] = w["valid_2cover"]
        run["witnesses"] = witnesses
        out["runs"][name] = run
        print(f"  -> status={res.status} message={res.message!r} elapsed={elapsed:.3f}s "
              f"nodes={run['mip_node_count']} fun={run['fun']} valid={run.get('incumbent_valid_2cover')}",
              flush=True)
    write_json(HERE / f"{args.tag}.json", out)
    print("wrote", args.tag + ".json")


if __name__ == "__main__":
    main()
