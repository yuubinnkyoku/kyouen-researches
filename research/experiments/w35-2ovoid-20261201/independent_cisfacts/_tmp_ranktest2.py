import random

def rank_int_fullpivot(M, n, m):
    A = [row[:] for row in M]
    prev = 1
    rank = 0
    kmax = min(n, m)
    for k in range(kmax):
        piv = None
        for i in range(k, n):
            for j in range(k, m):
                if A[i][j] != 0:
                    piv = (i, j); break
            if piv: break
        if piv is None:
            break
        i0, j0 = piv
        if i0 != k:
            A[k], A[i0] = A[i0], A[k]
        if j0 != k:
            for r in range(n):
                A[r][k], A[r][j0] = A[r][j0], A[r][k]
        pv = A[k][k]
        row_k = A[k]
        for i in range(k+1, n):
            ar = A[i]
            f = ar[k]
            if f == 0:
                continue
            for j in range(k+1, m):
                ar[j] = (ar[j]*pv - f*row_k[j]) // prev
            ar[k] = 0
        prev = pv
        rank += 1
    return rank

def rank_sympy(M):
    from sympy import Matrix
    return Matrix(M).rank()

rng = random.Random(1)
bad = 0
for trial in range(300):
    n = rng.randint(1, 7); m = rng.randint(1, 7)
    # mix of dense and sparse, with induced dependencies
    M = [[rng.choice([0,0,1,-1,2]) for _ in range(m)] for _ in range(n)]
    if n >= 3 and m >= 2 and rng.random() < 0.5:
        M[-1] = [2*M[0][j] - 3*M[1][j] for j in range(m)]   # dependent row
    if rng.random() < 0.5 and m >= 3:
        for r in range(n):
            M[r][-1] = M[r][0] + M[r][1]
    a = rank_int_fullpivot(M, n, m)
    b = rank_sympy(M)
    if a != b:
        bad += 1
        print("MISMATCH", n, m, a, b, M)
print("mismatches:", bad)
