import time, json, sys, itertools, random
sys.path.insert(0, ".")
import w34lib as W
import sympy
from collections import Counter

bd = W.build_board()
ver = W.verify_board(bd)
N = W.incidence_matrix(bd)
A = bd["adj"]
n = len(A)

# --- correct NN^T = A + 5I
t = time.time()
NNT = [[sum(N[i][k] * N[j][k] for k in range(n)) for j in range(n)] for i in range(n)]
A5 = W.mat_add_scalar(A, 5)
print("NN^T == A+5I:", NNT == A5, "seconds:", round(time.time() - t, 3))

# --- check minimal polynomial product
P = W.mat_mul(W.mat_sub_scalar(A, 20), W.mat_mul(W.mat_sub_scalar(A, 3), W.mat_add_scalar(A, 5)))
print("(A-20I)(A-3I)(A+5I)==0:", all(x == 0 for row in P for x in row))

# --- sympy exact ranks
for name, M in [("N", N), ("A-3I", W.mat_sub_scalar(A, 3)),
                ("A+5I", W.mat_add_scalar(A, 5)), ("A-20I", W.mat_sub_scalar(A, 20))]:
    t = time.time()
    r = sympy.Matrix(M).rank()
    print("sympy rank(%s) = %d  (nullity %d)  seconds: %.3f" % (name, r, 85 - r, time.time() - t))

# --- debug Bareiss on small random matrices
def brute_rank(M):
    return sympy.Matrix(M).rank()

random.seed(1)
bad = 0
for trial in range(200):
    nn = random.randint(2, 7)
    M = [[random.randint(-2, 2) for _ in range(nn)] for _ in range(nn)]
    r1 = W.rank_q_bareiss(M)
    r2 = brute_rank(M)
    if r1 != r2:
        bad += 1
        if bad <= 3:
            print("BAREISS MISMATCH", r1, r2, M)
print("bareiss mismatches on 200 small random matrices:", bad)

# --- search quick tests
for m, cap in [(0, 5), (1, 30), (2, 30)]:
    t = time.time()
    res = W.constant_sets(m, bd, cap=cap)
    print("m=%d count=%d complete=%s nodes=%d seconds=%.2f example_size=%s" % (
        m, res["count"], res["complete"], res["nodes"], res["seconds"],
        len(res["examples"][0]) if res["examples"] else None))
    if res["examples"]:
        h = W.intersection_histogram(res["examples"][0], bd)
        print("   histogram:", h, "constant:", W.is_constant(res["examples"][0], m, bd))

# --- fix-point count for m=1
t = time.time()
res = W.constant_sets(1, bd, cap=30, fix_point=0)
print("m=1 fix_point=0 count=%d complete=%s nodes=%d seconds=%.2f" % (
    res["count"], res["complete"], res["nodes"], res["seconds"]))
if res["examples"]:
    h = W.intersection_histogram(res["examples"][0], bd)
    print("   histogram:", h)
