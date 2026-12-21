"""Cheap validation of the SAT encoding (no search involved).

Two checks:
 1. Build the k=2 CNF and fix all 400 point variables to a known 2-ovoid from
    partition_2ovoids.json.  The CNF must be SAT -- if the cardinality encoding were
    wrong, a true 2-ovoid would be rejected.
 2. Build the k=3 CNF and fix all 400 point variables to 0 (or to any vector that
    misses a line).  The CNF must be UNSAT with a one-line reason, showing the
    per-line exactly-3 constraint is actually active.

Both checks are decided by unit propagation, so they take milliseconds and say
nothing about the 3-ovoid question.  They only certify the plumbing of the SAT
route, which the killed runs could not certify on their own.

Writes sat_encoding_check.json.
"""

from __future__ import annotations

import json
import os
import time

import sys

import numpy as np

HERE0 = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE0)

import w37_geom as G  # noqa: E402
from sat_attempt import card_encoding  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
P0 = 0


def solve_fixed(clauses, x):
    """Solve CNF with every point variable fixed to x (assumptions)."""
    from pysat.solvers import Cadical195

    assumptions = [(i + 1) if v else -(i + 1) for i, v in enumerate(x)]
    with Cadical195(bootstrap_with=clauses) as s:
        return s.solve(assumptions=assumptions)


def main() -> None:
    g = G.build(7, verify=False, cross_check=False)
    out: dict = {"checks": []}

    with open(os.path.join(HERE, "..", "w37-k53-20261202", "independent_m3_partitions",
                           "partition_2ovoids.json"), encoding="utf-8") as fh:
        parts = json.load(fh)["parts"]

    # --- 1. known 2-ovoid must satisfy the k=2 CNF -------------------------- #
    t0 = time.time()
    clauses2, nv2 = card_encoding(g, k=2)
    x2 = np.zeros(g.n_points, dtype=np.int64)
    x2[parts["1"]] = 1
    sat2 = solve_fixed(clauses2, x2)
    out["checks"].append({
        "check": "known 2-ovoid accepted by the k=2 CNF",
        "expected": "SAT",
        "got": "SAT" if sat2 else "UNSAT",
        "passed": bool(sat2),
        "n_clauses": len(clauses2),
        "n_vars": nv2,
        "seconds": round(time.time() - t0, 2),
    })

    # --- 2. all-zero vector must be rejected by the k=3 CNF ----------------- #
    t0 = time.time()
    clauses3, nv3 = card_encoding(g, k=3)
    sat_zero = solve_fixed(clauses3, np.zeros(g.n_points, dtype=np.int64))
    out["checks"].append({
        "check": "all-zero vector rejected by the k=3 CNF (a line needs 3 points)",
        "expected": "UNSAT",
        "got": "SAT" if sat_zero else "UNSAT",
        "passed": not bool(sat_zero),
        "n_clauses": len(clauses3),
        "n_vars": nv3,
        "seconds": round(time.time() - t0, 2),
    })

    # --- 3. a 0/1 vector that fails some line must be rejected --------------- #
    t0 = time.time()
    xbad = np.zeros(g.n_points, dtype=np.int64)
    xbad[np.argsort(-np.asarray([len(t) for t in g.through]))[:150]] = 1  # arbitrary
    sat_bad = solve_fixed(clauses3, xbad)
    line_sums = np.array(g.line_sums(xbad.tolist()))
    out["checks"].append({
        "check": "arbitrary 150-point set rejected by the k=3 CNF",
        "expected": "UNSAT (it cannot have all line sums = 3)",
        "got": "SAT" if sat_bad else "UNSAT",
        "line_sums_histogram": {str(int(k)): int((line_sums == k).sum())
                                for k in np.unique(line_sums)},
        "passed": (not bool(sat_bad)) if not (line_sums == 3).all() else None,
        "n_clauses": len(clauses3),
        "n_vars": nv3,
        "seconds": round(time.time() - t0, 2),
    })

    out["all_passed"] = all(c["passed"] for c in out["checks"])
    out["meaning"] = ("the cardinality encoding is correct on known objects and does "
                      "reject invalid 0/1 vectors; this certifies the SAT plumbing only. "
                      "It is NOT evidence about the existence of a 3-ovoid.")
    with open(os.path.join(HERE, "sat_encoding_check.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1)
        fh.write("\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
