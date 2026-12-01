"""Quick benchmark: per-pair strict CNF, 20 random pairs, with flush."""
import sys, time, random
from collections import Counter
from satcore import make_solver, solve_extras, verify_blocking, model_to_set, NP

random.seed(1)
pairs = []
seen = set()
while len(pairs) < 20:
    a, b = random.randrange(NP), random.randrange(NP)
    if a != b:
        k = (min(a, b), max(a, b))
        if k not in seen:
            seen.add(k); pairs.append(k)

t0 = time.time()
st = Counter()
for (a, b) in pairs:
    s, nv = make_solver([a, b])
    tb = time.time()
    r = s.solve()
    dt = time.time() - tb
    s.delete()
    st["SAT" if r else "UNSAT"] += 1
    print(f"pair {a},{b}: {'SAT' if r else 'UNSAT'} {dt*1000:.1f}ms  nv={nv}", flush=True)
print("total", f"{time.time()-t0:.2f}s", dict(st), flush=True)
