#!/usr/bin/env python3
"""All prime-order symmetry classes vs a 2-cover disjoint from K2903 Y0.

The script is independent of the C quotient enumerator for its verdict:
it builds each line-orbit quotient model, forces every orbit meeting Y0 to 0,
checks root capacity contradictions, and otherwise solves the reduced 0/1
system with scipy.optimize.milp (HiGHS).

Run: python trivial_stabilizer_audit.py --out output/independent_audit.json
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import lil_matrix

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
QUOTIENT_DIR = ROOT / "research/experiments/w37-quotient-exact-20261206"
Y0_PATH = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"
sys.path.insert(0, str(QUOTIENT_DIR))
import quotient as Q  # noqa: E402

QPRIME = 7


def flat(rows):
    return [int(x) % QPRIME for row in rows for x in row]


# Four involution classes of Aut(W(3,7)): K1770.
# Two noncentral Sp involutions are both included for class A; they turn out
# to give identical reduced systems. Odd-order representatives are from
# K1734/K1735 (2 classes order 3, 1 order 5, 6 order 7).
REPS = [
    ("A_inner_diag_a", 2, flat([[1, 0, 0, 0], [0, 6, 0, 0], [0, 0, 1, 0], [0, 0, 0, 6]])),
    ("A_inner_diag_b", 2, flat([[6, 0, 0, 0], [0, 1, 0, 0], [0, 0, 6, 0], [0, 0, 0, 1]])),
    ("B_pseudo", 2, [0, 0, 6, 0, 0, 0, 0, 6, 1, 0, 0, 0, 0, 1, 0, 0]),
    ("C_outer", 2, flat([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 6, 0], [0, 0, 0, 6]])),
    ("D_class4", 2, [0, 0, 0, 1, 0, 0, 6, 0, 0, 1, 0, 0, 6, 0, 0, 0]),
    ("p3_00", 3, flat([[2, 0, 0, 0], [0, 2, 0, 0], [0, 0, 4, 0], [0, 0, 0, 4]])),
    ("p3_01", 3, flat([[1, 0, 0, 0], [0, 2, 0, 0], [0, 0, 1, 0], [0, 0, 0, 4]])),
    ("p5_02", 5, flat([[0, 0, 6, 1], [6, 6, 0, 6], [1, 0, 0, 0], [1, 1, 0, 0]])),
    ("q7_211a", 7, flat([[1, 0, 6, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])),
    ("q7_211b", 7, flat([[1, 0, 4, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])),
    ("q7_22a", 7, flat([[1, 0, 1, 0], [0, 1, 0, 1], [0, 0, 1, 0], [0, 0, 0, 1]])),
    ("q7_22b", 7, flat([[1, 0, 1, 0], [0, 1, 0, 3], [0, 0, 1, 0], [0, 0, 0, 1]])),
    ("q7_4a", 7, flat([[1, 0, 0, 0], [4, 1, 0, 1], [6, 1, 1, 4], [1, 0, 0, 1]])),
    ("q7_4b", 7, flat([[1, 0, 0, 0], [1, 1, 0, 3], [1, 3, 1, 1], [3, 0, 0, 1]])),
]

J = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [6, 0, 0, 0], [0, 6, 0, 0]], dtype=int)
SQUARES = {1, 2, 4}


def matmul(a, b):
    return (a @ b) % QPRIME


def projective_order(M):
    P = np.eye(4, dtype=int)
    for k in range(1, 30):
        P = matmul(P, M)
        for c in range(1, QPRIME):
            if np.array_equal(P, (c * np.eye(4, dtype=int)) % QPRIME):
                return k, c
    raise AssertionError("projective order not found <=29")


def matrix_order(M):
    P = np.eye(4, dtype=int)
    for k in range(1, 50):
        P = matmul(P, M)
        if np.array_equal(P, np.eye(4, dtype=int)):
            return k
    raise AssertionError("matrix order not found <=49")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(HERE / "output" / "independent_audit.json"))
    ap.add_argument("--milp-time", type=float, default=60.0)
    ap.add_argument("--no-milp", action="store_true")
    args = ap.parse_args()
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)

    Y0 = set(json.loads(Y0_PATH.read_text())["solution"])
    assert len(Y0) == 100
    reps = []
    for name, expected_order, flat0 in REPS:
        M = np.array(flat0, dtype=int).reshape(4, 4) % QPRIME
        S = matmul(matmul(M.T, J), M)
        c = int(S[0, 2] % QPRIME)
        assert c in range(1, QPRIME)
        assert np.all(S == (c * J) % QPRIME), name
        pord, scalar = projective_order(M)
        mord = matrix_order(M)
        assert pord in (2, 3, 5, 7), (name, pord)
        assert pord == expected_order, (name, pord, expected_order)
        reps.append(dict(name=name, flat=flat0, M=M.tolist(), projective_order=pord,
                         matrix_order=mord, symplectic_scalar=c,
                         coset=("PSp" if c in SQUARES else "outer_GSp")))

    rows = []
    for rep in reps:
        name = rep["name"]
        t0 = time.time()
        mod, info, (pts, lines, variables, side) = Q.model_for(
            name, rep["flat"], q=QPRIME, m=2, verbose=False, side="lines")
        # quotient.model_for records the matrix order, which is 2x the
        # projective order for the pseudo-involution and class4 representatives.
        assert info["order"] in (rep["projective_order"], rep["matrix_order"])
        assert side == "lines"
        forced = {k for k, orb in enumerate(variables)
                  if any(li in Y0 for li in orb)}
        free = [k for k in range(len(variables)) if k not in forced]
        free_capacity = sum(len(variables[k]) for k in free)

        root = []
        for idx, (rhs, terms) in enumerate(mod.cons):
            ft = [(v, w) for v, w in terms if v not in forced]
            max_free_sum = sum(w for _v, w in ft)
            if (not ft and rhs != 0) or rhs > max_free_sum:
                root.append(dict(row=idx, rhs=rhs, max_free_sum=max_free_sum,
                                 free_terms=len(ft)))

        status = "root_contradiction"
        if not root and not args.no_milp:
            A = lil_matrix((len(mod.cons), len(free)), dtype=float)
            rhs_vec = []
            for i, (rhs, terms) in enumerate(mod.cons):
                rhs_vec.append(rhs)
                for v, w in terms:
                    if v not in forced:
                        A[i, free.index(v)] = w
            res = milp(c=np.zeros(len(free)), integrality=np.ones(len(free)),
                       bounds=Bounds(0, 1),
                       constraints=LinearConstraint(A.tocsr(), np.array(rhs_vec),
                                                    np.array(rhs_vec)),
                       options={"presolve": True, "time_limit": args.milp_time})
            status = {0: "optimal", 1: "limit", 2: "infeasible",
                      3: "unbounded", 4: "other"}.get(res.status, str(res.status))
            # HiGHS status 2 is its infeasibility certificate status; SciPy's
            # boolean success flag is False for it, so rely on res.status.
        elif root:
            status = "root_contradiction"
        else:
            status = "milp_skipped"

        row = dict(
            name=name, projective_order=rep["projective_order"],
            matrix_order=rep["matrix_order"], symplectic_scalar=rep["symplectic_scalar"],
            coset=rep["coset"], line_orbits=len(variables),
            orbit_size_hist={str(s): sum(1 for o in variables if len(o) == s)
                             for s in sorted({len(o) for o in variables})},
            forced_zero=len(forced), free_variables=len(free),
            free_capacity=free_capacity, target=100,
            root_contradictions=len(root),
            first_root_witness=(root[0] if root else None),
            status=status, solutions_if_unsat=0 if status in
            ("root_contradiction", "infeasible") else None,
            wall_s=round(time.time() - t0, 3),
        )
        rows.append(row)
        print(f"{name:<18} pord={row['projective_order']} c={row['symplectic_scalar']} "
              f"orbits={row['line_orbits']:3} {row['orbit_size_hist']} forced={row['forced_zero']:3} "
              f"free={row['free_variables']:3}/{row['free_capacity']:3} "
              f"root={row['root_contradictions']:3} status={status}", flush=True)

    all_unsat = all(r["status"] in ("root_contradiction", "infeasible") for r in rows)
    result = dict(
        q=7, side="lines", m=2, fixed_cover="K2903 Y0 (100 lines)",
        representatives=reps,
        note=("Every hypothetical 2-cover Z disjoint from Y0 with a nontrivial "
              "stabilizer in Aut(W(3,7)) is invariant under a prime-order "
              "element of order 2,3,5,7. The representative rows cover all "
              "classes: order 2 has 4 classes (K1770; two inner reps included), "
              "order 3 has 2, order 5 has 1, order 7 has 6 (K1735)."),
        rows=rows, all_zero=all_unsat,
        conclusion=("No Y0-disjoint line-side 2-cover is invariant under any "
                    "prime-order automorphism. Hence any such Z has trivial "
                    "stabilizer in Aut(W(3,7)) and full orbit 276,595,200. "
                    "Conditional: this does not prove that such Z exists.")
        if all_unsat else "AUDIT INCOMPLETE: some rows not decided",
    )
    out.write_text(json.dumps(result, indent=1) + "\n")
    print("wrote", out)
    return 0 if all_unsat else 2


if __name__ == "__main__":
    raise SystemExit(main())
