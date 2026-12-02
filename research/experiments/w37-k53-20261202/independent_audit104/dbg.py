import sys, numpy as np
sys.path.insert(0, "research/experiments/w37-k53-20261202/independent_audit104")
from w3lib import Board
import search

b = Board(3)
rng = np.random.default_rng(12345)
S = search.find_movoid(b, 2, rng)
print("S", len(S), S)
c = b.counts(S, "iso")
print("hist", {k: c.count(k) for k in set(c)})
print("sum", sum(c))
