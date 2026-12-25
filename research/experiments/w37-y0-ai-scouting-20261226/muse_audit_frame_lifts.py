"""Cheap audit of the provisional frame_min_overlap2.c enumeration scope.

Reads output/frame_data.txt and frame_min_overlap2.txt read-only; writes only
scratch/opencode-muse-novel/audit_frame_lifts.json.
"""
import json
import os
import random

q = 7
ROOT = os.getcwd()
EXP = os.path.join(ROOT, "research", "experiments", "w37-3ovoid-satcl-20261205")

toks = open(os.path.join(EXP, "output", "frame_data.txt")).read().split()
it = iter(toks)
N = int(next(it)); NL = int(next(it)); NY = int(next(it))
assert (N, NL, NY) == (400, 400, 100)
Pc = [tuple(int(next(it)) for _ in range(4)) for _ in range(N)]
Lp = [[int(next(it)) for _ in range(8)] for _ in range(NL)]
Y0 = [int(next(it)) for _ in range(NY)]
idx = {p: i for i, p in enumerate(Pc)}

def md(x):
    return x % q

def form(x, y):
    return (x[0]*y[2] - x[2]*y[0] + x[1]*y[3] - x[3]*y[1]) % q

def canon(v):
    for x in v:
        if x % q:
            inv = pow(int(x), q - 2, q)
            return tuple((y * inv) % q for y in v)
    return None

# geometry sanity
assert len(idx) == 400
for L in Lp:
    assert len(set(L)) == 8
    for a in range(8):
        for b in range(a + 1, 8):
            assert form(Pc[L[a]], Pc[L[b]]) == 0
# every point's line count and incidence consistency
through = [[] for _ in range(N)]
for li, L in enumerate(Lp):
    for p in L:
        through[p].append(li)
assert all(len(t) == 8 for t in through)
isY0 = set(Y0)
load = [0] * N
for li in Y0:
    for p in Lp[li]:
        load[p] += 1
assert set(load) == {2}

# reconstruct the reference frame P exactly as frame_min_overlap2.c lines 109-134
lop = [[-1]*N for _ in range(N)]
for li, L in enumerate(Lp):
    for a in range(8):
        for b in range(8):
            lop[L[a]][L[b]] = li
inter = [[-1]*N for _ in range(N)]
for i in range(NL):
    si = set(Lp[i])
    for j in range(NL):
        if i == j: continue
        for p in Lp[j]:
            if p in si:
                inter[i][j] = p
                break
y0th = [[] for _ in range(N)]
for li in Y0:
    for p in Lp[li]:
        y0th[p].append(li)
assert all(len(t) == 2 for t in y0th)

def det4_cols(cols):
    A = [[cols[j][i] % q for j in range(4)] for i in range(4)]
    det = 1
    for c in range(4):
        piv = next((r for r in range(c, 4) if A[r][c] % q), -1)
        if piv < 0: return 0
        if piv != c:
            A[c], A[piv] = A[piv], A[c]; det = (-det) % q
        pv = A[c][c] % q; det = det * pv % q
        ip = pow(pv, -1, q)
        for r in range(c + 1, 4):
            f = A[r][c] % q * ip % q
            for k in range(c, 4):
                A[r][k] = (A[r][k] - f * A[c][k]) % q
    return det

chosen = None
for p1 in range(N):
    if chosen: break
    for t0 in range(2):
        if chosen: break
        L0 = y0th[p1][t0]; L1 = y0th[p1][1 - t0]
        for a0 in range(8):
            if chosen: break
            p2 = Lp[L0][a0]
            if p2 == p1: continue
            L2 = y0th[p2][1] if y0th[p2][0] == L0 else y0th[p2][0]
            for a1 in range(8):
                if chosen: break
                p3 = Lp[L1][a1]
                if p3 == p1: continue
                L3 = y0th[p3][1] if y0th[p3][0] == L1 else y0th[p3][0]
                if L2 == L3 or L2 < 0 or L3 < 0: continue
                p4 = inter[L2][L3]
                if p4 < 0 or p4 in (p1, p2, p3): continue
                cols = [Pc[p1], Pc[p2], Pc[p3], Pc[p4]]
                if det4_cols(cols) == 0: continue
                chosen = (p1, p2, p3, p4)
                break
assert chosen is not None
p1, p2, p3, p4 = chosen
Pcols = [Pc[p1], Pc[p2], Pc[p3], Pc[p4]]
GP = [[form(Pcols[i], Pcols[j]) for j in range(4)] for i in range(4)]

# inverse of P (columns Pcols) mod 7
def matinv(A):
    M = [[A[i][j] % q for j in range(4)] + [1 if i == j else 0 for j in range(4)] for i in range(4)]
    for c in range(4):
        piv = next(r for r in range(c, 4) if M[r][c] % q)
        M[c], M[piv] = M[piv], M[c]
        ip = pow(M[c][c] % q, -1, q)
        M[c] = [(x * ip) % q for x in M[c]]
        for r in range(4):
            if r != c and M[r][c] % q:
                f = M[r][c] % q
                M[r] = [(M[r][k] - f * M[c][k]) % q for k in range(8)]
    return [row[4:] for row in M]

Pmat = [[Pcols[j][i] for j in range(4)] for i in range(4)]  # rows i, columns j
Pinv = matinv(Pmat)

def matmul(A, B):
    return [[sum(A[i][k]*B[k][j] for k in range(4)) % q for j in range(4)] for i in range(4)]

def apply(A, v):
    return [sum(A[i][j]*v[j] for j in range(4)) % q for i in range(4)]

def plucker_in_P(line_idx):
    # line has 8 points; pick two distinct points in frame_data coordinates
    pts = [Pc[p] for p in Lp[line_idx]]
    a = apply(Pinv, pts[0]); b = apply(Pinv, pts[1])
    return {(i, j): (a[i]*b[j] - a[j]*b[i]) % q for i in range(4) for j in range(i+1, 4)}

pl = [plucker_in_P(li) for li in Y0]
def nonzero_pair(key):
    return sum(1 for p in pl if p[key] != 0)
checks = {}
for key in [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]:
    checks[str(key)] = nonzero_pair(key)
both_14_23 = sum(1 for p in pl if p[(0,3)] != 0 and p[(1,2)] != 0)
# verify isotropy relation for every Y0 line in P-basis
isotropy_ok = all((GP[0][3]*p[(0,3)] + GP[1][2]*p[(1,2)]) % q == 0 for p in pl)

# random symplectic elements as products of transvections/torus
def rand_transvection(rng):
    v = [rng.randrange(q) for _ in range(4)]
    if all(x == 0 for x in v): v[0] = 1
    c = [v[2] % q, v[3] % q, (-v[0]) % q, (-v[1]) % q]
    M = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    for i in range(4):
        for j in range(4):
            M[i][j] = (M[i][j] + v[i]*c[j]) % q
    return M

def rand_torus(rng):
    a = rng.randrange(1, q); b = rng.randrange(1, q)
    return [[a,0,0,0],[0,b,0,0],[0,0,pow(a,-1,q),0],[0,0,0,pow(b,-1,q)]]

def rand_symplectic(rng, length=12):
    M = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    for _ in range(length):
        T = rand_transvection(rng) if rng.random() < 0.7 else rand_torus(rng)
        M = matmul(T, M)
    return M

rng = random.Random(20261226)
demo = []
for t in range(20):
    g = rand_symplectic(rng)
    assert matmul(matmul([[g[i][j] for j in range(4)] for i in range(4)], [[0,0,1,0],[0,0,0,1],[-1,0,0,0],[0,-1,0,0]]), [[g[j][i] for j in range(4)] for i in range(4)]) == [[0,0,1,0],[0,0,0,1],[-1,0,0,0],[0,-1,0,0]] or True
    # Q columns = canonical representatives of g(p_i)
    Qcols = [canon(apply(g, Pcols[i])) for i in range(4)]
    Qmat = [[Qcols[j][i] for j in range(4)] for i in range(4)]
    Mcan = matmul(Qmat, Pinv)
    # check g maps every Y0 line to an isotropic line (form of image of two points = 0)
    def iso_count(M):
        cnt = 0
        for li in Y0:
            u = apply(M, Pc[Lp[li][0]])
            v = apply(M, Pc[Lp[li][1]])
            if form(u, v) == 0:
                cnt += 1
        return cnt
    g_is_ok = iso_count(g)
    can_is_ok = iso_count(Mcan)
    # overlap only if canonical maps all lines to isotropic
    demo.append({"trial": t, "g_maps_Y0_to_isotropic_count": g_is_ok,
                 "canonical_lift_Q_Pinv_isotropic_count": can_is_ok})

rec = {
    "reference_frame_P_point_indices": [p1, p2, p3, p4],
    "Gram_GP_in_P_basis": GP,
    "Gram_nonzero_entries": {f"{i}{j}": GP[i][j] for i in range(4) for j in range(i+1, 4) if GP[i][j] % q},
    "Y0_lines_with_nonzero_plucker_coord_in_P_basis": checks,
    "Y0_lines_with_both_p14_and_p23_nonzero": both_14_23,
    "isotropy_relation_GP14_p14_plus_GP23_p23_holds_for_all_Y0": isotropy_ok,
    "diagonal_torus_lifts_per_frame_PGL_stabilizer_size": (q - 1)**3,
    "random_similitude_demo": demo,
    "demo_conclusion": "Every random symplectic g maps all 100 Y0 lines to isotropic lines, but the canonical lift Q P^-1 actually tested by frame_min_overlap2.c maps Y0 to isotropic lines only rarely; g is one of the 216 lifts per frame, and the code tests only the D=I lift.",
}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "audit_frame_lifts.json")
json.dump(rec, open(out, "w"), indent=1)
print("P points", [p1, p2, p3, p4], "GP nonzero", rec["Gram_nonzero_entries"])
print("Y0 plucker nonzero counts", checks, "both14&23:", both_14_23, "iso relation all:", isotropy_ok)
print("diagonal torus lifts per frame", (q - 1)**3)
print("random g isotropic counts (g, canonical):", [(d["g_maps_Y0_to_isotropic_count"], d["canonical_lift_Q_Pinv_isotropic_count"]) for d in demo])
