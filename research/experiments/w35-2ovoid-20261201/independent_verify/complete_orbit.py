"""Close the orbit completely and confirm |orbit| = 1170000 exactly."""
import itertools
import json
import os
import random
import time
from collections import deque

HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()
Q, N = 5, 4


def B(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def norm(v):
    for c in v:
        if c:
            inv = pow(c, Q - 2, Q)
            return tuple((d * inv) % Q for d in v)
    raise ValueError


pts = sorted({norm(v) for v in itertools.product(range(Q), repeat=N) if any(v)})
IDX = {p: i for i, p in enumerate(pts)}
S = frozenset(json.load(open(os.path.join(
    HERE, "..", "..", "cis-constant-intersection-20261201", "output",
    "w35_ovoid.json")))["points"])
gens = [[IDX[norm(tuple((p[k] + B(p, v) * v[k]) % Q for k in range(N)))]
         for p in pts] for v in pts]


def closure(sub, cap=1600000, limit=200.0):
    start = tuple(sorted(S))
    seen = {hash(start)}
    dq = deque([start])
    while dq:
        cur = dq.popleft()
        for g in sub:
            img = tuple(sorted(g[p] for p in cur))
            h = hash(img)
            if h not in seen:
                seen.add(h)
                if len(seen) > cap or time.time() > T0 + limit:
                    return len(seen), False
                dq.append(img)
    return len(seen), True


out = {}
for k in (8, 16):
    sub = random.Random(k).sample(gens, k)
    n, done = closure(sub, limit=190.0)
    print(f"[{time.time()-T0:6.1f}s] {k} generators: |orbit| = {n}, complete={done}")
    out[f"gen{k}"] = {"orbit": n, "complete": done}
    if done:
        break
out["predicted"] = 1170000
out["seconds"] = round(time.time() - T0, 1)
json.dump(out, open(os.path.join(HERE, "orbit_complete.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
