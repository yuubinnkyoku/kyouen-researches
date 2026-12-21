#!/usr/bin/env python3
# Independent verification (pure Python, Leibniz 4x4 determinant) of witness configs.
# Checks: safety (no forbidden quadruple), maximality (every empty point blocked),
# and for multi-set witnesses: pairwise shared k-subsets (H edges).
import itertools, json

def det4(p, q, r, s):
    # points as (x, y); circle through p,q,r: x^2+y^2+Dx+Ey+F=0
    # det of [[x^2+y^2, x, y, 1]] x4 == 0  <=>  concyclic or collinear
    rows = []
    for (x, y) in (p, q, r, s):
        rows.append([x * x + y * y, x, y, 1.0])
    # Leibniz over permutations
    import math
    total = 0.0
    for perm in itertools.permutations(range(4)):
        sign = 1
        seen = [False] * 4
        # compute sign via cycle decomposition
        tmp = list(perm)
        # sign of permutation
        arr = list(perm)
        sgn = 1
        for i in range(4):
            while arr[i] != i:
                j = arr[i]
                arr[i], arr[j] = arr[j], arr[i]
                sgn = -sgn
        total += sgn * rows[0][perm[0]] * rows[1][perm[1]] * rows[2][perm[2]] * rows[3][perm[3]]
    return total

def forbidden(a, b, c, d, N):
    pts = [(i % N, i // N) for i in (a, b, c, d)]
    return abs(det4(*pts)) < 1e-6

def check_config(N, pts, label):
    P = N * N
    S = set(pts)
    assert len(S) == len(pts), "duplicate stones"
    # safety
    bad = 0
    for quad in itertools.combinations(sorted(S), 4):
        if forbidden(*quad, N):
            bad += 1
    # maximality
    unblocked = []
    for q in range(P):
        if q in S:
            continue
        ok = False
        for tri in itertools.combinations(sorted(S), 3):
            if forbidden(*(tri + (q,)), N):
                ok = True
                break
        if not ok:
            unblocked.append(q)
    print(f"{label}: size={len(S)} forbiddenQuadsInS={bad} unblockedEmptyPoints={len(unblocked)} {'SAFE+MAXIMAL' if bad==0 and not unblocked else 'FAIL'}")
    return bad == 0 and not unblocked

allok = True
# n=6 stranded-10 witnesses (comp classes 11/21/31)
N = 6
for cs, pts in [(11, [0,1,2,6,14,17,26,28,31,33]), (21, [0,1,2,10,17,20,25,31,33,35]), (31, [0,1,2,16,17,19,25,27,29,30])]:
    allok &= check_config(N, pts, f"n6 stranded-10 comp{cs}")

# n=6 minimal maximal-6
allok &= check_config(6, [1,2,18,19,23,31], "n6 minmax-6")
# n=5 minimal maximal-5
allok &= check_config(5, [2,6,7,8,22], "n5 minmax-5")

# n=5 43-comp maxima (5 sets), verify all safe+maximal, and H structure
m43 = [[0,1,2,9,11,13,15,22,24],[0,1,2,9,11,13,22,23,24],[0,1,2,11,13,15,22,23,24],[0,2,9,11,12,13,15,22,24],[0,2,9,11,13,15,22,23,24]]
for i, pts in enumerate(m43):
    allok &= check_config(5, pts, f"n5 comp43 maxima[{i}]")
# H edges: pairs sharing exactly 8 points
edges = [(i, j) for i in range(5) for j in range(i+1, 5) if len(set(m43[i]) & set(m43[j])) == 8]
print(f"n5 comp43 H: m=5 edges={len(edges)}: {edges}")

# n=4 220-comp: first 6 maxima from hdump
m220 = [[0,1,3,5,8,10,14],[0,1,3,5,8,12,14],[0,1,3,6,7,8,15],[0,1,3,6,8,14,15],[0,1,3,8,10,14,15],[0,1,5,6,7,9,14]]
for i, pts in enumerate(m220):
    allok &= check_config(4, pts, f"n4 comp220 maxima[{i}]")

# n=6 117-comp: all 11 maxima
m117 = json.loads('[[0,1,4,7,16,17,18,27,29,30,33],[0,1,5,7,16,17,18,27,29,30,33],[0,1,7,14,16,17,27,29,30,32,33],[0,2,5,7,14,16,18,22,27,29,33],[0,2,5,7,14,16,18,27,29,30,33],[0,4,5,7,14,16,18,27,29,30,33],[0,4,5,7,14,17,18,27,29,30,33],[0,4,7,14,16,17,18,27,29,30,33],[0,4,7,14,16,17,27,29,30,32,33],[0,5,7,14,16,17,18,22,27,29,33],[0,5,7,14,16,17,18,27,29,30,33]]')
for i, pts in enumerate(m117):
    allok &= check_config(6, pts, f"n6 comp117 maxima[{i}]")
edges117 = [(i, j) for i in range(11) for j in range(i+1, 11) if len(set(m117[i]) & set(m117[j])) == 10]
print(f"n6 comp117 H: m=11 edges={len(edges117)}")

# n=6 56-comp and 75-comp maxima
m56 = [[0,1,3,8,12,23,27,28,31,34,35],[1,3,8,12,15,23,27,28,31,34,35],[1,8,12,13,15,23,27,28,31,34,35],[4,8,12,13,15,23,27,28,31,34,35],[5,8,12,13,15,23,27,28,31,34,35]]
for i, pts in enumerate(m56):
    allok &= check_config(6, pts, f"n6 comp56 maxima[{i}]")
m75 = [[0,1,3,7,11,13,22,23,30,32,35],[0,1,3,7,11,13,22,24,30,32,35],[0,1,3,7,13,22,23,24,26,29,30],[0,1,3,7,13,22,23,24,29,30,32],[0,1,3,7,13,22,23,24,30,32,35],[1,3,7,8,13,22,23,24,30,32,35],[1,3,7,11,13,22,23,24,30,32,35]]
for i, pts in enumerate(m75):
    allok &= check_config(6, pts, f"n6 comp75 maxima[{i}]")

# n=5 37-comp maxima
m37 = [[0,1,3,6,10,12,17,22,23],[0,1,6,10,12,14,17,22,23],[0,3,4,6,10,12,17,22,23],[0,3,6,10,12,17,19,22,23]]
for i, pts in enumerate(m37):
    allok &= check_config(5, pts, f"n5 comp37 maxima[{i}]")

print("ALL WITNESSES:", "PASS" if allok else "FAIL")