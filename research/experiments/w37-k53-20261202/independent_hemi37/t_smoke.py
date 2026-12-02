import json, sys, time
sys.path.insert(0, '.')
from hemi_lib import Board, invariants, as_bool
import numpy as np

t0 = time.time()
b = Board(7)
print("build", round(time.time()-t0, 2), "s")
print(json.dumps(b.sanity(), default=str))
print("adj degree set:", sorted({int(b.adj[p].sum()) for p in range(b.np)}))
print("inc line sums:", sorted({int(b.inc[li].sum()) for li in range(b.nl)}))
# spread
import random
rng = random.Random(1)
t0 = time.time()
sp = b.find_spread(rng)
print("spread", len(sp), "lines in", round(time.time()-t0, 2), "s")
print("spread covers all:", bool(b.inc[sp].sum(0).all()))
