"""CP-SAT enumeration of 2-ovoids of W(3,5) through a fixed pair.

Model: 156 Boolean variables x_p, one exactly-2 cardinality constraint per line,
plus x_p = x_q = 1.  Enumerates all solutions and writes each as 52 bytes
(point indices) to a binary file for the C histogram classifier.
"""
import itertools
import json
import sys
import time

sys.path.insert(0, "_vendor")
from ortools.sat.python import cp_model

P = 5
INV = {0: 0, 1: 1, 2: 3, 3: 2, 4: 4}


def canon(v):
    for x in v:
        if x % P:
            f = INV[x % P]
            return tuple((y * f) % P for y in v)
    raise ValueError


def B(u, v):
    return (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % P


pts = sorted({canon(v) for v in itertools.product(range(P), repeat=4) if any(v)})
idx = {p: i for i, p in enumerate(pts)}
lines = set()
for i in range(156):
    for j in range(i + 1, 156):
        if B(pts[i], pts[j]) == 0:
            L = frozenset(
                idx[canon(tuple((a * pts[i][k] + b * pts[j][k]) % P for k in range(4)))]
                for a in range(P) for b in range(P) if (a, b) != (0, 0))
            lines.add(L)
lines = sorted(lines, key=sorted)
assert len(lines) == 156
p = idx[(1, 0, 0, 0)]
q = idx[(0, 0, 1, 0)] if sys.argv[1] == "col" else idx[(0, 1, 0, 0)]
cap = int(sys.argv[2]) if len(sys.argv) > 2 else 0
outfile = sys.argv[3] if len(sys.argv) > 3 else None

model = cp_model.CpModel()
x = [model.NewBoolVar(f"x{i}") for i in range(156)]
for L in lines:
    model.Add(sum(x[i] for i in L) == 2)
model.Add(x[p] == 1)
model.Add(x[q] == 1)

solver = cp_model.CpSolver()
solver.parameters.num_search_workers = 1
solver.parameters.enumerate_all_solutions = True
# deterministic, no extra logging
solver.parameters.log_search_progress = False


class CB(cp_model.CpSolverSolutionCallback):
    def __init__(self):
        super().__init__()
        self.count = 0
        self.buf = bytearray()
        self.t0 = time.perf_counter()

    def OnSolutionCallback(self):
        mask = 0
        for i, v in enumerate(x):
            if self.Value(v):
                mask |= 1 << i
        if mask.bit_count() != 52:
            raise RuntimeError("bad size")
        for i in range(156):
            if (mask >> i) & 1:
                self.buf.append(i)
        self.count += 1
        if self.count % 20000 == 0:
            print(f"  ... {self.count} solutions, {time.perf_counter()-self.t0:.1f}s", flush=True)
        if cap and self.count >= cap:
            self.StopSearch()


cb = CB()
t0 = time.perf_counter()
status = solver.SearchForAllSolutions(model, cb)
dt = time.perf_counter() - t0
print(f"case={sys.argv[1]} p={p} q={q} count={cb.count} status={solver.StatusName(status)} wall={dt:.3f}s")
if outfile:
    with open(outfile, "wb") as f:
        f.write(cb.buf)
    print("wrote", outfile, len(cb.buf), "bytes")
