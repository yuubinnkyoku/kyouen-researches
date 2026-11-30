"""Verify |<generators>| = |Sp(4,5)| = 9,360,000 (independent of the orbit BFS)."""
import time
from sympy.combinatorics import Permutation, PermutationGroup
import gens_bench as GB
import orbits_core as C

t0 = time.time()
per = GB.perms(GB.generators())
syms = [Permutation([p[i] for i in range(C.NPTS)]) for p in per]
G = PermutationGroup(syms)
print("degree", G.degree, "n generators", len(G.generators))
print("order", G.order())
print("expected", C.ORDER_SP, "match", G.order() == C.ORDER_SP)
print("seconds", round(time.time() - t0, 2))
