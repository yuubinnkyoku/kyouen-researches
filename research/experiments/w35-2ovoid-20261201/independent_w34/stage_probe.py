import time, json, sys
sys.path.insert(0, ".")
import w34lib as W

t0 = time.time()
bd = W.build_board()
t1 = time.time()
print("board build seconds:", round(t1 - t0, 3))
print("points:", len(bd["points"]), "lines:", len(bd["lines"]))

ver = W.verify_board(bd)
t2 = time.time()
print("verify seconds:", round(t2 - t1, 3))
for k, v in ver.items():
    print(" ", k, ":", v)

N = W.incidence_matrix(bd)
t3 = time.time()
print("incidence matrix seconds:", round(t3 - t2, 3), "shape", len(N), len(N[0]))

A = bd["adj"]

# exact ranks
t = time.time()
rB = W.rank_q_bareiss(N)
print("bareiss rank(N):", rB, "seconds:", round(time.time() - t, 3))

import sympy
t = time.time()
rS = sympy.Matrix(N).rank()
print("sympy rank(N):", rS, "seconds:", round(time.time() - t, 3))

t = time.time()
rA3 = W.rank_q_bareiss(W.mat_sub_scalar(A, 3))
print("bareiss rank(A-3I):", rA3, "seconds:", round(time.time() - t, 3))
t = time.time()
rA5 = W.rank_q_bareiss(W.mat_add_scalar(A, 5))
print("bareiss rank(A+5I):", rA5, "seconds:", round(time.time() - t, 3))
t = time.time()
rA20 = W.rank_q_bareiss(W.mat_sub_scalar(A, 20))
print("bareiss rank(A-20I):", rA20, "seconds:", round(time.time() - t, 3))

# check NN^T == A + 5I
t = time.time()
NT = list(zip(*N))
NNT = [[sum(a * b for a, b in zip(row, col)) for col in NT] for row in N]
A5 = W.mat_add_scalar(A, 5)
print("NN^T == A+5I:", NNT == A5, "seconds:", round(time.time() - t, 3))

# minimal polynomial check
t = time.time()
P = W.mat_mul(W.mat_sub_scalar(A, 20), W.mat_mul(W.mat_sub_scalar(A, 3), W.mat_add_scalar(A, 5)))
zero = all(x == 0 for row in P for x in row)
print("(A-20I)(A-3I)(A+5I)==0:", zero, "seconds:", round(time.time() - t, 3))

# approximate spectrum
import numpy as np
t = time.time()
ev = np.linalg.eigvalsh(np.array(A, dtype=float))
evr = [round(x, 6) for x in ev]
from collections import Counter
c = Counter(evr)
print("numpy spectrum multiplicities:", dict(sorted(c.items())))
print("numpy seconds:", round(time.time() - t, 3))

print("total probe seconds:", round(time.time() - t0, 3))
