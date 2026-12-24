"""Kernel-parameterized SAT for m=4 (75 decision bits from the GF(2) kernel).

Any 0/1 solution x satisfies Ap x = 2*1 ==> Ap x = 0 (mod 2), so
x in ker_F2(Ap), a 75-dimensional binary code.  Write x = B^T t with
t in {0,1}^75.  Each x_i is an XOR of a subset of t bits (Tseitin chain).
Add exact-2-of-6 clauses on the x_i (400 point rows).  Solve with proof-
logging CaDiCaL; UNSAT -> DRAT proof; SAT -> validate 4-cover.
"""
import argparse, json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "w37-3ovoid-plane-20261205"))
import wplane
from extend_cnf import plane_lines_cache
from itertools import combinations

fix = json.load(open(os.path.join(HERE, "output", "dual_q7_m2.json")))
fixed = set(fix["solution"]); q = fix["q"]
geo = wplane.build(q); nl = len(geo["iso_lines"])
free = [i for i in range(nl) if i not in fixed]
n = geo["n"]; pl = plane_lines_cache(geo); F = len(free)

Ap = [[0] * F for _ in range(n)]
for k, L in enumerate(free):
    for p in geo["iso_lines"][L]:
        Ap[p][k] = 1

# RREF over F_2 to get nullspace basis
A = [row[:] for row in Ap]
rows = n
piv_row = 0
pivot_cols = []
for c in range(F):
    piv = None
    for r in range(piv_row, rows):
        if A[r][c] & 1:
            piv = r; break
    if piv is None:
        continue
    A[piv_row], A[piv] = A[piv], A[piv_row]
    for r in range(rows):
        if r != piv_row and (A[r][c] & 1):
            A[r] = [a ^ b for a, b in zip(A[r], A[piv_row])]
    pivot_cols.append(c)
    piv_row += 1
    if piv_row == rows:
        break
rank = len(pivot_cols)
free_cols = [c for c in range(F) if c not in pivot_cols]
print("rank_F2", rank, "nullity", len(free_cols), flush=True)
assert len(free_cols) == 75

# basis[j] = null vector with free_col j = 1
basis = []
for j, fc in enumerate(free_cols):
    x = [0] * F
    x[fc] = 1
    for i, pc in enumerate(pivot_cols):
        x[pc] = A[i][fc]  # RREF: x_pc + A[i][fc]*1 = 0 over F2 -> x_pc = A[i][fc]
    basis.append(x)

# supports: which basis rows have 1 at column i
supp = [[] for _ in range(F)]
for j in range(75):
    for i in range(F):
        if basis[j][i]:
            supp[i].append(j)

# variable numbering: t_j = j+1 (1..75); x_i = 76+i (76..375); aux from 376
clauses = []
next_var = 76 + F

def add_xor_eq_x(ai, support, out_var):
    """enforce out_var = XOR(t_j for j in support) with Tseitin chain."""
    global next_var
    if not support:
        clauses.append([-out_var])
        return
    if len(support) == 1:
        t = support[0] + 1
        clauses.extend([[-out_var, t], [out_var, -t]])
        return
    cur = support[0] + 1
    for idx, tj in enumerate(support[1:], start=1):
        a = tj + 1
        if idx == len(support) - 1:
            z = out_var
        else:
            z = next_var; next_var += 1
        # z = cur XOR a
        clauses.extend([
            [-cur, -a, -z],
            [cur, a, -z],
            [cur, -a, z],
            [-cur, a, z],
        ])
        cur = z

xvar = {}
for i in range(F):
    xvar[i] = 76 + i
    add_xor_eq_x(i, supp[i], xvar[i])

rows_pt = [[ri for ri, L in enumerate(free) if p in geo["iso_lines"][L]] for p in range(n)]
assert all(len(r) == 6 for r in rows_pt)
for r in rows_pt:
    xv = [xvar[c] for c in r]
    for triple in combinations(xv, 3):
        clauses.append([-a for a in triple])
    for five in combinations(xv, 5):
        clauses.append(list(five))

print("total vars", next_var - 1, "clauses", len(clauses), flush=True)

ap = argparse.ArgumentParser()
ap.add_argument("--solver", default="Cadical153")
ap.add_argument("--proof", default="output/kernel_m4.drat")
ap.add_argument("--out", default="output/kernel_sat.json")
ap.add_argument("--cnf", default="output/kernel_m4.cnf")
a = ap.parse_args()

cnfpath = os.path.join(HERE, a.cnf)
with open(cnfpath, "w") as f:
    f.write(f"p cnf {next_var - 1} {len(clauses)}\n")
    for cl in clauses:
        f.write(" ".join(map(str, cl)) + " 0\n")

import pysat.solvers as solvers
cls = getattr(solvers, a.solver)
t0 = time.time()
with cls(bootstrap_with=clauses, with_proof=True) as g:
    res = g.solve()
    wall = round(time.time() - t0, 2)
    rec = {"solver": a.solver, "method": "kernel-parameterized SAT (75 XOR bits)",
           "decision_vars": 75, "total_vars": next_var - 1, "clauses": len(clauses),
           "wall_s": wall, "result": "SAT" if res else "UNSAT"}
    print("result", rec["result"], "wall", wall, flush=True)
    if res:
        model = g.get_model()
        true_set = set(v for v in model if v > 0)
        x = [1 if (76 + i) in true_set else 0 for i in range(F)]
        sel = sorted(free[i] for i in range(F) if x[i] == 1)
        full = sorted(list(fixed | set(sel)))
        pt = [0] * n; plc = [0] * n
        for L in full:
            for p in geo["iso_lines"][L]:
                pt[p] += 1
        for pi in range(n):
            for L in full:
                if L in pl[pi]:
                    plc[pi] += 1
        ok_pt = all(v == 4 for v in pt); ok_pl = all(v == 4 for v in plc)
        rec.update({"found": True, "selected_free": sel, "total_lines": len(full),
                    "point_ok": ok_pt, "plane_ok": ok_pl,
                    "validated_4cover": bool(ok_pt and ok_pl and len(full) == 200)})
        if rec["validated_4cover"]:
            json.dump({"q": q, "m": 4, "method": "kernel SAT point-only",
                       "fix": "output/dual_q7_m2.json", "solution": full,
                       "free_selected": sel, "validated_4cover": True},
                      open(os.path.join(HERE, "output", "final_m4_cover.json"), "w"), indent=1)
        print("validated_4cover", rec["validated_4cover"], flush=True)
    else:
        proof = g.get_proof()
        with open(os.path.join(HERE, a.proof), "w") as f:
            for line in proof:
                f.write(line + "\n")
        rec["proof_lines"] = len(proof)
        rec["proof_file"] = a.proof
        rec["cnf_file"] = a.cnf
        print("proof lines", len(proof), flush=True)
json.dump(rec, open(os.path.join(HERE, a.out), "w"), indent=1)
print("saved", flush=True)
