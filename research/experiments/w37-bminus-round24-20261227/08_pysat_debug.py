#!/usr/bin/env python3
"""Diagnose PySAT encoding: check known cover satisfies clauses; test without blocking clause."""
import json, time
from pathlib import Path
import numpy as np
from pysat.formula import CNF
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
N = np.load(OUT/"N.npy").astype(np.int64)
g = json.load(open(OUT/"geom.json"))
pairs = [tuple(x) for x in g["pairs"]]
known = np.load(OUT/"S_known.npy").astype(np.int64)
# inspect CardEnc outputs
for p in range(2):
    cols = [int(c)+1 for c in np.flatnonzero(N[p])]
    a = CardEnc.atmost(lits=cols, bound=2, vpool=None, top_id=400, encoding=EncType.seqcounter)
    b = CardEnc.atleast(lits=cols, bound=2, vpool=None, top_id=a.nv, encoding=EncType.seqcounter)
    print("point", p, "cols", cols, "atmost nv", a.nv, "nclauses", len(a.clauses), "atleast nv", b.nv, "nclauses", len(b.clauses), flush=True)
    # check known assignment on aux vars: need find satisfying aux. Instead just test full solver encoding.
# Build full formula as before, with separate aux allocations via IDPool-like ensure top ids.
cnf = CNF()
top = 400
clauses = []
for p in range(400):
    cols = [int(c)+1 for c in np.flatnonzero(N[p])]
    a = CardEnc.atmost(lits=cols, bound=2, vpool=None, top_id=top, encoding=EncType.seqcounter)
    top = max(top, a.nv)
    b = CardEnc.atleast(lits=cols, bound=2, vpool=None, top_id=top, encoding=EncType.seqcounter)
    top = max(top, b.nv)
    clauses.extend(a.clauses); clauses.extend(b.clauses)
print("after cards: top", top, "nclauses", len(clauses), flush=True)
base = top
m = []
for P, (l, bl) in enumerate(pairs):
    mv = base + 1 + P
    m.append(mv)
    x, y = l+1, bl+1
    clauses.append([x, y, -mv])
    clauses.append([x, -y, mv])
    clauses.append([-x, y, mv])
    clauses.append([-x, -y, -mv])
top = max(top, base+len(pairs))
print("full: nv", top, "nclauses", len(clauses), flush=True)
# Check known cover x, m=0 satisfies all clauses under some aux assignment? Solve with x fixed to known and m fixed0
fixed = []
for i in range(400):
    fixed.append(i+1 if known[0, i] else -(i+1))
for P in range(196):
    fixed.append(-m[P])
def check(model_set):
    bad = [c for c in clauses if not any(lit in model_set for lit in c)]
    return bad
# solve with assumptions x=known, m=0
with Solver(name="cadical153", bootstrap_with=clauses) as S:
    t=time.time(); sat = S.solve(assumptions=fixed)
    print("known cover with m=0:", sat, "time", time.time()-t, flush=True)
    if sat:
        model=set(S.get_model())
        bad=check(model)
        print("bad clauses under returned model", len(bad), bad[:3], flush=True)
import sys
sys.exit(0)
# solve without blocking m clause
with Solver(name="cadical153", bootstrap_with=clauses) as S:
    t=time.time(); sat=S.solve()
    print("without blocking:", sat, "time", time.time()-t, flush=True)
# with blocking
with Solver(name="cadical153", bootstrap_with=clauses+[m]) as S:
    t=time.time(); sat=S.solve()
    print("with blocking:", sat, "time", time.time()-t, flush=True)
    if sat:
        model=set(S.get_model())
        xs=[1 if (i+1) in model else 0 for i in range(400)]
        print("size", sum(xs), "loadsok", bool(((N @ np.array(xs))==2).all()), "mtrue", [P for P in range(196) if m[P] in model][:10], flush=True)
