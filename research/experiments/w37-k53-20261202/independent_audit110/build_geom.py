import time, numpy as np
from wk import W3

for q in (5, 7):
    t0 = time.time()
    G = W3(q)
    info = G.check()
    A = G.A
    r = np.linalg.matrix_rank(A.astype(float))
    print(f"q={q} build {time.time()-t0:.1f}s", info)
    print(f"   A shape {A.shape}, rank(A) = {r}, dim ker = {A.shape[1]-r}")
    # row sums / col sums
    print("   row sums set:", set(map(int, A.sum(1))), " col sums set:", set(map(int, A.sum(0))))
    np.save(f"A_q{q}.npy", A)
