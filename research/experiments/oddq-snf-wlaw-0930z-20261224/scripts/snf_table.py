"""SNF(M'_q) full table: 2-adic exponent structure vs dim ker B (0930z fastlane).

M'_q = [E[0]; (E[i]-E[0])/2] (h x h integer), det M' = +-det C (Lemma CR),
B = M' mod 2, dim ker2 B = #even SNF invariant factors (SNF theory).
gap := v2(det C) - dim ker B = sum over even factors of (e_i - 1).
"""
import json, sys
sys.path.insert(0, 'scripts')
from cprime_gram import build_Efull
from cprime_shadow_kernel import gf2_kernel

def snf_full(M):
    A = [row[:] for row in M]
    n = len(A); m = len(A[0]) if n else 0
    diag = []
    r = 0
    for c0 in range(min(n, m)):
        while True:
            piv = None
            for i in range(r, n):
                for j in range(c0, m):
                    if A[i][j] != 0:
                        if piv is None or abs(A[i][j]) < abs(A[piv[0]][piv[1]]):
                            piv = (i, j)
            if piv is None:
                break
            i, j = piv
            A[r], A[i] = A[i], A[r]
            for row in A:
                row[c0], row[j] = row[j], row[c0]
            pivval = A[r][c0]
            clean = True
            for i in range(r+1, n):
                if A[i][c0] != 0:
                    q = A[i][c0] // pivval
                    for j in range(c0, m):
                        A[i][j] -= q * A[r][j]
                    if A[i][c0] != 0:
                        clean = False
            for j in range(c0+1, m):
                if A[r][j] != 0:
                    q = A[r][j] // pivval
                    for i in range(r, n):
                        A[i][j] -= q * A[i][c0]
                    if A[r][j] != 0:
                        clean = False
            if clean:
                break
        if A[r][c0] != 0:
            diag.append(abs(A[r][c0]))
            r += 1
        else:
            diag.append(0)
    return diag

def v2(x):
    v = 0
    while x and x % 2 == 0: x //= 2; v += 1
    return v

def factorize(x):
    x = abs(x)
    f = {}
    p = 2
    while p * p <= x:
        while x % p == 0: f[p] = f.get(p, 0) + 1; x //= p
        p += 1
    if x > 1: f[x] = f.get(x, 0) + 1
    return f

datasets = []
for fn in ['cprime_small.json', 'cprime_big.json', 'cprime_q37.json']:
    datasets += json.load(open('outputs/' + fn))
datasets += json.load(open('outputs/ext_seq.json'))
for fn in ['cprime_data_q47.json', 'cprime_data_q53.json', 'cprime_data_q59.json',
           'cprime_data_q61.json']:
    datasets.append(json.load(open('outputs/' + fn)))

rows = []
for D in datasets:
    q = D['q']; h = D['h']
    E, pairs, u = build_Efull(D)
    Mp = [E[0][:]] + [[(E[i][c]-E[0][c])//2 for c in range(h)] for i in range(1,h)]
    B = [[Mp[i][c] % 2 for c in range(h)] for i in range(h)]
    dimker = len(gf2_kernel(B, h))
    d = snf_full(Mp)
    nonunit = [x for x in d if x != 1]
    prod = 1
    for x in d: prod *= x
    e2 = sorted(v2(x) for x in d if x % 2 == 0)
    v2det = sum(e2)
    rows.append({
        'q': q, 'h': h, 'dim_ker_B': dimker, 'v2_detC': v2det,
        'gap': v2det - dimker, 'e2_even_factors': e2,
        'nonunit_snf': nonunit, 'detC': prod,
        'factorization': factorize(prod),
        'snf_ok': all(d[i] != 0 and d[i+1] % d[i] == 0 for i in range(len(d)-1)),
    })
    print(f"q={q:3d} h={h:2d} dimker={dimker} v2={v2det} gap={v2det-dimker} "
          f"e2={e2} nonunit={nonunit}")

rows.sort(key=lambda r: r['q'])
json.dump(rows, open('outputs/snf2_all.json', 'w'), indent=1)
print('saved outputs/snf2_all.json')
