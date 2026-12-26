"""SAT (PySAT CDCL) exact feasibility for R-invariant 2-covers; R line orbits 64 singletons +168 pairs.
Point load equations are cardinality exactly-2 over small supports; plus F=16,T=42."""
from __future__ import annotations
import json, sys, time
from collections import Counter
from pathlib import Path
import numpy as np
from pysat.card import CardEnc, EncType
from pysat.solvers import SolverNames, Solver

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from symlib import Geo, apply_matrix, orbit_partition, lines_to_mask, solve_orbits_cpsat

geo = Geo()
R = np.diag([1, -1, 1, -1]) % 7
perm, pmap = apply_matrix(geo, R)
orbs = orbit_partition(perm)
m = len(orbs)
A = []
for o in orbs:
    a = [0] * 400
    for l in o:
        for p in geo.lines[l]:
            a[p] += 1
    A.append(a)
coeffs = sorted(set(A[o][p] for o in range(m) for p in range(400)))
print("orbits", m, "coeff values", coeffs, "sizes", Counter(map(len, orbs)), flush=True)
# all coefficients should be 0/1
assert coeffs == [0, 1]
cnf = []
top = m
for p in range(400):
    lits = [o + 1 for o in range(m) if A[o][p]]
    # exactly 2
    cnf += CardEnc.equals(lits=lits, bound=2, top_id=top, encoding=EncType.seqcounter).clauses
    top = max(top, max(abs(l) for cl in cnf[-1:][0:1] for l in cl) if cnf else top)
# recompute top robustly
top = m
for p in range(400):
    pass
# CardEnc generated with top increment issue: rebuild properly by tracking max var id
cnf = []
top = m
for p in range(400):
    lits = [o + 1 for o in range(m) if A[o][p]]
    enc = CardEnc.equals(lits=lits, bound=2, top_id=top, encoding=EncType.totalizer)
    cnf += enc.clauses
    top = max(top, enc.nv)
singles = [o + 1 for o in range(m) if len(orbs[o]) == 1]
pairs = [o + 1 for o in range(m) if len(orbs[o]) == 2]
enc = CardEnc.equals(lits=singles, bound=16, top_id=top, encoding=EncType.totalizer)
cnf += enc.clauses; top = max(top, enc.nv)
enc = CardEnc.equals(lits=pairs, bound=42, top_id=top, encoding=EncType.totalizer)
cnf += enc.clauses; top = max(top, enc.nv)
print("CNF vars", top, "clauses", len(cnf), flush=True)
(HERE / "R_cnf_stats.json").write_text(json.dumps(dict(vars=top, clauses=len(cnf), n_orbits=m)) + "\n")

solvers = [
    ("cadical195", dict(name="cadical195")),
    ("glucose42", dict(name="glucose4")),
    ("minisat22", dict(name="minisat22")),
]
for name, kw in solvers:
    t = time.time()
    try:
        with Solver(bootstrap_with=cnf, **kw) as s:
            # try bounded? pysat solve_limited assumptions no timeout. Use interrupt timer.
            import threading
            timer = threading.Timer(45.0, s.interrupt)
            timer.start()
            sat = s.solve_limited(expect_interrupt=True)
            timer.cancel()
            el = time.time() - t
            print(name, "result", sat, "elapsed", round(el, 2), flush=True)
            if sat is True:
                model = set(v for v in s.get_model() if v > 0)
                chosen = [o for o in range(m) if o + 1 in model]
                S = sorted(l for o in chosen for l in orbs[o])
                ok, ld = geo.validate_2cover(S)
                lab, pr = geo.profile_label(S)
                print("  VALID", ok, "size", len(S), "loads", ld, "profile", lab, pr, flush=True)
                w = dict(matrix=R.tolist(), lines=S, mask_hex=format(lines_to_mask(S), "0100x"),
                         profile_label=lab, profile=pr, chosen_orbits=chosen, solver=name)
                (HERE / "R_valid_witness.json").write_text(json.dumps(w, indent=1) + "\n")
                print("  WROTE R_valid_witness.json", flush=True)
                break
    except Exception as e:
        print(name, "ERROR", type(e).__name__, str(e)[:200], flush=True)
