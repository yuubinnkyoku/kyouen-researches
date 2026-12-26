#!/usr/bin/env python3
"""Exhaustive projected-equivalence tests for both CNF encodings on tiny
arbitrary incidence hypergraphs (not only symplectic geometry)."""
from __future__ import annotations

import itertools
import json
import random
import time
from pathlib import Path

from pysat.solvers import Solver

from cnf_model import build_direct, build_totalizer, decode_model

HERE = Path(__file__).resolve().parent


def brute_ok(x, through, L, S, normalize_line):
    if normalize_line is not None and x[normalize_line] != 1:
        return False
    if sum(1 for a in x if a != 0) > S:
        return False
    for ls in through:
        cp = sum(1 for l in ls if x[l] == 1)
        cn = sum(1 for l in ls if x[l] == -1)
        if cp != cn:
            return False
    return True


def check_instance(name, through, L, S, normalize_line, builder, records):
    m = builder(through, L, S, normalize_line=normalize_line, individual_bounds=None)
    solver = Solver(name="cadical195", bootstrap_with=m.clauses)
    n_assign = 0
    n_valid = 0
    mismatches = []
    try:
        for x in itertools.product((-1, 0, 1), repeat=L):
            n_assign += 1
            expected = brute_ok(x, through, L, S, normalize_line)
            if expected:
                n_valid += 1
            assumptions = []
            for l, val in enumerate(x):
                assumptions.append(m.P[l] if val == 1 else -m.P[l])
                assumptions.append(m.N[l] if val == -1 else -m.N[l])
            got = solver.solve(assumptions=assumptions)
            if got is None or bool(got) != expected:
                mismatches.append({"x": list(x), "expected": expected, "got": got})
                if len(mismatches) >= 5:
                    break
            elif expected:
                # The returned total assignment must decode back to x.
                dec = decode_model(m, solver.get_model())
                if dec != ([l for l, v in enumerate(x) if v == 1], [l for l, v in enumerate(x) if v == -1]):
                    mismatches.append({"x": list(x), "decode_mismatch": dec})
                    break
    finally:
        solver.delete()
    rec = dict(name=name, kind=m.kind, L=L, S=S, normalize_line=normalize_line,
               points=list(map(list, through)), nvars=m.top, nclauses=len(m.clauses),
               regular=m.aux["regular"], individual_bounds_used=m.aux["individual_bounds"],
               assignments_checked=n_assign, brute_valid=n_valid, mismatches=mismatches[:5],
               ok=not mismatches and n_assign == 3 ** L)
    records.append(rec)
    return rec


def main():
    t0 = time.time()
    rng = random.Random(20261227)
    records = []
    builders = (build_direct, build_totalizer)
    # Hand-built small kernel example with minimum support 4:
    # line columns are {0,1}, {2,3} for P={0,1} and {0,2}, {1,3} for N={2,3}.
    # No single P column equals a single N column, so no support-2 vector.
    through_kernel = [[0, 2], [0, 3], [1, 2], [1, 3]]
    for builder in builders:
        for S, norm, tag in [(4, 0, "kernel_S4_ok"), (3, 0, "kernel_S3_no"), (4, None, "kernel_S4_nonorm")]:
            rec = check_instance(tag, through_kernel, 4, S, norm, builder, records)
            assert rec["ok"], rec
            if tag == "kernel_S4_ok":
                assert rec["brute_valid"] > 0
            elif tag == "kernel_S3_no":
                assert rec["brute_valid"] == 0

    # Random tiny arbitrary incidence hypergraphs, including varying degrees.
    n_cases = 0
    for trial in range(10):
        L = rng.choice([3, 4, 5, 6])
        npts = rng.choice([1, 2, 3, 4, 5])
        through = []
        for _ in range(npts):
            k = rng.randint(1, L)
            through.append(sorted(rng.sample(range(L), k)))
        S = rng.choice([0, 1, 2, 3, 4, 5, 6, 10])
        norm = rng.choice([None, 0, rng.randrange(L)])
        for builder in builders:
            tag = f"rand{trial}_{builder.__name__}_L{L}_S{S}_norm{norm}"
            rec = check_instance(tag, through, L, S, norm, builder, records)
            assert rec["ok"], rec
        n_cases += 1

    # Stress the count>=5 versus <=4 boundary with one degree-8 point.
    # K=4; assignments with count_P=5,count_N=4 or vice versa must be rejected.
    through_boundary = [list(range(8))]
    for builder in builders:
        rec = check_instance("degree8_boundary", through_boundary, 8, 40, 0, builder, records)
        assert rec["ok"], rec
        assert rec["brute_valid"] > 0

    summary = dict(ok=all(r["ok"] for r in records), n_instance_checks=len(records),
                   total_assignments_checked=sum(r["assignments_checked"] for r in records),
                   elapsed_s=round(time.time() - t0, 3), records=records)
    (HERE / "unit_tests.json").write_text(json.dumps(summary, indent=1) + "\n")
    print(json.dumps({k: summary[k] for k in ("ok", "n_instance_checks", "total_assignments_checked", "elapsed_s")}), flush=True)


if __name__ == "__main__":
    main()
